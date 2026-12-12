"""Resume the bound Step 26 run with bounded Windows snapshot-write retries."""
import sys, time, subprocess, json, hashlib
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import study
import release_ops
import socket

def dns_lookup(resolve, directory, *args, **kwargs):
    # Retry only the lookup itself. No HTTP request or socket send is repeated.
    for delay in (2, 5, 10, 20, 40, 60, None):
        try:
            return resolve(*args, **kwargs)
        except socket.gaierror as exc:
            if delay is None or exc.errno not in (11001, 11002):
                raise
            print("DNS lookup failed before connection, retry in", delay, "seconds", flush=True)
            time.sleep(delay)
            release_ops.pause(directory)

ORIGINAL = release_ops.publish
RUNNER = "73e1ac9d918a62e87a9f90a5536b5cea5b983239fa8ccda9260e7410e3b18cb3"
SNAPSHOTS = {"progress.json"} | {
    f"{role}.{kind}.json" for role in ("generator", "judge") for kind in ("counts", "status")
}

def publish(path, name, data):
    for attempt in range(9):
        try:
            return ORIGINAL(path, name, data)
        except PermissionError as exc:
            if name not in SNAPSHOTS or exc.winerror not in (5, 32, 33) or attempt == 8:
                raise
            time.sleep(min(0.05 * 2**attempt, 1.0))

def worker_command(cmd):
    study.require(cmd[:4] == [sys.executable, "-I", "-B", study.__file__]
                  and "--worker" in cmd and "--resume" in cmd, "Unexpected worker")
    return cmd[:3] + [str(Path(__file__).resolve())] + cmd[4:]

def run_worker(cmd, **kwargs):
    return subprocess.run(worker_command(cmd), **kwargs)

def prepare():
    study.require(hashlib.sha256(Path(study.__file__).read_bytes()).hexdigest() == RUNNER,
                  "Changed study runner")
    study.config()
    args, plan = study.options()
    study.require(args.resume and args.live and args.dataset == "final", "Resume only")
    active = ROOT / "runs/active"
    directory = active / ("live-" + study.fingerprint(plan)[:20])
    for f in (active / "binding-final.json", directory / "plan.json"):
        study.require(json.loads(f.read_bytes()) == plan, "Existing plan required")
    study.require((directory / "retrieve.seal").is_file(), "Missing retrieval seal")
    # Keep study.py and its plan identity intact. Apply the same I/O fix in each child.
    study.subprocess = SimpleNamespace(run=run_worker)
    release_ops.publish = publish
    if args.worker == "judge":
        # D080: reserve the entire unknown cost against BOTH dispatch limits.
        original_allowance = release_ops.allowance
        def net_allowance(funds, role, other):
            study.require(role == "judge", "Unexpected billing role")
            return original_allowance(funds, role, other) - 58716
        release_ops.allowance = net_allowance
        study.checked(ROOT/"src/judge_a02.py","b79b53135578d3eca4c871133569e51da3c24c97fc964f70b8388869d96bf6c5")
        import study_calls, judge_a02
        study_calls.parse = judge_a02.parse
        study_calls.Calls = judge_a02.AmendedCalls
        resolver = socket.getaddrinfo
        socket.getaddrinfo = lambda *a, **kw: dns_lookup(resolver, directory, *a, **kw)
    return directory

if __name__ == "__main__":
    prepare()
    study.main()
