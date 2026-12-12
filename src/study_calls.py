"""One reservation per attempt, one terminal result per blinded job."""
import json,time
from decimal import Decimal,ROUND_CEILING
import step18_transport as wire
from common_document import require
from llm_interface import CFG,parse,canonical,fingerprint
from flight_diagnostics import diagnostic

def systemic(states):
    # Approved for the 1,200-assessment run. Include missing jobs, never retries.
    return (states[-3:]==["missing"]*3 or
            len(states)>=50 and states[-50:].count("missing")>=8 or
            len(states)>=200 and states.count("missing")/len(states)>=0.10)

class Calls:
    def __init__(self,path,role,send,limit,secrets=(),pause=time.sleep,offline=False):
        self.role,self.secrets,self.pause=role,secrets,pause
        wire.LIMIT=limit
        self.ledger=wire.Ledger(path,send)
        self.ledger.phase={"generator":"generate","judge":"judge"}[role]
        self.db=self.ledger.db
        try:
            if offline:
                # The mock ledger contains no money. Keep live SQLite durability at its default.
                require(send is not wire.request,"Live durability required")
                self.db.execute("PRAGMA journal_mode=WAL")
                self.db.execute("PRAGMA synchronous=NORMAL")
            self.restore(role,limit)
        except BaseException:
            self.ledger.close()
            raise

    def restore(self,role,limit):
        self.db.execute("PRAGMA locking_mode=EXCLUSIVE")
        self.db.execute("CREATE TABLE IF NOT EXISTS outcome(seq INTEGER PRIMARY KEY, job TEXT, state TEXT, value TEXT, error TEXT, diagnostic BLOB, digest TEXT)")
        self.db.execute("CREATE INDEX IF NOT EXISTS job_idx ON outcome(job)")
        self.db.commit()
        self.states=[]
        self.total=0
        self.history={}
        entries=self.db.execute("""SELECT c.seq,c.job,c.role,c.status,c.state,c.usage,c.charged,c.reserved,c.body_hash,
            o.job,o.state,o.value,o.error,o.digest FROM charges c LEFT JOIN outcome o USING(seq) ORDER BY c.seq""")
        for seq,k,r,status,state,usage,fee,res,h,job,st,v,err,digest in entries:
            require(job==k and state=="accounted" and status==200 and r==role,"Unresolved billing or failed dispatch: reconcile before resume")
            require(digest==fingerprint([k,h,st,v,err]) and st in ("done","missing","retry"),"Outcome integrity")
            u=json.loads(usage)
            price=sum(Decimal(str(rate))*u[key] for key,rate in CFG[r]["usd_per_million"].items())
            require(price==Decimal(u["estimated_usd"])*1000000 and int(price.to_integral_value(rounding=ROUND_CEILING))==fee<=res and self.total+res<=limit,"Accounting mismatch")
            self.total+=fee
            prev=self.history.setdefault(k,[])
            require(not prev or prev[-1][1]=="retry","Duplicate terminal result")
            prev.append((h,st,v))
            if st!="retry":
                self.states.append(st)
                require(not systemic(self.states),"Systemic failure remains open")
        require(len(self.states)<=len(self.history) and self.total==self.ledger.committed(),"Reconcile reservations")
    def run(self,k,body):
        h=fingerprint(body)
        past=self.history.setdefault(k,[])
        require(all(x[0]==h for x in past),"Payload changed")
        if past and past[-1][1]!="retry":return json.loads(past[-1][2])
        self.ledger.job=k
        while True:
            if past:self.pause(2**(len(past)-1))
            if hasattr(self,"before_dispatch"):self.before_dispatch(self,body)
            code,data,_=self.ledger(self.role,body,CFG["timeout_seconds"])
            require(code==200,"HTTP failure: hold reservation and stop")
            seq=self.db.execute("SELECT max(seq) FROM charges").fetchone()[0]
            err=enc=None
            try:
                value=parse(self.role,data)
                state="done"
            except (ValueError,TypeError,IndexError,KeyError) as ex:
                if self.role!="judge":raise
                err,enc=diagnostic(data,ex,self.secrets)
                value=None
                state="retry" if data.get("stop_reason")=="end_turn" and len(past)<CFG["invalid_judge_retries"] and len(past)+1<CFG["max_attempts"] else "missing"
            raw=canonical(value)
            with self.db:
                self.db.execute("INSERT INTO outcome VALUES(?,?,?,?,?,?,?)",(seq,k,state,raw,err,enc,fingerprint([k,h,state,raw,err])))
            past.append((h,state,raw))
            if state!="retry":
                self.states.append(state)
                require(not systemic(self.states),"Systemic missing assessments")
                return value
    def finish(self,keys):
        require(set(keys)==set(self.history) and len(keys)==len(self.states),"Incomplete jobs")
        rows=self.db.execute("SELECT elapsed_ms,usage,stop FROM charges ORDER BY seq").fetchall()
        u=[json.loads(x[1]) for x in rows]
        import statistics
        result=dict(attempts=len(rows),jobs=len(keys),missing=self.states.count("missing"),
            committed=self.ledger.committed(),usd=str(sum(Decimal(x["estimated_usd"]) for x in u)),
            input_tokens=sum(x["total_input"] for x in u),output_tokens=sum(x["output"] for x in u),
            median_ms=statistics.median(x[0] for x in rows),truncations=sum(x[2] in ("max_tokens","max_output_tokens","incomplete") for x in rows))
        self.ledger.close()
        return result

def mock_transport(role,body,timeout):
    """Disconnected fixtures. No scores in this run represent research results."""
    model=CFG[role]["model"]
    if role=="generator":
        require(set(json.loads(body["input"]))=={"question","evidence"},"Generator leak")
        return 200,dict(model=model,status="completed",output=[dict(type="message",role="assistant",
            content=[dict(type="output_text",text="blue")])],usage=dict(input_tokens=100,output_tokens=3,total_tokens=103,
            input_tokens_details=dict(cached_tokens=0,cache_write_tokens=0),output_tokens_details=dict(reasoning_tokens=0))),{}
    obj=json.loads(body["messages"][0]["content"])
    require(set(obj)=={"question","alternatives","answer"} and all(set(a)=={"answer","passages"} for a in obj["alternatives"]),"Judge leak")
    return 200,dict(model=model,stop_reason="end_turn",content=[dict(type="text",text=canonical(
        dict(correctness=3,completeness=2,justification="offline fixture")))],usage=dict(input_tokens=100,output_tokens=15)),{}

