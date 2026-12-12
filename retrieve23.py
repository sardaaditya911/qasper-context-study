"""Reuse unchanged retrieval workers with held-out train inputs only."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import step23 as r
from unittest.mock import patch
r.released()
r.phase="pilot"
name=sys.argv[1]
if name=="A":
    import run_system_a as w
elif name=="B":
    import run_system_b as w
else:raise ValueError("Unknown worker")
w.OUT=r.PILOT/name
w.OUT.mkdir(parents=True,exist_ok=True)
pairs=r.inputs(True)
def projection(role):
    return pairs if role=="retrieval" else tuple(q.question for q,d in pairs)
def probe():
    forbidden=["data/dev/pilot/annotations/references.jsonl","data/dev/calibration/annotations/references.jsonl","data/eval/inputs/questions.jsonl","data/raw/qasper-train-dev-v0.3.tgz"]
    for p in forbidden:
        try:r.guard("open",(r.ROOT/p,))
        except PermissionError:continue
        raise AssertionError("Guard failure")
    return len(forbidden)
w.calibration_inputs=projection
with patch("socket.socket.connect",side_effect=AssertionError):
    if name=="A":
        w.check_guard=probe
        orig=w.dump
        def save(n,v):
            if n=="example.json":v["note"]="First pilot input"
            orig(n,v)
        w.dump=save
        w.worker("--dense")
    else:
        w.probe=probe
        w.worker()
