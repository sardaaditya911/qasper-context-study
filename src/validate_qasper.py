"""Verify and extract QASPER v0.3 train/dev, then audit the unmodified JSON offline."""
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import platform
import sys
import tarfile
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
ARCHIVE = RAW / "qasper-train-dev-v0.3.tgz"
EXTRACTED = RAW / "qasper-train-dev-v0.3"
REPORT = ROOT / "runs" / "qasper-v0.3-integrity" / "QASPER_VALIDATION_REPORT.md"
EXPECTED_SHA = "a28fdf966db827bcee3d873107d6b6669864fb7ca8fbf73a192f5e39191bdb5a"
FILES = {split: f"qasper-{split}-v0.3.json" for split in ("train", "dev")}
EXPECTED = {"train": (888, 2593, 2675), "dev": (281, 1005, 1764)}
METADATA = "https://huggingface.co/datasets/allenai/qasper/blob/main/dataset_infos.json"


def digest(data):
    return sha256(data).hexdigest()


def verified_members():
    """Only copy the three named regular files. Never apply archive paths or permissions."""
    data = ARCHIVE.read_bytes()
    if digest(data) != EXPECTED_SHA:
        raise ValueError(f"Archive checksum mismatch: {digest(data)}. Stopped before extraction.")
    with tarfile.open(fileobj=BytesIO(data), mode="r:gz") as tar:
        entries = tar.getmembers()
        allowed = {*FILES.values(), "README.md"}
        if (len(entries) != len(allowed) or {m.name for m in entries} != allowed
                or any(not m.isfile() for m in entries)):
            raise ValueError("Unexpected member names, types or duplicate members.")
        members = {m.name: tar.extractfile(m).read() for m in entries}
    if not EXTRACTED.exists():
        with tempfile.TemporaryDirectory(dir=RAW) as temp:
            staged = Path(temp) / "extracted"
            staged.mkdir()
            for name, content in members.items():
                (staged / name).write_bytes(content)
            staged.rename(EXTRACTED)
    if EXTRACTED.is_symlink() or {f.name for f in EXTRACTED.iterdir()} != allowed:
        raise ValueError("Unexpected extraction directory; no existing files replaced.")
    for name, content in members.items():
        path = EXTRACTED / name
        if path.is_symlink() or not path.is_file() or path.read_bytes() != content:
            raise ValueError(f"Extracted member differs or is unsafe: {name}")
    return len(data), members


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        obj[key] = value
    return obj


# A list with one schema element describes a repeated field. A tuple allows nullable types.
ANSWER = {"unanswerable": bool, "extractive_spans": [str], "yes_no": (bool, type(None)),
          "free_form_answer": str, "evidence": [str], "highlighted_evidence": [str]}
QA = {"question": str, "question_id": str, "answers": [
          {"answer": ANSWER, "annotation_id": str, "worker_id": str}],
      **dict.fromkeys(("question_writer", "nlp_background", "topic_background",
                      "paper_read", "search_query"), (str, type(None)))}
PAPER = {"title": str, "abstract": str, "full_text": [
             {"section_name": (str, type(None)), "paragraphs": [str]}],
         "figures_and_tables": [{"file": str, "caption": str}], "qas": [QA]}


def check_schema(value, spec, path, missing):
    """Raise on missing required keys or wrong types; count empty values separately."""
    if isinstance(spec, dict):
        if not isinstance(value, dict) or spec.keys() - value.keys():
            raise ValueError(f"Missing fields or object at {path}")
        for key, child in spec.items():
            check_schema(value[key], child, f"{path}.{key}", missing)
    elif isinstance(spec, list):
        if not isinstance(value, list):
            raise ValueError(f"Expected list at {path}")
        if not value:
            missing[path + " (empty list)"] += 1
        for item in value:
            check_schema(item, spec[0], path + "[]", missing)
    else:
        if not isinstance(value, spec):
            raise ValueError(f"Unexpected scalar type at {path}")
        if value is None:
            missing[path + " (null)"] += 1
        elif isinstance(value, str) and not value.strip():
            missing[path + " (blank text)"] += 1


def fingerprint(text):
    """Exclude QA labels. Ignore case, Unicode representation and whitespace layout."""
    text = unicodedata.normalize("NFKC", text).casefold()
    return digest(" ".join(text.split()).encode("utf-8"))


