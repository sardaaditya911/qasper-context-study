"""Question-weighted B minus A. One shared draw of papers across caps."""
import numpy as np

def paired(rows, settings):
    caps=(1000,2000,4000)
    pairs={}
    for paper,q,system,cap,f1 in rows:
        if system not in ("A","B") or cap not in caps or not 0<=f1<=1:
            raise ValueError("Invalid condition")
        group=pairs.setdefault(q,(paper,{}))
        if group[0]!=paper or (system,cap) in group[1]:
            raise ValueError("Duplicate or inconsistent ID")
        group[1][system,cap]=f1
    if not pairs or any(len(v)!=6 for _,v in pairs.values()):
        raise ValueError("Incomplete paired design")
    ids=sorted(set(p for p,_ in pairs.values()))
    index={p:i for i,p in enumerate(ids)}
    totals=np.zeros((len(ids),3))
    counts=np.zeros(len(ids),dtype=int)
    for q in sorted(pairs):
        p,v=pairs[q]
        counts[index[p]]+=1
        totals[index[p]]+=[v["B",b]-v["A",b] for b in caps]
    rng=np.random.Generator(np.random.PCG64(settings["seed"]))
    draw=rng.integers(len(ids),size=(settings["resamples"],len(ids)))
    samples=totals[draw].sum(axis=1)/counts[draw].sum(axis=1)[:,None]
    tail=(1-settings["interval"])/2
    return totals.sum(axis=0)/counts.sum(),np.quantile(samples,[tail,1-tail,tail/3,1-tail/3],axis=0)
