"""Step 20 calibration only. Explicit confirmation required. No pilot or test switch."""
from pathlib import Path
import csv
import hashlib
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common_document import require
from development_access import calibration_inputs, deny_sensitive_reads, sensitive_files
from llm_interface import CFG, blind_order, fingerprint, generator, judge
from experiment_log import Experiment
import step18_transport as transport_v2
from step18_transport import Ledger, request

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"runs/step19/recalibration-v2"
ANCHORS=ROOT/"config/step19_anchors.v2.json"
STAGES=("anchors","generate","evaluate")
PINS={"A":"2434f18a5a562a6d02ef0bbc292f537002bcab6f8c668d762d8bd41af839094c",
      "B":"7b183ea4e318d59126e5f5c36df850f0f265911fdca8a2d80062969e86a8398f"}


def pinned(path,expected):
    raw=path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==expected,"Digest mismatch: "+path.name)
    return raw


def preflight():
    require(Path(sys.prefix).resolve()==ROOT/".venv","Use project Python")
    manifest=pinned(ROOT/"runs/step17/STEP17_SHA256SUMS.txt",
        "bf020f5eaefb04e16ed04f0fd0044b65031f818a810d9def814566d333a11433")
    for line in manifest.decode().splitlines():
        pin,path=line.split("  ")
        pinned(ROOT/path,pin)
    v2manifest=pinned(ROOT/"runs/step19/STEP19_SHA256SUMS.txt",
        "2c7176d9683236340b1922c8db6e67d92ed7c530b585d88bd1bc77963840082d")
    for line in v2manifest.decode().splitlines():
        pin,path=line.split("  ")
        pinned(ROOT/path,pin)
    for line in (ROOT/"runs/step19/preserved.sha256").read_text().splitlines():
        pin,path=line.split("  ")
        pinned(ROOT/path,pin)
    return json.loads(ANCHORS.read_bytes())["cases"]


# Dedicated process only. Shared request builders read this process-local dict.
preflight()
V2=json.loads((ROOT/"config/evaluation.v2.json").read_bytes())
require(V2["version"]=="step19-v2" and ROOT/V2["run_namespace"]==OUT,"V2 configuration")
CFG.clear()
CFG.update(V2)
transport_v2.LIMIT=950000  # USD 0.95 plus USD 0.05 headroom
VERSION=fingerprint(V2)


def review_gate(folder):
    data=(folder/"anchors.json").read_bytes()
    values=json.loads(data)
    require(len(values)==16 and len({r["category"] for r in values})==16,"Incomplete anchors")
    require(all(abs(x["observed"][k]-x["target"][k])<=1 for x in values for k in x["target"]),
            "Discrepancy exceeds one")
    require((folder/"reviewed.sha256").read_text().strip()==hashlib.sha256(data).hexdigest(),
            "Manual systematic error review required")


def conditions():
    """Build a private map. Only the two clean fields ever reach the generator."""
    pairs=calibration_inputs("retrieval")
    qs={q.question_id:q for q,_ in pairs}
    tasks={}
    for system,pin in PINS.items():
        cases=json.loads(pinned(ROOT/f"runs/system-{system.lower()}/retrieval.json",pin))["cases"]
        require(len(cases)==30,"Wrong count")
        for c in cases:
            q=qs[c["question_id"]]
            require(q.paper_id==c["paper_id"] and c["cap"] in (1000,2000,4000),"Unknown condition")
            k=fingerprint([VERSION,system,q.question_id,c["cap"]])
            tasks[k]=(system,q,c)
    require(len(tasks)==60,"Incomplete matched conditions")
    return tasks


def probe():
    paths=sensitive_files()
    require(len(paths)==22,"Unexpected isolation inventory")
    for p in paths:
        try:
            with p.open("rb"):
                raise ValueError("Protected path readable")
        except PermissionError:
            pass


def put(folder,name,content):
    path=folder/name
    data=(json.dumps(content,ensure_ascii=False,indent=2,allow_nan=False,sort_keys=True)+"\n").encode()
    if not path.exists():
        with path.open("xb") as f:
            f.write(data)
    require(path.read_bytes()==data,"Result differs")


