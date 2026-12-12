"""System A. Pure windowing, exact local dense search and evidence assembly."""
import hashlib
import json
import math
import os
from pathlib import Path
from dataclasses import dataclass
from importlib.metadata import version
import sys

os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",TOKENIZERS_PARALLELISM="false",
                  HF_HUB_OFFLINE="1",HF_HUB_DISABLE_TELEMETRY="1")
import numpy as np
from tokenizers import Tokenizer
from common_document import require

ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"config/system_a.v1.json").read_bytes())
MODEL=ROOT/"work/system-a"/CFG["revision"]/"onnx"
WEIGHTS=MODEL/"model.onnx_data"


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def environment():
    lock=ROOT/"config/system_a_runtime.lock"
    require(sha(lock)==CFG["runtime_lock_sha256"],"Lock changed")
    require(Path(sys.prefix).resolve()==ROOT/".venv","Wrong environment")
    for row in lock.read_text().splitlines():
        dist,v=row.split()[0].split("==")
        require(version(dist)==v,dist+" version changed")
    for name in ("tokenizer.json","model.onnx"):
        require(sha(MODEL/name)==CFG["model_assets"][name],name+" checksum")
    require((CFG["chunk_tokens"],CFG["overlap"],CFG["caps"],CFG["dimensions"])==
            (512,64,[1000,2000,4000],1024),"Design differs")
    t=Tokenizer.from_file(str(MODEL/"tokenizer.json"))
    require(t.get_vocab_size()==250002 and t.padding is None and t.truncation is None,"Tokenizer setup")
    require(t.encode("Hello world").ids==[0,35378,8999,2] and
            t.encode("Hello world",add_special_tokens=False).ids==[35378,8999],"Tokenizer fixture")
    return t


@dataclass(frozen=True)
class Window:
    paper:str
    num:int
    first:int
    stop:int
    start:int
    end:int
    ids:tuple


def windows(pid,view,tok):
    raw=tok.encode(view.text,add_special_tokens=False)
    ids,offsets=raw.ids,raw.offsets
    out=[]
    for a in range(0,len(ids),448):
        b=min(len(ids),a+512)
        # Source offsets, never decoded normalized text. Preserve gaps at the end of a window.
        start=offsets[a][0] if a else 0
        end=max(offsets[b-1][1],offsets[b][0]) if b<len(ids) else len(view.text)
        w=Window(pid,len(out)+1,a,b,start,end,tuple(ids[a:b]))
        require(0<=start<end<=len(view.text) and view.text[start:end].strip(),"Empty window")
        if out:
            require(out[-1].stop-a==64 and out[-1].ids[-64:]==w.ids[:64],"Overlap")
        out.append(w)
        if b==len(ids):
            break
    require(out and list(out[0].ids)+[j for w in out[1:] for j in w.ids[64:]]==ids,"Token coverage")
    require(all(w.stop-w.first==512 for w in out[:-1]) and out[-1].stop==len(ids),"Window length")
    return out


class Encoder:
    def __init__(self):
        require(WEIGHTS.is_file() and WEIGHTS.stat().st_size==2266820608,"Missing or incomplete external weights")
        require(sha(WEIGHTS)==CFG["model_assets"][WEIGHTS.name],"Weights checksum mismatch")
        import onnxruntime as ort
        ort.disable_telemetry_events()
        opts=ort.SessionOptions()
        opts.intra_op_num_threads=CFG["threads"]
        opts.inter_op_num_threads=1
        opts.execution_mode=ort.ExecutionMode.ORT_SEQUENTIAL
        opts.enable_cpu_mem_arena=False
        opts.enable_mem_pattern=False
        opts.graph_optimization_level=ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
        self.session=ort.InferenceSession(str(MODEL/"model.onnx"),opts,providers=["CPUExecutionProvider"])
        require(self.session.get_providers()==["CPUExecutionProvider"],"Unexpected provider")
        require({v.name for v in self.session.get_inputs()}=={"input_ids","attention_mask"} and
                "sentence_embedding" in {v.name for v in self.session.get_outputs()},"ONNX contract")

    def embed(self,ids):
        require(0<len(ids)<=8190,"Payload length")
        batch=np.asarray([[0,*ids,2]],dtype=np.int64)
        vec=self.session.run(["sentence_embedding"],{"input_ids":batch,"attention_mask":np.ones_like(batch)})[0]
        require(vec.shape==(1,1024) and np.isfinite(vec).all(),"Dense output")
        a=vec[0].astype(np.float64)
        norm=np.linalg.norm(a)
        require(norm>0 and np.isfinite(norm),"Bad dense norm")
        return a/norm


