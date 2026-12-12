"""Disconnected rehearsal of Step 18. Mocks only. Temporary data never enter runs/."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from step18_transport import Ledger, LIMIT, reserve_amount, headers_for_log
from llm_interface import CFG, generator, judge
from run_step18 import run_phase, preflight, STAGES
from calibration_coverage import integrity
import step18_keys


def fake(role,body,timeout):
    model=CFG[role]["model"]
    if body is None:
        return 200,dict(id=model),{}
    if role=="generator":
        return 200,dict(model=model,status="completed",output=[dict(type="message",role="assistant",
             content=[dict(type="output_text",text="offline fixture")])],usage=dict(input_tokens=100,
             output_tokens=3,total_tokens=103,input_tokens_details=dict(cached_tokens=0,cache_write_tokens=0),
             output_tokens_details=dict(reasoning_tokens=0))),{}
    payload=json.loads(body["messages"][0]["content"])
    if set(payload)!={"question","answer","alternatives"}:
        raise AssertionError("judge fields")
    if any(set(a)!={"answer","passages"} for a in payload["alternatives"]):
        raise AssertionError("gold fields")
    return 200,dict(model=model,content=[dict(type="text",text=json.dumps(
        dict(correctness=0,completeness=0,justification="mock only")))],stop_reason="end_turn",
        usage=dict(input_tokens=100,output_tokens=15)),{}


class Tests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=ROOT/"work")
        self.addCleanup(tmp.cleanup)
        self.folder=Path(tmp.name)
        self.body=generator("Synthetic?","Mock.")
        self.db=Ledger(self.folder/"guard.sqlite",fake)
        self.addCleanup(self.db.close)
        self.db.job="fixture"
        self.db.phase="smoke"

    def test_end_to_end_and_resume(self):
        checks=integrity()
        with patch("step18_keys.read",side_effect=AssertionError("No key access")),contextlib.redirect_stdout(io.StringIO()):
            for phase in STAGES:
                output=run_phase(phase,self.folder,fake)
            self.assertEqual(len(output),60)
            def forbidden(*args):
                raise AssertionError("Already paid")
            self.assertEqual(run_phase("evaluate",self.folder,forbidden),output)
            self.assertEqual(len(run_phase("generate",self.folder,forbidden)),60)
        db=Ledger(self.folder/"budget.sqlite",fake)
        self.addCleanup(db.close)
        self.assertEqual(db.db.execute("SELECT count(*) FROM charges").fetchone()[0],130)
        self.assertEqual(db.db.execute("SELECT count(*) FROM charges WHERE state='accounted'").fetchone()[0],130)
        self.assertEqual(checks,integrity())

    def test_budget_prevents_dispatch(self):
        ceiling=reserve_amount("generator",self.body)
        with patch("step18_transport.LIMIT",ceiling-1),patch.object(self.db,"send") as send:
            with self.assertRaises(ValueError):
                self.db("generator",self.body,90)
            send.assert_not_called()
        self.assertEqual(self.db.committed(),0)

    def test_shared_balance(self):
        self.db("generator",self.body,90)
        self.assertEqual(self.db.committed(),236)
        body=judge("q",[dict(answer="a",passages=["a"])],"a")
        with patch("step18_transport.LIMIT",reserve_amount("judge",body)+235):
            with self.assertRaises(ValueError):
                self.db("judge",body,90)

    def test_interrupted(self):
        with patch.object(self.db,"send",side_effect=TimeoutError):
            with self.assertRaises(TimeoutError):
                self.db("generator",self.body,90)
        self.assertEqual(self.db.committed(),reserve_amount("generator",self.body))
        with self.assertRaises(ValueError):
            self.db("generator",self.body,90)

    def test_unreported_usage(self):
        with patch.object(self.db,"send",return_value=(503,{},{})):
            self.db("generator",self.body,90)
        self.assertEqual(self.db.committed(),reserve_amount("generator",self.body))
        with patch.object(self.db,"send",return_value=(200,{"model":self.body["model"]},{})):
            with self.assertRaises(ValueError):
                self.db("generator",self.body,90)

    def test_headers(self):
        self.assertEqual(headers_for_log({"authorization":"redacted","set-cookie":"private",
            "x-ratelimit-limit-requests":"100"}),{"x-ratelimit-limit-requests":"100"})

    def test_truncation(self):
        code,data,h=fake("generator",self.body,90)
        data.update(status="incomplete",incomplete_details=dict(reason="max_output_tokens"))
        with patch.object(self.db,"send",return_value=(code,data,h)):
            self.db("generator",self.body,90)
        self.assertEqual(self.db.db.execute("SELECT stop FROM charges").fetchone()[0],"max_output_tokens")

    def test_key_setup(self):
        with patch("sys.stdin.isatty",return_value=True),patch("getpass.getpass",side_effect=["x"*24,"y"*24]), \
                patch.object(step18_keys,"put") as put,patch.object(step18_keys,"read",side_effect=["x"*24,"y"*24]), \
                contextlib.redirect_stdout(io.StringIO()) as printed:
            step18_keys.setup()
        self.assertEqual(put.call_count,2)
        self.assertNotIn("x"*24,printed.getvalue())
        self.assertNotIn("y"*24,printed.getvalue())

    def test_anchors(self):
        anchors=preflight()
        self.assertEqual(len(anchors),8)
        for a in anchors:
            payload=judge(a["question"],a["alternatives"],a["candidate"])
            fields=json.loads(payload["messages"][0]["content"])
            self.assertEqual(set(fields),{"question","answer","alternatives"})
            self.assertNotIn(a["category"],payload["messages"][0]["content"])


if __name__=="__main__":
    with patch("socket.socket.connect",side_effect=AssertionError("Network prohibited")):
        unittest.main(verbosity=2)
