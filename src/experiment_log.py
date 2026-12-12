"""Single-process SQLite attempt journal. Keep under ignored, evaluation-only runs/."""
from datetime import datetime, timezone
from decimal import Decimal
import json
import re
import sqlite3
import time
from llm_interface import CFG, account, canonical, fingerprint, parse, http_transport, generator, judge


def now():
    return datetime.now(timezone.utc).isoformat()


def transient(status, data, headers):
    err=data.get("error",{}) if isinstance(data,dict) else {}
    if not isinstance(err,dict):
        return False
    if status==429:
        # Fail closed on billing, credit, spend limits and unclassified responses.
        return (err.get("code") in ("rate_limit_exceeded","slow_down")
                or (err.get("type")=="rate_limit_error" and err.get("code") is None
                    and "retry-after" in headers))
    return status in (500,502,503,504,529)


class Experiment:
    def __init__(self,path,transport=http_transport,sleep=time.sleep):
        self.db=sqlite3.connect(path)
        self.transport=transport
        self.sleep=sleep
        self.mode="provider" if transport is http_transport else "mock"
        self.db.execute("""CREATE TABLE IF NOT EXISTS attempts
          (job TEXT, role TEXT, fingerprint TEXT, num INTEGER, state TEXT,
           started TEXT, ended TEXT, metadata TEXT, metrics TEXT, result TEXT,
           PRIMARY KEY(job, role, num))""")
        self.db.commit()

    def close(self):
        self.db.close()

    def totals(self):
        out={}
        for role,meta,metrics in self.db.execute("SELECT role,metadata,metrics FROM attempts"):
            key=json.loads(meta)["mode"]+"_"+role
            item=out.setdefault(key,dict(attempts=0,unknown=0,estimated_usd=Decimal(0)))
            item["attempts"]+=1
            usage=json.loads(metrics)["usage"] if metrics else None
            if usage is None:
                item["unknown"]+=1
            else:
                item["estimated_usd"]+=Decimal(usage["estimated_usd"])
        return out

    def run(self,job,role,inputs,retrieval_ms=0.0):
        if not re.fullmatch(r"[a-f0-9]{64}",job) or role not in ("generator","judge"):
            raise ValueError("Use a hashed condition identifier and fixed role")
        start=time.perf_counter()
        body=(generator if role=="generator" else judge)(*inputs)
        prompt_ms=(time.perf_counter()-start)*1000
        key=fingerprint([self.mode,role,CFG,body])
        history=self.db.execute("""SELECT fingerprint,state,result,metrics FROM attempts
                              WHERE job=? AND role=? ORDER BY num""",(job,role)).fetchall()
        if history:
            old,state,result,metrics=history[-1]
            if old!=key:
                raise RuntimeError("Input, configuration or mode changed")
            if state=="done":
                return json.loads(result)
            if state!="retry":
                raise RuntimeError("Failed or uncertain job requires review")
            self.sleep(json.loads(metrics)["backoff_s"])
        invalid=sum(json.loads(h[3])["parse_status"]=="invalid" for h in history if h[3])
        meta=dict(mode=self.mode,requested_model=body["model"],version=CFG["version"],
                  config_sha256=fingerprint(CFG),prompt_sha256=fingerprint(body),
                  prompt_ms=prompt_ms,retrieval_ms=retrieval_ms,endpoint=CFG[role]["endpoint"])
        limit=CFG["max_attempts"]
        for num in range(len(history)+1,limit+1):
            with self.db:
                self.db.execute("INSERT INTO attempts VALUES(?,?,?,?,?,?,NULL,?,NULL,NULL)",
                                (job,role,key,num,"started",now(),canonical(meta)))
            t=time.perf_counter()
            code=None
            usage=result=returned=None
            state="failed"
            parsed="not_attempted"
            delay=0
            try:
                code,data,headers=self.transport(role,body,CFG["timeout_seconds"])
                if code==200:
                    returned=data.get("model")
                    if not isinstance(returned,str) or not re.fullmatch(r"[A-Za-z0-9_.:-]{1,100}",returned):
                        returned=None
                    if returned!=body["model"]:
                        parsed="model_mismatch"
                    else:
                        usage=account(role,data["usage"])
                        try:
                            result=parse(role,data)
                            parsed,state="valid","done"
                        except (KeyError,TypeError,ValueError,IndexError):
                            invalid+=1
                            parsed="invalid"
                            if (role=="judge" and data.get("stop_reason")=="end_turn"
                                    and invalid<=CFG["invalid_judge_retries"]):
                                state="retry"
                elif transient(code,data,headers):
                    state="retry"
                if state=="retry":
                    raw=headers.get("retry-after","0")
                    if not str(raw).isdigit() or num>=limit:
                        state="failed"
                    else:
                        delay=max(2**(num-1),int(raw))
                        if delay>CFG["review_above_retry_seconds"]:
                            state="failed"
            except PermissionError:
                state="failed"
            except (TimeoutError,ConnectionError,OSError):
                state="uncertain"
            except (KeyError,TypeError,ValueError,AttributeError,IndexError,RuntimeError):
                state="failed"
            elapsed=(time.perf_counter()-start)*1000
            metrics=dict(status=code,returned_model=returned,parse_status=parsed,usage=usage,
                         backoff_s=delay,attempt_ms=(time.perf_counter()-t)*1000,
                         elapsed_this_invocation_ms=elapsed,
                         retrieval_plus_invocation_ms=retrieval_ms+elapsed)
            with self.db:
                self.db.execute("""UPDATE attempts SET ended=?,state=?,metrics=?,result=?
                             WHERE job=? AND role=? AND num=?""",
                             (now(),state,canonical(metrics),canonical(result),job,role,num))
            if state=="done":
                return result
            if state!="retry":
                raise RuntimeError("Stopped without a valid outcome. Review the local journal.")
            self.sleep(delay)
        raise RuntimeError("Attempts exhausted")