def rank(pid,chunks,matrix,q):
    require(len(chunks)>0 and all(w.paper==pid for w in chunks),"Cross-paper candidate")
    m=np.asarray(matrix,dtype=np.float64)
    q=np.asarray(q,dtype=np.float64)
    require(m.shape==(len(chunks),1024) and q.shape==(1024,),"Vector dimensions")
    lengths=np.linalg.norm(m,axis=1)*np.linalg.norm(q)
    require(np.all(lengths>0) and np.isfinite(lengths).all(),"Non-finite or empty vector")
    scores=(m@q)/lengths
    require(np.isfinite(scores).all() and np.max(np.abs(scores))<=1+1e-12,"Cosine range")
    return sorted(zip(chunks,map(float,scores)),key=lambda x:(-x[1],x[0].num))


def provenance(view,a,b):
    refs=[]
    for s in view.spans:
        lo,hi=max(a,s.content_start),min(b,s.end)
        if lo<hi:
            refs.append(dict(pointer=s.block.pointer,section=s.block.section,
                       source_chars=[lo-s.content_start,hi-s.content_start],
                       plain_chars=[lo,hi],partial=(lo>s.content_start or hi<s.end)))
    return refs


def assemble(pid,view,ordered,cap,codec):
    """Use complete formatted candidate encodes. Trim only the first non-fitting window.
    Preserve Unicode, don't credit partial source blocks as complete.
    """
    evidence=""
    selected=[]
    intervals=[]
    for w,score in ordered:
        require(pid==w.paper,"Wrong paper")
        prefix=evidence+("\n\n" if evidence else "")+f"[D:{pid} W:{w.num}]\n"
        src=view.text[w.start:w.end]
        encoded=codec.encode_ordinary(prefix+src)
        partial=len(encoded)>cap
        if partial:
            # Prefix bytes of the full rendered string. Drop only an incomplete final codepoint.
            tail=codec.decode_bytes(encoded[:cap]).decode("utf-8",errors="ignore")
            require((prefix+src).startswith(tail),"Non-prefix truncation")
            if not tail.startswith(prefix):
                break
            src=tail[len(prefix):]
            while src and len(codec.encode_ordinary(prefix+src))>cap:
                src=src[:-1]
        if not src.strip():
            break
        stop=w.start+len(src)
        refs=provenance(view,w.start,stop)
        if not refs:
            break
        evidence=prefix+src
        for ref in refs:
            lo,hi=ref["plain_chars"]
            ref["evidence_chars"]=[len(prefix)+lo-w.start,len(prefix)+hi-w.start]
            intervals.append((lo,hi))
        selected.append(dict(window=w.num,score=score,full_window_bge_tokens=[w.first,w.stop],
                             included_plain_chars=[w.start,stop],evidence_chars=[len(prefix),len(evidence)],
                             truncated=partial,source=refs))
        if partial or len(encoded)==cap:
            break
    used=len(codec.encode_ordinary(evidence))
    require(selected and 0<used<=cap,"Invalid evidence length")
    edge=unique=gross=0
    for lo,hi in sorted(intervals):
        gross+=hi-lo
        unique+=max(0,hi-max(edge,lo))
        edge=max(edge,hi)
    return dict(cap=cap,used=used,unused=cap-used,evidence=evidence,selected=selected,
                unique_source_chars=unique,overlap_source_chars=gross-unique)


def verify_assembly(row,view,ordered,codec):
    actual=codec.encode_ordinary(row["evidence"])
    require(len(actual)==row["used"]==row["cap"]-row["unused"] and
            codec.decode_bytes(actual)==row["evidence"].encode(),"Evidence accounting")
    parts=[]
    for i,entry in enumerate(row["selected"]):
        chunk=ordered[i][0]
        a,b=entry["included_plain_chars"]
        require(chunk.num==entry["window"] and a==chunk.start and a<b<=chunk.end,"Ranking or slice")
        require((b<chunk.end)==entry["truncated"] and
                (not entry["truncated"] or i==len(row["selected"])-1),"Truncation order")
        parts.append(f"[D:{chunk.paper} W:{chunk.num}]\n"+view.text[a:b])
        for ref in entry["source"]:
            span=next(s for s in view.spans if s.block.pointer==ref["pointer"])
            x,y=ref["source_chars"]
            lo,hi=ref["evidence_chars"]
            require(row["evidence"][lo:hi]==span.block.text[x:y] and
                    ref["partial"]==(x!=0 or y!=len(span.block.text)),"Provenance mismatch")
    require("\n\n".join(parts)==row["evidence"],"Evidence reconstruction")
