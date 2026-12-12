"""Frozen QASPER selection. Python 3.12.4, standard library, no network.
Default replay checks the four files in place. --create writes missing files only.
"""
from collections import Counter, defaultdict, deque
from hashlib import sha256
from pathlib import Path
import argparse
import csv
import importlib.util
import io
import json

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261206
TYPES = ("extractive", "free_form", "yes_no", "unanswerable", "mixed")
QUOTAS = ((73,13,9,8,26),(28,7,3,2,13),(5,1,1,2,4),(3,1,1,0,0))
POOL = ((180,33,22,21,64),(68,17,7,6,33),(12,3,3,4,10),(6,1,3,1,1))
PINS = {
    "src/analyse_qasper_eligibility.py":"3bd5c746cd1023b048f6d3bfae19d91d9008936f0be28afc4b6a8d04cfca930c",
    "runs/qasper-eligibility/eligibility_summary.json":"ea00695e605a9c6883344e3f3926e9dca6e7bc36a5549a0ee5b8f3d56ab27633",
    "runs/qasper-eligibility/QASPER_Eligibility_and_Sampling.md":"a5b3b30424cf8026ab51164954327ae3ea4b46b4fb7fe1fce8c5b0856f35fa3d",
    "config/study.template.json":"3d2f179b246fca3e5f00bad9b1f5682408104896098d9942674b6d8829a1d8e1"}
MANIFEST = "data/eval/annotations/selection_manifest.json"
GOLD = "data/eval/annotations/evaluation_references.jsonl"
QUESTIONS = "data/eval/inputs/questions.jsonl"
PAPERS = "data/eval/inputs/papers.jsonl"


def guard(test, msg):
    if not test:
        raise ValueError(msg)


