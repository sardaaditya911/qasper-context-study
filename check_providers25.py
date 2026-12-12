"""Two authenticated model metadata GETs only, never a generation or a judge request."""
import sys,json,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import study
import step18_transport as wire
from unittest.mock import patch
import release_ops as ops
from common_document import require
def main():
    require(len(sys.argv)==1,"No arguments or secrets")
    study.config()
    keys,source=ops.credentials()
    result={}
    try:
        with patch.object(ops.step18_keys,"read",keys.__getitem__):
            for role in ("generator","judge"):
                try:
                    code,d,_=wire.request(role,None,timeout=15)
                    result[role]=dict(http=code,model_match=code==200 and d.get("id")==study.CFG[role]["model"])
                except Exception as exc:
                    result[role]=dict(error=type(exc).__name__,model_match=False)
                print(role,result[role])
    finally:keys.clear()
    out=ROOT/"runs/step25"
    out.mkdir(exist_ok=True,parents=True)
    now=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    with (out/("metadata-"+now+".json")).open("x") as f:json.dump(result,f)
    if not all(x["model_match"] for x in result.values()):raise SystemExit("Provider access pending")
if __name__=="__main__":main()

