"""Offline QASPER v0.3 paper-length audit. No question-level records are emitted.

Run from project root with .venv/Scripts/python.exe -I -B src/audit_qasper_lengths.py
Run the same script with --charts using a Python with matplotlib for the two PNGs.
"""
import argparse
import csv
from hashlib import sha1, sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import statistics
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/raw/qasper-train-dev-v0.3/qasper-dev-v0.3.json"
OUT = ROOT / "runs/qasper-token-audit"
CSV = OUT / "qasper_paper_lengths.csv"
MANIFEST = OUT / "audit_manifest.json"
VOCAB = ROOT / "work/tokenizer-setup/o200k_base.tiktoken"
VOCAB_URL = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
DEV_HASH = "2ae7ee62a65b1c4225791c70de80c2aad4e8998cf1fd4f09a53103db4f21af93"
VOCAB_HASH = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
REGISTRY_HASH = "855caa8d58ba8e694d20a1bf1e9aba8e9ed4f11bbefec68dfb93e7ef677b15f9"
MODEL = "gpt-5.6-terra"
VIEWS = ("canonical", "plain", "markdown")
BUDGETS = (1000, 2000, 4000, 8000, 16000, 32000)
BANDS = ("[0,1000)", "[1000,2000]", "(2000,4000]", "(4000,8000]", "(8000,16000]", "(16000,+inf)")
SCHEMA = {
    "version": "qasper-length-v1",
    "encoding": "UTF-8 without BOM; LF; two LF between blocks; no terminal LF",
    "source": "title, abstract, ordered full section paths and paragraphs; omit blank source blocks",
    "plain": "[D:paper_id] title, [A] abstract, [Sn] heading or standalone marker, paragraphs, [Cn] caption",
    "markdown": "same as plain plus # title and level 2 + count of ::: heading prefixes",
    "markers": "1-based original section/caption positions. No escaping, content rewriting or inferred hierarchy.",
    "captions": "one block per nonblank source caption at end in original order, plain and Markdown only",
    "budget_tokens": BUDGETS, "ranges": BANDS, "binding": "length > cap",
    "quantile": "linear interpolation at (n-1)*p", "model": MODEL, "encoding_name": "o200k_base",
}
FIXTURE = {
    "title": "Title", "abstract": "Text", "full_text": [
        {"section_name": "Part ::: Detail", "paragraphs": ["A μm", "  ", "B\r\nC"]},
        {"section_name": None, "paragraphs": ["<|endoftext|>"]}],
    "figures_and_tables": [{"caption": "Table 1."}],
}
EXPECTED = {
    "canonical": "Title\n\nText\n\nPart ::: Detail\n\nA μm\n\nB\nC\n\n<|endoftext|>",
    "plain": "[D:demo] Title\n\n[A] Text\n\n[S1] Part ::: Detail\n\nA μm\n\nB\nC\n\n[S2]\n\n<|endoftext|>\n\n[C1] Table 1.",
    "markdown": "# [D:demo] Title\n\n[A] Text\n\n### [S1] Part ::: Detail\n\nA μm\n\nB\nC\n\n[S2]\n\n<|endoftext|>\n\n[C1] Table 1.",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def clean(text):
    return (text or "").replace("\r\n", "\n").replace("\r", "\n")


def render(pid, paper):
    """Construct matched views from the same source, preserving original array order."""
    bare, plain, markdown = [], [], []
    missing, blanks, caption_count = [], [], 0

    def add(text, marker="", level=0, caption=False):
        value = clean(text)
        if not value.strip():
            return
        if not caption:
            bare.append(value)
        block = f"{marker} {value}" if marker else value
        plain.append(block)
        markdown.append(("#" * level + " " if level else "") + block)

    add(paper["title"], f"[D:{pid}]", 1)
    add(paper["abstract"], "[A]")
    for n, section in enumerate(paper["full_text"], 1):
        name = clean(section["section_name"])
        if name.strip():
            add(name, f"[S{n}]", 2 + name.count(":::"))
        else:
            missing.append(n)
            plain.append(f"[S{n}]")
            markdown.append(f"[S{n}]")
        for pos, paragraph in enumerate(section["paragraphs"], 1):
            if not paragraph.strip():
                blanks.append(f"{n}.{pos}")
            add(paragraph)
    for n, figure in enumerate(paper["figures_and_tables"], 1):
        if figure["caption"].strip():
            caption_count += 1
        add(figure["caption"], f"[C{n}]", caption=True)
    views = {key: "\n\n".join(blocks) for key, blocks in zip(VIEWS, (bare, plain, markdown))}
    return views, {"missing_heading_positions": "|".join(map(str, missing)),
                   "blank_paragraph_positions": "|".join(blanks), "caption_count": caption_count}


def validate_views(pid, paper, views):
    """Reconstruct all three strings independently, stripping only generated formatting."""
    sections = paper["full_text"]
    source = [paper["title"], paper["abstract"]]
    tagged = [f"[D:{pid}] {paper['title']}", f"[A] {paper['abstract']}"]
    prefixes = ["# ", ""]
    for i, sec in enumerate(sections, 1):
        heading = sec["section_name"] or ""
        source.append(heading)
        tagged.append(f"[S{i}]" + (" " + heading if heading.strip() else ""))
        prefixes.append("#" * (1 + len(heading.split(":::"))) + " " if heading.strip() else "")
        for p in sec["paragraphs"]:
            if p.strip():
                source.append(p)
                tagged.append(p)
                prefixes.append("")
    for i, fig in enumerate(paper["figures_and_tables"], 1):
        if fig["caption"].strip():
            tagged.append(f"[C{i}] {fig['caption']}")
            prefixes.append("")
    require(views["canonical"] == "\n\n".join(clean(s) for s in source if s.strip()), pid)
    require(views["plain"] == clean("\n\n".join(tagged)), pid)
    require(views["markdown"] == clean("\n\n".join(a+b for a, b in zip(prefixes, tagged))), pid)
    for text in views.values():
        require("\r" not in text and not text.endswith("\n") and not text.startswith("\ufeff"), pid)


def tokenizer():
    import tiktoken
    from tiktoken import model
    require(platform.python_version() == "3.12.4" and version("tiktoken") == "0.14.0", "Runtime mismatch")
    require(digest(Path(model.__file__).read_bytes()) == REGISTRY_HASH, "Registry mismatch")
    require(model.encoding_name_for_model(MODEL) == "o200k_base", "Model mapping mismatch")
    data = VOCAB.read_bytes()
    require(digest(data) == VOCAB_HASH, "Vocabulary checksum mismatch")
    with tempfile.TemporaryDirectory(dir=VOCAB.parent) as tmp:
        (Path(tmp) / sha1(VOCAB_URL.encode()).hexdigest()).write_bytes(data)
        with patch.dict(os.environ, TIKTOKEN_CACHE_DIR=tmp), \
                patch("tiktoken.load.read_file", side_effect=RuntimeError("Network fetch disabled")):
            enc = tiktoken.encoding_for_model(MODEL)
    require(enc.name == "o200k_base", "Incorrect encoding")
    return enc


def count_papers():
    data = SOURCE.read_bytes()
    require(digest(data) == DEV_HASH, "Unexpected QASPER official dev file")
    require(render("demo", FIXTURE)[0] == EXPECTED, "Schema fixture mismatch")
    validate_views("demo", FIXTURE, EXPECTED)
    enc = tokenizer()
    papers = json.loads(data.decode("utf-8"))
    require(len(papers) == 281 and sum(len(p["qas"]) for p in papers.values()) == 1005, "Source totals")
    rows = []
    for pid in sorted(papers):
        raw = papers[pid]
        # Only the list length is used. Serializer receives no QA or annotator fields.
        paper = {k: raw[k] for k in ("title", "abstract", "full_text", "figures_and_tables")}
        views, positions = render(pid, paper)
        validate_views(pid, paper, views)
        require((views, positions) == render(pid, paper), f"Non-deterministic rendering: {pid}")
        row = {"paper_id": pid, "question_count": len(raw["qas"])}
        for key, text in views.items():
            ids = enc.encode_ordinary(text)
            require(enc.decode_bytes(ids) == text.encode("utf-8"), f"Round trip mismatch: {pid}/{key}")
            row[key] = len(ids)
            row[key + "_sha256"] = digest(text.encode("utf-8"))
        row["markdown_minus_plain"] = row["markdown"] - row["plain"]
        row["overhead_pct"] = round(100 * row["markdown_minus_plain"] / row["plain"], 6)
        row.update(positions)
        rows.append(row)
    require(digest(SOURCE.read_bytes()) == DEV_HASH, "Source changed")
    return rows


def describe(values):
    centiles = statistics.quantiles(values, n=100, method="inclusive")
    stats = [min(values), statistics.mean(values), statistics.median(values),
             centiles[74], centiles[89], centiles[94], max(values)]
    return dict(zip(("min", "mean", "median", "p75", "p90", "p95", "max"), stats))


def band(n):
    if n < 1000:
        return BANDS[0]
    for i, upper in enumerate(BUDGETS[1:-1], 1):
        if n <= upper:
            return BANDS[i]
    return BANDS[-1]


def totals(group):
    n, q = len(group), sum(r["question_count"] for r in group)
    return {"papers": n, "paper_pct": 100*n/281, "questions": q, "question_pct": 100*q/1005}


def summarize(rows):
    require(len(rows) == len({r["paper_id"] for r in rows}) == 281, "Paper reconciliation")
    require(sum(r["question_count"] for r in rows) == 1005, "Question reconciliation")
    results = {}
    for key in VIEWS:
        lengths = [r[key] for r in rows]
        bins = {b: totals([r for r in rows if band(r[key]) == b]) for b in BANDS}
        require(sum(g["papers"] for g in bins.values()) == 281 and
                sum(g["questions"] for g in bins.values()) == 1005, "Bin reconciliation")
        above, fit = {}, {}
        for cap in BUDGETS:
            above[cap] = totals([r for r in rows if r[key] > cap])
            fit[cap] = totals([r for r in rows if r[key] <= cap])
            for field, population in (("papers", 281), ("questions", 1005)):
                require(above[cap][field] + fit[cap][field] == population, "Cap reconciliation")
        for field in ("papers", "questions"):
            seq = [g[field] for g in fit.values()]
            require(seq == sorted(seq), "Non-monotone fit rates")
        results[key] = {"stats": describe(lengths), "above": above, "fit": fit, "bands": bins}
    capacity = {}
    for cap in sorted(set(BUDGETS) | {5000, 6000, 7000}):
        group = [r for r in rows if min(r[k] for k in VIEWS) > cap]
        capacity[cap] = {**totals(group), "at_most_two_per_paper": sum(min(2,r["question_count"]) for r in group),
                         "at_most_three_per_paper": sum(min(3,r["question_count"]) for r in group)}
    delta = [r["markdown_minus_plain"] for r in rows]
    overhead = {"tokens": describe(delta), "extra_tokens": sum(delta),
                "pooled_pct": 100*sum(delta)/sum(r["plain"] for r in rows),
                "mean_pct_by_paper": statistics.mean(100*r["markdown_minus_plain"]/r["plain"] for r in rows),
                "change_in_cap_status": {c: totals([r for r in rows if (r["plain"] > c) !=
                                                               (r["markdown"] > c)]) for c in BUDGETS}}
    return {"views": results, "above_in_all_three": capacity, "markdown_vs_plain": overhead}


def audit():
    rows = count_papers()
    summary = summarize(rows)
    OUT.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=OUT.parent) as tmp:
        path = Path(tmp)/CSV.name
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        meta = {"schema": SCHEMA, "fixture": FIXTURE, "expected_strings": EXPECTED,
                "runtime": {"python": platform.python_version(), "tiktoken": version("tiktoken")},
                "sha256": {"dev": DEV_HASH, "vocabulary": VOCAB_HASH, "registry": REGISTRY_HASH,
                           "script": digest(Path(__file__).read_bytes()), "csv": digest(path.read_bytes()),
                           "schema": digest(json.dumps(SCHEMA, sort_keys=True).encode()),
                           "study_template": digest((ROOT/"config/study.template.json").read_bytes())},
                "checks": "PASS: fixture, rendering parity, deterministic re-render, UTF-8 round trips, source and totals",
                **summary}
        target = Path(tmp)/MANIFEST.name
        target.write_text(json.dumps(meta, indent=2, ensure_ascii=False)+"\n", encoding="utf-8", newline="\n")
        path.replace(CSV)
        target.replace(MANIFEST)
    print("Verified 281 papers, 1005 associated questions and 843 complete evidence strings.")
    for k in VIEWS:
        print(k, summary["views"][k]["stats"])
    print("Strictly above cap in all three views:", summary["above_in_all_three"])
    print("Overhead:", summary["markdown_vs_plain"])


