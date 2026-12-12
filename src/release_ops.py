"""Release operations only. No dataset or provider reads at import."""
from pathlib import Path
import os,sys,json,sqlite3,hashlib,re,time
from decimal import Decimal
import step18_keys
from common_document import require
ROOT=Path(__file__).resolve().parents[1]
KEYFILE=ROOT/"secrets"/"step18.env"
NAMES={"generator":"OPENAI_API_KEY","judge":"ANTHROPIC_API_KEY"}


def parse_keys(data):
    """Parse only two literal key-value pairs. No interpolation or shell execution."""
    values={}
    for raw in data.splitlines():
        line=raw.strip()
        if not line or line.startswith("#"):
            continue
        name,sep,value=line.partition("=")
        name=name.strip()
        if not sep or name not in NAMES.values() or name in values:
            raise ValueError("Invalid credential file layout")
        values[name]=value.strip()
    if set(values)!=set(NAMES.values()):
        raise ValueError("Expected both fields")
    if not any(values.values()):
        return None
    for v in values.values():
        step18_keys.validate(v)
        if not re.fullmatch(r"[A-Za-z0-9_.=-]+",v):
            raise ValueError("Use a plain value without quotes")
    if len(set(values.values()))!=2:
        raise ValueError("Duplicate keys")
    return {role:values[name] for role,name in NAMES.items()}


def file_keys(path):
    if not path.exists():
        return None
    if (path.resolve()!=path or not path.is_file() or path.is_symlink() or
            path.stat().st_size>4096 or path.stat().st_nlink!=1):
        raise ValueError("Unexpected credentials path")
    return parse_keys(path.read_text(encoding="utf-8-sig"))


LIMIT=24_000_000
BUFFER=500_000
ROLES={"generator":"OpenAI","judge":"Anthropic"}
def credentials():
    env={role:os.environ.get(name) for role,name in NAMES.items()}
    if any(env.values()):
        require(all(env.values()) and len(set(env.values()))==2,"Incomplete environment")
        for v in env.values():step18_keys.validate(v)
        return env,"environment"
    keys=file_keys(KEYFILE)
    require(keys,"Local credentials unavailable")
    return keys,"local file"

def balances(path):
    funds={r:10_000_000 for r in ROLES}
    if (path/"funding.json").exists():
        events=json.loads((path/"funding.json").read_bytes())
        for e in events:
            require(e["role"] in funds and type(e["added"])==int and e["added"]>0,"Invalid funding")
            funds[e["role"]]+=e["added"]
    return funds

def allowance(funds,role,other):
    require(role in ROLES and 0<=other<=LIMIT,"Invalid provider accounting")
    return min(funds[role]-BUFFER,LIMIT-other)

def publish(path,name,data):
    p=path/name
    tmp=p.with_suffix(".writing")
    tmp.write_text(json.dumps(data,indent=2))
    os.replace(tmp,p)

def pause(path):
    if (path/"PAUSE").exists():
        raise SystemExit("Paused at safe boundary. No further dispatch.")

def checkpoint(path,stage,count):
    publish(path,"progress.json",dict(stage=stage,completed=count,utc=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())))
    pause(path)

def dispatch_check(path,client,body,stage):
    from step18_transport import reserve_amount
    role=client.role
    spent=client.ledger.committed()
    reservation=reserve_amount(role,body)
    import step18_transport as wire
    paused=spent+reservation>wire.LIMIT
    publish(path,role+".status.json",dict(provider=ROLES[role],completed=len(client.states),stage=stage,
        committed_micro_usd=spent,next_reservation_micro_usd=reservation,provider_dispatch_limit_micro_usd=wire.LIMIT,
        status="funding hold" if paused else "pre-dispatch"))
    pause(path)
    if paused:raise SystemExit("Funding hold before reservation. Check provider balance and overall limit.")

def status(path):
    print("Local ledger only. Amounts in USD. No model requests.")
    if not path.is_dir():
        print("No main run initialized.")
        return
    print("Pause requested:",(path/"PAUSE").exists())
    if (path/"progress.json").exists():print((path/"progress.json").read_text())
    funds=balances(path)
    for role,provider in ROLES.items():
        f=path/(role+".status.json")
        v=json.loads(f.read_bytes()) if f.exists() else {}
        print(provider,"confirmed funding",funds[role]/1e6,"committed at last snapshot",v.get("committed_micro_usd",0)/1e6,
              "last reservation",v.get("next_reservation_micro_usd",0)/1e6,v.get("status","not started"))
    print("Snapshots can lag an in-flight charge. Use the authoritative ledger when stopped.")

