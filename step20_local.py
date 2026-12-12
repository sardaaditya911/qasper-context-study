"""Run locally in the approved project. With no arguments only the anchors phase runs."""
from pathlib import Path
import sys
import re

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
import step18_keys
from run_step20 import run_phase, request, OUT, STAGES, preflight

KEYFILE=ROOT/"secrets"/"step18.env"
NAMES={"generator":"OPENAI_API_KEY","judge":"ANTHROPIC_API_KEY"}


def parse_keys(data):
    """Parse only two literal key-value pairs. No interpolation or shell execution."""
    values={}
    for raw in data.splitlines():
        line=raw.strip()
        if not line or line.startswith("#"):
            continue
        name,sep,value=line.partition("=")
        name=name.strip()
        if not sep or name not in NAMES.values() or name in values:
            raise ValueError("Invalid credential file layout")
        values[name]=value.strip()
    if set(values)!=set(NAMES.values()):
        raise ValueError("Expected both fields")
    if not any(values.values()):
        return None
    for v in values.values():
        step18_keys.validate(v)
        if not re.fullmatch(r"[A-Za-z0-9_.=-]+",v):
            raise ValueError("Use a plain value without quotes")
    if len(set(values.values()))!=2:
        raise ValueError("Duplicate keys")
    return {role:values[name] for role,name in NAMES.items()}


def file_keys(path):
    if not path.exists():
        return None
    if (path.resolve()!=path or not path.is_file() or path.is_symlink() or
            path.stat().st_size>4096 or path.stat().st_nlink!=1):
        raise ValueError("Unexpected credentials path")
    return parse_keys(path.read_text(encoding="utf-8-sig"))


def local(stage="anchors"):
    if stage not in STAGES:
        raise ValueError("Unknown phase")
    preflight()
    previous=step18_keys.read
    values=file_keys(KEYFILE)
    if values is not None:
        step18_keys.read=values.__getitem__
        print("Credential source: local file. Values hidden.")
    else:
        print("Credential source: Windows session. Values hidden.")
    try:
        result=run_phase(stage,OUT,request,live=True)
        print("Completed",stage)
        if stage=="anchors":
            print("Synthetic assessments saved. No further phase started.")
        return result
    finally:
        step18_keys.read=previous
        if values is not None:
            values.clear()


if __name__=="__main__":
    if len(sys.argv)>2 or (len(sys.argv)==2 and sys.argv[1] not in STAGES):
        raise SystemExit("Use no arguments for anchors. Never enter keys on the command line.")
    try:
        local(sys.argv[1] if len(sys.argv)==2 else "anchors")
    except (Exception,KeyboardInterrupt) as e:
        print("Stopped. Share only this status, never credentials:",type(e).__name__,
              "Windows error",getattr(e,"winerror",None))
        sys.exit(1)
