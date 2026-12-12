"""Offline only. No pilot or real answer is used to test model interfaces."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from decimal import Decimal
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from evaluation import answer_f1, gold_sets, recall, official, judge_gold, observed
from stage_qasper_scorer import FILE
from llm_interface import (CFG, generator, judge, parse, blind_order, account, auth_headers,
                           fingerprint, http_transport)
from experiment_log import Experiment
from development_access import deny_sensitive_reads, sensitive_files, calibration_inputs


def annotation(i=1, spans=None, text="", yn=None, un=False, evidence=None):
    return dict(annotation_id=str(i),worker_id="PRIVATE",
                answer=dict(extractive_spans=spans or [],free_form_answer=text,
                            yes_no=yn,unanswerable=un,evidence=evidence or []))


def row(q,*a):
    return dict(paper_id="demo",question_id=q,original_answers=list(a))


def judged(value=None):
    if value is None:
        value=dict(correctness=4,completeness=3,justification="Synthetic test only.")
    return dict(model=CFG["judge"]["model"],stop_reason="end_turn",
                content=[dict(type="text",text=json.dumps(value))],
                usage=dict(input_tokens=100,output_tokens=20))


def generated():
    return dict(model=CFG["generator"]["model"],status="completed",
                output=[dict(type="message",role="assistant",content=[dict(type="output_text",text="fixture")])],
                usage=dict(input_tokens=100,input_tokens_details=dict(cached_tokens=10,cache_write_tokens=20),
                    output_tokens=20,output_tokens_details=dict(reasoning_tokens=6),total_tokens=120))


G=("synthetic question","synthetic passage")
J=("synthetic question",[{"answer":"fixture","passages":["synthetic passage"]}],"fixture")
JOB=fingerprint(["fixture",1])


class Evidence(unittest.TestCase):
    def test_union(self):
        g=[("a",["x","x","y"])]
        r=recall(g,{"x":[(3,6),(0,4),(0,4)],"y":[(0,1),(2,3)]},{"x":"abcdef","y":"abc"})
        self.assertEqual(r["recall"],.5)
        self.assertEqual(r["alternatives"][0]["partial"],1)
        self.assertAlmostEqual(r["fractional_diagnostic"],5/6)

    def test_alternatives(self):
        blocks=dict(x="aa",y="bb",z="cc")
        self.assertEqual(recall([(1,["x","y"]),(2,["z"])],{"x":[(0,2)]},blocks)["recall"],.5)
        self.assertEqual(recall([(1,["x","y"]),(2,["z"])],{"z":[(0,2)]},blocks)["recall"],1)
        self.assertIsNone(recall([],{},blocks)["recall"])

    def test_bad_intervals(self):
        r=dict(pointer="p",source_chars=[1,3],evidence_chars=[0,2],partial=False)
        with self.assertRaises(ValueError):
            observed(dict(source=[r],evidence="bc"),{"p":"abc"})

    def test_supported_only(self):
        r=row("q",annotation(text="allowed",evidence=["one"]),annotation(2,text="hidden"))
        r.update(coverage_applicable=True,supported_references=[
                dict(annotation_id="1",source_position_options=[["x"],["x"]])])
        self.assertEqual(judge_gold(r,{"x":"one"}),[dict(answer="allowed",passages=["one"])])
        self.assertEqual(answer_f1([r],{"q":"hidden"})["Answer F1"],1)
        r["supported_references"][0]["source_position_options"]=[["x","y"]]
        with self.assertRaises(ValueError):
            gold_sets(r,{"x":"one","y":"one"})

    def test_abstention(self):
        r=row("q",annotation(un=True))
        r.update(coverage_applicable=False,supported_references=[],abstention_annotation_ids=["1"])
        self.assertEqual(judge_gold(r,{}),[dict(answer="Unanswerable",passages=[])])
        self.assertEqual(gold_sets(r,{}),[])


class Qasper(unittest.TestCase):
    def test_official_cli(self):
        rows=[row("ex",annotation(spans=["the Cat","dogs"])),
              row("yes",annotation(yn=True)),row("no",annotation(yn=False)),
              row("u",annotation(un=True)),row("multi",annotation(text="blue"),annotation(2,text="red")),
              row("missing",annotation(text="absent"))]
        predictions=dict(ex="cat, DOGS!",yes="Yes.",no="No",u="Unanswerable",multi="red")
        score=answer_f1(rows,predictions)
        self.assertEqual(score["Missing predictions"],1)
        self.assertAlmostEqual(score["Answer F1"],5/6)
        with tempfile.TemporaryDirectory(dir=ROOT/"work") as tmp:
            gold=Path(tmp)/"g.json"
            gold.write_text(json.dumps({"p":{"qas":[dict(question_id=r["question_id"],
                answers=r["original_answers"]) for r in rows]}}))
            pred=Path(tmp)/"p.jsonl"
            pred.write_text("".join(json.dumps(dict(question_id=q,predicted_answer=v,
                            predicted_evidence=[]))+"\n" for q,v in predictions.items()))
            ref=json.loads(subprocess.check_output([sys.executable,"-I","-B",str(FILE),
                      "--gold",str(gold),"--predictions",str(pred)]))
            self.assertEqual(score,{k:ref[k] for k in score})

    def test_edge_cases(self):
        fn=official().token_f1_score
        self.assertAlmostEqual(fn("one one two","one two two"),2/3)
        self.assertEqual(fn("the a",""),0)
        self.assertEqual(fn("yes indeed","yes"),2/3)
        self.assertEqual(fn("unknown","Unanswerable"),0)
        self.assertEqual(fn("state-of-art","stateofart"),1)
        r=row("q",annotation(spans=["red"]),annotation(2,text="red"))
        self.assertEqual(answer_f1([r],{"q":"red"})["Answer F1 by type"]["extractive"],1)


class Interfaces(unittest.TestCase):
    def test_all_matched_request_bodies_without_sending(self):
        from audit_qasper_lengths import tokenizer
        with deny_sensitive_reads():
            enc=tokenizer()
            qs={q.question_id:(q.paper_id,q.question) for q,_ in calibration_inputs("retrieval")}
            signatures={}
            ids=[]
            for system in ("a","b"):
                path=ROOT/f"runs/system-{system}/retrieval.json"
                cases=json.loads(path.read_bytes())["cases"]
                for c in cases:
                    pid,q=qs[c["question_id"]]
                    self.assertEqual(pid,c["paper_id"])
                    body=generator(q,c["evidence"])
                    data=json.loads(body.pop("input"))
                    self.assertEqual(data,dict(question=q,evidence=c["evidence"]))
                    self.assertEqual(len(enc.encode_ordinary(data["evidence"])),c["used"])
                    key=(c["question_id"],c["cap"])
                    self.assertEqual(signatures.setdefault(key,body),body)
                    ids.append(fingerprint([system,*key]))
            self.assertEqual(len(signatures),30)
            self.assertEqual(len(blind_order(ids)),60)

    def test_mocked_https_envelopes(self):
        # Only fixture credentials. Both HTTPSConnection and sockets are blocked.
        for role,body,reply in [("generator",generator(*G),generated()),("judge",judge(*J),judged())]:
            env={CFG[role]["credential_env"]:"synthetic-only"}
            with patch.dict(CFG,live_enabled=True,status="LIVE_APPROVED"), \
                 patch.dict(os.environ,env,clear=True),patch("http.client.HTTPSConnection") as net:
                con=net.return_value
                res=con.getresponse.return_value
                res.status=200
                res.read.return_value=json.dumps(reply).encode()
                res.getheaders.return_value=[]
                status,got,_=http_transport(role,body,90)
                self.assertEqual(status,200)
                self.assertEqual(parse(role,got),parse(role,reply))
                method,path,payload,headers=con.request.call_args.args
                self.assertEqual(method,"POST")
                self.assertTrue(CFG[role]["endpoint"].endswith(path))
                self.assertEqual(json.loads(payload),body)
                self.assertNotIn("synthetic-only",payload.decode())
                self.assertTrue(headers["Authorization"].endswith("synthetic-only"))
        self.assertFalse(CFG["live_enabled"])

    def test_generator_and_guard(self):
        with deny_sensitive_reads() as locked:
            self.assertEqual(len(locked),22)
            for p in sensitive_files():
                with self.assertRaises(PermissionError):
                    with p.open("rb"):
                        pass
            qs=calibration_inputs("generation")
            self.assertEqual(len(qs),10)
            for q in qs:
                a,b=generator(q,"first"),generator(q,"second")
                self.assertEqual(json.loads(a.pop("input")),dict(question=q,evidence="first"))
                self.assertEqual(json.loads(b.pop("input")),dict(question=q,evidence="second"))
                self.assertEqual(a,b)
        with self.assertRaises(PermissionError):
            http_transport("generator",generator(*G),1)
        with self.assertRaises(ValueError):
            generator("q",{"reference":"no"})

    def test_blind(self):
        msg=judge(*J)
        self.assertEqual(json.loads(msg["messages"][0]["content"]),
            dict(question=J[0],alternatives=J[1],answer=J[2]))
        with self.assertRaises(ValueError):
            judge("q",[dict(answer="ok",passages=["ok"],system="A")],"x")
        for leak in ("System B output","[D:doc W:2] result","[S1] result"):
            with self.assertRaises(ValueError):
                judge("q",J[1],leak)
        keys=[str(i) for i in range(60)]
        self.assertEqual(blind_order(keys),blind_order(keys[::-1]))
        self.assertNotEqual(blind_order(keys),keys)

    def test_validation(self):
        for x in (True,-1,5,1.5,"2",None):
            with self.assertRaises(ValueError):
                parse("judge",judged(dict(correctness=x,completeness=2,justification="ok")))
        for raw in ["{}",'{"correctness":1,"correctness":4,"completeness":2,"justification":"ok"}',
                    '{"correctness":2,"completeness":1,"justification":" "}',"not JSON"]:
            m=judged()
            m["content"][0]["text"]=raw
            with self.assertRaises(ValueError):
                parse("judge",m)
        for reason in ("max_tokens","refusal"):
            m=judged()
            m["stop_reason"]=reason
            with self.assertRaises(ValueError):
                parse("judge",m)
        with self.assertRaises(ValueError):
            parse("generator",dict(generated(),status="incomplete"))

    def test_credentials(self):
        for role in ("judge","generator"):
            with self.assertRaises(RuntimeError):
                auth_headers(role,{})
            key=CFG[role]["credential_env"]
            self.assertEqual(auth_headers(role,{key:"test-placeholder"})["Authorization"],"Bearer test-placeholder")
            with self.assertRaises(RuntimeError):
                auth_headers(role,{key:"bad\nheader"})

    def test_cost(self):
        g=generated()["usage"]
        self.assertEqual(Decimal(account("generator",g)["estimated_usd"]),Decimal("0.000432"))
        g["input_tokens_details"]["cache_write_tokens_details"]=dict(ttl_30m_tokens=10,ttl_12h_tokens=10)
        self.assertEqual(Decimal(account("generator",g)["estimated_usd"]),Decimal("0.000457"))
        a=dict(input_tokens=100,output_tokens=20,cache_read_input_tokens=10,cache_creation_input_tokens=20,
               cache_creation=dict(ephemeral_5m_input_tokens=10,ephemeral_1h_input_tokens=10))
        self.assertEqual(account("judge",a)["total_input"],130)
        self.assertEqual(Decimal(account("judge",a)["estimated_usd"]),Decimal("0.0007005"))
        with self.assertRaises(ValueError):
            account("judge",dict(a,cache_creation_input_tokens=45))
        with self.assertRaises(ValueError):
            account("generator",dict(g,total_tokens=99))


class Recovery(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=ROOT/"work")
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/"fixture.sqlite"
        self.events=[]
        self.waits=[]

    def journal(self,events):
        def fake(role,body,timeout):
            self.events.append(role)
            reply=events.pop(0)
            if isinstance(reply,BaseException):
                raise reply
            return reply
        db=Experiment(self.path,fake,self.waits.append)
        self.addCleanup(db.close)
        return db

    def test_retry_and_resume(self):
        db=self.journal([(429,{"error":{"type":"rate_limit_error"}},{"retry-after":"3"}),
                         (503,{},{}),(200,generated(),{})])
        self.assertEqual(db.run(JOB,"generator",G),"fixture")
        self.assertEqual(self.waits,[3,2])
        self.assertEqual(db.totals()["mock_generator"]["unknown"],2)
        db.close()
        db=self.journal([])
        self.assertEqual(db.run(JOB,"generator",G),"fixture")
        self.assertEqual(len(self.events),3)
        with self.assertRaises(RuntimeError):
            db.run(JOB,"generator",("changed","input"))
        self.assertNotIn(b"synthetic passage",self.path.read_bytes())

    def test_paid_invalid_logged(self):
        db=self.journal([(200,judged({}),{}),(200,judged(),{})])
        self.assertEqual(db.run(JOB,"judge",J)["correctness"],4)
        self.assertEqual(db.totals()["mock_judge"]["estimated_usd"],Decimal("0.0012"))
        self.assertEqual(len(self.events),2)

    def test_invalid_limit(self):
        db=self.journal([(200,judged({}),{})]*3)
        with self.assertRaises(RuntimeError):
            db.run(JOB,"judge",J)
        self.assertEqual(len(self.events),2)

    def test_terminal(self):
        for i,response in enumerate([(401,{},{}),(429,{"error":{"code":"credit_balance_exhausted"}},{}),
                (200,dict(generated(),model="other"),{}),TimeoutError("mock")]):
            db=self.journal([response])
            for _ in range(2):
                with self.assertRaises(RuntimeError):
                    db.run(fingerprint(i),"generator",G)
            self.assertEqual(len(self.events),i+1)

    def test_crash(self):
        db=self.journal([KeyboardInterrupt()])
        with self.assertRaises(KeyboardInterrupt):
            db.run(JOB,"generator",G)
        with self.assertRaises(RuntimeError):
            db.run(JOB,"generator",G)
        self.assertEqual(len(self.events),1)


if __name__=="__main__":
    with patch("socket.socket.connect",side_effect=AssertionError("No network in tests")):
        unittest.main(verbosity=2)
