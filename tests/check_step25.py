"""Static preflight and administrative control checks only. No inference or dataset reads."""
import sys,json,os,shutil,tempfile,hashlib,sqlite3,socket
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import study
from common_document import require
import release_ops as ops,step18_transport as wire
from study_calls import Calls
from types import SimpleNamespace
def denied(fn):
    try:fn()
    except (ValueError,SystemExit):return
    raise AssertionError("Expected a hold")
def main():
    cfg=study.config()
    def guard(event,args):
        if event=="socket.connect":raise AssertionError("Network")
        if event=="open" and isinstance(args[0],(str,bytes)):
            if Path(os.path.abspath(os.fsdecode(args[0]))).is_relative_to(ROOT/"data"):raise AssertionError("Dataset")
    sys.addaudithook(guard)
    result={}
    old=json.loads((ROOT/"config/step24.lock.json").read_bytes())
    pins=json.loads((ROOT/"config/step25.lock.json").read_bytes())
    assert {x for x in old if old[x]!=pins[x]}=={"src/study_data.py","src/study_isolation.py","src/study_calls.py"}
    original=json.loads((ROOT/"runs/step24/historical.json").read_bytes())
    changed=[x for x,h in original.items() if hashlib.sha256((ROOT/x).read_bytes()).hexdigest()!=h]
    assert not changed,changed
    result["historical_hashes"]=len(original)
    release=json.loads(study.RELEASE_FILE.read_bytes())
    assert release["authorized"] is False and not release["supervisor_confirmed"] and not release["ethics_cleared"] and release["plan"] is None and release["i17_resolved"]
    with patch.object(sys,"argv",["study.py","--dataset","final","--live"]):
        denied(study.options)
    result["release"]=release
    import system_a as a
    from audit_qasper_lengths import tokenizer
    from importlib.metadata import version
    assert a.sha(a.WEIGHTS)==a.CFG["model_assets"]["model.onnx_data"]
    a.environment()
    assert tokenizer().name=="o200k_base"
    result["runtime"]={x.split("==")[0]:version(x.split("==")[0]) for x in (ROOT/"config/system_a_runtime.lock").read_text().splitlines()}
    result["weights_sha256"]=a.CFG["model_assets"]["model.onnx_data"]
    result["free_bytes"]=shutil.disk_usage(ROOT).free
    assert result["free_bytes"]>10**9
    keys,source=ops.credentials()
    result["local_credential_format"]={k:bool(x) for k,x in keys.items()}
    result["source"]=source
    keys.clear()
    assert not (ROOT/"runs/active/binding-final.json").exists()
    assert wire.HOSTS=={"generator":"api.openai.com","judge":"api.anthropic.com"}
    for role,host in wire.HOSTS.items():
        assert study.CFG[role]["endpoint"]=="https://"+host+wire.PATHS[role]
    m=(ROOT/"runs/qasper-selection/SHA256SUMS.txt").read_bytes()
    assert hashlib.sha256(m).hexdigest()=="7bab3fd479c5b0857a9b92f6f3b4115342468f50c39f06e715e64b6d1f0b8112"
    expected={p:h for h,p in (l.split("  ") for l in m.decode().splitlines())}
    result["dataset_metadata"]={v["path"]:v["sha256"] for f in ("inputs","protected_evaluation_only") for v in cfg[f].values() if isinstance(v,dict)}
    assert len(result["dataset_metadata"])==4 and all(expected[p]==h for p,h in result["dataset_metadata"].items())
    result["plan_before_release"]=study.fingerprint(dict(dataset="final",n=200,systems=["A","B"],caps=[1000,2000,4000],offline=False,lock=study.LOCK,protocol=study.fingerprint(study.CFG),runner=hashlib.sha256((ROOT/"study.py").read_bytes()).hexdigest()))
    with tempfile.TemporaryDirectory(dir=ROOT/"work") as tmp:
        path=Path(tmp)
        (path/"plan.json").write_text("{}")
        balances=ops.balances(path)
        assert balances==dict(generator=10000000,judge=10000000)
        assert all(ops.allowance(balances,k,0)==9500000 for k in balances)
        for role in balances:
            wire.LIMIT=9500000
            ledger=SimpleNamespace(committed=lambda:9499999)
            client=SimpleNamespace(role=role,ledger=ledger,states=[])
            body=dict(model=study.CFG[role]["model"])
            cap="max_output_tokens" if role=="generator" else "max_tokens"
            body[cap]=study.CFG[role][cap]
            denied(lambda:ops.dispatch_check(path,client,body,role))
            assert wire.reserve_amount(role,body)>1
        ops.topup(path,"judge","5.00","test1")
        denied(lambda:ops.topup(path,"judge","5.00","test1"))
        after=ops.balances(path)
        assert after==dict(generator=10000000,judge=15000000)
        assert ops.allowance(after,"judge",9000000)==14500000
        wire.LIMIT=ops.allowance(after,"judge",9000000)
        ops.dispatch_check(path,client,body,role)
        ops.topup(path,"judge","10.00","test2")
        assert ops.allowance(ops.balances(path),"judge",9400000)==14600000
        (path/"PAUSE").touch()
        denied(lambda:ops.dispatch_check(path,client,body,role))
        # Test a completed journal entry without invoking a transport.
        def forbidden(*args):raise AssertionError("No dispatch")
        db=Calls(path/"resume.sqlite","judge",forbidden,wire.LIMIT)
        db.history["saved"]=[(study.fingerprint(body),"done","42")]
        assert db.run("saved",body)==42
        db.ledger.close()
    result["controls"]="PASS: independent provider holds, top-up, duplicate protection, combined limit, pause, successful record reuse, live lock"
    result["network_calls"]=0
    result["data_files_read"]=0
    print(json.dumps(result,indent=2))
    (ROOT/"runs/step25/preflight.json").write_text(json.dumps(result,indent=2))
if __name__=="__main__":
    assert __debug__
    main()