def topup(path,role,amount,receipt):
    require((path/"plan.json").is_file(),"No active plan")
    require(re.fullmatch(r"[0-9]{1,3}(?:[.][0-9]{1,2})?",amount) is not None,"Use confirmed USD deposit, two decimals max")
    added=int(Decimal(amount)*1_000_000)
    require(added>0,"Positive confirmed deposit only")
    f=path/"funding.json"
    events=json.loads(f.read_bytes()) if f.exists() else []
    require(re.fullmatch(r"[a-zA-Z0-9_-]{1,32}",receipt) and not receipt.startswith("sk-"),"Use a nonsecret unique local deposit label")
    require(all(x["label"]!=receipt for x in events),"Deposit label already recorded")
    events.append(dict(role=role,added=added,label=receipt,utc=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())))
    publish(path,"funding.json",events)
    print("Recorded confirmed deposit. No payment made. Overall dispatch limit remains USD 24.")

def verify_initial(path):
    def get(x):return json.loads((path/(x+".initial.json")).read_bytes())
    rows=get("retrieve")
    require(len(rows)==6 and len({x["question_id"] for x in rows.values()})==1 and
            {(x["system"],x["cap"]) for x in rows.values()}=={(s,b) for s in "AB" for b in (1000,2000,4000)},"Initial grid")
    require(all(set(get(x))==set(rows) for x in ["generate","scores","blind","judge"]),"Incomplete initial jobs")
    require(all(0<x["used"]<=x["cap"] and x["used"]+x["unused"]==x["cap"] for x in rows.values()),"Evidence limits")
    require(all(0<=x["answer_f1"]<=1 for x in get("scores").values()),"Invalid scoring output")
    from llm_interface import generator,judge,fingerprint,blind_order
    for role,db,stage in (("generator","generator","generate"),("judge","judge_calls","judge")):
        costs=get(stage+"_cost")
        results=get(stage)
        require(costs["jobs"]==6 and costs["input_tokens"]>0 and costs["output_tokens"]>0 and
                costs["committed"]>0 and costs["missing"]==sum(v is None for v in results.values()),"Technical accounting")
        require((path/(db+".sqlite")).exists(),"Missing initial ledger")
        con=sqlite3.connect((path/(db+".sqlite")).as_uri()+"?mode=ro",uri=True)
        try:
            events=con.execute("SELECT c.job,c.role,c.body_hash,c.state,c.reserved,c.charged,o.state,o.value FROM charges c LEFT JOIN outcome o USING(seq) ORDER BY c.seq LIMIT ?",(costs["attempts"],)).fetchall()
        finally:con.close()
        require(len(events)==costs["attempts"] and sum(e[5] for e in events)==costs["committed"],"Charge snapshot")
        require(list(dict.fromkeys(e[0] for e in events))==(sorted(rows) if role=="generator" else blind_order(list(rows))),"Order")
        final={}
        for k,r,h,state,res,fee,outcome,value in events:
            row=rows[k]
            body=generator(row["question"],row["evidence"]) if role=="generator" else judge(*get("blind")[k])
            require(role==r and h==fingerprint(body) and state=="accounted" and fee<=res and outcome in ("done","missing","retry"),"Initial payload")
            if outcome!="retry":
                require(k not in final,"Repeated initial success")
                final[k]=json.loads(value)
        require(final==results,"Initial ledger mismatch")
    require(get("judge_cost")["committed"]+get("generate_cost")["committed"]<=LIMIT,"Combined limit")

def control(args):
    import msvcrt
    from llm_interface import fingerprint
    require(args and args[0] in ("status","pause","credit","credentials"),"Unknown control")
    if args==["credentials"]:
        keys,source=credentials()
        print("Credential structure verified locally:",source,"both providers. No authentication request.")
        keys.clear()
        return
    base=ROOT/"runs/active"
    binding=base/"binding-final.json"
    if not binding.exists():
        require(args==["status"],"Live run not initialized")
        print("No main run initialized. No credentials read.")
        return
    plan=json.loads(binding.read_bytes())
    require(plan["dataset"]=="final" and not plan["offline"],"Unexpected binding")
    path=base/("live-"+fingerprint(plan)[:20])
    if args==["status"]:return status(path)
    if args==["pause"]:
        (path/"PAUSE").touch()
        print("Pause requested. Wait for the worker to finish its in-flight operation.")
        return
    require(len(args)==5 and args[0]=="credit" and args[1] in ROLES and args[4]=="--confirmed-deposit","Confirmed deposit required")
    with (path/"run.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
        topup(path,args[1],args[2],args[3])
