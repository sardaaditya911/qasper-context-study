"""Independent read-only replay. Does not import the sampler or eligibility script.
Python 3.12.4 with the offline project tiktoken. Emits aggregate JSON on stdout.
"""
from collections import Counter, defaultdict
from hashlib import sha256, sha1
from pathlib import Path
from unittest.mock import patch
import csv
import io
import itertools
import json
import os
import platform
import re
import tarfile
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
D = "data/raw/qasper-train-dev-v0.3/"
A = "runs/qasper-token-audit/"
E = "runs/qasper-eligibility/"
T = ("extractive","free_form","yes_no","unanswerable","mixed")
B = ("(4000,6000]","(6000,8000]","(8000,16000]","(16000,infinity)")
EXPECTED = [[73,13,9,8,26],[28,7,3,2,13],[5,1,1,2,4],[3,1,1,0,0]]
PINS = {
    D[:-1]+".tgz":"a28fdf966db827bcee3d873107d6b6669864fb7ca8fbf73a192f5e39191bdb5a",
    D+"qasper-train-v0.3.json":"9458bfe76074a8fa8d1685af02bcc73537aa6d338ad20591dfaff1946bc88bf4",
    D+"qasper-dev-v0.3.json":"2ae7ee62a65b1c4225791c70de80c2aad4e8998cf1fd4f09a53103db4f21af93",
    A+"qasper_paper_lengths.csv":"c7a719fae9c58aa9973bf2653efe25db70c5bf49ca57687502b3e3bf46645638",
    A+"audit_manifest.json":"366cf01a2dec3d66d32ec9613abe3f8a92348bb5ceb12ecd5b5f8b95973c7a6a",
    E+"eligibility_summary.json":"ea00695e605a9c6883344e3f3926e9dca6e7bc36a5549a0ee5b8f3d56ab27633",
    E+"QASPER_Eligibility_and_Sampling.md":"a5b3b30424cf8026ab51164954327ae3ea4b46b4fb7fe1fce8c5b0856f35fa3d",
    "src/analyse_qasper_eligibility.py":"3bd5c746cd1023b048f6d3bfae19d91d9008936f0be28afc4b6a8d04cfca930c",
    "src/select_qasper_questions.py":"fde5524e58f59179f403a60c3d49f0f7400b5191f72b1e059ba386bb3e84baa2",
    "config/study.template.json":"3d2f179b246fca3e5f00bad9b1f5682408104896098d9942674b6d8829a1d8e1",
    "work/tokenizer-setup/o200k_base.tiktoken":"446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"}
CONTROL = "config/study.working.json"


def require(test, message):
    if not test:
        raise RuntimeError(message)


def sha(path):
    return sha256((ROOT/path).read_bytes()).hexdigest()


def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip())


def signature(s):
    return sha256(norm(unicodedata.normalize("NFKC", s).casefold()).encode()).digest()


def split_indices(raw, counts):
    qids, aids, body, whole = set(), set(), set(), set()
    for pid, d in raw.items():
        require(pid.strip(), "Blank paper ID")
        ps = []
        text = [d["title"],d["abstract"]]
        for sec in d["full_text"]:
            ps.extend(sec["paragraphs"])
            text.extend([sec["section_name"] or "", *sec["paragraphs"]])
        if norm(" ".join(ps)):
            body.add(signature(" ".join(ps)))
        whole.add(signature(" ".join(text)))
        for q in d["qas"]:
            qid = q["question_id"]
            require(qid.strip() and qid not in qids, "Question ID invalid")
            qids.add(qid)
            for a in q["answers"]:
                k = a["annotation_id"]
                require(k.strip() and k not in aids, "Annotation ID invalid")
                aids.add(k)
    require((len(raw),len(qids),len(aids)) == counts, "Split counts")
    return dict(paper_id=set(raw), question_id=qids, annotation_id=aids,
                normalized_body=body, normalized_full_text=whole)


def offline_tokenizer():
    import tiktoken
    from tiktoken import model
    require(platform.python_version()=="3.12.4" and tiktoken.__version__=="0.14.0", "Runtime")
    require(sha256(Path(model.__file__).read_bytes()).hexdigest() ==
            "855caa8d58ba8e694d20a1bf1e9aba8e9ed4f11bbefec68dfb93e7ef677b15f9", "Registry")
    uri = b"https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
    with tempfile.TemporaryDirectory(dir=ROOT/"work/tokenizer-setup") as folder:
        (Path(folder)/sha1(uri).hexdigest()).write_bytes((ROOT/"work/tokenizer-setup/o200k_base.tiktoken").read_bytes())
        with patch.dict(os.environ, TIKTOKEN_CACHE_DIR=folder), patch("tiktoken.load.read_file",side_effect=RuntimeError("Offline")):
            tok = tiktoken.encoding_for_model("gpt-5.6-terra")
    require(tok.name=="o200k_base", "Tokenizer")
    return tok


