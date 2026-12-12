"""Read-only pre-resume check. No subprocess, live API or experiment writes."""
import sys, json, hashlib, sqlite3, tempfile, threading
from pathlib import Path
from unittest.mock import patch

def offline(event, args):
    if event in ("socket.connect", "subprocess.Popen"):
        raise RuntimeError("Offline only")

sys.addaudithook(offline)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import resume26 as r
from study_calls import Calls
import step18_transport as wire

sys.argv = ["resume26.py","--dataset","final","--system","both","--budget","all","--live","--resume"]
p = r.prepare()
for stage in ("generate","score","judge","analyze"):
    cmd = [sys.executable,"-I","-B",r.study.__file__,*sys.argv[1:],"--worker",stage]
    out = r.worker_command(cmd)
    assert Path(out[3]).resolve() == Path(r.__file__).resolve() and out[4:] == cmd[4:]
for seal in p.glob("*.seal"):
    for key, digest in json.loads(seal.read_bytes()).items():
        f = p / (key+".initial.json" if ".initial." in seal.name else key)
        assert hashlib.sha256(f.read_bytes()).hexdigest() == digest
r.release_ops.verify_initial(p)
print("Plan, worker routing, initial validation and seals OK")
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    name = "generator.counts.json"
    r.publish(d,name,{"terminal":324})
    with (d/name).open("rb") as handle:
        timer = threading.Timer(.12, handle.close)
        timer.start()
        r.publish(d,name,{"terminal":325})
        timer.join()
    assert json.loads((d/name).read_bytes()) == {"terminal":325}
    with patch.object(r,"ORIGINAL",side_effect=PermissionError(13,"denied",str(d/name),5)) as fn, patch.object(r.time,"sleep"):
        for target, expected in ((name,9),("funding.json",1)):
            fn.reset_mock()
            try:r.publish(d,target,{})
            except PermissionError:pass
            else:raise AssertionError("Persistent failure suppressed")
            assert fn.call_count == expected, fn.call_count
print("Windows sharing conflict, recovery, retry cap and financial exclusion OK")
rows = json.loads((p/"retrieve.json").read_bytes())
assert len(rows)==1200
for role, database in (("generator","generator"),("judge","judge_calls")):
    source = sqlite3.connect((p/(database+".sqlite")).as_uri()+"?mode=ro",uri=True)
    client = Calls.__new__(Calls)
    client.role = role
    client.db = sqlite3.connect(":memory:")
    source.backup(client.db)
    source.close()
    client.ledger = wire.Ledger.__new__(wire.Ledger)
    client.ledger.db = client.db
    client.restore(role,9500000)
    if role=="generator":
        assert len(client.history)==325 and client.states==["done"]*325
        for key in client.history:
            x=rows[key]
            assert client.run(key,r.study.generator(x["question"],x["evidence"])) is not None
    print(role,len(client.states),"terminal",client.total,"micro USD")
    client.db.close()
