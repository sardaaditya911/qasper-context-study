"""Offline only. Check V2 request parity and project token costs from V1 usage."""
import hashlib,json,sys
from pathlib import Path
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
import llm_interface as api
from audit_qasper_lengths import tokenizer
from common_document import require
from development_access import deny_sensitive_reads
from run_step18 import conditions,probe,preflight
from check_step18 import check

OUT=ROOT/"runs/step19"
def load(path):
    return json.loads((ROOT/path).read_bytes())

def verify():
    lines=(OUT/"preserved.sha256").read_text().splitlines()
    for line in lines:
        pin,path=line.split("  ")
        require(hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==pin,path)
    return len(lines)

def main():
    count=verify()
    v1=api.CFG
    v2=load("config/evaluation.v2.json")
    changes={k for k in set(v1)|set(v2) if v1.get(k)!=v2.get(k)}
    require(changes=={"version","generator_instruction","judge_instruction","evidence_budgets","run_namespace"}
            and not v2["live_enabled"] and v2["evidence_budgets"]==[1000,2000,4000],"V1 drift")
    anchors=load("config/step19_anchors.v2.json")["cases"]
    old=preflight()
    questions={a["question"] for a in anchors}
    require(len(questions)==len(anchors)==16 and not questions.intersection(a["question"] for a in old),"Fixture overlap")
    enc=tokenizer()
    with patch.object(api,"CFG",v2):
        with deny_sensitive_reads():
            probe()
            tasks=conditions()
            forms=set()
            for _,q,c in tasks.values():
                body=api.generator(q.question,c["evidence"])
                require(json.loads(body.pop("input"))=={"question":q.question,"evidence":c["evidence"]},"Payload")
                require(q.question not in questions and len(enc.encode_ordinary(c["evidence"]))==c["used"],"Input")
                forms.add(api.fingerprint(body))
            require(len(forms)==1 and len(tasks)==60,"Generator parity")
            probe()
        for a in anchors:
            body=api.judge(a["question"],a["alternatives"],a["candidate"])
            fields=json.loads(body["messages"][0]["content"])
            require(fields=={"question":a["question"],"alternatives":a["alternatives"],"answer":a["candidate"]},"Blindness")
            require(all(type(a[k]) is int and 0<=a[k]<=4 for k in ("correctness","completeness")),"Score")
        require(not (ROOT/v2["run_namespace"]).exists(),"V2 namespace already exists")
    groups=check(ROOT/"runs/step18/live")["groups"]
    g,j,a=[next(r for r in groups if r["phase"]==p) for p in ("generate","judge","anchor")]
    delta={role:len(enc.encode_ordinary(v2[role+"_instruction"]))-len(enc.encode_ordinary(v1[role+"_instruction"])) for role in ("generator","judge")}
    base=sum(float(r["estimated_usd"]) for r in (g,j))
    # Sonnet tokens cannot be measured using the generator encoding. Proxy scenarios only.
    def project(extra):
        calibration=base+60*(delta["generator"]*2+extra*3)/1e6
        fixtures=16*(float(a["estimated_usd"])/a["attempts"]+extra*3/1e6)
        return dict(judge_extra_input_tokens=extra,sixty_pairs_usd=calibration,anchors_usd=fixtures,
                    recalibration_usd=calibration+fixtures,main_usd=20*calibration)
    result=dict(preserved=count,matched_payloads=len(tasks),blind_examples=len(anchors),
        v1_baseline_main_usd=base*20,step18_actual_usage=groups,instruction_delta_o200k=delta,
        scenarios=[project(x) for x in [100,delta["judge"],300]])
    require(verify()==count,"Integrity")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    with patch("socket.socket.connect",side_effect=AssertionError("Offline only")):
        main()
