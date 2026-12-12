"""Join terminal pilot jobs and reconcile every billed attempt read-only."""
import sys,json,statistics as st,csv,io
from pathlib import Path
from decimal import Decimal as D,ROUND_CEILING
sys.path.insert(0,str(Path(__file__).resolve().parent))
import recover23 as t
r=t.r
meta,old,bodies=t.baseline()
calls=r.rows(t.DB,"select * from charges order by seq")
events=r.rows(t.DB,"select seq,job,state,result,error,length(encrypted) as size from ratings order by seq")
assert list(dict.fromkeys(x["job"] for x in calls))==list(bodies)
hist={}
amount=511481
for c,e in zip(calls,events,strict=True):
    k=c["job"]
    assert e["seq"]==c["seq"] and e["job"]==k and c["role"]=="judge"
    assert c["body_hash"]==r.fingerprint(bodies[k]) and c["model"]==t.CFG["judge"]["model"]
    assert c["status"]==200 and c["state"]=="accounted" and c["elapsed_ms"]>=0
    assert c["reserved"]==r.wire.reserve_amount("judge",bodies[k]) and amount+c["reserved"]<=1950000
    u=json.loads(c["usage"])
    assert sum(D(str(rate))*u[key] for key,rate in t.CFG["judge"]["usd_per_million"].items())==D(u["estimated_usd"])*1000000
    assert c["charged"]==int((D(u["estimated_usd"])*1000000).to_integral_value(rounding=ROUND_CEILING))<=c["reserved"]
    amount+=c["charged"]
    if e["state"]=="done":
        assert not e["error"] and not e["size"]
        t.parse("judge",dict(model=c["model"],stop_reason=c["stop"],content=[dict(type="text",text=e["result"])]))
    else:assert e["error"] and e["size"] and not e["result"]
    hist.setdefault(k,[]).append(e)
valid=old.copy()
for k,ev in hist.items():
    assert len(ev)<=(1 if k==t.FAILED else 2) and all(x["state"]=="retry" for x in ev[:-1])
    assert ev[-1]["state"] in ("done","missing")
    if ev[-1]["state"]=="done":valid[k]=json.loads(ev[-1]["result"])
prior=r.rows(r.PILOT/"budget.sqlite","select * from charges order by seq")
allcalls=prior+calls
for k,x in meta.items():
    g=[c for c in allcalls if c["job"]==k and c["role"]=="judge"]
    assert g
    x["judge_attempts"]=len(g)
    x["judge_request_ms"]=sum(c["elapsed_ms"] for c in g)
    for key in ("total_input","output","estimated_usd"):
        x["judge_"+key]=str(sum(D(json.loads(c["usage"])[key]) for c in g))
    x["judge_status"]="done" if k in valid else "missing"
    for z in ("correctness","completeness"):
        if k in old:assert int(x[z])==old[k][z]
        x[z]=valid.get(k,{}).get(z)
cells=[]
for s in "AB":
    for cap in ("1000","2000","4000"):
        group=[x for x in meta.values() if x["system"]==s and x["cap"]==cap]
        assert len(group)==10
        cell=dict(system=s,cap=cap,judged=sum(x["judge_status"]=="done" for x in group))
        for z in ("answer_f1","recall","fractional","correctness","completeness","retrieval_ms","used","unused"):
            vals=[float(x[z]) for x in group if x[z] not in ("",None)]
            cell[z]=(st.median if z=="retrieval_ms" else st.mean)(vals) if vals else None
        cells.append(cell)
def usage(g):
    return dict(attempts=len(g),median_ms=st.median(c["elapsed_ms"] for c in g),**{k:str(sum(D(json.loads(c["usage"])[k]) for c in g)) for k in ("total_input","output","estimated_usd")})
cost={role:usage([x for x in allcalls if x["role"]==role]) for role in ["generator","judge"]}
total=sum(D(c["estimated_usd"]) for c in cost.values())
assert total==sum(D(x["judge_estimated_usd"])+D(x["generator_estimated_usd"]) for x in meta.values())
summary=dict(cells=cells,roles=cost,recovery=usage(calls),valid=len(valid),missing=sorted(set(meta)-set(valid)),original_recovered=t.FAILED in valid,pilot_usd=str(total),committed_micro_usd=amount,main_usd=str(total*20),planning_usd=str(total*25),truncations=sum(c["stop"] in ("max_tokens","max_output_tokens","incomplete") for c in allcalls))
r.j.put(t.OUT,"pilot_summary.json",summary)
r.j.put(t.OUT,"valid_judgments.json",valid)
buf=io.StringIO(newline="")
w=csv.DictWriter(buf,fieldnames=list(next(iter(meta.values()))))
w.writeheader()
w.writerows(meta.values())
file=t.OUT/"pilot_metrics.csv"
if not file.exists():file.write_bytes(buf.getvalue().encode())
assert file.read_bytes()==buf.getvalue().encode()
print(summary)
print([(x["seq"],x["error"]) for x in events if x["error"]])
