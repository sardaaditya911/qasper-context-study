"""Input-only contracts for development. No sampler, retriever, prompt or API.
A trusted Windows parent must keep the context open for the whole offline check.
Children use the two fixed projections. No caller-provided data paths or pilot switch.
"""
from contextlib import contextmanager, ExitStack
import ctypes as ct
from ctypes import wintypes as w
from hashlib import sha256
from pathlib import Path
import os
import time

from common_document import Document, Question, parse_record, require

ROOT=Path(__file__).resolve().parents[1]
CFG="config/development.v1.json"
PIN="3749bdaf76902057173da7a49aa41894a1e237bc5eb3d51367a63f1f6c9db0b9"


def _read(name,expected):
    path=ROOT/name
    require(path.resolve(strict=True)==path and not path.is_symlink(),"Redirected input path")
    data=path.read_bytes()
    require(sha256(data).hexdigest()==expected,"Changed input")
    return data


def calibration_inputs(role):
    """Retrieval-side records include the paper. Generation-side values are text only.
    The latter contains no chosen evidence yet. No generation is performed.
    """
    require(role in ("retrieval","generation"),"Unknown input projection")
    cfg=parse_record(_read(CFG,PIN))
    def load(filename,cls):
        path="data/dev/calibration/inputs/"+filename+".jsonl"
        return tuple(cls.from_record(parse_record(v)) for v in
                     _read(path,cfg["input_digests"][path]).splitlines())
    qs=load("questions",Question)
    require(len(qs)==len({q.question_id for q in qs})==len({q.paper_id for q in qs})==10,"Question IDs")
    if role=="generation":
        return tuple(q.question for q in qs)
    docs={p.paper_id:p for p in load("papers",Document)}
    require(set(docs)=={q.paper_id for q in qs},"Unmatched paper")
    return tuple((q,docs[q.paper_id]) for q in qs)


def sensitive_files():
    """Deny raw sources, both evaluation directories, pilot and calibration labels,
    plus project data archives. Standard project layout only.
    """
    files=set()
    for name in ("data/raw","data/eval","data/dev/pilot","data/dev/calibration/annotations"):
        d=ROOT/name
        require(d.is_dir() and d.resolve()==d,"Missing or redirected data directory")
        files.update(p for p in d.rglob("*") if p.is_file() and p.name!=".gitkeep")
    files.update((ROOT/"outputs").glob("QASPER*.zip"))
    for key in ("data/eval/annotations/selection_manifest.json",
                "data/eval/annotations/evaluation_references.jsonl",
                "data/raw/qasper-train-dev-v0.3/qasper-dev-v0.3.json",
                "data/raw/qasper-train-dev-v0.3/qasper-train-v0.3.json",
                "data/raw/qasper-train-dev-v0.3.tgz",
                "data/dev/calibration/annotations/references.jsonl",
                "data/dev/pilot/inputs/questions.jsonl","data/dev/pilot/annotations/references.jsonl"):
        require(ROOT/key in files,"Protected asset missing")
    return sorted(files)


@contextmanager
def deny_sensitive_reads():
    """Windows exclusive read handles. A sharing conflict aborts before child startup.
    No permission or content changes. Never pass the handles to a child process.
    """
    if os.name!="nt":
        raise OSError("Windows file-share enforcement is required for this check")
    lib=ct.WinDLL("kernel32",use_last_error=True)
    open_file=lib.CreateFileW
    open_file.argtypes=[w.LPCWSTR,w.DWORD,w.DWORD,w.LPVOID,w.DWORD,w.DWORD,w.HANDLE]
    open_file.restype=w.HANDLE
    close=lib.CloseHandle
    close.argtypes=[w.HANDLE]
    close.restype=w.BOOL
    files=sensitive_files()
    with ExitStack() as stack:
        for p in files:
            require(p.resolve(strict=True)==p,"Redirected sensitive path")
            # New archives can briefly have an existing reader. Wait without
            # starting any consumer. A persistent conflict must fail closed.
            for attempt in range(21):
                handle=open_file(str(p),0x80000000,0,None,3,0x80,None)
                if handle!=w.HANDLE(-1).value:
                    break
                error=ct.get_last_error()
                if error!=32 or attempt==20:
                    raise ct.WinError(error)
                time.sleep(0.1)
            stack.callback(close,handle)
        yield tuple(files)