def compact(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def lines(items):
    return b"".join(compact(x)+b"\n" for x in items)


def priority(pid, qid):
    return (sha256(compact(["qasper-long-v1", SEED, pid, qid])).digest(),
            pid.encode(), qid.encode())


def approved():
    for rel, pin in PINS.items():
        guard(sha256((ROOT/rel).read_bytes()).hexdigest() == pin, "Unexpected revision: "+rel)
    spec = importlib.util.spec_from_file_location("eligibility", ROOT/"src/analyse_qasper_eligibility.py")
    el = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(el)
    # The pinned module checks the dev file, audit, lengths, and all structural rules.
    summary = json.loads((ROOT/"runs/qasper-eligibility/eligibility_summary.json").read_bytes())
    guard(json.loads(json.dumps(el.run())) == summary, "Eligibility results changed")
    guard(el.TYPES == TYPES and summary["proposal_only"]["seed_unused"] == SEED, "Policy mismatch")
    for i, name in enumerate(el.BANDS):
        d = summary["canonical_band_margins"][name]
        guard(tuple(d["eligible_types"][t] for t in TYPES) == POOL[i] and
              tuple(d["proposed_types"][t] for t in TYPES) == QUOTAS[i], "Strata changed")
    return el


def feasible(remaining, used, due):
    """Integral residual flow. Source directly supplies one per still-uncovered paper.
    Extra demand goes through an optional node. Saturating the source enforces all minima.
    """
    total = sum(due.values())
    mandatory = sum(used[p] == 0 for p in remaining)
    if min(due.values()) < 0 or total < mandatory or max(used.values(), default=0) > 2:
        return False
    if total == 0:
        return True
    source, extra, sink = -1, -2, -3
    g = defaultdict(dict)
    def edge(a, b, cap):
        if cap:
            g[a][b], g[b][a] = cap, 0
    edge(source, extra, total - mandatory)
    for p, counts in remaining.items():
        low = int(used[p] == 0)
        edge(source, p, low)
        edge(extra, p, 2-used[p]-low)
        for t, n in counts.items():
            if n and due[t]:
                edge(p, t, min(n, 2-used[p]))
    for t, n in due.items():
        edge(t, sink, n)
    flow = 0
    while flow < total:
        level = {source:0}
        queue = deque([source])
        while queue:
            a = queue.popleft()
            for b, cap in g[a].items():
                if cap and b not in level:
                    level[b] = level[a]+1
                    queue.append(b)
        if sink not in level:
            return False
        it = {a:iter(g[a]) for a in level}
        def push(a, amount):
            if a == sink:
                return amount
            for b in it[a]:
                if g[a][b] and level.get(b) == level[a]+1:
                    f = push(b, min(amount, g[a][b]))
                    if f:
                        g[a][b] -= f
                        g[b][a] += f
                        return f
            return 0
        while (f := push(source, total-flow)):
            flow += f
    return True


def choose(group, target):
    left = defaultdict(Counter)
    for p, q, t in group:
        left[p][t] += 1
    need = dict(zip(TYPES, target))
    taken = Counter()
    result = []
    guard(feasible(left, taken, need), "Infeasible band before draw")
    for p, q, t in sorted(group, key=lambda x:priority(x[0], x[1])):
        left[p][t] -= 1
        if taken[p] == 2 or need[t] == 0:
            continue
        taken[p] += 1
        need[t] -= 1
        if feasible(left, taken, need):
            result.append((p,q,t))
        else:
            need[t] += 1
            taken[p] -= 1
    guard(not any(need.values()) and all(1 <= taken[p] <= 2 for p in left), "Incomplete band")
    return result


def build():
    el = approved()
    raw = json.loads(el.read("dev"))
    idx = {r["paper_id"]:r for r in csv.DictReader(io.StringIO(el.read("lengths").decode()))}
    groups = [[] for _ in QUOTAS]
    source, meta, locators = {}, {}, {}
    for pid, d in raw.items():
        length = [int(idx[pid][k]) for k in ("canonical","plain","markdown")]
        if min(length) <= 4000:
            continue
        band = sum(length[0] > h for h in (6000,8000,16000))
        pos = defaultdict(list)
        for k in ("title","abstract"):
            pos[el.norm(d[k])].append("/"+k)
        body = {el.norm(d["abstract"])}
        heads = {el.norm(d["title"])}
        for i, sec in enumerate(d["full_text"]):
            prefix = f"/full_text/{i}/"
            name = el.norm(sec["section_name"] or "")
            heads.add(name)
            pos[name].append(prefix+"section_name")
            for j, block in enumerate(sec["paragraphs"]):
                body.add(el.norm(block))
                pos[el.norm(block)].append(prefix+f"paragraphs/{j}")
        caps = {el.norm(f["caption"]) for f in d["figures_and_tables"]}
        locators[pid] = pos
        for q in d["qas"]:
            qid = q["question_id"]
            answers = [r["answer"] for r in q["answers"]]
            refs = [el.reference(a, body, heads, caps) for a in answers]
            votes = {a["yes_no"] for a in answers if a["yes_no"] is not None}
            if el.classify(refs,votes) != "eligible":
                continue
            formats = {r["kind"] for r in refs}
            t = next(iter(formats)) if len(formats) == 1 else "mixed"
            groups[band].append((pid,qid,t))
            source[qid] = q
            meta[qid] = (refs, length, el.BANDS[band])
    for i, group in enumerate(groups):
        counts = Counter(x[2] for x in group)
        guard(tuple(counts[t] for t in TYPES) == POOL[i] and
              len({p for p,_,_ in group}) == (98,46,11,4)[i], "Unexpected candidate matrix")
    pool_hash = sha256(lines(sorted(x for g in groups for x in g))).hexdigest()
    selected = sorted(x for group, quota in zip(groups,QUOTAS) for x in choose(group,quota))
    freq = Counter(p for p,_,_ in selected)
    guard(len(selected) == len({q for _,q,_ in selected}) == 200 and
          Counter(freq.values()) == {1:118,2:41}, "Invalid selection")
    rows, questions, gold, papers = [], [], [], []
    for p in sorted(freq):
        d = raw[p]
        papers.append({"paper_id":p, "title":d["title"], "abstract":d["abstract"],
                       "full_text":d["full_text"],
                       "figures_and_tables":[{"caption":f["caption"]} for f in d["figures_and_tables"]]})
    for p, q, t in selected:
        key = {"paper_id":p,"question_id":q}
        refs, lengths, band = meta[q]
        rows.append({**key,"length_band":band,"answer_type":t,
                     "tokens":dict(zip(("canonical","plain","markdown"), lengths))})
        questions.append({**key,"question":source[q]["question"]})
        answers = source[q]["answers"]
        supported, abstentions = [], []
        for original, ref in zip(answers,refs):
            aid = original["annotation_id"]
            if ref["kind"] == "unanswerable":
                abstentions.append(aid)
            if ref["usable"]:
                # Each distinct annotated text retains ALL matching source positions.
                unique = dict.fromkeys(el.norm(e) for e in original["answer"]["evidence"] if e.strip())
                locations = [locators[p][e] for e in unique]
                guard(locations and all(locations), "Evidence pointer missing")
                supported.append({"annotation_id":aid,"source_position_options":locations})
        guard(bool(supported) != bool(abstentions), "Unsupported or contradictory question")
        gold.append({**key,"original_answers":answers,"supported_references":supported,
                     "abstention_annotation_ids":abstentions,
                     "coverage_applicable":bool(supported)})
    manifest = {"protocol":"qasper-long-v1","dataset":"QASPER v0.3","split":"dev","seed":SEED,
                "eligible_pool_sha256":pool_hash,"questions":rows}
    return {MANIFEST:json.dumps(manifest,sort_keys=True,indent=2,ensure_ascii=False).encode()+b"\n",
            GOLD:lines(gold), QUESTIONS:lines(questions), PAPERS:lines(papers)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--create",action="store_true")
    create = parser.parse_args().create
    files = build()
    for rel, data in files.items():
        path = ROOT/rel
        if path.exists():
            guard(path.read_bytes() == data, "Frozen file differs, refusing overwrite: "+rel)
        else:
            guard(create, "Missing output: "+rel)
    for rel, data in files.items():
        path = ROOT/rel
        if not path.exists():
            path.parent.mkdir(parents=True,exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
        guard(path.read_bytes() == data, "Readback failed")
        print(sha256(data).hexdigest(), rel)


if __name__ == "__main__":
    main()
