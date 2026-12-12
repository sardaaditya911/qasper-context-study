"""Read-only pilot pre-dispatch checks. No provider transport."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import step23 as r
import system_b as b

def precheck():
    r.released()
    r.phase="pilot"
    enc=r.tokenizer()
    tasks=r.tasks_for(True)
    inputs=r.inputs(True)
    for q,d in inputs:
        view,units=b.prepare(d)
        ranked=b.rank(d.paper_id,units,b.query(q.question))
        for cap in [1000,2000,4000]:
            expected=b.assemble(view,ranked,cap,enc)
            c=next(c for s,item,_,c in tasks.values() if s=="B" and c["cap"]==cap and item.question_id==q.question_id)
            r.require(all(c[k]==v for k,v in expected.items()),"Markdown assembly")
    a=r.read(r.PILOT/"A/retrieval.json")
    r.require(len(a["papers"])==10 and len(a["cases"])==30,"Dense inventory")
    for p in a["papers"]:
        rank=p["ranking"]
        r.require(p["embedding_dimensions"]==1024 and len(rank)==p["chunk_count"] and
                  sorted(x["window"] for x in rank)==list(range(1,len(rank)+1)) and
                  rank==sorted(rank,key=lambda x:(-x["score"],x["window"])) and
                  all(-1.00000001<=x["score"]<=1.00000001 for x in rank),"Dense ranking")
    reserves=[r.wire.reserve_amount("generator",r.generator(q.question,c["evidence"])) for _,q,_,c in tasks.values()]
    r.require(max(reserves)<r.limit(True),"Reservation")
    print("Pilot evidence passed. Largest single generation reservation USD",max(reserves)/1e6)
    return tasks

if __name__=="__main__":precheck()
