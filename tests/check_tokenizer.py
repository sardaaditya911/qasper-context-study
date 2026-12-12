"""Offline readiness check. Run with .venv/Scripts/python.exe -I tests/check_tokenizer.py."""
from hashlib import sha1, sha256
from importlib import metadata
import json
import os
from pathlib import Path
import platform
import site
import subprocess
import sys
import tempfile
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
VENV = ROOT / ".venv"
SETUP = ROOT / "work" / "tokenizer-setup"
VERSION = "0.14.0"
MODEL = "gpt-5.6-terra"
ENCODING = "o200k_base"
WHEEL = SETUP / "wheels" / "tiktoken-0.14.0-cp312-cp312-win_amd64.whl"
WHEEL_HASH = "087538c080e5ff421abd3a0785ed63c5111d06af98e6cd0d374dbe5969147ca3"
VOCAB = SETUP / "o200k_base.tiktoken"
VOCAB_URL = "https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken"
VOCAB_HASH = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
REPORT = ROOT / "runs" / "tokenizer-readiness" / "TOKENIZER_READINESS.json"
CASES = {
    "plain": "The sample contains five units.",
    "markdown": "# Title\n\n## Results\n\n- **Value**: 5\n\n[doc-1/s-2]",
    "unicode": "café / cafe\u0301 · पुणे · 中文 · μm · 🧪",
    "numbers": "000123 3.14159 -0.05% 1.2e-8 2,000 ²",
    "whitespace": "  start\tmiddle\r\n\nend \n",
    "special_like": "<|endoftext|> <|endofprompt|> <|literal-marker|>",
}


class Blocked(Exception):
    """A prerequisite for the requested checks is missing."""


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def worker():
    # The parent supplies a verified temporary cache. A cache miss must never fetch.
    import tiktoken
    from tiktoken.model import encoding_name_for_model

    require(encoding_name_for_model(MODEL) == ENCODING, "Exact model-name lookup mismatch")
    with patch("tiktoken.load.read_file", side_effect=RuntimeError("Uncached asset requested")):
        enc = tiktoken.encoding_for_model(MODEL)
    require(enc.name == ENCODING, "Unexpected loaded encoding")
    special = {enc.encode_single_token(t) for t in enc.special_tokens_set}
    result = {}
    for name, original in CASES.items():
        ids = enc.encode_ordinary(original)
        require(ids == enc.encode_ordinary(original), f"Repeat mismatch: {name}")
        require(ids == enc.encode(original, allowed_special=set(), disallowed_special=()),
                f"Ordinary-text encoding mismatch: {name}")
        require(not special.intersection(ids), f"Control token emitted: {name}")
        require(enc.decode(ids, errors="strict") == original, f"Text round trip failed: {name}")
        require(enc.decode_bytes(ids) == original.encode("utf-8"), f"Byte round trip failed: {name}")
        result[name] = {"input": original, "ids": ids, "count": len(ids), "round_trip": True}
    return result


def fresh_run(cache):
    env = {**os.environ, "TIKTOKEN_CACHE_DIR": str(cache)}
    run = subprocess.run([sys.executable, "-I", "-B", __file__, "--worker"], env=env,
                         capture_output=True, text=True, encoding="utf-8")
    if run.returncode:
        raise ValueError(run.stderr.strip() or "Tokenizer worker exited unsuccessfully")
    return json.loads(run.stdout)


