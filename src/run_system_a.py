"""Offline calibration only. A trusted parent holds Windows protection during all worker I/O."""
import json
import sys
from pathlib import Path
from time import perf_counter
import subprocess
import hashlib
from collections import Counter
import statistics
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from development_access import calibration_inputs,deny_sensitive_reads,sensitive_files
from common_document import require
OUT=ROOT/"runs/system-a"


def frozen():
    for folder,pin in [("qasper-selection","7bab3fd479c5b0857a9b92f6f3b4115342468f50c39f06e715e64b6d1f0b8112"),
                       ("qasper-development","c769090b304c09579c2bd99425bfd257a2ed705c7595942f77c344d025667cda")]:
        f=ROOT/"runs"/folder/"SHA256SUMS.txt"
        require(hashlib.sha256(f.read_bytes()).hexdigest()==pin,"Digest list changed")
        for line in f.read_text().splitlines():
            h,path=line.split("  ")
            require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,"Frozen file changed: "+path)


def check_guard():
    files=sensitive_files()
    for p in files:
        try:
            with p.open("rb"):
                raise RuntimeError("Protected file was accessible")
        except PermissionError as ex:
            require(ex.errno==13,"Unexpected file error")
    return len(files)


def dump(name,value):
    data=(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
    target=OUT/name
    temp=target.with_suffix(target.suffix+".writing")
    temp.write_bytes(data)
    require(temp.read_bytes()==data,"Staging changed")
    temp.replace(target)
    require(json.loads((OUT/name).read_bytes())==value,"Output verification")


def worker(mode):
    count=check_guard()
    import system_a as a
    import audit_qasper_lengths as audit
    import numpy as np
    import onnxruntime as ort
    ort.disable_telemetry_events()
    require("CPUExecutionProvider" in ort.get_available_providers(),"CPU unavailable")
    tok,codec=a.environment(),audit.tokenizer()
    pairs=calibration_inputs("retrieval")
    require(tuple(q.question for q,p in pairs)==calibration_inputs("generation"),"Input mismatch")
    dry=mode=="--check"
    if not dry:
        start=perf_counter()
        model=a.Encoder()
        load=perf_counter()-start
    results=[]
    data=[]
    for q,doc in pairs:
        start=perf_counter()
        view=doc.render("plain")
        ws=a.windows(doc.paper_id,view,tok)
        chunk_ms=1000*(perf_counter()-start)
        ids=tok.encode(q.question,add_special_tokens=False).ids
        require(tok.encode(q.question).ids==[0,*ids,2],"Query token boundary")
        info=dict(paper_id=doc.paper_id,question_id=q.question_id,chunk_count=len(ws),
                  bge_paper_tokens=ws[-1].stop,bge_question_tokens=len(ids),last_window=len(ws[-1].ids),
                  duplicate_text_windows=len(ws)-len({view.text[w.start:w.end] for w in ws}),
                  render_and_chunk_ms=chunk_ms)
        if dry:
            # Strictly an assembly test. No fabricated embedding or similarity.
            require(ws==a.windows(doc.paper_id,view,tok),"Unstable chunking")
            order=[(w,None) for w in ws]
        else:
            t=perf_counter()
            m=np.stack([model.embed(w.ids) for w in ws])
            info["embedding_and_index_ms"]=1000*(perf_counter()-t)
            require(np.allclose(np.linalg.norm(m,axis=1),1.0,rtol=0,atol=1e-12),"Dense vector norms")
            info["index_bytes"]=m.nbytes
            info["embedding_dimensions"]=m.shape[1]
            info["vector_digest"]=hashlib.sha256(m.tobytes()).hexdigest()
            t=perf_counter()
            vector=model.embed(ids)
            info["query_embedding_ms"]=1000*(perf_counter()-t)
            info["query_vector_digest"]=hashlib.sha256(vector.tobytes()).hexdigest()
            t=perf_counter()
            order=a.rank(doc.paper_id,ws,m,vector)
            info["cosine_and_sort_ms"]=1000*(perf_counter()-t)
            direct=[float(np.dot(row,vector)/(np.linalg.norm(row)*np.linalg.norm(vector))) for row in m]
            require(all(abs(score-direct[w.num-1])<1e-12 for w,score in order),"Cosine discrepancy")
            require([w.num for w,_ in order]==sorted(range(1,len(ws)+1),key=lambda n:(-direct[n-1],n)),
                    "Reference ranking differs")
            require(order==a.rank(doc.paper_id,ws,m,vector),"Unstable rank")
            require(np.array_equal(model.embed(ws[0].ids),m[0]),"Repeat embedding changed")
            info["ranking"]=[{"window":w.num,"score":s,"plain_chars":[w.start,w.end],
                              "bge_tokens":[w.first,w.stop]} for w,s in order]
        for cap in a.CFG["caps"]:
            t=perf_counter()
            row=a.assemble(doc.paper_id,view,order,cap,codec)
            elapsed=1000*(perf_counter()-t)
            a.verify_assembly(row,view,order,codec)
            require(row==a.assemble(doc.paper_id,view,order,cap,codec),"Assembly replay changed")
            row.update(question_id=q.question_id,paper_id=doc.paper_id)
            if dry:
                row.pop("evidence")
                row["windows"]=len(row["selected"])
                row["truncated"]=row["selected"][-1]["truncated"]
                row["partial_spans"]=sum(r["partial"] for x in row["selected"] for r in x["source"])
                del row["selected"]
            else:
                row["assembly_ms"]=elapsed
                row["retrieval_ms"]=info["query_embedding_ms"]+info["cosine_and_sort_ms"]+elapsed
            results.append(row)
        data.append(info)
        if not dry:
            dump("progress.json",dict(completed_papers=len(data),papers=data,cases=results,
                                      status="intermediate only"))
        print("Checked calibration paper",len(data),"of 10",flush=True)
    require(len(data)==10 and len(results)==30 and count==check_guard(),"Incomplete run")
    doc={"mode":"source-order fixture only; no dense retrieval" if dry else "BGE-M3 dense",
         "protected_opens_denied_per_probe":count,"papers":data,"cases":results}
    if not dry:
        doc["model_load_including_digest_seconds"]=load
        doc["total_preprocessing_seconds"]=sum(
            p["render_and_chunk_ms"]+p["embedding_and_index_ms"] for p in data)/1000
        doc["by_budget"]={}
        for cap in a.CFG["caps"]:
            sub=[s for s in results if s["cap"]==cap]
            doc["by_budget"][str(cap)]=dict(count=len(sub),tokens=[r["used"] for r in sub],
                unused=[r["unused"] for r in sub],median_ms=statistics.median(r["retrieval_ms"] for r in sub),
                mean_ms=statistics.mean(r["retrieval_ms"] for r in sub),
                truncated=sum(r["selected"][-1]["truncated"] for r in sub),
                repeated_source_characters=sum(r["overlap_source_chars"] for r in sub))
        baseline=OUT/"retrieval.json"
        if baseline.exists():
            def stable(value):
                if isinstance(value,dict):
                    return {k:stable(v) for k,v in value.items() if not k.endswith(("_seconds","_ms"))}
                if isinstance(value,list):
                    return list(map(stable,value))
                return value
            require(stable(doc)==stable(json.loads(baseline.read_bytes())),"Dense replay mismatch")
            dump("dense_replay.json",dict(match=True,validated_rows=len(results),
                 baseline_sha256=hashlib.sha256(baseline.read_bytes()).hexdigest(),
                 repeat_by_budget=doc["by_budget"]))
            return
        dump("example.json",dict(note="First calibration question in the fixed input order",
                                  question=pairs[0][0].question,cases=results[:3]))
    dump("assembly_checks.json" if dry else "retrieval.json",doc)
    print(len(data),len(results),sum(x["chunk_count"] for x in data),doc["mode"])


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--guarded" and sys.argv[2] in ("--check","--dense"):
        worker(sys.argv[2])
    elif sys.argv[1:] in (["--check"],["--dense"]):
        frozen()
        OUT.mkdir(parents=True,exist_ok=True)
        try:
            with deny_sensitive_reads():
                subprocess.run([sys.executable,"-I","-B",__file__,"--guarded",sys.argv[1]],
                               cwd=ROOT,check=True,close_fds=True)
        finally:
            frozen()
    else:
        raise SystemExit("Use --check for source-order tests or --dense for the verified local model.")