def charts():
    """Render charts using only the checked CSV and summary. This mode needs matplotlib."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    meta = json.loads(MANIFEST.read_bytes())
    require(digest(CSV.read_bytes()) == meta["sha256"]["csv"], "Unexpected CSV")
    with CSV.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    names = ["Canonical text", "Plain evidence", "Markdown evidence"]
    colors = ["#385B91", "#087D78", "#99501D"]
    navy, muted = "#102D46", "#405B6E"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": navy})
    fig, axes = plt.subplots(3, 1, figsize=(12.5, 7.45), sharex=True)
    fig.subplots_adjust(left=.06, right=.983, top=.84, bottom=.105, hspace=.39)
    fig.text(.022, .946, "Paper lengths across three representations", weight="bold", fontsize=19)
    fig.text(.022, .897, "281 papers per panel  /  Bar labels count papers in each 1,000-token interval.",
             color=muted, fontsize=12)
    for ax, k, name, color in zip(axes, VIEWS, names, colors):
        values = [int(r[k]) for r in rows]
        freq, edges, patches = ax.hist(values, bins=range(0, 24001, 1000), color=color,
                                      edgecolor="white", linewidth=1.1)
        require(sum(freq) == 281, "Histogram totals")
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#DFE7ED", linewidth=.75)
        ax.set(xlim=(0, 24000), ylim=(0, 79), yticks=[0, 20, 40, 60])
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=muted, labelsize=10)
        ax.set_title(name, loc="left", fontsize=12, color=color, weight="bold", pad=1)
        ax.set_title(f"Median  {statistics.median(values):,} tokens", loc="right", fontsize=11, color=muted, pad=1)
        ax.bar_label(patches, labels=[str(int(v)) if v else "" for v in freq], padding=1, fontsize=9.5)
    axes[-1].set_xticks(range(0, 24001, 2000), ["0"] + [f"{i}K" for i in range(2, 25, 2)])
    axes[-1].set_xlabel("Whole-paper tokens  ·  bins include their left edge and exclude their right edge",
                         color=muted, labelpad=10)
    fig.savefig(OUT/"paper_length_histogram.png", dpi=180, facecolor="white")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(12.5, 5.7))
    fig.subplots_adjust(left=.082, right=.987, top=.70, bottom=.08)
    fig.text(.022, .919, "How often does the whole paper exceed the budget?", weight="bold", fontsize=19)
    fig.text(.022, .846, "Each cell shows count and percentage. Darker shading indicates a larger share. Equality fits.",
             color=muted, fontsize=12)
    cmap = LinearSegmentedColormap.from_list("coverage", ["#F0F6FA", "#A7DCD7", "#147F7D", "#124058"])
    ax.set_xlim(0, 6.12)
    ax.set_ylim(6, 0)
    ax.axis("off")
    for i, cap in enumerate(BUDGETS):
        ax.text(-.1, i+.5, f"{cap//1000}K", ha="right", va="center", weight="bold", fontsize=12)
    for j, (amount, pct, title) in enumerate([("papers", "paper_pct", "Papers  /  281"),
                                                ("questions", "question_pct", "Associated questions  /  1,005")]):
        start = j*3.12
        ax.text(start+1.5, -.81, title, ha="center", fontsize=13, weight="bold")
        for offset, (k, label) in enumerate(zip(VIEWS, ("Canonical", "Plain", "Markdown"))):
            x = start + offset
            ax.text(x+.5, -.20, label, ha="center", color=muted, fontsize=11)
            for i, cap in enumerate(BUDGETS):
                cell = meta["views"][k]["above"][str(cap)]
                ratio = cell[pct] / 100
                ax.add_patch(plt.Rectangle((x+.008, i+.024), .984, .952, color=cmap(ratio), linewidth=0))
                ink = "white" if ratio > .56 else navy
                ax.text(x+.5, i+.37, f"{cell[amount]:,}", ha="center", va="center", weight="bold",
                        fontsize=13, color=ink)
                ax.text(x+.5, i+.73, f"{cell[pct]:.2f}%", ha="center", va="center", fontsize=10.5, color=ink)
    fig.savefig(OUT/"budget_exceedance.png", dpi=180, facecolor="white")
    plt.close(fig)
    print("Charts rendered using matplotlib", matplotlib.__version__)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--charts", action="store_true", help="Plot previously verified results only")
    args = parser.parse_args()
    if args.charts:
        charts()
    else:
        audit()
