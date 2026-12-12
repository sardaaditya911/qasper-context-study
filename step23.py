"""A01-R1. Fixed calibration check and separate pilot. No final-data path."""
import sys,json,statistics,tempfile,hashlib,math
from pathlib import Path
from decimal import Decimal
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT/"src"),str(ROOT),str(ROOT/"tests")]
import run_j3 as j, step18_transport as wire, step18_keys
from common_document import Question,Document,parse_record,require
from check_step18 import check,rows
from evaluation import answer_f1,judge_gold,gold_sets,observed,recall
from llm_interface import generator,judge,blind_order,fingerprint
from development_access import calibration_inputs
from audit_qasper_lengths import tokenizer
from j3_local import file_keys,KEYFILE
BASE=ROOT/"runs/step23"
VERIFY=BASE/"verify"
PILOT=BASE/"pilot"
phase="locked"
def guard(event,args):
    if event=="open" and isinstance(args[0],(str,Path)):
        p="/"+str(args[0]).lower().replace(chr(92),"/")
        if any(t in p for t in ["/data/eval/","/data/raw/","/outputs/qasper"]):raise PermissionError("Protected")
        if "/data/dev/pilot/" in p and not phase.startswith("pilot"):raise PermissionError("Pilot locked")
        if "/data/dev/" in p and "/annotations/" in p and not phase.endswith("score"):raise PermissionError("Annotations locked")
sys.addaudithook(guard)
def read(p):return json.loads(p.read_bytes())
def dev(name):
    m=j.pinned(ROOT/"runs/qasper-development/SHA256SUMS.txt","c769090b304c09579c2bd99425bfd257a2ed705c7595942f77c344d025667cda")
    pins={p:h for h,p in (line.split("  ") for line in m.decode().splitlines())}
    return [parse_record(x) for x in j.pinned(ROOT/name,pins[name]).splitlines()]
def inputs(pilot):
    if not pilot:return calibration_inputs("retrieval")
    qs=[Question.from_record(x) for x in dev("data/dev/pilot/inputs/questions.jsonl")]
    ds=[Document.from_record(x) for x in dev("data/dev/pilot/inputs/papers.jsonl")]
    docs={d.paper_id:d for d in ds}
    require(len(qs)==len(ds)==len(docs)==len({q.question_id for q in qs})==len({q.paper_id for q in qs})==10,"IDs")
    require(not set(docs).intersection(q.paper_id for q,d in calibration_inputs("retrieval")),"Split")
    return [(q,docs[q.paper_id]) for q in qs]
def limit(pilot):
    prior=0
    for p in (ROOT/"runs/step19/recalibration-v2",j.OUT):
        i=check(p)
        require(not i["pending_or_review"],"Prior reservations")
        prior+=int(Decimal(i["committed_including_reservations_usd"])*1000000)
    require(prior==106380,"Prior spend")
    return 1950000 if pilot else 950000-prior
def tasks_for(pilot):
    pairs=inputs(pilot)
    if not pilot:
        import csv
        with (ROOT/"runs/step17/calibration_coverage.csv").open() as f:
            a=[r for r in csv.DictReader(f) if r["system"]=="A" and r["cap"]=="2000"]
        ids={next(r["question_id"] for r in a if (r["recall"]=="NA")==flag) for flag in [True,False]}
        pairs=[(q,d) for q,d in pairs if q.question_id in ids]
    docs={q.question_id:(q,d) for q,d in pairs}
    caps=[1000,2000,4000] if pilot else [2000]
    enc=tokenizer()
    tasks={}
    for s in "AB":
        data=read(PILOT/s/"retrieval.json") if pilot else json.loads(j.pinned(ROOT/f"runs/system-{s.lower()}/retrieval.json",j.PINS[s]))
        for c in data["cases"]:
            qid=c["question_id"]
            if qid not in docs or c["cap"] not in caps:continue
            q,d=docs[qid]
            require(q.paper_id==d.paper_id==c["paper_id"] and 0<len(enc.encode_ordinary(c["evidence"]))==c["used"]<=c["cap"] and c["unused"]==c["cap"]-c["used"] and c["retrieval_ms"]>=0,"Evidence")
            observed(c,{b.pointer:b.text for b in d.blocks})
            k=fingerprint(["step23",pilot,j.VERSION,s,qid,c["cap"]])
            require(k not in tasks,"Duplicate")
            tasks[k]=(s,q,d,c)
    require(len(tasks)==(60 if pilot else 4),"Incomplete")
    return tasks