def run_phase(stage,folder,transport,live=False):
    anchors=preflight()
    require(stage in STAGES,"Unknown stage")
    if live:
        require(folder==OUT and transport is request,"Unapproved route")
    else:
        require(transport is not request and folder!=OUT,"Mock path only")
    folder.mkdir(parents=True,exist_ok=True)
    for s in STAGES[:STAGES.index(stage)]:
        require((folder/(s+".json")).is_file(),"Previous stage missing")
    if stage!="anchors":
        review_gate(folder)
    require((folder/"budget.sqlite").exists()==(folder/"attempts.sqlite").exists(),"Missing ledger")
    if any(folder.glob("*.json")):
        require((folder/"budget.sqlite").exists(),"Ledger lost")
    ledger=Ledger(folder/"budget.sqlite",transport)
    journal=Experiment(folder/"attempts.sqlite",ledger)
    journal.mode="provider" if live else "mock"
    def call(phase,job,role,args,prior=0):
        ledger.phase,ledger.job=phase,job
        return journal.run(job,role,args,prior)
    try:
        if stage=="anchors":
            output=[]
            for a in sorted(anchors,key=lambda a:fingerprint([CFG["seed"],a["id"]])):
                value=call("anchor",fingerprint([VERSION,"anchor",a["category"]]),"judge",
                           (a["question"],a["alternatives"],a["candidate"]))
                output.append(dict(category=a["category"],observed=value,
                    target={k:a[k] for k in ("correctness","completeness")}))
        elif stage=="generate":
            with deny_sensitive_reads():
                probe()
                tasks=conditions()
                output={}
                for key in sorted(tasks):
                    system,q,c=tasks[key]
                    ans=call("generate",key,"generator",(q.question,c["evidence"]),c["retrieval_ms"])
                    output[key]=dict(question_id=q.question_id,system=system,cap=c["cap"],answer=ans)
                    print("Generated or resumed",len(output),flush=True)
                probe()
        else:
            # Separate process after generation. The judge sees no retrieval record.
            from evaluation import judge_gold,answer_f1,official
            protected=pinned(ROOT/"data/dev/calibration/annotations/references.jsonl",
                    "48f5cbcc744a9e94a14863e3699cbd9eeefa4f7e1ef2dccad514045ba0a87ee5")
            records=[json.loads(x) for x in protected.splitlines()]
            lookup={r["question_id"]:r for r in records}
            clean={q.question_id:(q,doc) for q,doc in calibration_inputs("retrieval")}
            require(set(clean)==set(lookup) and len(records)==10,"Calibration only")
            answers=json.loads((folder/"generate.json").read_bytes())
            expected={fingerprint([VERSION,s,qid,b]) for s in "AB" for qid in clean for b in (1000,2000,4000)}
            require(set(answers)==expected,"Wrong answer inventory")
            output=[]
            requests={}
            for key in blind_order(list(answers)):
                item=answers[key]
                qid=item["question_id"]
                require(key==fingerprint([VERSION,item["system"],qid,item["cap"]]),"Job mismatch")
                saved=journal.db.execute("SELECT result FROM attempts WHERE job=? AND role='generator' AND state='done'",
                                         (key,)).fetchone()
                require(saved and json.loads(saved[0])==item["answer"],"Changed answer")
                q,doc=clean[qid]
                require(lookup[qid]["paper_id"]==q.paper_id,"Reference mismatch")
                gold=judge_gold(lookup[qid],{b.pointer:b.text for b in doc.blocks})
                args=(q.question,gold,item["answer"])
                judge(*args)  # validate every blind payload before the first real assessment
                requests[key]=args
            for key,args in requests.items():
                item=answers[key]
                qid=item["question_id"]
                score=answer_f1([lookup[qid]],{qid:item["answer"]})["Answer F1"]
                value=call("judge",key,"judge",args)
                output.append(dict(**item,judgment=value,answer_f1=score,anonymous_id=key))
                print("Assessed or resumed",len(output),flush=True)
        put(folder,stage+".json",output)
        return output
    finally:
        print("Committed including unresolved reservations, USD", ledger.committed()/1e6,flush=True)
        ledger.close()
        journal.close()


