"""Step 24 data adapters. Synthetic inputs for all disconnected rehearsals."""
import json,hashlib,time
from pathlib import Path
from common_document import Question,Document,parse_record,require
from llm_interface import fingerprint
ROOT=Path(__file__).resolve().parents[1]
def checked(p,h):
    require(p.resolve()==p,"Redirected input")
    raw=p.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==h,"Changed input "+p.name)
    return raw

def source(plan,study,kind):
    if plan["offline"]:
        for i in range(plan["n"]):
            pid="paper"+str(i%159)
            qid="q"+str(i)
            text="The recorded colour was blue."
            if kind=="questions":
                yield dict(paper_id=pid,question_id=qid,question="What colour was recorded for item "+str(i)+"?")
            elif kind=="papers":
                if i<159:
                    yield dict(paper_id=pid,title="Colour study "+pid,abstract=text,
                        full_text=[dict(section_name="Methods",paragraphs=["Repeated measurement. "*185])],figures_and_tables=[])
            else:
                ua=i>=188
                ans=dict(unanswerable=ua,extractive_spans=[],yes_no=None,free_form_answer="" if ua else "blue",evidence=[] if ua else [text])
                yield dict(paper_id=pid,question_id=qid,original_answers=[dict(annotation_id=qid,answer=ans)],
                    coverage_applicable=not ua,abstention_annotation_ids=[qid] if ua else [],
                    supported_references=[] if ua else [dict(annotation_id=qid,source_position_options=[["/abstract"]])])
        return
    if plan["dataset"]=="final":
        section="protected_evaluation_only" if kind=="references" else "inputs"
        item=study[section][kind]
        raw=checked(ROOT/item["path"],item["sha256"])
    else:
        pins=checked(ROOT/"runs/qasper-development/SHA256SUMS.txt","c769090b304c09579c2bd99425bfd257a2ed705c7595942f77c344d025667cda")
        mapping={p:h for h,p in (line.split("  ") for line in pins.decode().splitlines())}
        part="annotations" if kind=="references" else "inputs"
        p=f"data/dev/{plan['dataset']}/{part}/{kind}.jsonl"
        raw=checked(ROOT/p,mapping[p])
    for line in raw.splitlines():yield parse_record(line)

def clean(plan,study):
    qs=[Question.from_record(x) for x in source(plan,study,"questions")]
    ds=[Document.from_record(x) for x in source(plan,study,"papers")]
    docs={d.paper_id:d for d in ds}
    require(len(docs)==len(ds) and set(docs)=={q.paper_id for q in qs},"Paper inventory")
    require(len(qs)==len({q.question_id for q in qs}) and len(qs)>=plan["n"],"Question inventory")
    if plan["dataset"]=="final":require(len(qs)==200 and len(ds)==159,"Full frozen sample required")
    return qs[:plan["n"]],docs

def retrieve(plan,study,store,initial=False):
    import system_a as a,system_b as b,numpy as np
    from audit_qasper_lengths import tokenizer
    from evaluation import observed
    clock=time.perf_counter
    codec=tokenizer()
    qs,docs=clean(plan,study)
    model=None
    def embed(ids):
        if not plan["offline"]:return model.embed(ids)
        v=np.zeros(1024)
        v[sum(ids)%1024]=1
        return v
    if "A" in plan["systems"]:tok=a.environment()
    for pid,doc in docs.items():
        group=[q for q in qs if q.paper_id==pid]
        if not group or (initial and pid!=qs[0].paper_id):continue
        for system in plan["systems"]:
            key=system+"-"+pid
            if store.has(key):continue
            if system=="A" and model is None and not plan["offline"]:model=a.Encoder()
            start=clock()
            if system=="A":
                view=doc.render("plain")
                ws=a.windows(pid,view,tok)
                matrix=np.stack([embed(w.ids) for w in ws])
            else:view,units=b.prepare(doc)
            prep=(clock()-start)*1000
            records=[]
            for q in group:
                start=clock()
                if system=="A":
                    ids=tok.encode(q.question,add_special_tokens=False).ids
                    start=clock()
                    order=a.rank(pid,ws,matrix,embed(ids))
                    norm=0
                else:
                    terms=b.query(q.question)
                    norm=(clock()-start)*1000
                    start=clock()
                    order=b.rank(pid,units,terms)
                rank_ms=(clock()-start)*1000
                for cap in plan["caps"]:
                    start=clock()
                    row=a.assemble(pid,view,order,cap,codec) if system=="A" else b.assemble(view,order,cap,codec)
                    ms=(clock()-start)*1000
                    if system=="A":a.verify_assembly(row,view,order,codec)
                    require(0<len(codec.encode_ordinary(row["evidence"]))==row["used"]==cap-row["unused"]<=cap,"Cap")
                    observed(row,{x.pointer:x.text for x in doc.blocks})
                    k=fingerprint([plan,system,q.question_id,cap])
                    row.update(job=k,system=system,question=q.question,question_id=q.question_id,paper_id=pid,
                               normalization_ms=norm,retrieval_ms=rank_ms+ms,assembly_ms=ms)
                    records.append(row)
            store.put(key,dict(preprocessing_ms=prep,cases=records))
    return qs[0].question_id

def score(plan,study,cases,answers,store):
    from evaluation import answer_f1,observed,recall,gold_sets,judge_gold
    qs,docs=clean(plan,study)
    refs=list(source(plan,study,"references"))
    gold={x["question_id"]:x for x in refs}
    require(len(gold)==len(refs) and {q.question_id for q in qs}<=set(gold),"Gold IDs")
    if plan["dataset"]=="final":
        require(len(refs)==200 and sum(x["coverage_applicable"] for x in refs)==188,"Coverage population")
    for k,c in cases.items():
        if store.has(k):continue
        q=c["question_id"]
        ref=gold[q]
        require(ref["paper_id"]==c["paper_id"],"Wrong reference")
        blocks={b.pointer:b.text for b in docs[c["paper_id"]].blocks}
        cov=recall(gold_sets(ref,blocks),observed(c,blocks),blocks)
        f1=answer_f1([ref],{q:answers[k]})["Answer F1"]
        store.put(k,dict(answer_f1=f1,recall=cov["recall"],fractional=cov["fractional_diagnostic"],
            blind=[c["question"],judge_gold(ref,blocks),answers[k]]))
    return gold

