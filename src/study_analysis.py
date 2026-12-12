"""Aggregate only terminal conditions. F1 never depends on judge availability."""
from statistics import mean,median
from common_document import require
from paired_bootstrap import paired
import numpy as np

def analyze(rows,plan,settings):
    expected=plan["n"]*len(plan["systems"])*len(plan["caps"])
    index={(x["system"],x["cap"],x["question_id"]):x for x in rows}
    require(len(index)==len(rows)==expected,"Incomplete grid")
    cells=[]
    contrasts=[]
    for cap in plan["caps"]:
        groups={}
        for s in plan["systems"]:
            g=[x for x in rows if x["system"]==s and x["cap"]==cap]
            require(len(g)==plan["n"],"Cell size")
            groups[s]={x["question_id"]:x for x in g}
            cell=dict(system=s,cap=cap,n=len(g),valid_judge=sum(x["correctness"] is not None for x in g),
                      coverage_n=sum(x["recall"] is not None for x in g))
            for field in ("answer_f1","recall","fractional","correctness","completeness","used","unused","retrieval_ms"):
                vals=[x[field] for x in g if x[field] is not None]
                cell[field]=(median if field=="retrieval_ms" else mean)(vals) if vals else None
                if field in ("correctness","completeness"):cell[field+"_counts"]=[vals.count(i) for i in range(5)]
            cells.append(cell)
        if len(groups)==2:
            a,b=groups["A"],groups["B"]
            require(a.keys()==b.keys() and all(a[k]["paper_id"]==b[k]["paper_id"] for k in a),"Unpaired")
            for field in ("answer_f1","recall","fractional","correctness","completeness"):
                deltas=[b[k][field]-a[k][field] for k in a if a[k][field] is not None and b[k][field] is not None]
                contrasts.append(dict(cap=cap,metric=field,n=len(deltas),mean=mean(deltas) if deltas else None,
                    median=median(deltas) if deltas else None,positive=sum(x>0 for x in deltas),
                    negative=sum(x<0 for x in deltas),ties=deltas.count(0)))
    intervals={}
    if len(plan["systems"])==2 and len(plan["caps"])==3:
        for field in ("answer_f1","recall","fractional"):
            valid=[(x["paper_id"],x["question_id"],x["system"],x["cap"],x[field]) for x in rows if x[field] is not None]
            if len({x[0] for x in valid})<2:continue
            if field=="answer_f1":
                point,ci=paired(valid,settings)
            else:
                # Reuse the full population draw sequence and exclude N/A only within a replicate.
                papers=sorted({x["paper_id"] for x in rows})
                ix={p:i for i,p in enumerate(papers)}
                weights=np.zeros(len(ix))
                totals=np.zeros((len(ix),3))
                for p,q,s,b,value in valid:
                    if s=="A":
                        other=index["B",b,q][field]
                        require(other is not None,"Unequal coverage applicability")
                        totals[ix[p],plan["caps"].index(b)]+=other-value
                        weights[ix[p]]+=int(b==1000)
                draw=np.random.Generator(np.random.PCG64(settings["seed"])).integers(len(ix),size=(settings["resamples"],len(ix)))
                denom=weights[draw].sum(axis=1)
                use=denom>0
                point=totals.sum(axis=0)/weights.sum()
                ci=np.quantile(totals[draw[use]].sum(axis=1)/denom[use,None],[.025,.975],axis=0)
            intervals[field]=dict(caps=plan["caps"],mean=point.tolist(),lower95=ci[0].tolist(),upper95=ci[1].tolist())
            if field=="answer_f1":intervals[field].update(lower_family=ci[2].tolist(),upper_family=ci[3].tolist())
    return dict(cells=cells,paired_B_minus_A=contrasts,intervals=intervals)