def check(report):
    require(sys.version_info[:3] == (3, 12, 4), "Python version mismatch")
    require(Path(sys.prefix).resolve() == VENV.resolve() and sys.base_prefix != sys.prefix,
            "Run with the project virtual environment")
    require(not site.ENABLE_USER_SITE and "include-system-site-packages = false" in
            (VENV / "pyvenv.cfg").read_text().lower(), "Virtual environment is not isolated")
    require(all(Path(p).resolve().is_relative_to(VENV.resolve()) for p in sys.path
                if "site-packages" in p.lower()), "External site-packages found")
    report["checks"]["environment"] = "PASS"
    report["installed_distributions"] = dict(sorted(
        (d.metadata["Name"], d.version) for d in metadata.distributions()))
    if not WHEEL.is_file():
        raise Blocked(f"Official wheel missing at {WHEEL.relative_to(ROOT).as_posix()}")
    report["wheel_sha256_observed"] = sha(WHEEL)
    require(report["wheel_sha256_observed"] == WHEEL_HASH, "Wheel SHA-256 mismatch")
    report["checks"]["wheel"] = "PASS"
    try:
        dist = metadata.distribution("tiktoken")
    except metadata.PackageNotFoundError as exc:
        raise Blocked("Verified wheel is present; tiktoken is not installed in .venv") from exc
    require(dist.version == VERSION, "Installed tiktoken version mismatch")
    with ZipFile(WHEEL) as wheel:
        for member in wheel.namelist():
            if member.startswith(("tiktoken/", "tiktoken_ext/")) and not member.endswith("/"):
                require(dist.locate_file(member).read_bytes() == wheel.read(member),
                        f"Installed package differs from official wheel: {member}")
    subprocess.run([sys.executable, "-I", "-m", "pip", "--disable-pip-version-check", "check"],
                   check=True, capture_output=True, text=True)
    report["checks"]["installed_package_and_dependencies"] = "PASS"
    from tiktoken.model import encoding_name_for_model
    report["resolved_name"] = encoding_name_for_model(MODEL)
    require(report["resolved_name"] == ENCODING, "Exact model-name lookup mismatch")
    report["checks"]["model_lookup"] = "PASS"
    if not VOCAB.is_file():
        raise Blocked(f"Official vocabulary missing at {VOCAB.relative_to(ROOT).as_posix()}")
    data = VOCAB.read_bytes()
    report["vocabulary_sha256_observed"] = sha256(data).hexdigest()
    require(report["vocabulary_sha256_observed"] == VOCAB_HASH, "Vocabulary SHA-256 mismatch")
    report["checks"]["vocabulary"] = "PASS"
    with tempfile.TemporaryDirectory(dir=SETUP) as temp:
        cache = Path(temp)
        (cache / sha1(VOCAB_URL.encode()).hexdigest()).write_bytes(data)
        first = fresh_run(cache)
        report["checks"]["synthetic_round_trips"] = "PASS"
        require(fresh_run(cache) == first, "Token IDs or counts changed between fresh processes")
    report["checks"]["fresh_process_reproducibility"] = "PASS"
    report["fixtures"] = first


def main():
    steps = ("environment", "wheel", "installed_package_and_dependencies", "model_lookup",
             "vocabulary", "synthetic_round_trips", "fresh_process_reproducibility")
    report = {"model": MODEL, "expected_encoding": ENCODING, "python": platform.python_version(),
              "interpreter": sys.executable, "script_sha256": sha(Path(__file__)),
              "wheel_sha256_expected": WHEEL_HASH, "vocabulary_sha256_expected": VOCAB_HASH,
              "checks": dict.fromkeys(steps, "NOT RUN")}
    try:
        check(report)
        report["status"] = "PASS"
    except Blocked as exc:
        report.update(status="BLOCKED", reason=str(exc))
    except Exception as exc:
        report.update(status="FAIL", reason=f"{type(exc).__name__}: {exc}")
        for step, status in report["checks"].items():
            if status == "NOT RUN":
                report["checks"][step] = "FAIL"
                break
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n",
                                     dir=REPORT.parent, delete=False) as out:
        json.dump(report, out, indent=2, ensure_ascii=False)
        out.write("\n")
    Path(out.name).replace(REPORT)
    print(report["status"], report.get("reason", ""), REPORT.relative_to(ROOT))
    return {"PASS": 0, "BLOCKED": 2, "FAIL": 1}[report["status"]]


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        print(json.dumps(worker(), ensure_ascii=True))
    else:
        sys.exit(main())
