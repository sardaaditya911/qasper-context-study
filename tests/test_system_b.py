"""Synthetic checks only. The approved generator vocabulary is loaded offline."""
from pathlib import Path
import sys
import unittest
from dataclasses import replace
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from common_document import Document
from audit_qasper_lengths import tokenizer
import system_b as b


def fixture(sections, title="Constant title", caption=None, abstract=""):
    return Document.from_record(dict(paper_id="p", title=title, abstract=abstract,
        full_text=[dict(section_name=h, paragraphs=body) for h,body in sections],
        figures_and_tables=[] if caption is None else [dict(caption=caption)]))


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.enc = tokenizer()

    def setup_case(self,doc,q):
        view, units=b.prepare(doc)
        return view,b.rank("p",units,b.query(q))

    def test_lexical(self):
        self.assertEqual(b.terms("The ＦＯＯ–Foo didn't NOT 2.5kg, ３% no never without 10 ms"),
            {"foo","did","not","2.5","kg","3","%","no","never","without","10","ms"}-b.STOP)
        self.assertEqual(b.terms("isn’t"),{"not"})
        self.assertNotIn("cat", b.terms("categories catfish"))
        self.assertEqual(b.terms("no not never nor without"),{"no","not","never","nor","without"})

    def test_heading_path_and_title(self):
        doc=fixture([("Alpha ::: Beta",["beta beta delta"]),("Other",["gamma"])],title="gamma")
        v,ranked=self.setup_case(doc,"alpha beta gamma beta delta")
        self.assertIn("### [S1] Alpha ::: Beta",v.text)
        self.assertEqual([s["score"] for _,s in ranked],[2.5,0.25])
        self.assertEqual(ranked[0][1]["path"],["Alpha","Beta"])
        self.assertEqual(self.setup_case(doc,"constant title")[1][0][1]["score"],0)
        self.assertEqual(self.setup_case(doc,"gamma")[1][1][1]["score"],0)

    def test_cue_requires_both(self):
        d=fixture([("Table",["see table 5"])],caption="Figure results")
        for q in ["Table 1","how many","how much","50%","3.5kg","rate"]:
            scores={u.sid:s["T"] for u,s in self.setup_case(d,q)[1]}
            self.assertEqual(scores,{"C1":1,"S1":0})
        self.assertFalse(any(s["T"] for u,s in self.setup_case(d,"cat")[1]))
        self.assertFalse(b.query("discount accountable")[1])

    def test_empty_and_ties(self):
        v,u=b.prepare(fixture([(None,["x"]),("B",["y"])],abstract="Intro"))
        r=b.rank("p",u[::-1],b.query("the and is?"))
        self.assertEqual([i.sid for i,_ in r],["A","S1","S2"])
        self.assertTrue(all(s["score"]==0 for _,s in r))
        self.assertEqual([x.sid for x,s in b.rank("p",[replace(i,order=1) for i in u[::-1]],b.query(""))],
                         ["A","S1","S2"])
        with self.assertRaises(ValueError):
            b.rank("other",u,b.query("x"))

    def test_duplicate_ids_and_bodies(self):
        v,r=self.setup_case(fixture([("First",["repeat","repeat"]),("Second",["repeat","new"])],
                                    caption="repeat"),"Second")
        row=b.assemble(v,r+r,1000,self.enc)
        self.assertEqual(row["evidence"].count("repeat"),1)
        self.assertNotIn("First",row["evidence"])
        self.assertEqual(len(row["selected"]),1)
        self.assertEqual(row["overlap_source_chars"],0)

    def test_partial_path_roundtrip(self):
        doc=fixture([("A ::: B",["First.", "Unicode é🙂語\n"*300])])
        v,r=self.setup_case(doc,"unicode")
        for cap in range(45,75):
            c=b.assemble(v,r,cap,self.enc)
            self.assertTrue(v.text.startswith(c["evidence"]))
            self.assertIn("### [S1] A ::: B\n\nFirst.",c["evidence"])
            self.assertTrue(c["source"][-1]["partial"])
            self.assertLessEqual(len(self.enc.encode_ordinary(c["evidence"])),cap)
            self.assertNotIn("\ufffd",c["evidence"])

    def test_boundary_and_no_orphan(self):
        d=fixture([("First",["text"]),("Second ::: Longer heading",["more"])])
        v,r=self.setup_case(d,"First")
        first=v.text.split("\n\n###")[0]
        limit=len(self.enc.encode_ordinary(first))
        for allowance in [0,1,3]:
            c=b.assemble(v,r,limit+allowance,self.enc)
            self.assertEqual(c["evidence"],first)
            self.assertEqual(c["unused"],allowance)
        self.assertEqual(b.assemble(v,r,1000,self.enc)["evidence"],v.text)
        with self.assertRaises(ValueError):
            b.assemble(v,r,1,self.enc)

    def test_source_order_and_empty_heading(self):
        v,r=self.setup_case(fixture([("Empty",[]),(None,["one","two"])],caption="cap"),"zzz")
        c=b.assemble(v,r,1000,self.enc)
        self.assertIn("## [S1] Empty",v.text)
        self.assertIn("[S2]\n\none\n\ntwo\n\n[C1] cap",c["evidence"])
        self.assertNotIn("Empty",c["evidence"])
        self.assertEqual(c["source"][1]["source_chars"],[0,0])

    def test_preserves_original(self):
        v,r=self.setup_case(fixture([("Root ::: Child",["<|endoftext|> Ａ 0.3kg\r\n😀"])],abstract="abs"),"")
        c=b.assemble(v,r,1000,self.enc)
        self.assertEqual(c["evidence"],v.text)
        self.assertIn("Ａ 0.3kg\n😀",v.text)
        self.assertEqual(c["used"],len(self.enc.encode_ordinary(v.text)))


if __name__=="__main__":
    unittest.main(verbosity=2)
