"""A02. Pinned Step 26 parser and restore with length-only amendment and first-valid replay."""
import hashlib,json
from decimal import Decimal,ROUND_CEILING
from llm_interface import CFG,canonical,fingerprint,unique,valid,SCHEMA
from common_document import require
from flight_diagnostics import protect
from study_calls import Calls,systemic

PREFIX = "dc5ca94f4c0bc2e122871a8c67c17b46f0c58a87a4d021539bfc19f187a3ef35"

def parse(role,response):
    if response["model"]!=CFG[role]["model"]:
        raise ValueError("Model mismatch")
    if role=="generator":
        messages=[item for item in response["output"] if item["type"]=="message"]
        if response["status"]!="completed" or len(messages)!=1 or messages[0]["role"]!="assistant":
            raise ValueError("Incomplete or ambiguous output")
        parts=messages[0]["content"]
        if not parts or any(p["type"]!="output_text" or type(p["text"]) is not str for p in parts):
            raise ValueError("No plain answer")
        answer="".join(x["text"] for x in parts).strip()
        if not valid(answer):
            raise ValueError("Empty output")
        return answer
    parts=response["content"]
    if response["stop_reason"]!="end_turn" or len(parts)!=1 or parts[0]["type"]!="text":
        raise ValueError("Refusal or incomplete judgment")
    value=json.loads(parts[0]["text"],object_pairs_hook=unique)
    if type(value) is not dict or set(value)!=set(SCHEMA["required"]):
        raise ValueError("Invalid judge fields")
    for name in ("correctness","completeness"):
        if type(value[name]) is not int or value[name] not in range(5):
            raise ValueError("Invalid ordinal score")
    if not valid(value["justification"]):
        raise ValueError("Missing reason")
    return value



def replay(db):
    rows=db.execute("select c.*,o.* from charges c join outcome o using(seq) where c.seq<=63 order by c.seq").fetchall()
    require(hashlib.sha256(repr(rows).encode()).hexdigest()==PREFIX,"Historical judge attempts changed")
    first={}
    for seq,k,model,stop,state,raw,blob in db.execute("""select c.seq,c.job,c.model,c.stop,o.state,o.value,o.diagnostic
        from charges c join outcome o using(seq) where c.seq<=63 order by c.seq"""):
        blocks=[dict(type="text",text=raw)] if state=="done" else json.loads(protect(blob,True))
        value=parse("judge",dict(model=model,stop_reason=stop,content=blocks))
        first.setdefault(k,(seq,value))
    require(len(first)==50,"First-valid inventory")
    return first

class AmendedCalls(Calls):
    def restore(self,role,limit):
        require(role=="judge","Judge only")
        self.db.execute("PRAGMA locking_mode=EXCLUSIVE")
        self.db.execute("CREATE TABLE IF NOT EXISTS outcome(seq INTEGER PRIMARY KEY, job TEXT, state TEXT, value TEXT, error TEXT, diagnostic BLOB, digest TEXT)")
        self.db.execute("CREATE INDEX IF NOT EXISTS job_idx ON outcome(job)")
        self.db.commit()
        self.states=[]
        self.total=0
        self.history={}
        first = replay(self.db)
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
            if st!="retry" and k in first:
                st,v="done",canonical(first[k][1])
            prev.append((h,st,v))
            if st!="retry":
                self.states.append(st)
                require(not systemic(self.states),"Systemic failure remains open")
        require(len(self.states)<=len(self.history) and self.total==self.ledger.committed(),"Reconcile reservations")
