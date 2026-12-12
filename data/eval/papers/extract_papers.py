"""Recover the selected QASPER document fields locally from the official archive."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import tarfile

archive = Path(sys.argv[1])
with archive.open("rb") as stream:
    digest = hashlib.file_digest(stream, "sha256").hexdigest()
if digest != "a28fdf966db827bcee3d873107d6b6669864fb7ca8fbf73a192f5e39191bdb5a":
    raise ValueError("Expected the official QASPER v0.3 train/dev archive")
with tarfile.open(archive, "r:gz") as source:
    member, = [m for m in source if m.isfile() and Path(m.name).name == "qasper-dev-v0.3.json"]
    data = json.load(source.extractfile(member))
with Path(__file__).with_name("papers_159.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
ids = [row["paper_id"] for row in rows]
if len(ids) != 159 or len(set(ids)) != 159 or any(data[r["paper_id"]]["title"] != r["paper_title"] for r in rows):
    raise ValueError("Paper index mismatch")
fields = ("title", "abstract", "full_text", "figures_and_tables")
papers = {p: {k: data[p][k] for k in fields} for p in ids}
with Path("papers_159.json").open("x", encoding="utf-8") as output:
    json.dump(papers, output, ensure_ascii=False)
print("Saved 159 papers to papers_159.json")
