"""Offline administration only. Default is byte-for-byte replay. --create adds missing files.
The only evaluation text used is the frozen question list for the I12 exclusion.
"""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from common_document import Document, Question, VIEWS, SCHEMA, require, parse_record

TRAIN="data/raw/qasper-train-dev-v0.3/qasper-train-v0.3.json"
QFILE="data/eval/inputs/questions.jsonl"
LOCK="runs/qasper-selection/SHA256SUMS.txt"
PINS={TRAIN:"9458bfe76074a8fa8d1685af02bcc73537aa6d338ad20591dfaff1946bc88bf4",
      LOCK:"7bab3fd479c5b0857a9b92f6f3b4115342468f50c39f06e715e64b6d1f0b8112",
      "src/audit_qasper_lengths.py":"37a26c595e27c124d68ecbed3834c2c80f350c2c3af446517b7879073ff0b5df",
      "outputs/QASPER_200_Inputs.zip":"34a3c2df5a97ef788cb233b1a3731c2eeacbb8ef68e8b288277f600a9a43afa9",
      "outputs/QASPER_200_Protected.zip":"08a0d25b08a36afb05763ce412d731b60e9ca3e5287f50955a5cfa85eebaa9b1",
      "outputs/QASPER_200_Replay.zip":"db481b98c54374cf2a95a97bb94ee39a178da2d650c35c93d8721dec1db2fc0b"}
SEED=20261206
DOMAIN="qasper-train-dev-v1"
ROLES=("calibration","pilot")
BANDS=("(4000,6000]","(6000,8000]","(8000,16000]","(16000,infinity)")
TYPES=("extractive","free_form","yes_no","unanswerable","mixed")
SLOTS=[(0,t) for t in TYPES]+[(1,t) for t in TYPES[:3]]+[(2,TYPES[0]),(3,TYPES[0])]
SUMMARY="runs/qasper-development/development_summary.json"
CONFIG="config/development.v1.json"


def digest(b):
    return sha256(b).hexdigest()


def check_frozen():
    for p,h in PINS.items():
        require(digest((ROOT/p).read_bytes())==h, "Pinned bytes changed: "+p)
    rows=(ROOT/LOCK).read_text(encoding="utf8").splitlines()
    require(len(rows)==15,"Incomplete freeze")
    for line in rows:
        h,p=line.split("  ",1)
        require(digest((ROOT/p).read_bytes())==h, "Selection file differs: "+p)


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC",text).casefold().split())


def encoded(obj,pretty=False):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2 if pretty else None,
                       separators=None if pretty else (",",":"))+"\n").encode("utf8")


def priority(pid,qid):
    return (sha256(encoded([DOMAIN,SEED,pid,qid])[:-1]).digest(),pid,qid)


def clean_paper(pid,p):
    return dict(paper_id=pid,title=p["title"],abstract=p["abstract"],
                full_text=[dict(section_name=s["section_name"],paragraphs=s["paragraphs"])
                           for s in p["full_text"]],
                figures_and_tables=[{"caption":f["caption"]} for f in p["figures_and_tables"]])


def sources(doc,norm):
    pos=defaultdict(list)
    groups=defaultdict(set)
    for block in doc.blocks:
        s=norm(block.text)
        if s:
            pos[s].append(block.pointer)
            groups[block.kind].add(s)
    return pos,groups


def classify(q,doc,el):
    pos,kinds=sources(doc,el.norm)
    answers=[a["answer"] for a in q["answers"]]
    refs=[el.reference(a,kinds["abstract"]|kinds["paragraph"],kinds["heading"]|kinds["title"],
                       kinds["caption"]) for a in answers]
    reason=el.classify(refs,{a["yes_no"] for a in answers if a["yes_no"] is not None})
    formats={r["kind"] for r in refs}
    t=next(iter(formats)) if len(formats)==1 else "mixed"
    return reason,t,refs,pos


