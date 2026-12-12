"""Offline regression and failure injection. No real dataset files."""
import sys,tempfile,unittest,json,sqlite3
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/"src"),str(ROOT/"tests")]
import study
study.config()
from study_calls import Calls,mock_transport,systemic
from llm_interface import judge,generator
from flight_diagnostics import protect
from study_analysis import analyze
from study_isolation import holdout
from common_document import require
import test_system_a,test_system_b,test_step17
class Guard(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(dir=ROOT/"work")
        self.addCleanup(tmp.cleanup)
        self.db=Path(tmp.name)/"tmp.sqlite"
        self.body=judge("Question",[dict(answer="blue",passages=["Blue."])],"blue")
    def calls(self,send=mock_transport,limit=1000000):
        return Calls(self.db,"judge",send,limit,(),lambda _:None)
    def test_spending(self):
        client=self.calls(lambda *a:self.fail("dispatch"),1)
        with self.assertRaisesRegex(ValueError,"reservation limit"):client.run("x",self.body)
        self.assertEqual(client.ledger.committed(),0)
        client.ledger.close()
    def test_uncertain(self):
        def loss(*args):raise TimeoutError
        c=self.calls(loss)
        with self.assertRaises(TimeoutError):c.run("x",self.body)
        c.ledger.close()
        with self.assertRaisesRegex(ValueError,"Unresolved"):self.calls()
    def test_crash_after_charge(self):
        c=self.calls()
        c.ledger.job="x"
        c.ledger("judge",self.body,90)
        c.ledger.close()
        with self.assertRaisesRegex(ValueError,"Unresolved"):self.calls()
    def test_denied(self):
        c=self.calls(lambda *a:(401,{},{}))
        with self.assertRaisesRegex(ValueError,"HTTP"):c.run("x",self.body)
        c.ledger.close()
        with self.assertRaisesRegex(ValueError,"Unresolved"):self.calls()
    def test_retry_resume(self):
        def bad(*args):
            status,d,h=mock_transport(*args)
            d["content"][0]["text"]="broken"
            return status,d,h
        c=self.calls(bad)
        c.pause=lambda _:sys.exit(75)
        with self.assertRaises(SystemExit):c.run("x",self.body)
        c.ledger.close()
        c=self.calls()
        self.assertEqual(c.run("x",self.body)["correctness"],3)
        self.assertEqual(c.run("x",self.body)["correctness"],3)
        self.assertEqual(c.finish(["x"])["attempts"],2)
    def test_systemic(self):
        ok="done"
        m="missing"
        self.assertFalse(systemic(([m]+[ok]*29)*40))
        self.assertFalse(systemic([ok]*300+[m,m]))
        self.assertTrue(systemic([ok]*300+[m]*3))
        self.assertTrue(systemic(([m]+[ok]*5)*8+[ok]*2))
        self.assertFalse(systemic(([m]+[ok]*6)*7+[ok]))
        self.assertTrue(systemic(([m]+[ok]*9)*20))
        self.assertFalse(systemic(([m]+[ok]*9)*19+[ok]*10))
    def test_live_and_subset_locks(self):
        for args in [["--live"],["--dry-run","--system","B"],["--dry-run","--limit","200"],["--dry-run","--budget","1000"]]:
            with patch.object(sys,"argv",["study.py","--dataset","final",*args]),self.assertRaises(ValueError):study.options()
    def test_mismatch(self):
        c=self.calls()
        c.run("x",self.body)
        with self.assertRaises(ValueError):c.run("x",dict(self.body,max_tokens=1))
        c.ledger.close()
    def test_accounting(self):
        c=self.calls()
        c.run("x",self.body)
        with c.db:c.db.execute("UPDATE charges SET charged=0")
        c.ledger.close()
        with self.assertRaisesRegex(ValueError,"Accounting"):self.calls()
    def test_missing(self):
        rows=[dict(paper_id=str(i),question_id=str(i),system=s,cap=1000,answer_f1=.5,recall=1,fractional=1,used=10,unused=990,retrieval_ms=1,
              correctness=None if i==j else 4,completeness=None if i==j else 3) for j,s in enumerate("AB") for i in range(3)]
        result=analyze(rows,dict(n=3,systems=["A","B"],caps=[1000]),{})
        self.assertEqual([x["n"] for x in result["paired_B_minus_A"]],[3,3,3,1,1])
    def test_windows_lock(self):
        path=self.db.parent
        with holdout("generate",{"offline":True},path):
            with self.assertRaises(PermissionError):(ROOT/"work"/(path.name+".sentinel")).read_bytes()
    def test_integrity(self):
        from study_data import checked
        with self.assertRaises(ValueError):checked(ROOT/"config/study.a01.json","bad")

if __name__=="__main__":
    load=unittest.defaultTestLoader
    suite=unittest.TestSuite(load.loadTestsFromModule(m) for m in (test_system_a,test_system_b))
    for cls in (test_step17.Evidence,test_step17.Qasper,Guard):suite.addTests(load.loadTestsFromTestCase(cls))
    for n in ("test_blind","test_validation","test_cost","test_credentials"):
        suite.addTest(test_step17.Interfaces(n))
    with patch("socket.socket.connect",side_effect=AssertionError):
        result=unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(not result.wasSuccessful())

