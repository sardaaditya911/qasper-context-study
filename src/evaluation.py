"""Evaluation only. No provider or retrieval imports."""
from collections import defaultdict
from functools import lru_cache
import types
from common_document import require
from stage_qasper_scorer import FILE, check


@lru_cache
def official():
    module = types.ModuleType("official_qasper")
    exec(compile(check(FILE.read_bytes()), str(FILE), "exec"), module.__dict__)
    return module


def answer_f1(records, predictions):
    """Run the unmodified Ai2 evaluator with every original annotation in original order."""
    data = {}
    ids = set()
    for row in records:
        qid = row["question_id"]
        require(qid not in ids and row["original_answers"], "Duplicate question or empty references")
        ids.add(qid)
        data.setdefault(row["paper_id"], {"qas":[]})["qas"].append(
            dict(question_id=qid, answers=row["original_answers"]))
    require(ids and set(predictions) <= ids and all(type(x) is str for x in predictions.values()),
            "Prediction IDs or types")
    gold = official().get_answers_and_evidence(data, False)
    metrics = official().evaluate(gold, {q:dict(answer=a,evidence=[]) for q,a in predictions.items()})
    return {k:metrics[k] for k in ("Answer F1","Answer F1 by type","Missing predictions")}


def gold_sets(record, blocks):
    """Reject ambiguous passage locators. De-duplicate within, never across, alternatives."""
    answers = {r["annotation_id"]:r["answer"] for r in record["original_answers"]}
    require(answers and len(answers)==len(record["original_answers"]), "Bad annotation IDs")
    if not record["coverage_applicable"]:
        require(not record["supported_references"] and set(record["abstention_annotation_ids"])==set(answers)
                and all(x["unanswerable"] for x in answers.values()), "Unsupported reference policy")
        return []
    result = []
    clean = lambda s:" ".join(s.split())
    for ref in record["supported_references"]:
        aid = ref["annotation_id"]
        answer = answers[aid]
        require(not answer["unanswerable"], "Invalid supported reference")
        options = ref["source_position_options"]
        require(options and all(len(s)==1 for s in options),"Ambiguous or missing gold passage")
        paths = list(dict.fromkeys(s[0] for s in options))
        require(all(blocks[p].strip() for p in paths) and
                {clean(blocks[p]) for p in paths} == {clean(s) for s in answer["evidence"] if clean(s)},
                "Gold does not match source")
        result.append((aid,paths))
    require(result, "No qualifying evidence")
    return result


def judge_gold(record, blocks):
    """Return only neutral alternatives. Original identifiers and worker metadata stay local."""
    groups = gold_sets(record,blocks)
    if not groups:
        return [{"answer":"Unanswerable","passages":[]}]
    answers = {a["annotation_id"]:a for a in record["original_answers"]}
    clean = []
    for aid,paths in groups:
        qa = dict(question_id="q",answers=[answers[aid]])
        value = official().get_answers_and_evidence({"p":{"qas":[qa]}},False)["q"][0]["answer"]
        clean.append(dict(answer=value,passages=[" ".join(blocks[p].split()) for p in paths]))
    return clean


def observed(case, blocks):
    spans = defaultdict(list)
    pointers = case.get("source")
    if pointers is None:
        pointers = [r for unit in case["selected"] for r in unit["source"]]
    for r in pointers:
        p = r["pointer"]
        a,b = r["source_chars"]
        i,j = r["evidence_chars"]
        require(0<=a<=b<=len(blocks[p]) and 0<=i<=j<=len(case["evidence"])
                and b-a==j-i and blocks[p][a:b]==case["evidence"][i:j]
                and r["partial"]==(a!=0 or b!=len(blocks[p])), "Provenance mismatch")
        spans[p].append((a,b))
    return spans


def covered(intervals):
    edge = count = 0
    for a,b in sorted(intervals):
        count += max(0,b-max(edge,a))
        edge = max(edge,b)
    return count


def recall(groups, spans, blocks):
    rows = []
    for _,paths in groups:
        paths = list(dict.fromkeys(paths))
        require(paths, "Empty reference")
        fractions = [covered(spans.get(p,()))/len(blocks[p]) for p in paths]
        rows.append(dict(passages=len(paths), full=fractions.count(1.0),
                         partial=sum(0<v<1 for v in fractions),
                         recall=fractions.count(1.0)/len(paths),
                         mean_fraction=sum(fractions)/len(paths)))
    return dict(alternatives=rows, recall=max((r["recall"] for r in rows),default=None),
                fractional_diagnostic=max((r["mean_fraction"] for r in rows),default=None))
