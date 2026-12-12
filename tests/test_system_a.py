"""System A unit tests, independent of model weights and protected records."""
from pathlib import Path
import sys
import unittest
from dataclasses import replace
from types import SimpleNamespace
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
import system_a as sa
import audit_qasper_lengths as audit
import numpy as np
from common_document import Document


class UnitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t=sa.environment()
        cls.c=audit.tokenizer()
        doc=Document.from_record({"paper_id":"fixture","title":"Test","abstract":"Some abstract",
            "full_text":[{"section_name":"A ::: B","paragraphs":[
                ("Unicode 😀 and quantities ≤ 0.5 µm. No changes. ")*280,
                ("Second paragraph with numbers: 0, 15 and 3000. ")*60]}],
            "figures_and_tables":[{"caption":"Label only"}]})
        cls.v=doc.render("plain")
        cls.ws=sa.windows("fixture",cls.v,cls.t)

    def test_width_overlap_tail_and_reconstruction(self):
        ids=self.t.encode(self.v.text,add_special_tokens=False).ids
        self.assertEqual(self.ws[0].first,0)
        self.assertEqual(self.ws[-1].stop,len(ids))
        for i,w in enumerate(self.ws):
            self.assertEqual(w.first,i*448)
            self.assertEqual(list(w.ids),ids[w.first:w.first+512])
            if i:
                self.assertEqual(self.ws[i-1].ids[-64:],w.ids[:64])
                self.assertLessEqual(w.start,self.ws[i-1].end)
        self.assertEqual(self.ws,sa.windows("fixture",self.v,self.t))

    def test_exact_boundaries(self):
        for n,expected in [(1,[1]),(512,[512]),(513,[512,65]),(960,[512,512]),(961,[512,512,65])]:
            tok=SimpleNamespace(encode=lambda *a,**k:SimpleNamespace(ids=list(range(n)),offsets=[(i,i+1) for i in range(n)]))
            win=sa.windows("x",SimpleNamespace(text="z"*n),tok)
            self.assertEqual([len(w.ids) for w in win],expected)

    def test_same_paper_cosine_and_ties(self):
        # Orthogonal and oppositely aligned test vectors, never substitute for model results.
        vec=np.zeros((4,1024))
        vec[:,0]=[-2,4,7,0]
        vec[3,1]=3
        q=np.zeros(1024);q[0]=5
        ranking=sa.rank("fixture",self.ws[:4],vec,q)
        self.assertEqual([(w.num,s) for w,s in ranking],[(2,1.0),(3,1.0),(4,0.0),(1,-1.0)])
        self.assertEqual(ranking,sa.rank("fixture",self.ws[3::-1],vec[::-1],q))
        with self.assertRaises(ValueError):
            sa.rank("fixture",[replace(self.ws[0],paper="other")],vec[:1],q)

    def test_invalid_vectors(self):
        for m in (np.zeros((1,1024)),np.ones((1,512)),np.full((1,1024),np.nan)):
            with self.assertRaises(ValueError):
                sa.rank("fixture",self.ws[:1],m,np.ones(1024))

    def test_encoder_contract_on_fixture_only(self):
        # Validate wrapping, dispatch and shape checks without claiming actual inference.
        enc=sa.Encoder.__new__(sa.Encoder)
        from unittest.mock import Mock
        enc.session=Mock()
        enc.session.run.return_value=[np.ones((1,1024),dtype=np.float32)]
        emb=enc.embed(self.ws[0].ids)
        self.assertAlmostEqual(np.linalg.norm(emb),1)
        name,data=enc.session.run.call_args.args
        self.assertEqual(name,["sentence_embedding"])
        self.assertEqual(data["input_ids"].tolist(),[[0,*self.ws[0].ids,2]])
        self.assertTrue(np.all(data["attention_mask"]==1))
        enc.session.run.return_value=[np.ones((1,768))]
        with self.assertRaises(ValueError):
            enc.embed([1,2])

    def test_no_weight_fallback(self):
        with patch.object(sa,"WEIGHTS",ROOT/"work/not-a-model.bin"):
            with self.assertRaises(ValueError):
                sa.Encoder()

    def test_partial_passages_and_accounting(self):
        order=[(w,None) for w in self.ws]
        for cap in (1000,2000,4000):
            result=sa.assemble("fixture",self.v,order,cap,self.c)
            self.assertEqual(result,sa.assemble("fixture",self.v,order,cap,self.c))
            sa.verify_assembly(result,self.v,order,self.c)
            self.assertGreater(result["overlap_source_chars"],0)
            self.assertLessEqual(result["used"],cap)
            self.assertTrue(result["selected"][-1]["truncated"])
            self.assertTrue(any(x["partial"] for z in result["selected"] for x in z["source"]))
            self.assertNotIn("\ufffd",result["evidence"])

    def test_exact_fit_and_no_dangling_prefix(self):
        w=self.ws[0]
        first="[D:fixture W:1]\n"+self.v.text[w.start:w.end]
        cap=len(self.c.encode_ordinary(first))
        for limit in (cap,cap+1):
            row=sa.assemble("fixture",self.v,[(x,None) for x in self.ws],limit,self.c)
            self.assertEqual(row["evidence"],first)
            self.assertEqual(row["unused"],limit-cap)
            self.assertFalse(row["selected"][0]["truncated"])

    def test_non_source_order_and_duplicate_bytes(self):
        order=[(self.ws[i],None) for i in (3,2,1,0)]
        row=sa.assemble("fixture",self.v,order,1000,self.c)
        self.assertEqual(row["selected"][0]["window"],4)
        sa.verify_assembly(row,self.v,order,self.c)
        self.assertTrue(row["evidence"].startswith("[D:fixture W:4]"))
        # A truncated preceding chunk can end before it reaches the later chunk.
        expanded=[i for piece in row["selected"] for src in piece["source"]
                  for i in range(*src["plain_chars"])]
        self.assertEqual(row["overlap_source_chars"],len(expanded)-len(set(expanded)))
        full=sa.assemble("fixture",self.v,order,4000,self.c)
        self.assertGreater(full["overlap_source_chars"],0)


if __name__=="__main__":
    unittest.main(verbosity=2)
