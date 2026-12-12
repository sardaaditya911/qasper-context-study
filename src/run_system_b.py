"""Offline calibration worker and trusted Windows supervisor. Run from the project root."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
from time import perf_counter_ns
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"src"))
from common_document import require
from development_access import calibration_inputs, deny_sensitive_reads, sensitive_files

OUT = ROOT/"runs/system-b"
CONFIG = "b3bd17e519b051600125e2a590b062213b1f00b8a803b8355db94984047a39f0"
DIGESTS = {
    "qasper-selection":"7bab3fd479c5b0857a9b92f6f3b4115342468f50c39f06e715e64b6d1f0b8112",
    "qasper-development":"c769090b304c09579c2bd99425bfd257a2ed705c7595942f77c344d025667cda",
    "system-a":"e410d2ee12f8a01af8f57ab07fb7d15e5bcef18eca703a97b0164f012c90ddbd"
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def integrity():
    counts = {}
    for group,pin in DIGESTS.items():
        data = (ROOT/"runs"/group/"SHA256SUMS.txt").read_bytes()
        require(digest(data) == pin, "Manifest mismatch "+group)
        lines = data.decode().splitlines()
        for line in lines:
            h, path = line.split("  ")
            require(digest((ROOT/path).read_bytes()) == h, "Changed file "+path)
        counts[group] = len(lines)
    require(digest((ROOT/"outputs/System_A_Code_and_Results.zip").read_bytes()) ==
            "0df15f97fe9217b6a0147d17ef9ffd858be685e7dc21859678292d78f35e9a56", "A archive")
    require(digest((ROOT/"config/system_b.v1.json").read_bytes()) == CONFIG, "B configuration")
    return counts


def probe():
    paths = sensitive_files()
    require(len(paths) == 22, "Unexpected protected inventory")
    for path in paths:
        try:
            with path.open("rb"):
                raise RuntimeError("Protected file accessible")
        except PermissionError as err:
            require(err.errno == 13, "Unexpected failure")
    return len(paths)


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(path.read_bytes() == data, "Refusing to overwrite "+path.name)
    else:
        with path.open("xb") as f:
            f.write(data)
    require(path.read_bytes() == data, "Readback mismatch")


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)+"\n").encode()


def stable(obj):
    if isinstance(obj, dict):
        return {k:stable(v) for k,v in obj.items() if not k.endswith("_ms")}
    if isinstance(obj, list):
        return list(map(stable, obj))
    return obj


def worker():
    start_guard = probe()
    import system_b as b
    from audit_qasper_lengths import tokenizer
    require(Path(sys.prefix).resolve() == ROOT/".venv", "Use the project environment")
    enc = tokenizer()
    pairs = calibration_inputs("retrieval")
    require(tuple(q.question for q,d in pairs) == calibration_inputs("generation"), "Projection")
    papers, cases = [], []
    for q, doc in pairs:
        start = perf_counter_ns()
        view, units = b.prepare(doc)
        prep = (perf_counter_ns()-start)/1e6
        start = perf_counter_ns()
        state = b.query(q.question)
        query_ms = (perf_counter_ns()-start)/1e6
        start = perf_counter_ns()
        ranked = b.rank(doc.paper_id,units,state)
        sort_ms = (perf_counter_ns()-start)/1e6
        for cap in b.CFG["caps"]:
            start = perf_counter_ns()
            row = b.assemble(view,ranked,cap,enc)
            assembly = (perf_counter_ns()-start)/1e6
            row.update(question_id=q.question_id, assembly_ms=assembly,
                       retrieval_ms=sort_ms+assembly, inclusive_ms=query_ms+sort_ms+assembly)
            cases.append(row)
        data = view.text.encode()
        save(OUT/"documents"/(doc.paper_id+".md"),data)
        sources = [dict(pointer=s.block.pointer, kind=s.block.kind, path=list(s.block.path),
                        section=s.block.section, caption=s.block.caption, start=s.start,
                        content_start=s.content_start, end=s.end) for s in view.spans]
        papers.append(dict(paper_id=doc.paper_id, question_id=q.question_id,
                           markdown_sha256=digest(data), markdown_tokens=len(enc.encode_ordinary(view.text)),
                           blocks=sources, terms=sorted(state[0]), numeric_or_table_cue=state[1],
                           ranking=[info for _,info in ranked], preprocessing_ms=prep,
                           query_normalization_ms=query_ms, selection_ms=sort_ms))
    require(len(papers)==10 and len(cases)==30, "Incomplete run")
    require(not any(x in sys.modules for x in ("onnxruntime","torch","system_a","transformers")),
            "Unexpected model import")
    result = dict(config_sha256=CONFIG, guard=[start_guard,probe()], papers=papers, cases=cases)
    path = OUT/"retrieval.json"
    if path.exists():
        baseline = path.read_bytes()
        require(stable(json.loads(baseline)) == stable(result), "Non-timing replay mismatch")
        replay = dict(match=True, cases=len(cases), baseline_sha256=digest(baseline),
                      stable_sha256=digest(encoded(stable(result))), guard=result["guard"],
                      timings=[{k:v for k,v in r.items() if k.endswith("_ms") or
                                k in ("paper_id","question_id","cap")} for r in papers+cases])
        print("PASS fresh process replay", replay["stable_sha256"])
        if not (OUT/"replay.json").exists():
            save(OUT/"replay.json", encoded(replay))
        else:
            require(json.loads((OUT/"replay.json").read_bytes())["stable_sha256"] ==
                    replay["stable_sha256"], "Prior replay mismatch")
    else:
        save(path,encoded(result))
        save(OUT/"example.json",encoded(dict(question=pairs[0][0].question,
                                            paper=papers[0],cases=cases[:3])))
        print("PASS first run",len(papers),"papers",len(cases),"cases")


def guarded(script):
    before = integrity()
    try:
        with deny_sensitive_reads():
            subprocess.run([sys.executable,"-I","-B",str(script),"--guarded"],
                           cwd=ROOT, check=True, close_fds=True)
    finally:
        require(integrity()==before, "Integrity after run")
    print("PASS before and after",before,"and A archive")


if __name__ == "__main__":
    if sys.argv[1:] == ["--guarded"]:
        worker()
    elif not sys.argv[1:]:
        guarded(Path(__file__).resolve())
    else:
        raise SystemExit("No data path or split arguments accepted.")
