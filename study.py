"""One controlled entry point. No release is authorized by Step 25."""
import argparse,hashlib,json,os,sqlite3,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from common_document import require
from llm_interface import CFG,canonical,fingerprint,blind_order,generator,judge
from study_data import checked

LOCK="8b4c5c0782e3b200d9d655c15e95a4f492e1f2432cdef7b259515427c9d2b4d0"
RELEASE_FILE=ROOT/"config/study.release.json"  # no command-line release override
STAGES=["retrieve","generate","score","judge","analyze"]
def config():
    pins=json.loads(checked(ROOT/"config/step25.lock.json",LOCK))
    for p,h in pins.items():checked(ROOT/p,h)
    study=json.loads((ROOT/"config/study.a01.json").read_bytes())
    CFG.clear()
    CFG.update(json.loads((ROOT/study["protocol"]).read_bytes()))
    require(CFG["version"]=="g2-j3" and study["evaluation"]["judge_required"],"Protocol")
    require(Path(sys.prefix).resolve()==ROOT/".venv" and sys.version_info[:3]==(3,12,4),"Project Python")
    return study
def options():
    p=argparse.ArgumentParser()
    p.add_argument("--dataset",choices=["calibration","pilot","final"],required=True)
    p.add_argument("--system",choices=["A","B","both"],default="both")
    p.add_argument("--budget",choices=["1000","2000","4000","all"],default="all")
    p.add_argument("--limit",type=int)
    p.add_argument("--resume",action="store_true")
    m=p.add_mutually_exclusive_group(required=True)
    m.add_argument("--dry-run","--offline",action="store_true")
    m.add_argument("--live",action="store_true")
    p.add_argument("--initial",action="store_true",help=argparse.SUPPRESS)
    p.add_argument("--worker",choices=STAGES,help=argparse.SUPPRESS)
    p.add_argument("--interrupt",choices=STAGES,help=argparse.SUPPRESS)
    a=p.parse_args()
    n=200 if a.dataset=="final" else 10
    if a.limit is not None:require(a.dataset!="final" and 1<=a.limit<=10,"Development limit only")
    if a.dataset=="final":require(a.system=="both" and a.budget=="all","Full final grid only")
    plan=dict(dataset=a.dataset,n=a.limit or n,systems=list("AB" if a.system=="both" else a.system),
              caps=[1000,2000,4000] if a.budget=="all" else [int(a.budget)],offline=a.dry_run,
              lock=LOCK,protocol=fingerprint(CFG),runner=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    require(not a.initial or (a.live and a.worker and a.worker!="analyze"),"Internal launch stage only")
    if a.live:
        require(a.dataset=="final","No live development releases")
        release=json.loads(RELEASE_FILE.read_bytes())
        require(not a.interrupt and release.get("authorized") is True and
                release.get("plan")==fingerprint(plan) and release.get("i17_resolved") is True and
                release.get("balances_reconfirmed") is True and release.get("known_requirement_conflict") is False and
                release.get("academic_basis")=="researcher_statement_20261208" and
                release.get("supervisor_confirmed") is False and release.get("ethics_cleared") is False,
                "Live release locked")
        require(type(release["micro_usd"]) is int and release["micro_usd"]==24000000 and release["ceiling_micro_usd"]==25000000,"Unapproved ceiling")
    plan["ceiling"]=25000000 if a.dry_run else release["micro_usd"]
    return a,plan

def guard(stage,path,plan):
    # Guard before loading any dataset. Each child receives one role.
    base=ROOT/"data"/("eval" if plan["dataset"]=="final" else "dev/"+plan["dataset"])
    allow=set()
    if not plan["offline"] and stage in ("retrieve","score"):
        allow={base/"inputs"/x for x in ("questions.jsonl","papers.jsonl")}
        if stage=="score":allow.add(base/"annotations"/("evaluation_references.jsonl" if plan["dataset"]=="final" else "references.jsonl"))
    files={"retrieve":["retrieve"],"generate":["retrieve","generate","generator"],
           "score":["retrieve","generate","score","blind","scores"],"judge":["blind","judge","judge_calls","generate_cost"],
           "analyze":["scores","judge","analysis","generate_cost","judge_cost"]}[stage]
    files.extend([stage+"_cost","PAUSE","progress","funding"])
    if stage=="generate":files.append("judge_cost")
    if stage=="judge":files.append("generator_cost")
    def audit(event,args):
        if event=="socket.connect" and (plan["offline"] or stage not in ("generate","judge")):raise PermissionError("Network denied")
        if event not in ("open","sqlite3.connect") or not isinstance(args[0],(bytes,str,Path)):return
        raw=os.fsdecode(args[0])
        if raw.startswith("file:"):raise PermissionError("URI denied")
        p=Path(os.path.abspath(raw))
        if p.is_relative_to(ROOT/"data") and p not in allow:raise PermissionError("Data denied")
        if p.is_relative_to(ROOT/"secrets") or p.is_relative_to(ROOT/"outputs") or p.suffix==".env":raise PermissionError("Private")
        if p==ROOT/"runs/qasper-development/SHA256SUMS.txt" and stage in ("retrieve","score") and not plan["offline"]:return
        if p.is_relative_to(ROOT/"runs") and not (p.parent==path and p.name.split(".")[0] in files):
            raise PermissionError("Stage denied")
    sys.addaudithook(audit)
    for forbidden in [path/"other.private",ROOT/"secrets"/"test.env",ROOT/"data"/"blocked"/"probe"]:
        try:forbidden.open("rb")
        except PermissionError:continue
        raise ValueError("Isolation failure")
    if stage in ("retrieve","generate","judge"):
        # The parent holds this sentinel with share mode zero, independently of Python audit hooks.
        try:(ROOT/"work"/(path.name+".sentinel")).open("rb")
        except PermissionError:pass
        else:raise ValueError("OS isolation absent")
        for f in [base/"annotations"/"probe",path/"scores.json"]:
            try:f.open("rb")
            except PermissionError:continue
            raise ValueError("Reference accessible")

def save(p,value):
    data=canonical(value).encode()
    if not p.exists():
        temp=p.with_suffix(".tmp")
        temp.write_bytes(data)
        temp.replace(p)
    require(p.read_bytes()==data,"Checkpoint mismatch "+p.name)

class Store:
    def __init__(self,p,interrupt,offline):
        self.db=sqlite3.connect(p)
        if offline:
            self.db.execute("PRAGMA journal_mode=WAL")
            self.db.execute("PRAGMA synchronous=NORMAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS items(k TEXT PRIMARY KEY, raw TEXT, digest TEXT)")
        self.interrupt=interrupt
        self.all={}
        for k,raw,h in self.db.execute("SELECT * FROM items"):
            require(fingerprint([k,raw])==h,"Checkpoint integrity")
            self.all[k]=json.loads(raw)
    def has(self,k):return k in self.all
    def put(self,k,v):
        raw=canonical(v)
        with self.db:self.db.execute("INSERT INTO items VALUES(?,?,?)",(k,raw,fingerprint([k,raw])))
        self.all[k]=v
        if hasattr(self,"on_save"):self.on_save(len(self.all))
        if self.interrupt:raise SystemExit(75)

def worker(a,plan,path,study):
    stage=a.worker
    guard(stage,path,plan)
    stop=a.interrupt==stage
    import release_ops as ops
    suffix=".initial.json" if a.initial else ".json"
    def get(name):return json.loads((path/(name+suffix)).read_bytes())
    def put(name,v):save(path/(name+suffix),v)
    n=plan["n"]*len(plan["systems"])*len(plan["caps"])
    if a.initial:n=6
    if a.live:ops.pause(path)
    if stage=="retrieve":
        from study_data import retrieve
        store=Store(path/"retrieve.sqlite",stop,plan["offline"])
        if a.live:store.on_save=lambda count:ops.checkpoint(path,stage,count)
        first=retrieve(plan,study,store,a.initial)
        cases={row["job"]:row for group in store.all.values() for row in group["cases"]}
        if a.initial:cases={k:c for k,c in cases.items() if c["question_id"]==first}
        require(len(cases)==n,"Retrieval inventory")
        store.db.close()
        put(stage,cases)
    elif stage in ("generate","judge"):
        from study_calls import Calls,mock_transport
        import step18_transport as wire
        generating=stage=="generate"
        role="generator" if generating else "judge"
        data=get("retrieve" if generating else "blind")
        require(len(data)==n,"Call inventory")
        keys=sorted(data) if generating else blind_order(list(data))
        remaining=plan["ceiling"]-(0 if generating else get("generate_cost")["committed"])
        if a.live:
            if generating and not a.initial:
                other=json.loads((path/"judge_cost.initial.json").read_bytes())["committed"]
            else:other=plan["ceiling"]-remaining
            remaining=ops.allowance(ops.balances(path),role,other)
        secrets=[]
        if plan["offline"]:
            def send(role,body,timeout):
                code,response,headers=mock_transport(role,body,timeout)
                if role=="judge" and (idx in (1,6) or (idx==3 and not client.history[k])):
                    response["content"][0]["text"]="{"
                return code,response,headers
        else:
            import step18_keys
            token=os.environ.pop(CFG[role]["credential_env"])
            step18_keys.validate(token)
            secrets=[token]
            step18_keys.read=lambda name:{role:token}[name]
            send=wire.request
        db=path/("generator.sqlite" if generating else "judge_calls.sqlite")
        require(db.exists() or not (path/(stage+".started")).exists(),"Missing payment ledger")
        client=Calls(db,role,send,remaining,secrets,offline=plan["offline"])
        if a.live:
            client.before_dispatch=lambda caller,body:ops.dispatch_check(path,caller,body,stage)
        save(path/(stage+".started"),plan)
        values={}
        for idx,k in enumerate(keys):
            x=data[k]
            body=generator(x["question"],x["evidence"]) if generating else judge(*x)
            values[k]=client.run(k,body)
            if a.live:
                ops.publish(path,role+".counts.json",dict(terminal=len(client.states),
                    retries=sum(max(0,len(v)-1) for v in client.history.values()),
                    missing=client.states.count("missing")))
                ops.publish(path,role+".status.json",dict(committed_micro_usd=client.ledger.committed(),status="checkpointed"))
                ops.checkpoint(path,stage,len(client.states))
            if stop and idx==min(4,len(keys)-1):raise SystemExit(75)
        put(stage+"_cost",client.finish(keys))
        put(stage,values)
    elif stage=="score":
        from study_data import score
        from evaluation import answer_f1
        from statistics import mean
        import math
        cases,answers=get("retrieve"),get("generate")
        require(len(cases)==n and cases.keys()==answers.keys(),"Score pair")
        store=Store(path/"score.sqlite",stop,plan["offline"])
        if a.live:store.on_save=lambda count:ops.checkpoint(path,stage,count)
        gold=score(plan,study,cases,answers,store)
        require(store.all.keys()==cases.keys(),"Score inventory")
        for s in plan["systems"]:
            for b in plan["caps"]:
                g={c["question_id"]:k for k,c in cases.items() if c["system"]==s and c["cap"]==b}
                preds={q:answers[k] for q,k in g.items()}
                full=answer_f1([gold[q] for q in g],preds)
                require(len(g)==(1 if a.initial else plan["n"]) and not full["Missing predictions"] and math.isclose(
                    full["Answer F1"],mean(store.all[k]["answer_f1"] for k in g.values())),"F1 mismatch")
        store.db.close()
        put("blind",{k:v["blind"] for k,v in store.all.items()})
        put("scores",{k:dict(**{f:c[f] for f in ("paper_id","question_id","system","cap","retrieval_ms","used","unused")},
                 **{f:x for f,x in store.all[k].items() if f!="blind"}) for k,c in cases.items()})
    else:
        from study_analysis import analyze
        scores,ratings=get("scores"),get("judge")
        require(scores.keys()==ratings.keys(),"Missing terminal state")
        for k,row in scores.items():
            for f in ("correctness","completeness"):row[f]=(ratings[k] or {}).get(f)
        if stop:raise SystemExit(75)
        result=analyze(list(scores.values()),plan,study["evaluation"]["bootstrap"])
        result.update(plan=plan,generation=get("generate_cost"),judging=get("judge_cost"))
        put("analysis",result)

def main():
    study=config()
    a,plan=options()
    path=ROOT/"runs"/"active"/(("mock-" if plan["offline"] else "live-")+fingerprint(plan)[:20])
    if a.worker:
        require(json.loads((path/"plan.json").read_bytes())==plan,"Unbound worker")
        return worker(a,plan,path,study)
    import msvcrt
    from study_isolation import holdout
    path.mkdir(parents=True,exist_ok=True)
    require(path.resolve()==path,"Redirected checkpoint")
    with (path/"run.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        require(a.resume or not (path/"plan.json").exists(),"Use --resume")
        if a.live:
            if (path.parent/"binding-final.json").exists():
                require((path/"plan.json").is_file(),"Existing binding without checkpoint. Reconcile first.")
            # One run per authorized dataset. A changed plan cannot silently start over.
            save(path.parent/("binding-"+a.dataset+".json"),plan)
        save(path/"plan.json",plan)
        print("SYNTHETIC ONLY" if a.dry_run else "AUTHORIZED",path,flush=True)
        import release_ops as ops
        if a.live:
            require(a.resume or not (path/"PAUSE").exists(),"Pause pending")
            if a.resume and (path/"PAUSE").exists():(path/"PAUSE").unlink()
            keys,source=ops.credentials()
            # Only after the release gates, verify the protected manifest before any calls.
            for section,kind in (("protected_evaluation_only","manifest"),("inputs","questions"),
                                 ("inputs","papers"),("protected_evaluation_only","references")):
                item=study[section][kind]
                checked(ROOT/item["path"],item["sha256"])
            # Only the main release runs an initial subset. Same databases and immutable condition IDs.
        def launch(s,initial=False):
            env={k:v for k,v in os.environ.items() if not any(x in k.upper() for x in ("TOKEN","KEY","PASSWORD","SECRET"))}
            if a.live:
                ops.pause(path)
                if s in ("generate","judge"):
                    role="generator" if s=="generate" else "judge"
                    env[CFG[role]["credential_env"]]=keys[role]
            cmd=[sys.executable,"-I","-B",__file__,*sys.argv[1:],"--worker",s]
            if initial:cmd.append("--initial")
            with holdout(s,plan,path,initial):
                ret=subprocess.run(cmd,env=env,cwd=ROOT)
            if ret.returncode:raise SystemExit(ret.returncode)
        if a.live:
            for s in STAGES[:-1]:
                marker=path/(s+".initial.seal")
                files={"retrieve":["retrieve"],"generate":["generate","generate_cost"],"score":["scores","blind"],"judge":["judge","judge_cost"]}[s]
                if not marker.exists():
                    require(not any((path/(stage+".seal")).exists() for stage in STAGES),"Lost initial seal")
                    launch(s,True)
                save(marker,{x:hashlib.sha256((path/(x+".initial.json")).read_bytes()).hexdigest() for x in files})
            ops.verify_initial(path)
            print("Technical stage verified. Initial jobs count toward the full grid.",flush=True)
        for s in STAGES:
            # When a previous stage has been sealed, validate its exact files on resume.
            seal=path/(s+".seal")
            def snapshot():
                names={"retrieve":["retrieve.json","retrieve.sqlite"],
                       "generate":["generate.json","generator.sqlite","generate_cost.json"],
                       "score":["scores.json","blind.json","score.sqlite"],
                       "judge":["judge.json","judge_calls.sqlite","judge_cost.json"],
                       "analyze":["analysis.json"]}[s]
                return {name:hashlib.sha256((path/name).read_bytes()).hexdigest() for name in names}
            if seal.exists():
                require(json.loads(seal.read_bytes())==snapshot(),"Changed sealed output")
                print(s,"checkpoint verified",flush=True)
                continue
            require(not any((path/(z+".seal")).exists() for z in STAGES[STAGES.index(s)+1:]),"Lost seal")
            launch(s)
            save(seal,snapshot())
            print(s,"verified",flush=True)
        if a.live:ops.checkpoint(path,"complete",1200)
def monitor():
    import time
    binding=ROOT/"runs/active/binding-final.json"
    if not binding.exists():
        print("No main run initialized.")
        return
    plan=json.loads(binding.read_bytes())
    require(plan["dataset"]=="final" and not plan["offline"],"Unexpected binding")
    path=binding.parent/("live-"+fingerprint(plan)[:20])
    def snapshot(name):
        p=path/(name+".json")
        return json.loads(p.read_bytes()) if p.exists() else {}
    progress=snapshot("progress")
    elapsed=int(time.time()-(path/"run.lock").stat().st_ctime)
    print("Stage",progress.get("stage","starting"),"last checkpoint UTC",progress.get("utc","pending"),
          "elapsed including pauses",f"{elapsed//3600}:{elapsed//60%60:02}:{elapsed%60:02}",
          "pause requested",(path/"PAUSE").exists())
    for role,label in (("generator","OpenAI"),("judge","Anthropic")):
        counts=snapshot(role+".counts")
        status=snapshot(role+".status")
        done=counts.get("terminal",0)
        print(label,"terminal",done,"committed USD",format(status.get("committed_micro_usd",0)/1e6,".6f"),
              "retries",counts.get("retries",0),"terminal failures (missing)",counts.get("missing",0),
              status.get("status","waiting"))
    print(f"Conditions through judging {done}/1200 | remaining {1200-done} | {done/12:.2f}%")
    print("Snapshots lag in-flight work. Fatal errors appear in the launch terminal. Only stage complete confirms analysis.")

if __name__=="__main__":
    if sys.argv[1:]==["--control","monitor"]:
        monitor()
    elif sys.argv[1:2]==["--control"]:
        from release_ops import control
        control(sys.argv[2:])
    else:main()

