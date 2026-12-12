"""Stage only pinned, compatible wheels from PyPI and verified BAAI ONNX assets."""
import concurrent.futures as ft
import argparse
import hashlib
from pathlib import Path
import sys
import urllib.parse
import urllib.request
import json
from pip._vendor.packaging.tags import sys_tags
from pip._vendor.packaging.utils import parse_wheel_filename

ROOT=Path(__file__).resolve().parents[1]
STAGE=ROOT/"work/system-a"
REV="5617a9f61b028005a4858fdac845db406aefb181"
PINS="""onnxruntime==1.20.1 tokenizers==0.21.4 numpy==2.2.6 coloredlogs==15.0.1
flatbuffers==25.2.10 packaging==25.0 protobuf==5.29.5 sympy==1.14.0 mpmath==1.3.0
humanfriendly==10.0 pyreadline3==3.5.4 huggingface-hub==0.30.2 filelock==3.18.0
fsspec==2025.3.2 PyYAML==6.0.2 tqdm==4.67.1 typing-extensions==4.13.2 colorama==0.4.6""".split()
ASSETS={"tokenizer.json":"6710678b12670bc442b99edc952c4d996ae309a7020c1fa0096dd245c2faf790",
        "model.onnx":"f84251230831afb359ab26d9fd37d5936d4d9bb5d1d5410e66442f630f24435b",
        "model.onnx_data":"1eebfb28493f67bba03ce0ef64bfdc7fc5a3bd9d7493f818bb1d78cd798416b4"}
ORDER={t:i for i,t in enumerate(sys_tags())}
TAGS=set(ORDER)


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def fetch(url,p,expected):
    p.parent.mkdir(parents=True,exist_ok=True)
    if not p.exists():
        tmp=p.with_suffix(p.suffix+".partial")
        with urllib.request.urlopen(url,timeout=180) as response,tmp.open("wb") as f:
            if not response.geturl().startswith("https://"):
                raise RuntimeError("HTTPS required")
            while data:=response.read(1<<20):
                f.write(data)
        if sha(tmp)!=expected:
            raise RuntimeError("Rejected checksum for "+p.name)
        tmp.rename(p)
    if sha(p)!=expected:
        raise RuntimeError("Staged file differs: "+p.name)
    print("Verified",p.name,p.stat().st_size,flush=True)


def wheel(pin):
    name,version=pin.split("==")
    with urllib.request.urlopen("https://pypi.org/pypi/"+name+"/"+version+"/json",timeout=45) as f:
        data=json.load(f)
    matches=[r for r in data["urls"] if r["packagetype"]=="bdist_wheel" and not r["yanked"]
             and parse_wheel_filename(r["filename"])[3]&TAGS]
    if not matches:
        raise RuntimeError("No compatible wheel for "+name)
    row=min(matches,key=lambda r:(min(ORDER[t] for t in parse_wheel_filename(r["filename"])[3]&TAGS),
                                  r["filename"]))
    if urllib.parse.urlsplit(row["url"]).hostname!="files.pythonhosted.org":
        raise RuntimeError("Untrusted origin")
    h=row["digests"]["sha256"]
    fetch(row["url"],STAGE/"wheels"/row["filename"],h)
    return pin+" --hash=sha256:"+h


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--wheels-only",action="store_true")
    parser.add_argument("--weights-only",action="store_true",
                        help="Manually fetch and verify just the external ONNX weights")
    args=parser.parse_args()
    if sys.version_info[:3]!=(3,12,4) or Path(sys.prefix).resolve()!=ROOT/".venv":
        raise RuntimeError("Use the approved project Python")
    if args.weights_only:
        name="model.onnx_data"
        fetch("https://huggingface.co/BAAI/bge-m3/resolve/"+REV+"/onnx/"+name,
              STAGE/REV/"onnx"/name,ASSETS[name])
        sys.exit(0)
    with ft.ThreadPoolExecutor(max_workers=5) as pool:
        pins=list(pool.map(wheel,PINS))
    lock=ROOT/"config/system_a_wheels.lock"
    payload=("\n".join(sorted(pins))+"\n").encode()
    if lock.exists() and lock.read_bytes()!=payload:
        raise RuntimeError("Published pins differ from the existing lock")
    if not lock.exists():
        with lock.open("xb") as f:
            f.write(payload)
    if not args.wheels_only:
        for name,h in ASSETS.items():
            fetch("https://huggingface.co/BAAI/bge-m3/resolve/"+REV+"/onnx/"+name,
                  STAGE/REV/"onnx"/name,h)
