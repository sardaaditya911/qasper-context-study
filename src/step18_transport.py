"""Fixed-host Step 18 HTTPS adapter and durable shared spending ledger."""
from decimal import Decimal, ROUND_CEILING
import http.client
import json
import re
import sqlite3
import time
from urllib.parse import urlsplit
from llm_interface import CFG, auth_headers, canonical, account, fingerprint
from common_document import require
from experiment_log import now

# All reservations are integer microdollars. Leave a 50 cent margin inside the cap.
LIMIT = 4_500_000
HOSTS = {"generator":"api.openai.com","judge":"api.anthropic.com"}
PATHS = {"generator":"/v1/responses","judge":"/v1/messages"}
LIMIT_HEADER = re.compile(r"^(?:x-ratelimit|anthropic-ratelimit)-[a-z0-9-]+$")
SAFE = re.compile(r"[a-zA-Z0-9._:/ +-]{1,128}\Z")


def headers_for_log(headers):
    return {k:v for k,v in headers.items() if (LIMIT_HEADER.fullmatch(k) or
            k in ("x-request-id","request-id","retry-after")) and SAFE.fullmatch(v)}


def reserve_amount(role,body):
    require(role in HOSTS and body["model"]==CFG[role]["model"],"Model differs")
    cap="max_output_tokens" if role=="generator" else "max_tokens"
    require(body[cap]==CFG[role][cap] and "tools" not in body,"Unapproved settings")
    # Conservative bound for these short text-only payloads: one token per UTF-8 byte,
    # plus 4096 tokens for provider framing. No extended cache, tools or priority tier.
    upper=len(canonical(body).encode())+4096
    require(upper<=100000,"Outside short-context study tariff")
    return upper*(5 if role=="generator" else 6)+body[cap]*(12 if role=="generator" else 15)


def request(role,body=None,timeout=90):
    """Import the local vault reader only at confirmed live dispatch. No secret logging."""
    from step18_keys import read
    c=CFG[role]
    url=urlsplit(c["endpoint"])
    require(url.scheme=="https" and url.netloc==HOSTS[role] and url.path==PATHS[role],"Endpoint")
    headers=auth_headers(role,{c["credential_env"]:read(role)})
    con=http.client.HTTPSConnection(HOSTS[role],timeout=timeout)
    try:
        if body is None:
            con.request("GET","/v1/models/"+c["model"],headers=headers)
        else:
            con.request("POST",PATHS[role],canonical(body).encode(),headers)
        response=con.getresponse()
        data=json.loads(response.read())
        return response.status,data,{k.lower():v for k,v in response.getheaders()}
    finally:
        con.close()


class Ledger:
    """Each dispatch, including retries, has its own committed reservation."""
    def __init__(self,path,transport):
        self.db=sqlite3.connect(path)
        self.send=transport
        self.job=None
        self.phase=None
        self.db.execute("""CREATE TABLE IF NOT EXISTS charges
          (seq INTEGER PRIMARY KEY, job TEXT, phase TEXT, role TEXT, body_hash TEXT,
          started TEXT, ended TEXT, reserved INTEGER, charged INTEGER, status INTEGER,
          model TEXT, elapsed_ms REAL, usage TEXT, stop TEXT, headers TEXT, state TEXT)""")
        self.db.commit()

    def close(self):
        self.db.close()

    def committed(self):
        return self.db.execute("SELECT COALESCE(sum(COALESCE(charged,reserved)),0) FROM charges").fetchone()[0]

    def __call__(self,role,body,timeout):
        amount=reserve_amount(role,body)
        require(self.job and self.phase in ("smoke","anchor","generate","judge"),"No active job")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            require(not self.db.execute("SELECT 1 FROM charges WHERE state IN ('pending','review')").fetchone(),
                    "Unreconciled dispatch")
            require(self.committed()+amount<=LIMIT,"Step 18 reservation limit")
            seq=self.db.execute("""INSERT INTO charges(job,phase,role,body_hash,started,reserved,state)
                  VALUES(?,?,?,?,?,?,'pending')""",(self.job,self.phase,role,fingerprint(body),now(),amount)).lastrowid
        start=time.perf_counter()
        status,data,headers=self.send(role,body,timeout)
        elapsed=1000*(time.perf_counter()-start)
        model=data.get("model")
        if not isinstance(model,str) or not SAFE.fullmatch(model):
            model=None
        usage=charged=None
        state="unknown"
        stop=None
        if status==200:
            stop=data.get("stop_reason") if role=="judge" else data.get("status")
            if stop=="incomplete":
                stop=(data.get("incomplete_details") or {}).get("reason","incomplete")
            if not isinstance(stop,str) or not SAFE.fullmatch(stop):
                stop="unknown"
            state="review"
            try:
                if model==body["model"] and data.get("service_tier") in (None,"default","standard"):
                    usage=account(role,data["usage"])
                    charged=int((Decimal(usage["estimated_usd"])*1000000).to_integral_value(rounding=ROUND_CEILING))
                    if charged<=amount:
                        state="accounted"
            except (KeyError,TypeError,ValueError,AttributeError):
                pass
        with self.db:
            self.db.execute("""UPDATE charges SET ended=?,charged=?,status=?,model=?,elapsed_ms=?,
              usage=?,stop=?,headers=?,state=? WHERE seq=?""",
              (now(),charged,status,model,elapsed,canonical(usage),stop,canonical(headers_for_log(headers)),state,seq))
        require(state!="review","Review model, tariff or returned usage")
        return status,data,headers
