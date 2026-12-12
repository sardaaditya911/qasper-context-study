"""Check saved dense results against clean calibration sources without reusing the assembler."""
import csv
from hashlib import sha256
import io
import json
import math
from pathlib import Path
import statistics as stats
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from common_document import require
from development_access import calibration_inputs, deny_sensitive_reads
from run_system_a import frozen, check_guard, OUT
from audit_qasper_lengths import tokenizer
from system_a import environment


def read(name):
    return json.loads((OUT / name).read_bytes())


def validate():
    results = read("retrieval.json")
    replay = read("dense_replay.json")
    digest = sha256((OUT / "retrieval.json").read_bytes()).hexdigest()
    require(replay["match"] is True and replay["validated_rows"] == 30 and
            replay["baseline_sha256"] == digest, "Inconsistent replay")
    inputs = calibration_inputs("retrieval")
    enc, bge = tokenizer(), environment()
    papers, cases = results["papers"], results["cases"]
    require(results["mode"] == "BGE-M3 dense" and len(papers) == 10 and len(cases) == 30,
            "Incomplete baseline")
    require(results["protected_opens_denied_per_probe"] == 22, "Unexpected isolation result")
    example = read("example.json")
    require(example["question"] == inputs[0][0].question and example["cases"] == cases[:3],
            "Example differs")
    rows = []
    for i, ((q, doc), paper) in enumerate(zip(inputs, papers, strict=True)):
        pid = doc.paper_id
        require((paper["paper_id"], paper["question_id"]) == (pid, q.question_id), "Wrong input")
        view = doc.render("plain")
        raw = bge.encode(view.text, add_special_tokens=False)
        offsets = raw.offsets
        n = len(offsets)
        count = 1 + math.ceil(max(n - 512, 0) / 448)
        ranked = paper["ranking"]
        require(paper["bge_paper_tokens"] == n and paper["chunk_count"] == count and
                sorted(r["window"] for r in ranked) == list(range(1, count+1)), "Missing candidate")
        require(paper["embedding_dimensions"] == 1024 and paper["index_bytes"] == count*1024*8,
                "Index layout")
        require(ranked == sorted(ranked, key=lambda r: (-r["score"], r["window"])), "Rank order")
        for r in ranked:
            a = (r["window"]-1)*448
            b = min(n, a+512)
            left = offsets[a][0] if a else 0
            right = len(view.text) if b == n else max(offsets[b][0], offsets[b-1][1])
            require(r["bge_tokens"] == [a,b] and r["plain_chars"] == [left,right]
                    and abs(r["score"]) <= 1+1e-12, "Invalid ranked interval")
        for j, cap in enumerate((1000, 2000, 4000)):
            c = cases[3*i+j]
            require((c["paper_id"], c["question_id"], c["cap"]) == (pid, q.question_id, cap),
                    "Question or cap mismatch")
            evidence = c["evidence"]
            ids = enc.encode(evidence, disallowed_special=())
            require(enc.decode(ids, errors="strict") == evidence and 0 < len(ids) == c["used"] <= cap
                    and cap-len(ids) == c["unused"], "Token count or round trip")
            seen, total, partial = set(), 0, 0
            reconstructed = ""
            for k, item in enumerate(c["selected"]):
                r = ranked[k]
                lo, hi = item["included_plain_chars"]
                left, right = r["plain_chars"]
                require(item["window"] == r["window"] and item["score"] == r["score"] and
                        item["full_window_bge_tokens"] == r["bge_tokens"] and lo == left and
                        lo < hi <= right and item["truncated"] == (hi < right) and
                        (hi == right or k+1 == len(c["selected"])), "Invalid prefix")
                reconstructed += ("\n\n" if k else "") + f"[D:{pid} W:{r['window']}]\n"
                start = len(reconstructed)
                reconstructed += view.text[lo:hi]
                require(item["evidence_chars"] == [start, len(reconstructed)], "Evidence span")
                expected = []
                for s in view.spans:
                    x, y = max(s.content_start, lo), min(s.end, hi)
                    if x >= y:
                        continue
                    cut = x != s.content_start or y != s.end
                    expected.append(dict(pointer=s.block.pointer, section=s.block.section,
                        plain_chars=[x,y], source_chars=[x-s.content_start,y-s.content_start],
                        evidence_chars=[start+x-lo,start+y-lo], partial=cut))
                    require(evidence[start+x-lo:start+y-lo] == s.block.text[x-s.content_start:y-s.content_start],
                            "Source text differs")
                    partial += cut
                    seen.update(range(x,y))
                    total += y-x
                require(expected and item["source"] == expected, "Missing or invalid provenance")
            require(reconstructed == evidence and total-len(seen) == c["overlap_source_chars"]
                    and len(seen) == c["unique_source_chars"], "Evidence or overlap differs")
            last = c["selected"][-1]
            if last["truncated"]:
                start = last["evidence_chars"][0]
                a, b = ranked[len(c["selected"])-1]["plain_chars"]
                uncut = evidence[:start] + view.text[a:b]
                raw_ids = enc.encode(uncut, disallowed_special=())
                require(len(raw_ids) > cap and
                        enc.decode(raw_ids[:cap], errors="ignore") == evidence,
                        "Final cut differs from the Unicode-safe prefix")
            elif c["unused"] and len(c["selected"]) < count:
                next_num = ranked[len(c["selected"])]["window"]
                header = f"\n\n[D:{pid} W:{next_num}]\n"
                require(len(enc.encode_ordinary(evidence+header)) > cap,
                        "Check unused space against the next identifier")
            timing = [paper["query_embedding_ms"], paper["cosine_and_sort_ms"], c["assembly_ms"]]
            require(all(math.isfinite(t) and t >= 0 for t in timing) and
                    math.isclose(sum(timing), c["retrieval_ms"]), "Invalid latency")
            rows.append(dict(paper_id=pid, question_id=q.question_id, cap=cap, used=c["used"],
                unused=c["unused"], candidates=count, selected=len(c["selected"]),
                window_order=" ".join(str(w["window"]) for w in c["selected"]),
                last_truncated=c["selected"][-1]["truncated"], partial_source_spans=partial,
                repeated_source_chars=total-len(seen), query_embedding_ms=timing[0],
                cosine_sort_ms=timing[1], assembly_ms=timing[2], retrieval_ms=c["retrieval_ms"],
                render_chunk_ms=paper["render_and_chunk_ms"], embed_index_ms=paper["embedding_and_index_ms"],
                evidence_sha256=sha256(evidence.encode()).hexdigest()))
    require(sum(p["chunk_count"] for p in papers) == 216, "Unexpected number of windows")
    for cap, metrics in results["by_budget"].items():
        group = [r for r in rows if r["cap"] == int(cap)]
        require(len(group) == metrics["count"] == 10 and
                metrics["tokens"] == [r["used"] for r in group] and
                metrics["unused"] == [r["unused"] for r in group] and
                metrics["truncated"] == sum(r["last_truncated"] for r in group) and
                metrics["repeated_source_characters"] == sum(r["repeated_source_chars"] for r in group)
                and metrics["median_ms"] == stats.median(r["retrieval_ms"] for r in group)
                and metrics["mean_ms"] == stats.mean(r["retrieval_ms"] for r in group), "Summary mismatch")
    return rows


if __name__ == "__main__":
    frozen()
    try:
        with deny_sensitive_reads() as files:
            require(check_guard() == len(files) == 22, "Protection at start")
            rows = validate()
            require(check_guard() == 22, "Protection at end")
    finally:
        frozen()
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    path = OUT / "metrics.csv"
    path.write_bytes(buf.getvalue().encode())
    require(list(csv.DictReader(io.StringIO(path.read_text(encoding="utf-8")))) ==
            [{k:str(v) for k,v in r.items()} for r in rows], "CSV readback")
    print("PASS | 10 calibration papers | 216 candidates | 30 cases | 22 denied per probe")
    print("Verified ranks, offsets, source coverage, overlap, tokens, timings, replay digest and frozen files.")
    print("metrics.csv SHA-256", sha256(path.read_bytes()).hexdigest())
