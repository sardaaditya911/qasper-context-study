"""Audit saved Markdown, scores and evidence using clean inputs and a separate reconstruction."""
import csv
from fractions import Fraction
import io
import json
import math
from pathlib import Path
import re
import sys
import unicodedata
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from common_document import require
from development_access import calibration_inputs
from audit_qasper_lengths import tokenizer
from run_system_b import OUT, CONFIG, guarded, probe, digest, save, stable, encoded

CFG = json.loads((ROOT/"config/system_b.v1.json").read_bytes())


def lexical(s):
    s = unicodedata.normalize("NFKC",s).casefold().replace("’","'")
    return re.findall(CFG["token_pattern"], re.sub(r"n't\b"," not",s))


def inspect_sections(view,q,p):
    raw = lexical(q.question)
    keys = set(raw).difference(CFG["stopwords"])
    cue = bool(set(raw).intersection(CFG["cue_words"] + CFG["cue_symbols"]))
    cue |= any(" "+k+" " in " "+" ".join(raw)+" " for k in CFG["cue_phrases"])
    cue |= any(c.isdecimal() for word in raw for c in word)
    require(sorted(keys)==p["terms"] and cue==p["numeric_or_table_cue"],"Query normalisation")
    groups = {}
    for i,s in enumerate(view.spans):
        b = s.block
        desc = p["blocks"][i]
        require(desc == dict(pointer=b.pointer, kind=b.kind, path=list(b.path), section=b.section,
                caption=b.caption, start=s.start, content_start=s.content_start, end=s.end), "Map")
        if b.kind=="title":
            continue
        sid = "A" if b.kind=="abstract" else f"C{b.caption}" if b.kind=="caption" else f"S{b.section}"
        groups.setdefault(sid, (i,[]))[1].append(s)
    expected = []
    for sid,(i,spans) in groups.items():
        head = spans[0].block if spans[0].block.kind=="heading" else None
        payload = [s for s in spans if s.block.kind!="heading"]
        if not payload:
            continue
        h = keys.intersection(lexical(head.text if head else ""))
        body = {w for s in payload for w in lexical(s.block.text)}
        b = keys.intersection(body)
        t = int(cue and sid.startswith("C"))
        d = max(len(keys),1)
        score = 4*Fraction(len(h),d)+Fraction(len(b),d)+t
        info = dict(section_id=sid, source_order=i, path=list(head.path) if head else [],
                    H=len(h)/d, B=len(b)/d, T=t, heading_hits=sorted(h), body_hits=sorted(b),
                    numerator=int(score*d), denominator=d, score=float(score))
        expected.append((-score,i,sid,info))
    ordered = [r[-1] for r in sorted(expected)]
    require(ordered==p["ranking"], "Score, order or path differs")
    return [groups[r["section_id"]][1] for r in ordered]


def verify_case(c,p,view,groups,codec):
    text=c["evidence"]
    ids=codec.encode(text,disallowed_special=())
    require(codec.decode(ids,errors="strict")==text and 0<len(ids)==c["used"]<=c["cap"]
            and c["cap"]-len(ids)==c["unused"],"Generator count")
    # Rebuild the ideal ranked stream before applying a cap, with first occurrence wins.
    spans=[view.spans[0]]
    seen=set()
    unit_info=[]
    skipped=[]
    for rank,group in zip(p["ranking"],groups,strict=True):
        if len(unit_info)==len(c["selected"]):
            break
        keep=[]
        for s in group:
            if s.block.kind=="heading":
                continue
            if s.block.text in seen:
                skipped.append(s.block.pointer)
            else:
                seen.add(s.block.text)
                keep.append(s)
        if keep:
            if group[0].block.kind=="heading":
                keep.insert(0,group[0])
            spans.extend(keep)
            unit_info.append((rank,keep))
    raw="\n\n".join(view.text[s.start:s.end] for s in spans)
    prefix=codec.decode(codec.encode_ordinary(raw)[:c["cap"]],errors="ignore")
    require(prefix==text and skipped==c["skipped_duplicates"],"Ranked prefix or deduplication")
    mapping=[]
    cursor=0
    positions=set()
    emitted=set()
    duplicate_chars=0
    for s in spans:
        if cursor>=len(text):
            break
        end=min(len(text),cursor+s.end-s.start)
        begin=cursor+s.content_start-s.start
        require(begin<=end and text[cursor:end]==view.text[s.start:s.start+end-cursor],"Text mismatch")
        size=end-begin
        b=s.block
        require(text[begin:end]==b.text[:size],"Source mismatch")
        if b.kind in ("paragraph","caption","abstract"):
            require(text[begin:end].strip() and text[begin:end] not in emitted,"Empty or duplicate body")
            emitted.add(text[begin:end])
        else:
            require(end-begin==s.end-s.content_start,"Truncated title or heading")
        idx=set(range(s.content_start,s.content_start+size))
        duplicate_chars += len(positions & idx)
        positions.update(idx)
        mapping.append(dict(pointer=b.pointer,kind=b.kind,section=b.section,
                            markdown_chars=[s.content_start,s.content_start+size],
                            source_chars=[0,size],evidence_chars=[begin,end],partial=size<len(b.text)))
        cursor=end+2
    require(mapping==c["source"] and len(positions)==c["unique_source_chars"] and
            duplicate_chars==c["overlap_source_chars"]==0, "Incomplete or repeated intervals")
    pointers={s["pointer"] for s in mapping}
    require(len(pointers)==len(mapping) and not any(s["partial"] for s in mapping[:-1]),"Partial order")
    for selected,(r,group) in zip(c["selected"],unit_info,strict=True):
        included=[s.block.pointer for s in group if s.block.pointer in pointers]
        require(any(s.block.kind!="heading" and s.block.pointer in pointers for s in group),"Orphan heading")
        require(selected==dict(section_id=r["section_id"],path=r["path"],score=r["score"],
                block_pointers=included,truncated=(len(included)<len(group) or
                (included[-1]==mapping[-1]["pointer"] and mapping[-1]["partial"]))),"Truncation or path")
    require(all(math.isfinite(v) and v>=0 for obj in (p,c) for k,v in obj.items() if k.endswith("_ms"))
            and math.isclose(c["retrieval_ms"],p["selection_ms"]+c["assembly_ms"])
            and math.isclose(c["inclusive_ms"],p["query_normalization_ms"]+c["retrieval_ms"]), "Timing")
    return duplicate_chars


