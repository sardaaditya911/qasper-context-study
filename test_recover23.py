import sys,tempfile,contextlib,io,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import recover23 as t
from unittest.mock import patch
from test_step18 import fake
def test():
    _,old,b=t.baseline()
    assert len(old)==16 and len(b)==44
    raw=b"local test"
    assert t.protect(t.protect(raw),True)==raw
    good=dict(correctness=3,completeness=4,justification="valid")
    invalid=["{", "[]",'{"correctness":2,"correctness":3,"completeness":4,"justification":"reason"}']+[json.dumps(x) for x in [dict(good,correctness=True),dict(good,completeness=5),dict(good,extra=1),dict(good,justification=" "),dict(good,justification="x"*501),dict(good,correctness=2.0),{}]]
    body=next(iter(b.values()))
    for text in invalid:
        d=fake("judge",body,90)[1]
        d["content"][0]["text"]=text
        try:t.parse("judge",d)
        except ValueError as e:
            msg,enc=t.diagnostic(d,e,())
            assert msg and json.loads(t.protect(enc,True))[0]["text"]==text
        else:raise AssertionError("Bad fixture accepted")
    with tempfile.TemporaryDirectory(dir=t.r.ROOT/"work") as tmp:
        f=Path(tmp)/"test.db"
        sequence=iter(["sk-fakefixture","{",None,None])
        def send(role,body,timeout):
            code,d,h=fake(role,body,timeout)
            v=next(sequence)
            if v:d["content"][0]["text"]=v
            return code,d,h
        queue=dict(list(b.items())[:3])
        for _ in range(2):t.run(f,queue,send,("sk-fakefixture",),lambda _:None)
        rows=t.r.rows(f,"select * from ratings order by seq")
        assert [x["state"] for x in rows]==["missing","retry","done","done"]
        assert b"sk-fakefixture" not in t.protect(rows[0]["encrypted"],True)
        sequence=iter(["{"]*3)
        try:t.run(Path(tmp)/"b.db",queue,send,(),lambda _:None)
        except ValueError as e:assert "Systemic" in str(e)
        else:raise AssertionError("Stop bypass")
with patch("socket.socket.connect",side_effect=AssertionError),contextlib.redirect_stdout(io.StringIO()):test()
print("PASS 10 malformed fixtures, encryption/redaction, one recovery attempt, missing, retry, replay and systemic stop")
