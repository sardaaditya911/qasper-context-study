"""Verify saved live dispatches, anonymization, usage and F1. No network."""
import csv
import io
import json
import statistics as st
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_step18 import check,rows
from run_step20 import OUT, ROOT, preflight, pinned, conditions, probe, VERSION
from development_access import calibration_inputs,deny_sensitive_reads
from calibration_coverage import integrity
from evaluation import judge_gold,answer_f1
from llm_interface import generator,judge,blind_order,fingerprint,CFG
from common_document import require


def load(name):
    return json.loads((OUT/(name+".json")).read_bytes())


def main():
    preflight()
    prior=integrity()
    info=check(OUT)
    require(info["successful_jobs"]==136 and not info["pending_or_review"],"Incomplete ledger")
    records=rows(OUT/"budget.sqlite","SELECT * FROM charges ORDER BY seq")
    logs=rows(OUT/"attempts.sqlite","SELECT * FROM attempts ORDER BY rowid")
    require(len(records)==len(logs),"Ledger counts")
    good={}
    for c,l in zip(records,logs,strict=True):
        m=json.loads(l["metadata"])
        require(c["job"]==l["job"] and c["role"]==l["role"] and m["mode"]=="provider"
                and c["body_hash"]==m["prompt_sha256"] and m["config_sha256"]==fingerprint(CFG),
                "Request fingerprint")
        if l["state"]=="done":
            require(c["status"]==200 and c["state"]=="accounted" and
                    json.loads(l["metrics"])["usage"]==json.loads(c["usage"]),"Billing")
            good[c["job"],c["role"]]=(c,json.loads(l["result"]))
    require(len(good)==136,"Unique jobs")
    anchors=load("anchors")
    for a in anchors:
        key=fingerprint([VERSION,"anchor",a["category"]])
        src=next(x for x in preflight() if x["category"]==a["category"])
        body=judge(src["question"],src["alternatives"],src["candidate"])
        rec,val=good[key,"judge"]
        require(rec["body_hash"]==fingerprint(body) and val==a["observed"] and
            all(a["target"][k]==src[k] for k in a["target"]),"Anchor check")
    outputs=load("generate")
    with deny_sensitive_reads():
        probe()
        tasks=conditions()
        require(set(outputs)==set(tasks),"Generated IDs")
        for key,(s,q,c) in tasks.items():
            charge,val=good[key,"generator"]
            require(charge["body_hash"]==fingerprint(generator(q.question,c["evidence"]))
                    and outputs[key]==dict(system=s,cap=c["cap"],question_id=q.question_id,answer=val),
                    "Generator body")
        probe()
    labels=pinned(ROOT/"data/dev/calibration/annotations/references.jsonl",
        "48f5cbcc744a9e94a14863e3699cbd9eeefa4f7e1ef2dccad514045ba0a87ee5")
    gold={x["question_id"]:x for x in map(json.loads,labels.splitlines())}
    pairs={q.question_id:(q,d) for q,d in calibration_inputs("retrieval")}
    rated=load("evaluate")
    require([x["anonymous_id"] for x in rated]==blind_order(list(tasks)),"Judge order")
    metrics=[]
    for x in rated:
        key=x["anonymous_id"]
        qid=x["question_id"]
        q,d=pairs[qid]
        ref=judge_gold(gold[qid],{b.pointer:b.text for b in d.blocks})
        rec,val=good[key,"judge"]
        require(all(x[k]==v for k,v in outputs[key].items()) and val==x["judgment"] and
            rec["body_hash"]==fingerprint(judge(q.question,ref,x["answer"])),"Blind judge mismatch")
        require(answer_f1([gold[qid]],{qid:x["answer"]})["Answer F1"]==x["answer_f1"],"F1")
        row=dict(system=x["system"],cap=x["cap"],question_id=qid,answer_f1=x["answer_f1"],
            correctness=val["correctness"],completeness=val["completeness"])
        for role in ("generator","judge"):
            ch=good[key,role][0]
            u=json.loads(ch["usage"])
            for field in ("total_input","output","estimated_usd"):
                row[role+"_"+field]=u[field]
            row[role+"_ms"]=ch["elapsed_ms"]
        metrics.append(row)
    summary=[]
    coverage=json.loads((ROOT/"runs/step17/coverage_summary.json").read_bytes())
    for cov in coverage:
        g=[r for r in metrics if r["system"]==cov["system"] and r["cap"]==cov["cap"]]
        require(len(g)==10,"Cell count")
        agg={k:st.mean(r[k] for r in g) for k in ("correctness","completeness","answer_f1")}
        for role in ("generator","judge"):
            agg[role+"_median_ms"]=st.median(r[role+"_ms"] for r in g)
        summary.append(dict(system=cov["system"],cap=cov["cap"],recall=cov["macro"],
                            fractional=cov["fractional"],**agg))
    buf=io.StringIO(newline="")
    writer=csv.DictWriter(buf,fieldnames=metrics[0],lineterminator="\n")
    writer.writeheader()
    writer.writerows(metrics)
    require(prior==integrity(),"Integrity")
    for name,content in [("calibration_metrics.csv",buf.getvalue()),
             ("calibration_summary.json",json.dumps(dict(cells=summary,ledger=info),indent=2)+"\n")]:
        p=OUT/name
        if not p.exists():
            with p.open("xb") as f:f.write(content.encode())
        require(p.read_bytes()==content.encode(),"Readback")
    v1=json.loads((ROOT/"runs/step18/live/evaluate.json").read_bytes())
    ident=lambda x:(x["system"],x["cap"],x["question_id"])
    old={ident(x):x for x in v1}
    require(len(old)==60 and set(old)==set(map(ident,metrics)),"Pairing")
    pairs=[]
    for x in metrics:
        a=old[ident(x)]
        row={k:x[k] for k in ("system","cap","question_id")}
        for k in ("correctness","completeness","answer_f1"):
            row["v1_"+k]=a[k] if k=="answer_f1" else a["judgment"][k]
            row["v2_"+k]=x[k]
            row["delta_"+k]=x[k]-row["v1_"+k]
        pairs.append(row)
    buf=io.StringIO(newline="")
    w=csv.DictWriter(buf,fieldnames=list(pairs[0]),lineterminator="\n")
    w.writeheader()
    w.writerows(pairs)
    (OUT/"matched.csv").write_bytes(buf.getvalue().encode())
    print("Verified 60 generator and 60 blind judge bodies, scores and costs.")
    for x in summary:print(x)


if __name__=="__main__":
    main()