def run(folder,pilot,live):
    global phase
    phase="pilot" if pilot else "verify"
    require((folder==(PILOT if pilot else VERIFY))==live,"Route")
    wire.LIMIT=limit(pilot)
    folder.mkdir(exist_ok=True,parents=True)
    require((folder/"budget.sqlite").exists()==(folder/"attempts.sqlite").exists(),"Ledger pair")
    if (folder/"evaluate.json").exists():require((folder/"budget.sqlite").exists(),"Lost ledger")
    tasks=tasks_for(pilot)
    if live:
        for role in ("generator","judge"):
            code,v,_=wire.request(role)
            require(code==200 and v.get("id")==j.CFG[role]["model"],"Model unavailable")
        send=wire.request
    else:
        from test_step18 import fake as send
    ledger=wire.Ledger(folder/"budget.sqlite",send)
    journal=j.Experiment(folder/"attempts.sqlite",ledger)
    journal.mode="provider" if live else "mock"
    expected={}
    def call(k,role,args,ms=0):
        ledger.phase="generate" if role=="generator" else "judge"
        ledger.job=k
        body=(generator if role=="generator" else judge)(*args)
        expected[k,role]=fingerprint(body)
        result=journal.run(k,role,args,ms)
        print(role,len(expected),"of",2*len(tasks),"reserved/charged USD",ledger.committed()/1e6,flush=True)
        return result
    try:
        answers={k:call(k,"generator",(q.question,c["evidence"]),c["retrieval_ms"]) for k,(_,q,d,c) in sorted(tasks.items())}
        j.put(folder,"generate.json",answers)
        phase+="score"
        refs={r["question_id"]:r for r in dev("data/dev/"+("pilot" if pilot else "calibration")+"/annotations/references.jsonl")}
        require(len(refs)==10,"References")
        out=[]
        for k in blind_order(list(answers)):
            s,q,d,c=tasks[k]
            ref=refs[q.question_id]
            require(ref["paper_id"]==q.paper_id,"Paper")
            blocks={b.pointer:b.text for b in d.blocks}
            cov=recall(gold_sets(ref,blocks),observed(c,blocks),blocks)
            result=answer_f1([ref],{q.question_id:answers[k]})
            require(result["Missing predictions"]==0 and 0<=result["Answer F1"]<=1,"F1")
            rating=call(k,"judge",(q.question,judge_gold(ref,blocks),answers[k]))
            out.append(dict(job=k,system=s,question_id=q.question_id,paper_id=q.paper_id,cap=c["cap"],used=c["used"],unused=c["unused"],retrieval_ms=c["retrieval_ms"],answer=answers[k],answer_f1=result["Answer F1"],judgment=rating,**cov))
        for s,b in {(x["system"],x["cap"]) for x in out}:
            g=[x for x in out if (x["system"],x["cap"])==(s,b)]
            require(len(g)==(10 if pilot else 2) and (pilot or sum(x["recall"] is None for x in g)==1),"Cells")
            pred={x["question_id"]:x["answer"] for x in g}
            require(math.isclose(answer_f1([refs[q] for q in pred],pred)["Answer F1"],statistics.mean(x["answer_f1"] for x in g)),"Parity")
        info=check(folder)
        require(info["successful_jobs"]==len(expected) and not info["pending_or_review"] and not info["non_successful_attempts"] and ledger.committed()<=wire.LIMIT,"Ledger")
        for x in info["groups"]:require(not x["truncations"] and x["input_tokens"]>0 and x["output_tokens"]>0,"Usage")
        records=rows(folder/"budget.sqlite","select * from charges order by seq")
        require(len(records)==len(expected) and {(r["job"],r["role"]):r["body_hash"] for r in records}==expected,"Payloads")
        for r in records:require(r["state"]=="accounted" and r["elapsed_ms"]>=0 and r["charged"]<=r["reserved"],"Cost")
        j.put(folder,"evaluate.json",out)
        j.put(folder,"verified.json",dict(config=j.VERSION,live=live,ledger=info,digest=fingerprint(out)))
    finally:
        journal.close()
        ledger.close()
def released():
    v=read(VERIFY/"verified.json")
    current=check(VERIFY)
    require(current["stage_files"]==["generate","evaluate"] and v["ledger"]["stage_files"]==["generate"],"Unexpected stage inventory")
    require(v["live"] and v["config"]==j.VERSION and v["digest"]==fingerprint(read(VERIFY/"evaluate.json")) and v["ledger"]==dict(current,stage_files=["generate"]) and current["successful_jobs"]==8,"Verification missing")
if __name__=="__main__":
    stage=sys.argv[1:] 
    if stage==["offline"]:
        from unittest.mock import patch
        with tempfile.TemporaryDirectory(dir=ROOT/"work") as t,patch("socket.socket.connect",side_effect=AssertionError):
            run(Path(t),False,False)
    elif stage in (["verify"],["pilot"]):
        pilot=stage==["pilot"]
        if pilot:released()
        keys=file_keys(KEYFILE)
        if keys:step18_keys.read=keys.__getitem__
        try:run(PILOT if pilot else VERIFY,pilot,True)
        finally:
            if keys:keys.clear()
    else:raise SystemExit("Explicit phase required")
    print("PASS",stage[0])
