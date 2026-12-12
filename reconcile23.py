"""No dispatch. Reconcile the stopped pilot, including invalid judge attempts."""
import sys,json,statistics as st,csv,io
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import step23 as r
from decimal import Decimal as D
r.released()
p=r.PILOT
r.phase="pilot"
tasks=r.tasks_for(True)
answers=r.read(p/"generate.json")
assert set(tasks)==set(answers) and len(tasks)==60
r.phase="pilotscore"
refs={x["question_id"]:x for x in r.dev("data/dev/pilot/annotations/references.jsonl")}
info=r.check(p)
calls=r.rows(p/"budget.sqlite","select * from charges order by seq")
logs=r.rows(p/"attempts.sqlite","select * from attempts order by rowid")
assert len(logs)==len(calls)==79 and info["pending_or_review"]==0
assert list(dict.fromkeys(x["job"] for x in calls if x["role"]=="judge"))==r.blind_order(list(answers))[:17]
audit={}
committed=0
for c,l in zip(calls,logs,strict=True):
    k,role=c["job"],c["role"]
    s,q,d,row=tasks[k]
    blocks={b.pointer:b.text for b in d.blocks}
    body=r.generator(q.question,row["evidence"]) if role=="generator" else r.judge(q.question,r.judge_gold(refs[q.question_id],blocks),answers[k])
    m=json.loads(l["metadata"])
    assert m["mode"]=="provider" and m["config_sha256"]==r.j.VERSION
    assert c["body_hash"]==m["prompt_sha256"]==r.fingerprint(body) and (k,role)==(l["job"],l["role"])
    assert c["reserved"]==r.wire.reserve_amount(role,body) and committed+c["reserved"]<=1950000
    assert c["status"]==200 and c["state"]=="accounted" and c["charged"]<=c["reserved"] and c["elapsed_ms"]>=0
    committed+=c["charged"]
    u=json.loads(c["usage"])
    assert u==json.loads(l["metrics"])["usage"]
    if l["state"]!="done":assert role=="judge" and json.loads(l["metrics"])["parse_status"]=="invalid"
    audit.setdefault((k,role),[]).append((c,l))
assert committed==511481
metrics=[]
for k,(s,q,d,c) in tasks.items():
    a=answers[k]
    gen=audit[k,"generator"]
    assert len(gen)==1 and json.loads(gen[0][1]["result"])==a
    ref=refs[q.question_id]
    assert ref["paper_id"]==q.paper_id
    blocks={b.pointer:b.text for b in d.blocks}
    spans=r.observed(c,blocks)
    groups=r.gold_sets(ref,blocks)
    cov=r.recall(groups,spans,blocks)
    parts=[[len({i for lo,hi in spans.get(z,[]) for i in range(lo,hi)})/len(blocks[z]) for z in paths] for _,paths in groups]
    assert cov["recall"]==max((v.count(1)/len(v) for v in parts),default=None)
    assert cov["fractional_diagnostic"]==max((sum(v)/len(v) for v in parts),default=None)
    f=r.answer_f1([ref],{q.question_id:a})["Answer F1"]
    js=audit.get((k,"judge"),[])
    state=js[-1][1]["state"] if js else "unattempted"
    rating=json.loads(js[-1][1]["result"]) if state=="done" else {}
    if rating:assert all(type(rating[z])==int and 0<=rating[z]<=4 for z in ("correctness","completeness"))
    fields=dict(system=s,cap=c["cap"],question_id=q.question_id,paper_id=q.paper_id,job=k,used=c["used"],unused=c["unused"],retrieval_ms=c["retrieval_ms"],answer_f1=f,recall=cov["recall"],fractional=cov["fractional_diagnostic"],judge_status=state,judge_attempts=len(js),correctness=rating.get("correctness"),completeness=rating.get("completeness"))
    for label,attempts in [("generator",gen),("judge",js)]:
        fields[label+"_request_ms"]=sum(x["elapsed_ms"] for x,l in attempts) if attempts else None
        for z in ("total_input","output","estimated_usd"):
            fields[label+"_"+z]=str(sum(D(json.loads(x["usage"])[z]) for x,l in attempts)) if attempts else None
    metrics.append(fields)
    if state=="failed":print("Failed",s,c["cap"],q.question_id,k)
assert [sum(x["judge_status"]==state for x in metrics) for state in ["done","failed","unattempted"]]==[16,1,43]
cells=[]
for s in "AB":
    for b in [1000,2000,4000]:
        g=[x for x in metrics if x["system"]==s and x["cap"]==b]
        pred={x["question_id"]:answers[x["job"]] for x in g}
        full=r.answer_f1(list(refs.values()),pred)
        assert len(g)==10 and full["Missing predictions"]==0 and r.math.isclose(full["Answer F1"],st.mean(x["answer_f1"] for x in g))
        cell=dict(system=s,cap=b,n=len(g),coverage_n=sum(x["recall"] is not None for x in g),judge_n=sum(x["judge_status"]=="done" for x in g))
        for z in ("answer_f1","recall","fractional","used","unused","retrieval_ms","generator_request_ms","correctness","completeness"):
            vals=[x[z] for x in g if x[z] is not None]
            cell[z]=(st.median if z.endswith("_ms") else st.mean)(vals) if vals else None
        cells.append(cell)
        print(cell)
r.j.put(p,"partial_summary.json",dict(status="STOPPED",ledger=info,cells=cells))
buf=io.StringIO(newline="")
w=csv.DictWriter(buf,fieldnames=list(metrics[0]))
w.writeheader()
w.writerows(metrics)
path=p/"partial_metrics.csv"
if not path.exists():path.write_bytes(buf.getvalue().encode())
assert path.read_bytes()==buf.getvalue().encode()
print("prep",r.read(p/"A/retrieval.json")["model_load_including_digest_seconds"],sum(x["preprocessing_ms"] for x in r.read(p/"B/retrieval.json")["papers"]))
print("main",D("0.4101605")*20,D("0.101304")*1200/19,D("0.101304")*1200/17)
r.j.preflight()
