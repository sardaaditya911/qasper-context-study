"""Run in an isolated G2J3 process. No real requests."""
import sys, hashlib, tempfile, json, contextlib, io
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/"src"),str(ROOT/"tests"),str(ROOT)]
from run_j3 import preflight,run_phase,review_gate,CFG,VERSION,transport_v2
from test_step18 import fake
from check_step18 import check
from llm_interface import generator,judge
import j3_local

def test():
    assert transport_v2.LIMIT==894896
    assert CFG==json.loads((ROOT/"config/evaluation.g2-j3.json").read_bytes())
    bank=preflight()
    seen=[]
    def transport(role,body,timeout):
        seen.append(role)
        assert body.get("instructions",body.get("system"))==CFG[role+"_instruction"]
        code,d,h=fake(role,body,timeout)
        if len(seen)<=12:
            assert role=="judge"
            fields=json.loads(body["messages"][0]["content"])
            a=next(a for a in bank if a["question"]==fields["question"])
            d["content"][0]["text"]=json.dumps(dict(correctness=a["correctness"],completeness=a["completeness"],justification="mock"))
        return code,d,h
    with tempfile.TemporaryDirectory(dir=ROOT/"work") as tmp:
        folder=Path(tmp)
        run_phase("anchors",folder,transport)
        assert len(seen)==12
        try:run_phase("generate",folder,transport)
        except FileNotFoundError:pass
        else:raise AssertionError("Gate bypass")
        raw=(folder/"anchors.json").read_bytes()
        def mark(data):
            (folder/"anchors.json").write_bytes(data)
            (folder/"reviewed.sha256").write_text(hashlib.sha256(data).hexdigest())
        bad=json.loads(raw)
        bad[0]["observed"]["correctness"]=(bad[0]["target"]["correctness"]+2)%5
        mark(json.dumps(bad).encode())
        try:review_gate(folder)
        except ValueError:pass
        else:raise AssertionError("Excessive difference")
        bad=json.loads(raw)
        next(r for r in bad if r["category"].startswith("omit_"))["observed"]["correctness"]=3
        mark(json.dumps(bad).encode())
        try:review_gate(folder)
        except ValueError as e:assert "Omission penalty" in str(e)
        else:raise AssertionError("Omission gate bypass")
        mark(raw)
        for phase in ("generate","evaluate","generate","evaluate"):
            run_phase(phase,folder,transport)
        assert len(seen)==132 and check(folder)["successful_jobs"]==132
        db=transport_v2.Ledger(folder/"budget.sqlite",transport)
        with patch.object(transport_v2,"LIMIT",db.committed()+1):
            db.phase="generate"
            db.job="mock"
            try:db("generator",generator("q","e"),90)
            except ValueError:pass
            else:raise AssertionError("Budget bypass")
        db.close()
        assert len(seen)==132
    preflight()

if __name__=="__main__":
    with patch("socket.socket.connect",side_effect=AssertionError),patch("step18_keys.read",side_effect=AssertionError),contextlib.redirect_stdout(io.StringIO()):
        test()
    print("PASS G2J3 only, 12 blinded anchors, manual and >1 gates, 60 + 60 mock jobs, replay, budget block, preserved V1")