def sample():
    check_frozen()
    import analyse_qasper_eligibility as el
    import audit_qasper_lengths as audit
    enc=audit.tokenizer()
    raw=json.loads((ROOT/TRAIN).read_bytes())
    questions=[Question.from_record(parse_record(s)) for s in (ROOT/QFILE).read_bytes().splitlines()]
    ban={normalize(q.question) for q in questions}
    eval_ids={q.question_id for q in questions}
    eval_papers={q.paper_id for q in questions}
    require((len(raw),len(eval_ids),len(eval_papers),len(ban))==(888,200,159,193),"Split shape")
    counts=Counter()
    matches=set()
    groups=defaultdict(list)
    seen=set()
    require(not set(raw)&eval_papers,"Cross-split paper IDs")
    for pid,p in sorted(raw.items()):
        candidates=[]
        for q in p["qas"]:
            qid=q["question_id"]
            require(qid and qid not in seen|eval_ids,"Question ID conflict")
            seen.add(qid)
            text=normalize(q["question"])
            if text in ban:
                matches.add(text)
                counts["I12"]+=1
            elif not any(x.isalnum() for x in text) or not q["answers"]:
                counts["invalid"]+=1
            else:
                candidates.append(q)
        if not candidates:
            continue
        doc=Document.from_record(clean_paper(pid,p))
        if not any(b.kind=="paragraph" and b.text.strip() for b in doc.blocks):
            counts["no_body"]+=len(candidates)
            continue
        lengths={}
        for name in VIEWS:
            lengths[name]=len(enc.encode_ordinary(doc.render(name).text))
            if lengths[name]<=4000:
                break
        if min(lengths.values())<=4000:
            counts["length"]+=len(candidates)
            continue
        band=sum(lengths["canonical"]>v for v in (6000,8000,16000))
        for q in candidates:
            reason,t,refs,_=classify(q,doc,el)
            counts[reason]+=1
            if reason=="eligible":
                supported=all(r["usable"] or r["kind"]=="unanswerable" for r in refs)
                groups[band,t].append((not supported,priority(pid,q["question_id"]),pid,q,lengths))
    require(len(seen)==sum(counts.values())==2593 and len(matches)==23 and counts["I12"]==85,
            "Training split or wording mismatch")
    # Scarce cells first. Give each role one pick per cell, alternating first pick.
    # Fully supported alternatives first, then seeded priorities. Never relax constraints.
    used=set()
    wording=set()
    selected={role:[] for role in ROLES}
    cells=sorted(SLOTS,key=lambda s:(len(groups[s]),s[0],TYPES.index(s[1])))
    for j,(band,t) in enumerate(cells):
        for role in (ROLES if j%2==0 else ROLES[::-1]):
            for _,_,p,q,lengths in sorted(groups[band,t]):
                norm=normalize(q["question"])
                if p in used or norm in wording:
                    continue
                require(norm not in ban and min(lengths.values())>4000,"Scope")
                used.add(p)
                wording.add(norm)
                selected[role].append((p,q,band,t,lengths))
                break
            else:
                raise ValueError("No disjoint pick for "+str((band,t)))
    require(len(used)==len(wording)==20,"Coverage")
    files={}
    report={"release":"QASPER v0.3","source":"train","seed":SEED,"domain":DOMAIN,
            "exclusive_counts":dict(counts),"shared_training_strings_blocked":len(matches),
            "blocked_evaluation_strings":len(ban),"train_questions":len(seen),
            "frozen_file_digests_checked":15,"frozen_archive_digests_checked":3,
            "per_group":{},"overlap_with_frozen":{"question_ids":0,"paper_ids":0,"normalized_wording":0},
            "between_groups":{"question_ids":0,"paper_ids":0,"normalized_wording":0},
            "candidate_counts":{BANDS[i]:{t:len(groups[i,t]) for t in TYPES} for i in range(4)}}
    for role,records in selected.items():
        base="data/dev/"+role+"/"
        clean_q,clean_p,protected,manifest=[],[],[],[]
        nrefs=0
        for pid,q,i,t,lengths in sorted(records):
            paper=clean_paper(pid,raw[pid])
            doc=Document.from_record(paper)
            reason,category,refs,pos=classify(q,doc,el)
            require(reason=="eligible" and t==category,"Eligibility mismatch")
            legacy=audit.render(pid,raw[pid])[0]
            for view in VIEWS:
                require(doc.render(view).text==legacy[view],"Serialization change")
            question=dict(paper_id=pid,question_id=q["question_id"],question=q["question"])
            Question.from_record(question)
            clean_q.append(question)
            clean_p.append(paper)
            key=dict(paper_id=pid,question_id=q["question_id"])
            manifest.append(dict(**key,answer_type=t,length_band=BANDS[i],tokens=lengths))
            support,abstain=[],[]
            for ref,original in zip(refs,q["answers"],strict=True):
                aid=original["annotation_id"]
                if ref["usable"]:
                    unique=dict.fromkeys(el.norm(x) for x in original["answer"]["evidence"] if el.norm(x))
                    options=[pos[x] for x in unique]
                    require(options and all(options),"Unmatched source")
                    support.append(dict(annotation_id=aid,source_position_options=options))
                if ref["kind"]=="unanswerable":
                    abstain.append(aid)
            require(bool(support)!=bool(abstain),"Reference policy")
            nrefs+=len(refs)
            protected.append(dict(**key,original_answers=q["answers"],supported_references=support,
                                  abstention_annotation_ids=abstain,coverage_applicable=bool(support)))
        for path,rows in (("inputs/questions.jsonl",clean_q),("inputs/papers.jsonl",clean_p),
                          ("annotations/references.jsonl",protected)):
            files[base+path]=b"".join(map(encoded,rows))
        files[base+"annotations/manifest.json"]=encoded(dict(role=role,seed=SEED,domain=DOMAIN,
                    split="train",questions=manifest),True)
        require(Counter((i,t) for _,_,i,t,_ in records)==Counter(SLOTS),"Slot mismatch")
        report["per_group"][role]=dict(questions=len(records),papers=len(clean_p),
            answer_types=Counter(x["answer_type"] for x in manifest),
            canonical_bands=Counter(x["length_band"] for x in manifest),
            token_range={v:[min(x["tokens"][v] for x in manifest),max(x["tokens"][v] for x in manifest)]
                         for v in VIEWS},original_annotations=nrefs,
            supported_references=sum(len(x["supported_references"]) for x in protected),
            abstention_references=sum(len(x["abstention_annotation_ids"]) for x in protected),
            ambiguous_positions=sum(len(z)!=1 for x in protected for y in x["supported_references"]
                                    for z in y["source_position_options"]))
    cfg={"version":DOMAIN,"source":"train","source_sha256":PINS[TRAIN],
         "frozen_parent":"config/study.working.json","parent_sha256":digest((ROOT/"config/study.working.json").read_bytes()),
         "scope":"Development preparation and common document processing only",
         "authorization":{"retrieval":False,"generation":False,"pilot":False,"judge":False},
         "serialization":SCHEMA,"seed":SEED,"slots_per_role":[[BANDS[b],t] for b,t in SLOTS],
         "roles":{"calibration":"development and calibration","pilot":"HELD_OUT_PENDING_APPROVAL"},
         "wording_exclusion":"NFKC, Unicode casefold, split and rejoin whitespace with a single space",
         "input_digests":{path:digest(b) for path,b in files.items() if "/inputs/" in path},
         "human_audit":{"paired_questions":40,"outputs":80,"sampling":"PENDING","common_binding_tier":"PENDING",
              "correctness":"Judge-human agreement on the same reference-grounded 0-4 rubric. Report exact and adjacent agreement and disagreements. Seek two independent raters and quantify ordinal reliability where feasible.",
              "faithfulness":"0-2 claim support against the actual evidence supplied to each system, reviewed separately."},
         "pending":["supervisor confirmation","ethics","pilot execution and measured costs","human reviewers",
                    "runtime isolation integration","model, prompt and scoring settings"]}
    files[CONFIG]=encoded(cfg,True)
    report["sha256"]={p:digest(b) for p,b in files.items()}
    report["code_sha256"]={n:digest((ROOT/n).read_bytes()) for n in
                            ("src/prepare_development.py","src/common_document.py","src/audit_qasper_lengths.py",
                             "src/analyse_qasper_eligibility.py")}
    files[SUMMARY]=encoded(report,True)
    check_frozen()
    return files,report


def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--create",action="store_true")
    create=args.parse_args().create
    files,summary=sample()
    for path,b in files.items():
        f=ROOT/path
        require(f.read_bytes()==b if f.exists() else create,"Missing or changed file "+path)
    for path,b in files.items():
        f=ROOT/path
        if not f.exists():
            f.parent.mkdir(parents=True,exist_ok=True)
            with f.open("xb") as w:
                w.write(b)
        require(f.read_bytes()==b,"Readback failed")
    check_frozen()
    print(json.dumps(summary["exclusive_counts"]))
    print(json.dumps(summary["per_group"],indent=2))
    print("Preparation verified",digest(files[SUMMARY]))


if __name__=="__main__":
    main()