def excess(counter):
    return sum(n - 1 for n in counter.values() if n > 1)


def inspect_split(path):
    papers = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(papers, dict):
        raise ValueError("Expected a top-level paper ID mapping")
    counts, missing = Counter(), Counter()
    indexes = defaultdict(Counter)
    for pid, paper in papers.items():
        check_schema(paper, PAPER, "paper", missing)
        counts["Papers"] += 1
        counts["Blank paper IDs"] += int(not pid.strip())
        indexes["Paper ID"][pid] += 1
        sections = paper["full_text"]
        headings = [s["section_name"] or "" for s in sections]
        headings_used = [fingerprint(h) for h in headings if h.strip()]
        counts["Papers with repeated nonblank headings"] += int(len(set(headings_used)) < len(headings_used))
        counts["Sections"] += len(sections)
        paragraphs = [p for s in sections for p in s["paragraphs"]]
        counts["Paragraphs"] += len(paragraphs)
        counts["Sections without nonblank paragraph text"] += sum(
            not any(p.strip() for p in s["paragraphs"]) for s in sections)
        counts["Papers without nonblank body text"] += int(not any(p.strip() for p in paragraphs))
        body = " ".join(paragraphs)
        if body.strip():
            indexes["Normalised body"][fingerprint(body)] += 1
        text = [paper["title"], paper["abstract"]]
        for name, section in zip(headings, sections):
            text.extend([name, *section["paragraphs"]])
        indexes["Normalised title + abstract + sections"][fingerprint(" ".join(text))] += 1
        for q in paper["qas"]:
            counts["Questions"] += 1
            counts["Blank question IDs"] += int(not q["question_id"].strip())
            indexes["Question ID"][q["question_id"]] += 1
            usable = False
            answerable = False
            supported_reference_present = False
            for ref in q["answers"]:
                counts["Answer annotations"] += 1
                indexes["Annotation ID"][ref["annotation_id"]] += 1
                counts["Blank annotation IDs"] += int(not ref["annotation_id"].strip())
                a = ref["answer"]
                active = [label for label, used in (
                    ("Unanswerable", a["unanswerable"]),
                    ("Extractive", any(s.strip() for s in a["extractive_spans"])),
                    ("Yes/no", a["yes_no"] is not None),
                    ("Free-form", bool(a["free_form_answer"].strip()))) if used]
                if len(active) == 1:
                    counts["Answer type: " + active[0]] += 1
                    usable = True
                else:
                    counts["Answers without exactly one active type"] += 1
                evidence = [e for e in a["evidence"] if e.strip()]
                if not a["unanswerable"]:
                    answerable = True
                    supported_reference_present |= bool(evidence)
                counts["Answerable annotations without nonblank evidence"] += int(
                    not a["unanswerable"] and not evidence)
                counts["Annotations citing a figure or table"] += int(
                    any(e.lstrip().startswith("FLOAT SELECTED") for e in evidence))
            counts["Questions without a usable typed reference"] += int(not usable)
            counts["Questions with answerable references but none carrying evidence"] += int(
                answerable and not supported_reference_present)
    return counts, missing, indexes, papers


def table(headers, rows):
    return ["| " + " | ".join(map(str, row)) + " |"
            for row in [headers, ["---"] * len(headers), *rows]]


