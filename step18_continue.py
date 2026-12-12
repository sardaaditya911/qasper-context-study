"""Local continuation only. Keep the existing ledger and use a fresh process per phase."""
from pathlib import Path
import json
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from check_step18 import check
from run_step18 import OUT, preflight
from common_document import require


def resume(folder,launch):
    preflight()
    status=check(folder)
    require("smoke" in status["stage_files"] and not status["pending_or_review"],"Review smoke or ledger")
    for stage,n in [("anchors",8),("generate",60),("evaluate",60)]:
        print("Checking",stage,flush=True)
        launch(stage)
        report=check(folder)
        require(not report["pending_or_review"],"Review unresolved dispatch")
        data=json.loads((folder/(stage+".json")).read_bytes())
        require(len(data)==n,"Incomplete output")
        if stage=="anchors":
            for field in ("correctness","completeness"):
                differences=[abs(x["observed"][field]-x["target"][field]) for x in data]
                print(field,"exact",differences.count(0),"within one",sum(d<=1 for d in differences),"of",n)
    require(report["successful_jobs"]==130,"Check successful job count")
    print("Step 18 calibration complete. Usage estimate USD",report["known_estimate_usd"])


def launch(stage):
    subprocess.run([sys.executable,"-I","-B",str(ROOT/"step18_local.py"),stage],cwd=ROOT,check=True)


if __name__=="__main__":
    try:
        require(len(sys.argv)==1,"No arguments")
        resume(OUT,launch)
    except (Exception,KeyboardInterrupt) as e:
        print("Stopped for review. Keep the existing ledger.",type(e).__name__)
        sys.exit(1)
