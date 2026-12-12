"""Offline unit, data integrity and negative access checks. No pipeline or model.
Run from the existing project with .venv/Scripts/python.exe -I -B tests/test_common_development.py
"""
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from collections import Counter
import unicodedata
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from common_document import Document, Question, VIEWS, clean_pair, parse_record
from development_access import calibration_inputs, deny_sensitive_reads
from prepare_development import check_frozen, normalize, TRAIN, QFILE, SUMMARY, CONFIG
import audit_qasper_lengths as audit

def read(path):
    return json.loads((ROOT/path).read_bytes())


def rows(path):
    return list(map(json.loads,(ROOT/path).read_bytes().splitlines()))


def word(s):
    return re.sub(r"\s+"," ",unicodedata.normalize("NFKC",s).casefold()).strip()


def at(obj,pointer):
    for part in pointer[1:].split("/"):
        obj=obj[int(part)] if isinstance(obj,list) else obj[part]
    return obj


def fixture():
    return {"paper_id":"demo","title":"Title","abstract":"Text",
            "full_text":[{"section_name":"Part ::: Detail","paragraphs":["A μm","  ","B\r\nC"]},
                         {"section_name":None,"paragraphs":["<|endoftext|>"]}],
            "figures_and_tables":[{"caption":"Table 1."}]}


class CommonTests(unittest.TestCase):
    def test_approved_fixture(self):
        d=Document.from_record(fixture())
        for k in VIEWS:
            self.assertEqual(d.render(k).text,audit.EXPECTED[k])

    def test_nested_repeated_heading_and_parent(self):
        f=fixture()
        f["full_text"]*=2
        d=Document.from_record(f)
        h=[b for b in d.blocks if b.kind=="heading" and b.path]
        self.assertEqual(h[0].path,("Part","Detail"))
        self.assertEqual(h[0].parent_path,("Part",))
        self.assertNotEqual(h[0].uid,h[1].uid)
        self.assertIn("### [S3] Part ::: Detail",d.render("markdown").text)
        self.assertEqual(d.blocks[3].parent_path,h[0].path)

    def test_blanks_caption_and_null_heading(self):
        f=fixture()
        f["figures_and_tables"].insert(0,{"caption":" "})
        d=Document.from_record(f)
        self.assertFalse(d.blocks[-1].visual_available)
        self.assertIn("[C2] Table 1.",d.render("plain").text)
        self.assertNotIn("[C1]",d.render("plain").text)
        self.assertIn("[S2]\n\n<|endoftext|>",d.render("markdown").text)
        self.assertNotIn("Table 1.",d.render("canonical").text)
        self.assertIn(None,[b.original for b in d.blocks])
        self.assertIn("  ",[b.original for b in d.blocks])

    def test_unicode_offsets_and_raw_roundtrip(self):
        f=fixture()
        f["full_text"][0]["paragraphs"].append("😀 No 0.5 µg e\u0301 # \rend")
        d=Document.from_record(f)
        for b in d.blocks:
            self.assertEqual(b.original,at(f,b.pointer))
        for v in VIEWS:
            view=d.render(v)
            self.assertNotIn("\r",view.text)
            self.assertFalse(view.text.endswith("\n"))
            for span in view.spans:
                self.assertEqual(view.text[span.content_start:span.end],span.block.text)
                self.assertEqual(view.sources(span.start,span.content_start),())
                if span.end>span.content_start:
                    self.assertEqual(view.sources(span.content_start,span.end),(span.block,))
            with self.assertRaises(ValueError):
                view.sources(-1,3)

    def test_dirty_or_malformed_records(self):
        for key in ("qas","answers","annotation_id","evidence","score","answer_type"):
            with self.assertRaises(ValueError):
                Document.from_record({**fixture(),key:[]})
        for key in ("full_text","figures_and_tables"):
            f=fixture()
            f[key][0]["evidence"]=[]
            with self.assertRaises(ValueError):
                Document.from_record(f)
        with self.assertRaises(ValueError):
            Question.from_record(dict(paper_id="p",question_id="q",question="Why?",answers=[]))
        with self.assertRaises(ValueError):
            parse_record('{"x":{"k":1,"k":2}}')
        with self.assertRaises(ValueError):
            Document.from_record(fixture()).render("html")

    def test_join_and_path_safety(self):
        q=dict(paper_id="demo",question_id="q",question="What?")
        self.assertEqual(clean_pair(q,fixture())[1].paper_id,"demo")
        for bad in ("other","../demo","a\nb",".."):
            with self.assertRaises(ValueError):
                clean_pair({**q,"paper_id":bad},fixture())
        for bad in ("pilot","annotations","../questions.jsonl","dev","evaluation"):
            with self.assertRaises(ValueError):
                calibration_inputs(bad)

    def test_normalize(self):
        self.assertEqual(normalize("  Ａ\tStraße\nÉ  "),normalize("a strasse E\u0301"))
        self.assertNotEqual(normalize("Why?"),normalize("Why"))


class IntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        check_frozen()
        cls.raw=read(TRAIN)
        cls.cfg=read(CONFIG)
        cls.summary=read(SUMMARY)

    def test_selection_integrity_and_role_status(self):
        self.assertFalse(any(self.cfg["authorization"].values()))
        self.assertEqual(self.cfg["roles"]["pilot"],"HELD_OUT_PENDING_APPROVAL")
        self.assertTrue({"faithfulness","correctness"}<=self.cfg["human_audit"].keys())
        self.assertEqual(self.cfg["human_audit"]["paired_questions"],40)
        for field in ("sha256","code_sha256"):
            for path,expected in self.summary[field].items():
                self.assertEqual(hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),expected)
        check_frozen()

    def test_all_frozen_input_serializations(self):
        # Administrative conformance against fixed hashes only, no evaluation labels.
        with (ROOT/"runs/qasper-token-audit/qasper_paper_lengths.csv").open(encoding="utf8") as stream:
            idx={r["paper_id"]:r for r in csv.DictReader(stream)}
        docs=rows("data/eval/inputs/papers.jsonl")
        self.assertEqual(len(docs),159)
        for p in docs:
            d=Document.from_record(p)
            for name in VIEWS:
                self.assertEqual(hashlib.sha256(d.render(name).text.encode()).hexdigest(),
                                 idx[d.paper_id][name+"_sha256"])

    def test_disjoint_ids_and_wording(self):
        sets=[]
        for filename,n in [(QFILE,200),("data/dev/calibration/inputs/questions.jsonl",10),
                           ("data/dev/pilot/inputs/questions.jsonl",10)]:
            qs=rows(filename)
            self.assertEqual(len(qs),n)
            s=({q["question_id"] for q in qs},{q["paper_id"] for q in qs},{word(q["question"]) for q in qs})
            self.assertEqual(tuple(map(len,s)),(200,159,193) if n==200 else (10,10,10))
            for prev in sets:
                self.assertTrue(all(a.isdisjoint(b) for a,b in zip(prev,s)))
            sets.append(s)
        exclusion=[word(q["question"]) for p in self.raw.values() for q in p["qas"]
                   if word(q["question"]) in sets[0][2]]
        self.assertEqual((len(exclusion),len(set(exclusion))),(85,23))

    def test_train_records_references_and_lengths(self):
        tok=audit.tokenizer()
        for role in ("calibration","pilot"):
            base="data/dev/"+role+"/"
            manifest=read(base+"annotations/manifest.json")
            self.assertEqual(manifest["split"],"train")
            self.assertEqual(manifest["role"],role)
            self.assertEqual(len(manifest["questions"]),10)
            types,bands=Counter(),Counter()
            group=zip(manifest["questions"],rows(base+"inputs/questions.jsonl"),
                      rows(base+"inputs/papers.jsonl"),rows(base+"annotations/references.jsonl"),strict=True)
            for m,q,p,g in group:
                pid,qid=m["paper_id"],m["question_id"]
                orig=self.raw[pid]
                rawq=next(r for r in orig["qas"] if r["question_id"]==qid)
                self.assertEqual(q,dict(paper_id=pid,question_id=qid,question=rawq["question"]))
                self.assertEqual((g["paper_id"],g["question_id"]),(pid,qid))
                self.assertEqual(g["original_answers"],rawq["answers"])
                self.assertEqual(p,dict(paper_id=pid,title=orig["title"],abstract=orig["abstract"],
                    full_text=orig["full_text"],figures_and_tables=[{"caption":z["caption"]} for z in orig["figures_and_tables"]]))
                source=clean_pair(q,p)[1]
                old=audit.render(pid,orig)[0]
                for v in VIEWS:
                    self.assertEqual(old[v],source.render(v).text)
                    self.assertEqual(len(tok.encode_ordinary(old[v])),m["tokens"][v])
                    self.assertGreater(m["tokens"][v],4000)
                bands[sum(m["tokens"]["canonical"]>k for k in (6000,8000,16000))]+=1
                kinds=set()
                yesno=set()
                acceptable={}
                abstains=[]
                for ann in g["original_answers"]:
                    a=ann["answer"]
                    if a["unanswerable"]:
                        kinds.add("unanswerable")
                        abstains.append(ann["annotation_id"])
                        continue
                    if a["yes_no"] is not None:
                        kinds.add("yes_no")
                        yesno.add(a["yes_no"])
                    else:
                        kinds.add("extractive" if a["extractive_spans"] else "free_form")
                    evidence=list(dict.fromkeys(" ".join(e.split()) for e in a["evidence"] if e.strip()))
                    if not evidence or any(e.startswith("FLOAT SELECTED:") for e in evidence):
                        continue
                    if not all(any(" ".join(s.split()).casefold() in e.casefold() for e in evidence)
                               for s in a["extractive_spans"]):
                        continue
                    locs=[[b.pointer for b in source.blocks if b.kind!="caption" and
                           " ".join(b.text.split())==e] for e in evidence]
                    if all(locs) and any(x=="/abstract" or "/paragraphs/" in x for opts in locs for x in opts):
                        acceptable[ann["annotation_id"]]=locs
                self.assertLessEqual(len(yesno),1)
                self.assertTrue(not abstains or kinds=={"unanswerable"})
                self.assertEqual(g["abstention_annotation_ids"],abstains)
                self.assertEqual(g["coverage_applicable"],bool(acceptable))
                self.assertNotEqual(bool(abstains),bool(acceptable))
                self.assertEqual({r["annotation_id"]:r["source_position_options"] for r in g["supported_references"]},acceptable)
                t="mixed" if len(kinds)>1 else next(iter(kinds))
                self.assertEqual(t,m["answer_type"])
                types[t]+=1
            self.assertEqual(types,dict(extractive=4,free_form=2,yes_no=2,unanswerable=1,mixed=1))
            self.assertEqual(bands,{0:5,1:3,2:1,3:1})


