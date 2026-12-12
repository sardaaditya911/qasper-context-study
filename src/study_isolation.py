"""Windows parent locks using the validated Step 14 sharing policy."""
from contextlib import contextmanager,ExitStack
from pathlib import Path
import ctypes as ct
from ctypes import wintypes as w
import os,time
from common_document import require
ROOT=Path(__file__).resolve().parents[1]
@contextmanager
def holdout(stage,plan,path,initial=False):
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
    if stage not in ("retrieve","generate","judge"):
        yield ()
        return
    sentinel=ROOT/"work"/(path.name+".sentinel")
    sentinel.touch(exist_ok=True)
    files=[sentinel]
    if not plan["offline"]:
        for d in ("data/dev/calibration/annotations","data/dev/pilot/annotations","data/eval/annotations","data/raw"):
            files.extend(p for p in (ROOT/d).rglob("*") if p.is_file())
        files.extend((ROOT/"outputs").glob("QASPER*.zip"))
        if stage in ("generate","judge"):
            for d in ("data/dev/calibration/inputs","data/dev/pilot/inputs","data/eval/inputs"):
                files.extend(p for p in (ROOT/d).rglob("*") if p.is_file())
    if stage=="judge":
        files.extend(path/f for f in ["retrieve.sqlite","score.sqlite","generator.sqlite"])
        for f in ("retrieve","scores","generate"):
            if not initial:files.append(path/(f+".json"))
            if (path/(f+".initial.json")).exists():files.append(path/(f+".initial.json"))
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
