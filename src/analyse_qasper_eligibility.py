"""QASPER v0.3 offline eligibility profile only. No random draw, ranking or ID export.
Run .venv/Scripts/python.exe -I -B src/analyse_qasper_eligibility.py from the project.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import csv
import io
import json
import platform

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs/qasper-eligibility"
FILES = {
    "dev": ("data/raw/qasper-train-dev-v0.3/qasper-dev-v0.3.json",
            "2ae7ee62a65b1c4225791c70de80c2aad4e8998cf1fd4f09a53103db4f21af93"),
    "lengths": ("runs/qasper-token-audit/qasper_paper_lengths.csv",
                "c7a719fae9c58aa9973bf2653efe25db70c5bf49ca57687502b3e3bf46645638"),
    "audit": ("runs/qasper-token-audit/audit_manifest.json",
              "366cf01a2dec3d66d32ec9613abe3f8a92348bb5ceb12ecd5b5f8b95973c7a6a")}
TYPES = ("extractive", "free_form", "yes_no", "unanswerable", "mixed")
BANDS = ("(4000,6000]", "(6000,8000]", "(8000,16000]", "(16000,infinity)")
VIS = "FLOAT SELECTED:"
U = "unanswerable"
REASONS = ("base_invalid", "length", "answerability_conflict", "yes_no_conflict",
           "missing_gold", "visual_without_text", "no_independent_text_reference",
           "source_or_span_check", "eligible")
def check(test, msg):
    if not test:
        raise ValueError(msg)


def read(key):
    relative, expected = FILES[key]
    raw = (ROOT / relative).read_bytes()
    check(sha256(raw).hexdigest() == expected, "Integrity error: " + key)
    return raw


def norm(s):
    return " ".join(s.split())


def answer_type(a):
    spans = a["extractive_spans"]
    check(type(a["unanswerable"]) is bool and
          (a["yes_no"] is None or type(a["yes_no"]) is bool), "Invalid boolean")
    check(all(norm(x) for x in spans), "Empty extractive span")
    live = [bool(spans), bool(norm(a["free_form_answer"])), a["yes_no"] is not None,
            a["unanswerable"]]
    check(sum(live) == 1, "Ambiguous or missing answer fields")
    return TYPES[live.index(True)]


def reference(a, body, headings, captions):
    """Use exact source-block equality after whitespace normalization.
    Evidence sufficiency is not inferred from a matching locator.
    """
    t = answer_type(a)
    ev = [norm(e) for e in a["evidence"] if norm(e)]
    texts = [e for e in ev if not e.startswith(VIS)]
    visual = [e[len(VIS):].strip() for e in ev if e.startswith(VIS)]
    check(all(e in captions for e in visual), "Unmatched visual caption")
    check(all(e in body or e in headings for e in texts), "Unmatched evidence")
    located = any(e in body for e in texts)
    span_ok = all(any(norm(s).casefold() in e.casefold() for e in texts)
                  for s in a["extractive_spans"])
    return dict(kind=t, visual=bool(visual), text=bool(texts), empty=not ev,
                n_visual=len(visual), n_text=len(texts), text_only=bool(texts) and not visual,
                usable=(t != U and located and not visual and span_ok),
                span_flag=t == "extractive" and bool(texts) and not visual and not span_ok)


def classify(refs, votes):
    kinds = {r["kind"] for r in refs}
    if kinds == {U}:
        return "eligible"
    if U in kinds:
        return "answerability_conflict"
    if len(votes) > 1:
        return "yes_no_conflict"
    if all(r["empty"] for r in refs):
        return "missing_gold"
    if not any(r["text"] for r in refs):
        return "visual_without_text"
    if not any(r["text_only"] for r in refs):
        return "no_independent_text_reference"
    if not any(r["usable"] for r in refs):
        return "source_or_span_check"
    return "eligible"


def capacity(papers):
    return {"papers": len(papers), "questions": sum(papers.values()),
            "capacity_two": sum(min(n, 2) for n in papers.values())}


def hamilton(counts, target):
    total = sum(counts)
    check(0 < target <= total, "Invalid allocation")
    result = [c * target // total for c in counts]
    order = sorted(range(len(counts)), key=lambda i: (-(counts[i]*target % total), i))
    for i in order[:target - sum(result)]:
        result[i] += 1
    return result


def certify(group, quota):
    """Bounded transportation feasibility via all type-subset cuts, no assignments.
    Each paper must supply 1..2 units, bounded by its available counts per type.
    """
    tests = 0
    for mask in range(1 << len(TYPES)):
        subset = {t for i, t in enumerate(TYPES) if (mask >> i) & 1}
        target = sum(x for t, x in zip(TYPES, quota) if t in subset)
        low = sum(set(hist) <= subset for hist in group.values())
        high = sum(min(2, sum(hist[t] for t in subset)) for hist in group.values())
        check(low <= target <= high, "Infeasible cell margins for paper bounds")
        tests += 1
    return tests


def run():
    papers = json.loads(read("dev"))
    audit = json.loads(read("audit"))
    rows = list(csv.DictReader(io.StringIO(read("lengths").decode("utf-8"))))
    idx = {r["paper_id"]: r for r in rows}
    check(len(rows) == len(idx) == len(papers) == 281 and idx.keys() == papers.keys(),
          "Paper join")
    check(audit["sha256"]["dev"] == FILES["dev"][1] and
          audit["sha256"]["csv"] == FILES["lengths"][1], "Audit join")
    ids, annotations, questions = set(), set(), set()
    pools = defaultdict(Counter)
    reasons = Counter({k: 0 for k in REASONS})
    stats = {key: Counter() for key in ("all", "long", "eligible")}
    matrix = [defaultdict(Counter) for _ in BANDS]
    patterns, breakdown, excluded = Counter(), Counter(), Counter()
    raw_types = {k: Counter() for k in stats}
    answer_counts = {k: Counter() for k in stats}
    for pid, p in papers.items():
        r = idx[pid]
        check(int(r["question_count"]) == len(p["qas"]), "Weight mismatch")
        is_long = min(int(r[k]) for k in ("canonical", "plain", "markdown")) > 4000
        band = sum(int(r["canonical"]) > c for c in (6000, 8000, 16000))
        paragraphs = {norm(z) for s in p["full_text"] for z in s["paragraphs"] if norm(z)}
        body = paragraphs | {norm(p["abstract"])}
        headings = {norm(s["section_name"] or "") for s in p["full_text"]} | {norm(p["title"])}
        captions = {norm(f["caption"]) for f in p["figures_and_tables"]}
        for q in p["qas"]:
            qid = q["question_id"]
            check(qid.strip() and qid not in ids, "Nonunique/empty question ID")
            ids.add(qid)
            pair = (pid, norm(q["question"]).casefold())
            check(pair not in questions, "Repeated question within paper")
            questions.add(pair)
            aa = []
            for entry in q["answers"]:
                aid = entry["annotation_id"]
                check(aid.strip() and aid not in annotations, "Nonunique/empty annotation ID")
                annotations.add(aid)
                aa.append(entry["answer"])
            refs = [reference(a, body, headings, captions) for a in aa]
            votes = {a["yes_no"] for a in aa if a["yes_no"] is not None}
            kinds = {r["kind"] for r in refs}
            label = "+".join(t for t in TYPES if t in kinds)
            kind = label if len(kinds) == 1 else "mixed"
            ans = [r for r in refs if r["kind"] != U]
            visual = any(r["visual"] for r in ans)
            missing = any(r["empty"] for r in ans)
            span_flag = any(r["span_flag"] for r in ans)
            reason = "base_invalid" if not (paragraphs and any(c.isalnum() for c in pair[1])
                                            and refs) else "length" if not is_long else classify(refs, votes)
            reasons[reason] += 1
            stages = ["all"] + (["long"] if is_long else []) + (["eligible"] if reason == "eligible" else [])
            for stage in stages:
                pools[stage][pid] += 1
                raw_types[stage][label] += 1
                answer_counts[stage].update(r["kind"] for r in refs)
                stats[stage].update({
                    "answerability_conflict": U in kinds and bool(ans),
                    "opposed_yes_no": len(votes) == 2,
                    "all_unanswerable": kinds == {U},
                    "any_visual_reference": visual,
                    "any_missing_answerable_evidence": missing,
                    "no_answerable_evidence": bool(ans) and all(r["empty"] for r in ans),
                    "missing_answerable_annotations": sum(r["empty"] for r in ans),
                    "text_only_extractive_span_flags": sum(r["span_flag"] for r in ans),
                    "questions_with_span_flag": span_flag,
                    "visual_locators": sum(r["n_visual"] for r in refs),
                    "text_locators": sum(r["n_text"] for r in refs)})
            if not is_long:
                continue
            if reason != "eligible":
                excluded[reason] += 1
                continue
            matrix[band][pid][kind] += 1
            patterns["+".join(t for t in TYPES if any(r["usable"] and r["kind"] == t for r in refs))
                     or U] += 1
            breakdown["abstention" if not ans else "has_visual_alternative" if visual else
                      "has_empty_alternative" if missing else "other_answerable"] += 1
            for key, keep in (("no_visual_flags", not visual),
                              ("no_visual_or_missing_flags", not visual and not missing),
                              ("answerable_only", bool(ans)),
                              ("no_visual_missing_or_span_flags", not (visual or missing or span_flag))):
                if keep:
                    pools[key][pid] += 1
    check(len(ids) == 1005 and len(annotations) == 1764, "Unexpected source counts")
    check(sum(reasons.values()) == 1005 and reasons["base_invalid"] == 0, "Base criteria")
    check(len(pools["long"]) == 166 and sum(pools["long"].values()) == 595, "Length screen")
    check(sum(excluded.values()) + reasons["eligible"] == 595, "Exclusions do not reconcile")
    check(sum(patterns.values()) == sum(breakdown.values()) == reasons["eligible"], "Type totals")
    counts = [[sum(hist[t] for hist in d.values()) for t in TYPES] for d in matrix]
    allocation = hamilton([sum(row) for row in counts], 200)
    bands = {}
    for name, d, row, n in zip(BANDS, matrix, counts, allocation):
        proposed = hamilton(row, n)
        bands[name] = {**capacity(Counter({pid: sum(h.values()) for pid,h in d.items()})),
                       "eligible_types": dict(zip(TYPES, row)), "target": n,
                       "proposed_types": dict(zip(TYPES, proposed)),
                       "feasible_subset_bounds_checked": certify(d, proposed)}
    check(sum(b["target"] for b in bands.values()) == 200 and
          sum(b["papers"] for b in bands.values()) == len(pools["eligible"]) >= 100 and
          sum(b["questions"] for b in bands.values()) == reasons["eligible"], "Band totals")
    for key in FILES:
        read(key)
    return {"status": "aggregate feasibility only; no sample, scores or question-level output",
            "protocol": "long-text-v1-proposed", "python": platform.python_version(),
            "input_sha256": {k:v[1] for k,v in FILES.items()},
            "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "exclusive_outcomes": reasons, "overlapping_flags": stats,
            "capacities": {k:capacity(v) for k,v in pools.items()},
            "eligible_questions_per_paper_histogram": Counter(pools["eligible"].values()),
            "question_types_all_original_references": raw_types,
            "reference_types": answer_counts, "eligible_text_supported_types_or_abstention": patterns,
            "eligible_breakdown": breakdown, "canonical_band_margins": bands,
            "proposal_only": {"seed_unused": 20261206, "type_tie_order": TYPES,
             "band_tie_order": BANDS, "band_then_type": "Hamilton largest remainder",
             "paper_bounds": [1,2], "planned_generations": 200*2*3, "planned_judgments": 200*2*3}}


if __name__ == "__main__":
    result = run()
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / "eligibility_summary.json"
    target.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n", encoding="utf-8", newline="\n")
    print(result["capacities"]["eligible"], "No question IDs sampled or exported.")
