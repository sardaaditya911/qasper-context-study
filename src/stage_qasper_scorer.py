"""Fetch only the pinned official scoring program, never dataset splits."""
import hashlib
from pathlib import Path
from urllib.request import urlopen

REVISION = "afd0fb96bf78ce8cd8157639c6f6a6995e4f9089"
URL = f"https://raw.githubusercontent.com/allenai/qasper-led-baseline/{REVISION}/scripts/evaluator.py"
SHA = "781aba7cd8e524bef4f0a1b4bf3504e5b02cb1d8d5bf32a8f0a89dfa83e86bfe"
FILE = Path(__file__).resolve().parents[1]/"work/qasper-scorer/evaluator.py"


def check(data):
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Official scorer checksum failed")
    return data


if __name__ == "__main__":
    if not FILE.exists():
        with urlopen(URL, timeout=30) as source:
            data = check(source.read(100000))
        FILE.parent.mkdir(exist_ok=True, parents=True)
        with FILE.open("xb") as output:
            output.write(data)
    print(len(check(FILE.read_bytes())), SHA, REVISION)
