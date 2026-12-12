"""Pilot-only recovery. No generation or retrieval calls."""
import sys,ctypes as ct,json,time,re,sqlite3,csv
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import step23 as r
from llm_interface import parse,judge,fingerprint,CFG
from experiment_log import transient
from common_document import require
from ctypes import wintypes as w
OUT=r.BASE/"recovery"
DB=OUT/"recovery.sqlite"
FAILED="daad1501dc3cd095d07959f4fb37a38d5ff65a80877e25329a016c30ae59e386"
LIMIT=1950000-511481
class Blob(ct.Structure):
    _fields_=[("size",w.DWORD),("data",ct.c_void_p)]
def protect(raw,decode=False):
    buf=ct.create_string_buffer(raw)
    src=Blob(len(raw),ct.addressof(buf))
    out=Blob()
    lib=ct.WinDLL("crypt32",use_last_error=True)
    fn=lib.CryptUnprotectData if decode else lib.CryptProtectData
    if not fn(ct.byref(src),None,None,None,None,1,ct.byref(out)):
        raise ct.WinError(ct.get_last_error())
    try:return ct.string_at(out.data,out.size)
    finally:ct.windll.kernel32.LocalFree(ct.c_void_p(out.data))
def diagnostic(data,exc,secrets):
    content=data.get("content")
    # Only assistant output blocks, never request headers or credentials.
    blocks=[{k:x[k] for k in ("type","text") if k in x} if isinstance(x,dict) else x for x in content] if isinstance(content,list) else content
    raw=json.dumps(blocks,ensure_ascii=True)
    for token in secrets:
        if token:raw=raw.replace(token,"[REDACTED]")
    raw=re.sub(r"(?i)(?:sk-|bearer +)[a-z0-9._=-]+","[REDACTED]",raw)
    error=type(exc).__name__+": "+str(exc)
    try:
        obj=json.loads(content[0]["text"])
        if isinstance(obj,dict):
            if isinstance(obj.get("justification"),str):error+="; justification_chars="+str(len(obj["justification"]))
            for key in ("correctness","completeness"):
                if type(obj.get(key))!=int or obj[key] not in range(5):error+="; invalid "+key
    except (KeyError,ValueError,TypeError,IndexError):pass
    return error,protect(raw.encode())
def baseline():
    pins=json.loads(r.j.pinned(OUT/"baseline.json","278e62697eb2621b1a14b47267ba831b63036edd1b3365fa36c72036e50c7c56"))
    for name,h in pins.items():r.j.pinned(r.ROOT/name,h)
    info=r.check(r.PILOT)
    require(info["committed_including_reservations_usd"]=="0.511481" and not info["pending_or_review"],"Ledger")
    r.phase="pilotscore"
    answers=r.read(r.PILOT/"generate.json")
    with (r.PILOT/"partial_metrics.csv").open() as f:meta={x["job"]:x for x in csv.DictReader(f)}
    docs={q.question_id:(q,d) for q,d in r.inputs(True)}
    refs={x["question_id"]:x for x in r.dev("data/dev/pilot/annotations/references.jsonl")}
    bodies={}
    order=r.blind_order(list(answers))
    require(len(order)==60 and set(order)==set(meta) and order[16]==FAILED,"Order")
    for k in order:
        x=meta[k]
        q,d=docs[x["question_id"]]
        require(k==fingerprint(["step23",True,r.j.VERSION,x["system"],q.question_id,int(x["cap"])]) and q.paper_id==x["paper_id"],"Join")
        gold=r.judge_gold(refs[q.question_id],{b.pointer:b.text for b in d.blocks})
        bodies[k]=judge(q.question,gold,answers[k])
    old={}
    for x in r.rows(r.PILOT/"attempts.sqlite","select * from attempts where role='judge' order by rowid"):
        k=x["job"]
        require(json.loads(x["metadata"])["prompt_sha256"]==fingerprint(bodies[k]),"Changed body")
        if x["state"]=="done":old[k]=json.loads(x["result"])
    require(set(old)==set(order[:16]) and meta[FAILED]["judge_status"]=="failed" and all(meta[k]["judge_status"]=="unattempted" for k in order[17:]),"Inventory")
    return meta,old,{k:bodies[k] for k in order[16:]}
def run(path,bodies,send,secrets=(),sleep=time.sleep):
    require((path==DB)==(send is r.wire.request),"Route")
    r.wire.LIMIT=LIMIT
    ledger=r.wire.Ledger(path,send)
    db=ledger.db
    try:
        db.execute("PRAGMA locking_mode=EXCLUSIVE")
        db.execute("CREATE TABLE IF NOT EXISTS ratings(seq INTEGER PRIMARY KEY,job TEXT,state TEXT,result TEXT,error TEXT,encrypted BLOB)")
        db.commit()
        require(db.execute("select count(*) from charges").fetchone()==db.execute("select count(*) from ratings").fetchone(),"Unresolved attempt")
        require(not db.execute("select 1 from charges where state!='accounted'").fetchone(),"Unaccounted")
        missing=streak=0
        for i,(k,body) in enumerate(bodies.items(),1):
            ledger.phase="judge"
            ledger.job=k
            history=db.execute("select r.state,c.body_hash from ratings r join charges c using(seq) where r.job=? order by seq",(k,)).fetchall()
            require(all(h==fingerprint(body) for _,h in history),"Changed request")
            state=history[-1][0] if history else "retry"
            n=len(history)
            maximum=1 if k==FAILED else CFG["max_attempts"]
            while state=="retry":
                require(n<maximum,"Retry limit")
                n+=1
                code,data,headers=ledger("judge",body,CFG["timeout_seconds"])
                require(code==200,"HTTP failure")
                result=error=encrypted=None
                try:
                    result=json.dumps(parse("judge",data))
                    state="done"
                except (KeyError,TypeError,ValueError,IndexError) as ex:
                    error,encrypted=diagnostic(data,ex,secrets)
                    state="retry" if data.get("stop_reason")=="end_turn" and n<maximum and n<=CFG["invalid_judge_retries"] else "missing"
                with db:
                    db.execute("insert into ratings values((select max(seq) from charges),?,?,?,?,?)",(k,state,result,error,encrypted))
                if state=="retry":sleep(2**(n-1))
            require(state in ("done","missing"),"State")
            streak=streak+1 if state=="missing" else 0
            missing+=int(state=="missing")
            print(i,"/",len(bodies),state,"pilot committed USD",(511481+ledger.committed())/1e6,flush=True)
            require(streak<2 and missing<3,"Systemic invalid results")
    finally:ledger.close()
if __name__=="__main__":
    require(sys.argv[1:]==["resume"],"Explicit resume required")
    _,_,bodies=baseline()
    keys=r.file_keys(r.KEYFILE)
    require(keys and len(bodies)==44,"Credentials or queue")
    r.step18_keys.read=keys.__getitem__
    try:
        protect(b"diagnostic readiness")
        run(DB,bodies,r.wire.request,tuple(keys.values()))
    finally:keys.clear()
    print("Recovery queue complete")
