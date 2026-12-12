"""Read-only provider verification. Never releases generation."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from run_j3 import OUT, VERSION, CFG, preflight, fingerprint, judge, require, json
from check_step18 import check, rows
import hashlib
bank=sorted(preflight(),key=lambda a:fingerprint([CFG["seed"],a["id"]]))
info=check(OUT)
print(info)
if not (OUT/"anchors.json").is_file():
    raise SystemExit("No completed synthetic batch. No generation release.")
require(not info["pending_or_review"],"Unresolved charge")
raw=(OUT/"anchors.json").read_bytes()
values=json.loads(raw)
logs=rows(OUT/"attempts.sqlite","SELECT * FROM attempts WHERE state='done' AND role='judge' ORDER BY rowid")
calls=rows(OUT/"budget.sqlite","SELECT * FROM charges WHERE phase='anchor' AND status=200 ORDER BY seq")
require(len(values)==len(bank)==12,"Inventory")
for a,x,l in zip(bank,values,logs[:12],strict=True):
    key=fingerprint([VERSION,"anchor",a["category"]])
    h=fingerprint(judge(a["question"],a["alternatives"],a["candidate"]))
    m=json.loads(l["metadata"])
    require(m["mode"]=="provider" and m["config_sha256"]==VERSION and m["prompt_sha256"]==h and l["job"]==key,"Request")
    require(any(c["job"]==key and c["body_hash"]==h and json.loads(c["usage"])==json.loads(l["metrics"])["usage"] for c in calls),"Usage")
    require(x["category"]==a["category"] and x["observed"]==json.loads(l["result"]) and x["target"]=={k:a[k] for k in ["correctness","completeness"]},"Result")
    print(x["category"],x["target"],x["observed"])
for k in ["correctness","completeness"]:
    d=[x["observed"][k]-x["target"][k] for x in values]
    print(k,d.count(0),sum(abs(v)<=1 for v in d),sum(map(abs,d))/12,sum(d)/12)
    require(max(map(abs,d))<=1,"Difference above one")
require(all(x["observed"]["correctness"]==4 for x in values if x["category"].startswith("omit_")),"Omission penalty")
print("Manual review required",hashlib.sha256(raw).hexdigest())