def main():
    size, members = verified_members()
    stats = {s: inspect_split(EXTRACTED / name) for s, name in FILES.items()}
    train, dev = stats["train"], stats["dev"]
    problems = []
    for split, (counts, _, ids, _) in stats.items():
        if tuple(counts[k] for k in ("Papers", "Questions", "Answer annotations")) != EXPECTED[split]:
            problems.append(f"{split} count mismatch")
        if any(counts[k] for k in ("Blank paper IDs", "Blank question IDs", "Blank annotation IDs")):
            problems.append(f"{split} blank IDs")
        for k in ("Paper ID", "Question ID", "Annotation ID"):
            if excess(ids[k]):
                problems.append(f"{split} repeated {k}")
    overlaps = []
    for k in ("Paper ID", "Question ID", "Annotation ID", "Normalised body",
              "Normalised title + abstract + sections"):
        a, b = train[2][k], dev[2][k]
        shared = a.keys() & b.keys()
        overlaps.append((k, excess(a), excess(b), len(shared), sum(a[h]*b[h] for h in shared)))
        if shared:
            problems.append(f"Cross-split {k} overlap")
    status = "REVIEW REQUIRED" if problems else "PASS"
    metrics = list(dict.fromkeys(["Papers", "Questions", "Answer annotations", "Sections", "Paragraphs",
        "Answers without exactly one active type", *sorted(train[0].keys() | dev[0].keys())]))
    lines = ["# QASPER v0.3 train/dev integrity report", "",
             f"**Release identity, counts and split checks:** {status}.",
             "Content-quality counts are diagnostics. Neither split was repaired or filtered.", "",
             "## Source and reproducibility", "",
             f"- Archive: `data/raw/{ARCHIVE.name}`, {size:,} bytes.",
             f"- Published and observed SHA-256: `{EXPECTED_SHA}`. [Publisher metadata]({METADATA})",
             "- Extraction: verified the compressed bytes before opening the tar, allowed three named regular files, then compared every extracted byte to its archive member.",
             f"- Python {platform.python_version()}, standard library. From the project root run `python src/validate_qasper.py`.",
             f"- Validator SHA-256: `{digest(Path(__file__).read_bytes())}`.",
             "- QASPER by Dasigi et al. (2021), CC BY 4.0. [Dataset](https://allenai.org/data/qasper) · [Paper](https://aclanthology.org/2021.naacl-main.365/) · [Licence](https://creativecommons.org/licenses/by/4.0/)", "",
             "Extracted under `data/raw/qasper-train-dev-v0.3/`.", ""]
    lines += table(["Original member", "Bytes", "SHA-256"], [
        (n, len(b), digest(b)) for n, b in sorted(members.items())])
    lines += ["", "## Observed structure and counts", "",
              "Both files decoded as UTF-8 and parsed with duplicate-key rejection at every object, including the paper-ID mapping. Required field presence and types were verified for every paper, section, paragraph, figure/table descriptor, question and answer annotation.", ""]
    lines += table(["Measure", "Train", "Official dev"], [(k, train[0][k], dev[0][k]) for k in metrics])
    lines += ["", "## Duplicate and overlap checks", "",
              "Within-split columns count occurrences beyond the first. Cross-split columns count shared keys and the corresponding number of record pairs. Body fingerprints compare all nonblank paper bodies independently of title and abstract. The second text comparison includes title, abstract, headings and paragraphs. Both use NFKC, case folding and collapsed whitespace before SHA-256. Partial matches, paraphrases and near-duplicates were outside this check.", ""]
    lines += table(["Key", "Repeat occurrences, train", "Repeat occurrences, dev", "Shared keys", "Cross-split pairs"], overlaps)
    lines += ["", "## Missing-value inventory", "",
              "All observed nulls, blank strings (after trimming), and empty arrays in the declared fields are counted below. Absent required keys would stop validation. Empty inactive answer fields and null yes/no values on other answer types are expected. False is a valid yes/no answer. Empty optional annotator metadata is retained as supplied.", ""]
    lines += table(["Field and condition", "Train", "Official dev"],
                   [(k, train[1][k], dev[1][k]) for k in sorted(train[1].keys() | dev[1].keys())])
    pid, paper = next(iter(train[3].items()))
    q = paper["qas"][0]
    a = q["answers"][0]["answer"]
    lines += ["", "## One training example", "",
              "First paper, first question and first annotation in the original train JSON, shown for orientation only.", "",
              f"- Paper `{pid}`: {paper['title']}",
              f"- Within this paper: {len(paper['full_text'])} sections, {len(paper['qas'])} questions.",
              f"- Question `{q['question_id']}`: {q['question']}",
              f"- `qas[0].answers[0].answer.free_form_answer`: {a['free_form_answer']}",
              f"- Evidence entries: {len(a['evidence'])}. The first begins with “{a['evidence'][0].split('.')[0]}.”",
              "", "## Disposition", "", *[f"- {p}" for p in problems],
              "The approved split roles are train for development and official dev for final evaluation. Keep annotations separate from generator-visible text. Review missing body text, empty sections and answerable annotations without evidence before deciding eligibility or how to report coverage. No question manifest, tokenizer audit or model output was produced.", ""]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n", dir=REPORT.parent,
                                     delete=False) as output:
        output.write("\n".join(lines))
    Path(output.name).replace(REPORT)
    print(f"{status}: {REPORT.relative_to(ROOT)}")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