def verify():
    require(probe()==22,"Isolation")
    data=(OUT/"retrieval.json").read_bytes()
    run=json.loads(data)
    replay=json.loads((OUT/"replay.json").read_bytes())
    require(run["guard"]==replay["guard"]==[22,22] and run["config_sha256"]==CONFIG and
            replay["match"] and replay["cases"]==30 and replay["baseline_sha256"]==digest(data) and
            digest(encoded(stable(run)))==replay["stable_sha256"],"Replay")
    a=json.loads((ROOT/"runs/system-a/retrieval.json").read_bytes())
    pairs=calibration_inputs("retrieval")
    codec=tokenizer()
    require(len(pairs)==len(run["papers"])==len(a["papers"])==10 and
            len(run["cases"])==len(a["cases"])==30,"Counts")
    ex=json.loads((OUT/"example.json").read_bytes())
    require(ex==dict(question=pairs[0][0].question,paper=run["papers"][0],cases=run["cases"][:3]),"Example")
    stats=Counter()
    rows=[]
    for i,(q,doc) in enumerate(pairs):
        p,pa=run["papers"][i],a["papers"][i]
        for item in (p,pa):
            require(item["paper_id"]==doc.paper_id==q.paper_id and item["question_id"]==q.question_id,"Pair")
        view=doc.render("markdown")
        raw=(OUT/"documents"/(doc.paper_id+".md")).read_bytes()
        require(raw==view.text.encode() and digest(raw)==p["markdown_sha256"] and
                len(view.spans)==len(p["blocks"]) and p["markdown_tokens"]==len(codec.encode_ordinary(view.text)),
                "Full document")
        groups=inspect_sections(view,q,p)
        stats["candidates"]+=len(groups)
        stats["cue_questions"]+=p["numeric_or_table_cue"]
        stats["captions"]+=sum(s.block.kind=="caption" for s in view.spans)
        stats["nested_headings"]+=sum(s.block.kind=="heading" and len(s.block.path)>1 for s in view.spans)
        body=[s.block.text for s in view.spans if s.block.kind in ("paragraph","abstract","caption")]
        stats["duplicate_payload_occurrences_in_full_documents"]+=len(body)-len(set(body))
        for j,cap in enumerate([1000,2000,4000]):
            c,ca=run["cases"][3*i+j],a["cases"][3*i+j]
            for case in (c,ca):
                require((case["paper_id"],case["question_id"],case["cap"])==
                        (q.paper_id,q.question_id,cap),"Condition")
            require(ca["used"]==len(codec.encode_ordinary(ca["evidence"]))==cap-ca["unused"],"A recount")
            repeated=verify_case(c,p,view,groups,codec)
            stats["cases"]+=1
            stats["partial_passages"]+=sum(s["partial"] for s in c["source"])
            stats["duplicate_payloads_skipped"]+=len(c["skipped_duplicates"])
            stats["repeated_source_chars"]+=repeated
            rows.append(dict(paper_id=q.paper_id,question_id=q.question_id,cap=cap,used=c["used"],unused=c["unused"],
                full_markdown_tokens=p["markdown_tokens"],candidates=len(groups),selected=len(c["selected"]),
                section_order=" ".join(s["section_id"] for s in c["selected"]),cut=c["selected"][-1]["truncated"],
                final_pointer=c["source"][-1]["pointer"],final_source_end=c["source"][-1]["source_chars"][1],
                partial=c["source"][-1]["partial"],unique_source_chars=c["unique_source_chars"],
                repeated_source_chars=repeated,duplicates_skipped=len(c["skipped_duplicates"]),
                preprocess_ms=p["preprocessing_ms"],query_normalization_ms=p["query_normalization_ms"],
                selection_ms=p["selection_ms"],assembly_ms=c["assembly_ms"],retrieval_ms=c["retrieval_ms"],
                inclusive_ms=c["inclusive_ms"],a_used=ca["used"],a_unused=ca["unused"],
                a_retrieval_ms=ca["retrieval_ms"],a_assembly_ms=ca["assembly_ms"],
                a_repeated_source_chars=ca["overlap_source_chars"],evidence_sha256=digest(c["evidence"].encode())))
    require(len(set((r["question_id"],r["cap"]) for r in rows))==30 and probe()==22,"Final checks")
    buf=io.StringIO(newline="")
    writer=csv.DictWriter(buf,fieldnames=rows[0],lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(OUT/"system_b_metrics.csv",buf.getvalue().encode())
    require(list(csv.DictReader(io.StringIO((OUT/"system_b_metrics.csv").read_text(encoding="utf8"))))==
            [{k:str(v) for k,v in r.items()} for r in rows],"CSV readback")
    print("PASS: independent recomputation, source fidelity, A alignment, replay, isolation, CSV")
    print(dict(stats))


if __name__=="__main__":
    if sys.argv[1:]==["--guarded"]:
        verify()
    elif not sys.argv[1:]:
        guarded(Path(__file__).resolve())
    else:
        raise SystemExit("Unexpected arguments")
