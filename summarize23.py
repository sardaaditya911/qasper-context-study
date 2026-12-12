"""Read-only source and charge reconciliation. Write only derived summaries."""
import sys,csv,io,json,statistics as st
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import step23 as r
from decimal import Decimal
from evaluation import official
r.released()
pilot=sys.argv[1]=="pilot"
folder=r.PILOT if pilot else r.VERIFY
r.phase="pilot" if pilot else "verify"
tasks=r.tasks_for(pilot)
data=r.read(folder/"evaluate.json")
v=r.read(folder/"verified.json")
info=r.check(folder)
assert v["live"] and v["digest"]==r.fingerprint(data) and v["config"]==r.j.VERSION
assert info["successful_jobs"]==len(data)*2 and info["stage_files"]==["generate","evaluate"] and info==dict(v["ledger"],stage_files=info["stage_files"])
r.phase+="score"
refs={x["question_id"]:x for x in r.dev("data/dev/"+("pilot" if pilot else "calibration")+"/annotations/references.jsonl")}
answers=r.read(folder/"generate.json")
def index(table,db):
    records=r.rows(folder/(db+".sqlite"),"select * from "+table+" order by rowid")
    assert len(records)==2*len(tasks)
    return {(x["job"],x["role"]):x for x in records}
charges=index("charges","budget")
logs=index("attempts","attempts")
assert set(answers)==set(tasks) and [x["job"] for x in data]==r.blind_order(list(answers))
metrics=[]
for x in data:
    k=x["job"]
    s,q,d,c=tasks[k]
    a=answers[k]
    assert (x["system"],x["question_id"],x["paper_id"],x["answer"],x["cap"])==(s,q.question_id,q.paper_id,a,c["cap"])
    ref=refs[q.question_id]
    blocks={b.pointer:b.text for b in d.blocks}
    spans=r.observed(c,blocks)
    groups=r.gold_sets(ref,blocks)
    fractions=[[len({i for lo,hi in spans.get(p,[]) for i in range(lo,hi)})/len(blocks[p]) for p in paths] for _,paths in groups]
    assert x["recall"]==max((f.count(1)/len(f) for f in fractions),default=None)
    assert x["fractional_diagnostic"]==max((sum(f)/len(f) for f in fractions),default=None)
    assert x["answer_f1"]==r.answer_f1([ref],{q.question_id:a})["Answer F1"]
    row={f:x[f] for f in ["system","question_id","paper_id","cap","used","unused","retrieval_ms","answer_f1","recall","fractional_diagnostic"]}
    row.update(correctness=x["judgment"]["correctness"],completeness=x["judgment"]["completeness"])
    for role,body,val in [("generator",r.generator(q.question,c["evidence"]),a),("judge",r.judge(q.question,r.judge_gold(ref,blocks),a),x["judgment"])]:
        z=charges[k,role]
        l=logs[k,role]
        meta=json.loads(l["metadata"])
        assert meta["mode"]=="provider" and meta["config_sha256"]==r.j.VERSION and meta["prompt_sha256"]==z["body_hash"]==r.fingerprint(body)
        assert z["reserved"]==r.wire.reserve_amount(role,body) and z["status"]==200 and z["state"]=="accounted"
        assert json.loads(l["result"])==val and l["state"]=="done"
        u=json.loads(z["usage"])
        assert u==json.loads(l["metrics"])["usage"]
        row[role+"_ms"]=z["elapsed_ms"]
        for f in ["total_input","output","estimated_usd"]:row[role+"_"+f]=u[f]
    metrics.append(row)
cells=[]
for s,b in sorted({(x["system"],x["cap"]) for x in metrics}):
    g=[x for x in metrics if x["system"]==s and x["cap"]==b]
    cell=dict(system=s,cap=b,n=len(g),coverage_n=sum(x["recall"] is not None for x in g))
    for f in ["answer_f1","correctness","completeness","recall","fractional_diagnostic","used","unused","retrieval_ms","generator_ms","judge_ms"]:
        vals=[x[f] for x in g if x[f] is not None]
        cell[f]=(st.median if f.endswith("_ms") else st.mean)(vals) if vals else None
    cell["usd"]=str(sum(Decimal(x[role+"_estimated_usd"]) for x in g for role in ("generator","judge")))
    cells.append(cell)
assert sum(Decimal(c["usd"]) for c in cells)==Decimal(info["known_estimate_usd"])
r.j.put(folder,"summary.json",dict(cells=cells,ledger=info))
buf=io.StringIO(newline="")
w=csv.DictWriter(buf,fieldnames=list(metrics[0]))
w.writeheader()
w.writerows(metrics)
p=folder/"metrics.csv"
if not p.exists():p.write_bytes(buf.getvalue().encode())
assert p.read_bytes()==buf.getvalue().encode()
print(info)
for c in cells:print(c)