def blocks(p):
    yield "/title",p["title"]
    yield "/abstract",p["abstract"]
    for i,s in enumerate(p["full_text"]):
        yield f"/full_text/{i}/section_name",s["section_name"] or ""
        for j,z in enumerate(s["paragraphs"]):
            yield f"/full_text/{i}/paragraphs/{j}",z


def recount(pid, p, row, enc):
    source = list(blocks(p))
    canonical = [v for _,v in source if v.strip()]
    plain, md = [], []
    for path, val in source:
        if path=="/title":
            block, prefix = "[D:"+pid+"] "+val,"# "
        elif path=="/abstract":
            block, prefix = "[A] "+val,""
        elif path.endswith("section_name"):
            block = "[S%d]" % (int(path.split("/")[2])+1)
            prefix = ""
            if val.strip():
                block += " "+val
                prefix = "#"*(len(val.split(":::"))+1)+" "
        elif val.strip():
            block, prefix = val,""
        else:
            continue
        plain.append(block)
        md.append(prefix+block)
    captions = ["[C%d] %s"%(k,f["caption"]) for k,f in enumerate(p["figures_and_tables"],1)
                if f["caption"].strip()]
    lengths = {}
    for name, items in zip(("canonical","plain","markdown"), (canonical,plain+captions,md+captions)):
        s = "\n\n".join(items).replace("\r\n","\n").replace("\r","\n")
        require(sha256(s.encode()).hexdigest()==row[name+"_sha256"], "Rendering differs")
        lengths[name] = len(enc.encode_ordinary(s))
        require(lengths[name]==int(row[name]), "Length differs")
    return lengths


def classify(q, pos, caps):
    choices, votes, valid, abstain, flags = set(),set(),[],[],[]
    for a in q["answers"]:
        x, aid = a["answer"],a["annotation_id"]
        forms = (bool(x["extractive_spans"]), bool(norm(x["free_form_answer"])),
                 type(x["yes_no"]) is bool, x["unanswerable"])
        require(sum(forms)==1 and all(norm(z) for z in x["extractive_spans"]), "Answer form")
        kind = T[forms.index(True)]
        choices.add(kind)
        if kind=="yes_no":
            votes.add(x["yes_no"])
        if kind=="unanswerable":
            abstain.append(aid)
            continue
        ev = list(dict.fromkeys(norm(e) for e in x["evidence"] if norm(e)))
        visual = [e for e in ev if e.startswith("FLOAT SELECTED:")]
        require(all(e.split(":",1)[1].strip() in caps for e in visual), "Caption")
        if visual:
            flags.append("visual")
        elif not ev:
            flags.append("missing")
        elif any(not any(norm(z).casefold() in e.casefold() for e in ev) for z in x["extractive_spans"]):
            flags.append("span")
        else:
            opts = [pos[e] for e in ev]
            require(all(opts), "Gold evidence missing from paper")
            if any(path=="/abstract" or "/paragraphs/" in path for paths in opts for path in paths):
                valid.append(dict(annotation_id=aid,source_position_options=opts))
    if (abstain and len(choices)>1) or len(votes)>1 or not (abstain or valid):
        return None
    return (next(iter(choices)) if len(choices)==1 else "mixed",valid,abstain,flags)


def priority(item):
    pid,qid,_ = item
    # Independently encode the approved JSON tuple. Verified IDs need no escaping.
    require(re.fullmatch(r"[A-Za-z0-9.]+",pid) and re.fullmatch(r"[A-Za-z0-9]+",qid), "ID encoding")
    payload = ('["qasper-long-v1",20261206,"'+pid+'","'+qid+'"]').encode("utf-8")
    return sha256(payload).hexdigest(),pid,qid


def replay(group, quota):
    """Residual transportation cut inequalities, no max-flow code from the sampler.
    For every type subset, demand must cover forced contributions and fit capacity.
    """
    rest = defaultdict(lambda:[0]*5)
    for pid,_,t in group:
        rest[pid][T.index(t)] += 1
    taken = Counter()
    due = list(quota)
    out = []
    partitions = [(tuple(k for k,b in enumerate(m) if b),tuple(k for k,b in enumerate(m) if not b))
                  for m in itertools.product([False,True],repeat=5)]
    def possible():
        for inside,outside in partitions:
            owed = sum(due[k] for k in inside)
            lo = hi = 0
            for pid,n in rest.items():
                lo += taken[pid]==0 and all(n[k]==0 for k in outside)
                hi += min(2-taken[pid],sum(n[k] for k in inside))
            if not lo <= owed <= hi:
                return False
        return True
    for row in sorted(group,key=priority):
        pid,_,t = row
        j=T.index(t)
        rest[pid][j]-=1
        if taken[pid]<2 and due[j]:
            due[j]-=1
            taken[pid]+=1
            if possible():
                out.append(row)
            else:
                taken[pid]-=1
                due[j]+=1
    require(sum(due)==0 and all(1<=taken[p]<=2 for p in rest), "Replay quotas")
    return out


