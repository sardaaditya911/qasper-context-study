"""Offline evaluation of the two frozen calibration runs. Never invoke retrieval."""
import csv
import hashlib
import io
import json
from pathlib import Path
import statistics
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common_document import require
from development_access import calibration_inputs
from evaluation import gold_sets, observed, recall, judge_gold

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"runs/step17"
CAPS = (1000,2000,4000)
PINS = {
    "qasper-selection":"7bab3fd479c5b0857a9b92f6f3b4115342468f50c39f06e715e64b6d1f0b8112",
    "qasper-development":"c769090b304c09579c2bd99425bfd257a2ed705c7595942f77c344d025667cda",
    "system-a":"e410d2ee12f8a01af8f57ab07fb7d15e5bcef18eca703a97b0164f012c90ddbd",
    "system-b":"63b5bc2e685f4e450ffcfa012f36424feba3ed74d877972d41412bfe92a8f111"}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def integrity():
    counts = {}
    for group,h in PINS.items():
        file = ROOT/"runs"/group/"SHA256SUMS.txt"
        require(sha(file)==h, "Manifest changed")
        checked = 0
        for line in file.read_text().splitlines():
            pin,name = line.split("  ")
            if "pilot" in name or name.startswith("data/eval/"):
                continue  # no held-out inputs or annotation bytes
            require(sha(ROOT/name)==pin, "Changed file "+name)
            checked += 1
        counts[group]=checked
    for label,pin in [("A","0df15f97fe9217b6a0147d17ef9ffd858be685e7dc21859678292d78f35e9a56"),
                      ("B","47994f93e7a81fb39338aacd270fd6576af46dba870a07e3ed899bf0f31f5c61")]:
        require(sha(ROOT/f"outputs/System_{label}_Code_and_Results.zip")==pin,"Archive changed")
    return counts


def save(name,data):
    OUT.mkdir(parents=True,exist_ok=True)
    path=OUT/name
    if not path.exists():
        with path.open("xb") as f:
            f.write(data)
    require(path.read_bytes()==data, "Output differs "+name)


def evaluate():
    pairs = calibration_inputs("retrieval")
    path=ROOT/"data/dev/calibration/annotations/references.jsonl"
    require(sha(path)=="48f5cbcc744a9e94a14863e3699cbd9eeefa4f7e1ef2dccad514045ba0a87ee5","Protected inputs")
    records=[json.loads(s) for s in path.read_bytes().splitlines()]
    require(len(records)==len(pairs)==10,"Count")
    expected={(q.paper_id,q.question_id,b) for q,_ in pairs for b in CAPS}
    rows=[]
    for system in ("A","B"):
        cases=json.loads((ROOT/f"runs/system-{system.lower()}/retrieval.json").read_bytes())["cases"]
        by_id={(c["paper_id"],c["question_id"],c["cap"]):c for c in cases}
        require(len(cases)==30 and set(by_id)==expected,"Unmatched conditions")
        for (q,doc),r in zip(pairs,records,strict=True):
            require((r["paper_id"],r["question_id"])==(q.paper_id,q.question_id),"Mismatched question")
            blocks={b.pointer:b.text for b in doc.blocks}
            groups=gold_sets(r,blocks)
            neutral=judge_gold(r,blocks)
            require(len(neutral)==max(1,len(groups)) and all(set(x)=={"answer","passages"} for x in neutral),
                    "Blind projection")
            for cap in CAPS:
                case=by_id[q.paper_id,q.question_id,cap]
                spans=observed(case,blocks)
                result=recall(groups,spans,blocks)
                # Independent exact character-set check, including split and overlapping chunks.
                for (_,paths),alt in zip(groups,result["alternatives"],strict=True):
                    sizes=[len({i for a,b in spans.get(p,[]) for i in range(a,b)}) for p in paths]
                    require(sum(s==len(blocks[p]) for s,p in zip(sizes,paths))==alt["full"]
                            and sum(0<s<len(blocks[p]) for s,p in zip(sizes,paths))==alt["partial"]
                            and statistics.mean(s/len(blocks[p]) for s,p in zip(sizes,paths))==
                            alt["mean_fraction"],"Interval union check")
                rows.append(dict(system=system,paper_id=q.paper_id,question_id=q.question_id,cap=cap,
                                 used=case["used"],**result))
    summary=[]
    for system in "AB":
        for cap in CAPS:
            g=[r for r in rows if r["system"]==system and r["cap"]==cap and r["recall"] is not None]
            require(len(g)==9,"Scorable denominator")
            summary.append(dict(system=system,cap=cap,n=len(g),na=10-len(g),
                macro=statistics.mean(r["recall"] for r in g),
                full_sets=sum(r["recall"]==1 for r in g),
                part_sets=sum(0<r["recall"]<1 for r in g),
                any_partial_span=sum(any(z["partial"] for z in r["alternatives"]) for r in g),
                fractional=statistics.mean(r["fractional_diagnostic"] for r in g)))
    return rows,summary


if __name__=="__main__":
    check=integrity()
    rows,summary=evaluate()
    require((rows,summary)==evaluate(),"Replay")
    buf=io.StringIO(newline="")
    w=csv.DictWriter(buf,fieldnames=rows[0],lineterminator="\n")
    w.writeheader()
    for row in rows:
        w.writerow({k:("NA" if v is None else json.dumps(v) if isinstance(v,list) else v) for k,v in row.items()})
    save("calibration_coverage.csv",buf.getvalue().encode())
    save("coverage_summary.json",(json.dumps(summary,indent=2)+"\n").encode())
    require(check==integrity(),"Post-run integrity")
    print("PASS 60 cases, independent span union, exact replay, pre/post checks",check)
    for s in summary:print(s)
