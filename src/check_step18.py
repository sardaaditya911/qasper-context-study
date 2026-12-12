"""Read-only Step 18 diagnostic. No credential access or provider connections."""
from pathlib import Path
from decimal import Decimal, ROUND_CEILING
import sqlite3
import json
import statistics
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from llm_interface import CFG
from common_document import require


def rows(path,query):
    db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    try:
        db.row_factory=sqlite3.Row
        return [dict(r) for r in db.execute(query)]
    finally:
        db.close()


def check(folder):
    out={"model_access":{},"stage_files":[],"groups":[]}
    p=folder/"model_access.json"
    if p.exists():
        meta=json.loads(p.read_bytes())
        for role in ("generator","judge"):
            x=meta[role]
            out["model_access"][role]=dict(status=x["http"],matched=x["model_match"])
    out["stage_files"]=[s for s in ("smoke","anchors","generate","evaluate") if (folder/(s+".json")).is_file()]
    if not (folder/"budget.sqlite").is_file():
        out["state"]="No local dispatch ledger found"
        return out
    charges=rows(folder/"budget.sqlite","SELECT * FROM charges ORDER BY seq")
    attempts=rows(folder/"attempts.sqlite","SELECT job,role,num,state,metadata,metrics FROM attempts ORDER BY rowid")
    committed=0
    counts={}
    known=Decimal(0)
    for r in charges:
        role=r["role"]
        u=json.loads(r["usage"]) if r["usage"] else None
        committed+=r["charged"] if r["charged"] is not None else r["reserved"]
        group=counts.setdefault((r["phase"],role),dict(attempts=0,unknown=0,truncations=0,
            input_tokens=0,output_tokens=0,estimated_usd=Decimal(0),durations=[],http=[],models=[],limits={}))
        group["attempts"]+=1
        group["truncations"]+=int(r["stop"] in ("max_tokens","max_output_tokens","incomplete"))
        group["http"].append(r["status"])
        if r["model"] and r["model"] in (CFG["judge"]["model"],CFG["generator"]["model"]):
            group["models"].append(r["model"])
        if r["headers"]:
            for k,v in json.loads(r["headers"]).items():
                if "ratelimit" in k and "limit-" in k and "remaining" not in k and "reset" not in k and v.isdecimal():
                    group["limits"][k]=int(v)
        if r["elapsed_ms"] is not None:
            group["durations"].append(r["elapsed_ms"])
        if not u:
            group["unknown"]+=1
            continue
        rates=CFG[role]["usd_per_million"]
        fee=sum(Decimal(str(rate))*u[k] for k,rate in rates.items())/1000000
        require(fee==Decimal(u["estimated_usd"]) and
                int((fee*1000000).to_integral_value(rounding=ROUND_CEILING))==r["charged"],"Charge mismatch")
        require(r["model"]==CFG[role]["model"] and r["state"]=="accounted","Reconcile charge")
        require(u["total_input"]==u["input"]+u["read"]+u["short_write"]+u["long_write"],"Usage")
        known+=fee
        group["estimated_usd"]+=fee
        group["input_tokens"]+=u["total_input"]
        group["output_tokens"]+=u["output"]
    for (phase,role),g in counts.items():
        durations=g.pop("durations")
        g["estimated_usd"]=str(g["estimated_usd"])
        g["median_ms"]=round(statistics.median(durations),2) if durations else None
        g["models"]=sorted(set(g["models"]))
        g["http"]=sorted(set(g["http"]),key=str)
        out["groups"].append(dict(phase=phase,role=role,**g))
    out["known_estimate_usd"]=str(known)
    out["committed_including_reservations_usd"]=str(Decimal(committed)/1000000)
    out["pending_or_review"]=sum(c["state"] in ("pending","review") for c in charges)
    out["non_successful_attempts"]=sum(a["state"]!="done" for a in attempts)
    out["successful_jobs"]=sum(a["state"]=="done" for a in attempts)
    require(committed<=4500000,"Review spend guard")
    if "smoke" in out["stage_files"]:
        require(all(out["model_access"][s]["matched"] for s in ("generator","judge")), "Model access")
        require({x["role"] for x in charges if x["phase"]=="smoke" and x["state"]=="accounted"}
                =={"generator","judge"},"Incomplete smoke ledger")
    return out


if __name__=="__main__":
    print(json.dumps(check(ROOT/"runs/step18/live"),indent=2))
