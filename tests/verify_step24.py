"""Read-only verification of the latest full disconnected rehearsal."""
import sys,hashlib,json,sqlite3,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import study
study.config()
sys.argv=["study.py","--dataset","final","--dry-run"]
_,plan=study.options()
p=root/"runs/active"/("mock-"+study.fingerprint(plan)[:20])
def read(f):return json.loads((p/f).read_bytes())
assert __debug__ and read("plan.json")==plan and plan["offline"]
for stage in study.STAGES:
    for file,h in read(stage+".seal").items():assert hashlib.sha256((p/file).read_bytes()).hexdigest()==h
s=read("analysis.json")
scores=read("scores.json")
ratings=read("judge.json")
assert len(scores)==len(ratings)==1200 and set(ratings)==set(scores)
assert len({x["paper_id"] for x in scores.values()})==159
for db,attempts,missing in [("generator",1200,0),("judge_calls",1203,2)]:
    c=sqlite3.connect((p/(db+".sqlite")).as_uri()+"?mode=ro",uri=True)
    assert c.execute("pragma integrity_check").fetchone()==("ok",)
    assert c.execute("select count(*),count(distinct job) from charges where state='accounted' and charged<=reserved").fetchone()==(attempts,1200)
    assert c.execute("select count(*),count(distinct job) from outcome where state!='retry'").fetchone()==(1200,1200)
    assert c.execute("select count(*) from outcome where state='missing'").fetchone()==(missing,)
    assert c.execute("select count(*) from outcome where length(diagnostic)>0").fetchone()==(5 if missing else 0,)
    c.close()
for x in s["cells"]:
    assert x["n"]==200 and x["coverage_n"]==188
for row in s["paired_B_minus_A"]:
    allowed={s:set() for s in "AB"}
    metric=row["metric"]
    for k,v in scores.items():
        if v["cap"]==row["cap"] and (v.get(metric) if metric in v else (ratings[k] or {}).get(metric)) is not None:
            allowed[v["system"]].add(v["question_id"])
    assert row["n"]==len(allowed["A"]&allowed["B"])
history=json.loads((root/"runs/step24/historical.json").read_bytes())
assert all(hashlib.sha256((root/f).read_bytes()).hexdigest()==h for f,h in history.items())
print("PASS",p.name,len(history),"historical digests. All sealed stages, ledgers and pairs verified.")
print([(x["system"],x["cap"],x["valid_judge"]) for x in s["cells"]])
print([(x["cap"],x["n"]) for x in s["paired_B_minus_A"] if x["metric"]=="correctness"])