def probe(role):
    # Runs in a separate interpreter without inherited sensitive handles.
    from development_access import sensitive_files
    batch=calibration_inputs(role)
    if role=="generation":
        if not all(type(x) is str for x in batch):
            raise ValueError("Generator projection contains extra fields")
    elif not all(q.paper_id==doc.paper_id for q,doc in batch):
        raise ValueError("Mismatched paper")
    blocked=0
    for f in sensitive_files():
        try:
            with f.open("rb"):
                raise RuntimeError("Unexpected readable protected file "+f.name)
        except PermissionError as err:
            if err.errno!=13:
                raise
            blocked+=1
    print(json.dumps({"role":role,"blocked":blocked,"usable":len(batch)}))


class IsolationTests(unittest.TestCase):
    def test_existing_reader_stops_startup(self):
        with (ROOT/"data/dev/calibration/annotations/manifest.json").open("rb"):
            with self.assertRaises(PermissionError) as error:
                with deny_sensitive_reads():
                    self.fail("Consumer started despite an existing reader")
            self.assertEqual(error.exception.winerror,32)
        check_frozen()

    def test_negative_access_in_separate_processes(self):
        with deny_sensitive_reads() as files:
            for role in ("retrieval","generation"):
                run=subprocess.run([sys.executable,"-I","-B",str(Path(__file__).resolve()),"--probe",role],
                         cwd=ROOT,close_fds=True,capture_output=True,text=True,timeout=40)
                self.assertEqual(run.returncode,0,run.stderr)
                result=json.loads(run.stdout)
                self.assertEqual(result,{"role":role,"blocked":len(files),"usable":10})
                print(role,"blocked",len(files),"of",len(files),"file opens, 10 clean inputs available")
        check_frozen()

    def test_guard_releases_on_failure(self):
        with self.assertRaisesRegex(RuntimeError,"interrupted"):
            with deny_sensitive_reads():
                raise RuntimeError("interrupted")
        check_frozen()


if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--probe":
        probe(sys.argv[2])
    else:
        unittest.main(verbosity=2)