def main():
    for f,digest in PINS.items():
        require(sha(f)==digest,f)
    with tarfile.open(ROOT/(D[:-1]+".tgz"),"r:gz") as archive:
        for split in ("train","dev"):
            name=f"qasper-{split}-v0.3.json"
            require(archive.extractfile(name).read()==(ROOT/D/name).read_bytes(), "Archive member")
    raw=json.loads((ROOT/D/"qasper-dev-v0.3.json").read_bytes())
    train=json.loads((ROOT/D/"qasper-train-v0.3.json").read_bytes())
    di=split_indices(raw,(281,1005,1764))
    ti=split_indices(train,(888,2593,2675))
    overlap={k:len(di[k]&ti[k]) for k in di}
    require(not any(overlap.values()), "Split overlap")
    del train
    idx = {r["paper_id"]:r for r in csv.DictReader(io.StringIO((ROOT/A/"qasper_paper_lengths.csv").read_text()))}
    require(set(idx)==set(raw), "Audit IDs")
    enc=offline_tokenizer()
    groups=[[] for _ in B]
    lengths, meta, question_pairs = {}, {}, set()
    for pid,p in raw.items():
        require(len(p["qas"])==int(idx[pid]["question_count"]), "Paper weight")
        counts=recount(pid,p,idx[pid],enc)
        lengths[pid]=counts
        if any(n<=4000 for n in counts.values()):
            continue
        band=next(i for i,u in enumerate((6000,8000,16000,float("inf"))) if counts["canonical"]<=u)
        pos=defaultdict(list)
        for path,v in blocks(p):
            if norm(v):
                pos[norm(v)].append(path)
        require(any("/paragraphs/" in z for paths in pos.values() for z in paths), "No body")
        caps={norm(f["caption"]) for f in p["figures_and_tables"]}
        for q in p["qas"]:
            qid=q["question_id"]
            key=pid,norm(q["question"]).casefold()
            require(key not in question_pairs and any(c.isalnum() for c in key[1]), "Question text")
            question_pairs.add(key)
            result=classify(q,pos,caps)
            if result:
                t,valid,abstain,flags=result
                groups[band].append((pid,qid,t))
                meta[qid]=(q,B[band],valid,abstain,flags)
    require(len(question_pairs)==595 and len(meta)==495 and len({p for g in groups for p,_,t in g})==159,"Pool")
    pool=sorted(itertools.chain.from_iterable(groups))
    eligible=json.loads((ROOT/E/"eligibility_summary.json").read_bytes())
    for i,g in enumerate(groups):
        cell=eligible["canonical_band_margins"][B[i]]
        require(Counter(t for _,_,t in g)==cell["eligible_types"] and
                [cell["proposed_types"][t] for t in T]==EXPECTED[i], "Quota input")
    pool_digest=sha256("".join(json.dumps(list(r),separators=(",",":"))+"\n" for r in pool).encode()).hexdigest()
    # Complete the separate draw before opening the selected manifest or gold files.
    chosen=sorted(itertools.chain.from_iterable(replay(g,v) for g,v in zip(groups,EXPECTED)))
    freq=Counter(p for p,q,t in chosen)
    require(set(freq)=={p for p,q,t in pool} and Counter(freq.values())=={1:118,2:41}, "Coverage")
    require(len(chosen)==len({q for _,q,t in chosen})==200, "Unique sample")
    cfg=json.loads((ROOT/CONTROL).read_bytes())
    sel=cfg["selection"]
    require(sel["seed"]==20261206 and sel["pool_sha256"]==pool_digest and sel["joint_quota"]==EXPECTED
            and sel["type_order"]==list(T) and sel["canonical_band_order"]==list(B),"Working quotas")
    study=cfg["design"]
    require(study["evidence_caps_tokens"]==[1000,2000,4000] and study["questions_per_system_per_tier"]==200
            and not study["additional_subset"] and study["planned"]["generations"]==
            study["planned"]["judge_assessments"]==1200 and cfg["evaluation"]["human_audit"]["paired_questions"]==40
            and cfg["execution_authorized"] is False and set(cfg["pending"].values())=={"PENDING"}, "Design")
    require(cfg["template"]["sha256"]==PINS["config/study.template.json"] and
            all(cfg["dataset"][s+"_sha256"]==PINS[D+f"qasper-{s}-v0.3.json"] for s in ("train","dev")), "Source pins")
    outputs={}
    for name,desc in (("questions",cfg["inputs"]["questions"]),("papers",cfg["inputs"]["papers"]),
                      ("manifest",cfg["protected_evaluation_only"]["manifest"]),
                      ("references",cfg["protected_evaluation_only"]["references"])):
        path=desc["path"]
        scope="inputs" if name in ("questions","papers") else "annotations"
        require((ROOT/path).resolve().parent==(ROOT/"data/eval"/scope).resolve() and
                sha(path)==desc["sha256"], "Scope or output checksum")
        outputs[name]=path
    manifest=dict(protocol="qasper-long-v1",dataset="QASPER v0.3",split="dev",seed=20261206,
                  eligible_pool_sha256=pool_digest,questions=[
                      dict(paper_id=p,question_id=q,answer_type=t,length_band=meta[q][1],tokens=lengths[p])
                      for p,q,t in chosen])
    buf=(json.dumps(manifest,indent=2,sort_keys=True,ensure_ascii=False)+"\n").encode()
    require(buf==(ROOT/outputs["manifest"]).read_bytes(), "Independent manifest mismatch")
    def rows(name):
        return list(map(json.loads,(ROOT/outputs[name]).read_bytes().splitlines()))
    for item,pid in zip(rows("papers"),sorted(freq),strict=True):
        orig=raw[pid]
        require(item==dict(paper_id=pid, title=orig["title"],abstract=orig["abstract"],
                           full_text=orig["full_text"],figures_and_tables=[
                               {"caption":x["caption"]} for x in orig["figures_and_tables"]]), "Paper isolation")
        require(all(set(s)=={"paragraphs","section_name"} for s in item["full_text"]), "Unexpected field")
    stats=Counter()
    refs=Counter()
    qflags=Counter()
    joint=[[0]*5 for _ in B]
    for (p,q,t),visible,protected in zip(chosen,rows("questions"),rows("references"),strict=True):
        orig,band,valid,absent,flags=meta[q]
        joint[B.index(band)][T.index(t)]+=1
        require(visible==dict(paper_id=p,question_id=q,question=orig["question"]), "Question isolation")
        expected=dict(paper_id=p,question_id=q,original_answers=orig["answers"],supported_references=valid,
                      abstention_annotation_ids=absent,coverage_applicable=bool(valid))
        require(json.dumps(protected,sort_keys=True)==json.dumps(expected,sort_keys=True), "Protected reference integrity")
        refs.update(flags)
        qflags.update(set(flags))
        stats["questions_with_flagged_alternatives"]+=bool(flags)
        stats["all_original_annotations"]+=len(orig["answers"])
        stats["supported_annotations"]+=len(valid)
        stats["abstention_annotations"]+=len(absent)
        stats["coverage_denominator"]+=bool(valid)
        stats["coverage_not_applicable"]+=bool(absent)
        for a in valid:
            for options in a["source_position_options"]:
                stats["distinct_blocks_within_reference"]+=1
                stats["ambiguous_blocks"]+=len(options)!=1
    require(joint==EXPECTED and stats["coverage_denominator"]==188 and stats["coverage_not_applicable"]==12,
            "Joint matrix or denominator mismatch")
    require(stats["all_original_annotations"]==stats["supported_annotations"]+stats["abstention_annotations"]+
            sum(refs.values()), "Annotation totals")
    for path,h in PINS.items():
        require(sha(path)==h, "Source changed during verification")
    targets=[*outputs.values(),CONTROL,"tests/verify_qasper_selection.py"]
    hashes={k:sha(k) for k in targets}
    result={"status":"PASS","protocol":"qasper-long-v1","seed":20261206,
            "independent_replay":"Raw split, independent token recount, eligibility and residual cut inequalities",
            "manifest_replay_sha256":sha256(buf).hexdigest(),"pool_sha256":pool_digest,
            "verified_paper_serializations":len(raw)*3,"split_overlap":overlap,
            "eligible_questions":len(pool),"selected_questions":len(chosen),"selected_papers":len(freq),
            "questions_per_paper":Counter(freq.values()),"bands":B,"types":T,"joint_counts":joint,
            "reference_checks":stats,"nonqualifying_alternative_annotations":refs,
            "questions_by_alternative_flag":qflags,"input_sha256":PINS,"output_and_verifier_sha256":hashes,
            "runtime":{"python":platform.python_version(),"tiktoken":"0.14.0"},
            "executed":"Question selection and verification only. No answers, judgments or audit subset."}
    rendered=json.dumps(result,indent=2,sort_keys=True)+"\n"
    lock=ROOT/"runs/qasper-selection/selection_validation.json"
    if lock.exists():
        require(lock.read_bytes()==rendered.encode(), "Frozen validation receipt mismatch")
    print(rendered,end="")


if __name__=="__main__":
    main()
