"""Step 22. Disconnected calibration-only rehearsal, no synthetic judge bank execution."""
import sys, json, tempfile, hashlib, statistics, math
from pathlib import Path
from unittest.mock import patch
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/"src"),str(root/"tests")]
if not __debug__:raise SystemExit("Assertions required")
def guard(event,args):
    if event=="socket.connect":raise AssertionError("No network")
    if event=="open" and isinstance(args[0],(str,Path)):
        path="/"+str(args[0]).lower().replace(chr(92),"/")
        if any(p in path for p in ("/secrets/","/data/eval/","/data/dev/pilot/","/data/raw/")):
            raise AssertionError("Forbidden input")
        if "/data/dev/calibration/annotations/" in path and generating:
            raise AssertionError("Label leakage")
generating=True
sys.addaudithook(guard)
import numpy as np
import run_j3 as j
from test_step18 import fake
from check_step18 import check
from calibration_coverage import evaluate
from evaluation import answer_f1,judge_gold
from paired_bootstrap import paired
from development_access import calibration_inputs
from llm_interface import blind_order
def read(p):return json.loads((root/p).read_bytes())
cfg=read("config/study.a01.json")
e=cfg["evaluation"]
settings=e["bootstrap"]
assert not cfg["execution_authorized"] and e["judge_required"] and not e["human_audit"]["required"]
assert e["primary"]=="Official QASPER Answer F1" and settings["resamples"]==10000
assert cfg["design"]==read("config/study.working.json")["design"]
assert j.CFG==read(cfg["protocol"]) and j.CFG["judge"]["model"]=="claude-sonnet-4-6"
assert j.CFG["generator_instruction"]==read("config/evaluation.v2.json")["generator_instruction"]
assert j.CFG["evidence_budgets"]==cfg["design"]["evidence_caps_tokens"]
def historic():
    j.preflight()
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in j.OUT.iterdir() if p.is_file()}
before=historic()
prior=0
for folder in (root/"runs/step19/recalibration-v2",j.OUT):
    info=check(folder)
    assert not info["pending_or_review"]
    from decimal import Decimal
    prior+=int(Decimal(info["committed_including_reservations_usd"])*1000000)
assert prior==106380
j.transport_v2.LIMIT=950000-prior
seen=[]
def mock(role,body,timeout):
    assert body.get("instructions",body.get("system"))==j.CFG[role+"_instruction"]
    if role=="generator":
        assert generating and set(json.loads(body["input"]))=={"question","evidence"}
    else:assert not generating and role=="judge"
    seen.append(role)
    return fake(role,body,timeout)
with tempfile.TemporaryDirectory(dir=root/"work") as temp,patch("step18_keys.read",side_effect=AssertionError):
    folder=Path(temp)
    tasks=j.conditions()
    assert len(tasks)==60
    for replay in (False,True):
        ledger=j.Ledger(folder/"budget.sqlite",mock)
        journal=j.Experiment(folder/"attempts.sqlite",ledger)
        def call(k,role,args,ms=0):
            ledger.phase="generate" if role=="generator" else "judge"
            ledger.job=k
            return journal.run(k,role,args,ms)
        generating=True
        answers={k:call(k,"generator",(q.question,c["evidence"]),c["retrieval_ms"]) for k,(_,q,c) in sorted(tasks.items())}
        generating=False
        refs=[json.loads(x) for x in j.pinned(root/"data/dev/calibration/annotations/references.jsonl","48f5cbcc744a9e94a14863e3699cbd9eeefa4f7e1ef2dccad514045ba0a87ee5").splitlines()]
        byid={r["question_id"]:r for r in refs}
        blocks={q.question_id:{b.pointer:b.text for b in doc.blocks} for q,doc in calibration_inputs("retrieval")}
        results=[]
        for k in blind_order(list(answers)):
            system,q,c=tasks[k]
            ref=byid[q.question_id]
            score=answer_f1([ref],{q.question_id:answers[k]})["Answer F1"]
            rating=call(k,"judge",(q.question,judge_gold(ref,blocks[q.question_id]),answers[k]))
            assert all(0<=rating[m]<=4 for m in ("correctness","completeness"))
            results.append((q.paper_id,q.question_id,system,c["cap"],score))
        assert seen==["generator"]*60+["judge"]*60
        if replay:
            with patch.object(j.transport_v2,"LIMIT",ledger.committed()+1):
                try:ledger("generator",j.generator("q","e"),90)
                except ValueError as ex:assert "reservation limit" in str(ex)
                else:raise AssertionError("Spending guard")
        journal.close()
        ledger.close()
    stats=check(folder)
    assert stats["successful_jobs"]==120 and not stats["pending_or_review"] and len(seen)==120
    assert all(g["median_ms"]>=0 and g["input_tokens"]>0 and g["output_tokens"]>0 and float(g["estimated_usd"])>0 for g in stats["groups"])
# Nonconstant scorer parity using archived calibration outputs, no new model requests.
old=read("runs/step18/live/evaluate.json")
for system in "AB":
    for cap in (1000,2000,4000):
        cell=[x for x in old if x["system"]==system and x["cap"]==cap]
        pred={x["question_id"]:x["answer"] for x in cell}
        assert len(cell)==10 and set(pred)==set(byid)
        assert math.isclose(answer_f1(refs,pred)["Answer F1"],statistics.mean(x["answer_f1"] for x in cell))
        pred.pop(cell[0]["question_id"])
        missing=answer_f1(refs,pred)
        assert missing["Missing predictions"]==1 and math.isclose(missing["Answer F1"],sum(x["answer_f1"] for x in cell[1:])/10)
rows,summary=evaluate()
assert len(rows)==60 and summary==read("runs/step17/coverage_summary.json")
assert all(0<r["used"]<=r["cap"] for r in rows)
# Two questions in one paper, one in another. Repeated caps must stay paired.
fixture=[(p,q,s,b,0 if s=="A" or p=="y" else b/4000) for p,q in [("x",1),("x",2),("y",3)] for s in "AB" for b in (1000,2000,4000)]
mean,ci=paired(fixture,settings)
assert np.allclose(mean,[1/6,1/3,2/3]) and np.allclose(ci,[[0]*3,[.25,.5,1]]*2)
assert np.array_equal(ci,paired(fixture[::-1],settings)[1])
for bad in (fixture[:-1],fixture+fixture[:1]):
    try:paired(bad,settings)
    except ValueError:pass
    else:raise AssertionError("Bad pair accepted")
assert before==historic()
print(json.dumps(dict(status="PASS",mode="offline mocks only",calibration_questions=10,mock_generations=60,mock_blinded_judgments=60,additional_calls_on_resume=0,coverage_rows=len(rows),f1_parity_cells=6,missing_prediction_checks=6,bootstrap_draws=settings["resamples"],seed=settings["seed"],numpy=np.__version__,prior_micro_usd=prior,available_after_margin_micro_usd=j.transport_v2.LIMIT,live_calls=0,live_authorized=False,checks=["budget refusal","mock latency, tokens and cost","pair integrity","input isolation","historical hashes"]),indent=2))
