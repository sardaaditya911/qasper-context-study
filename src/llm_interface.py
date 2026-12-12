"""One generator contract, one blinded judge contract. Network disabled in Step 17."""
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import os
import re
import time

CFG = json.loads((Path(__file__).resolve().parents[1]/"config/evaluation.v1.json").read_bytes())
SCHEMA = {"type":"object","additionalProperties":False,
          "required":["correctness","completeness","justification"],
          "properties":{"correctness":{"type":"integer","enum":[0,1,2,3,4]},
                        "completeness":{"type":"integer","enum":[0,1,2,3,4]},
                        "justification":{"type":"string"}}}


def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)


def fingerprint(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()


def valid(x):
    return type(x) is str and bool(x.strip())


def generator(question, evidence):
    if not (valid(question) and valid(evidence)):
        raise ValueError("Expected clean text")
    c=CFG["generator"]
    return dict(model=c["model"],instructions=CFG["generator_instruction"],
                input=canonical(dict(question=question,evidence=evidence)),store=False,
                reasoning={"effort":c["reasoning"]},max_output_tokens=c["max_output_tokens"])


def judge(question, alternatives, answer):
    if not (valid(question) and valid(answer) and type(alternatives) is list and alternatives):
        raise ValueError("Incomplete judge inputs")
    if re.search(r"\[(?:D:|[SC]\d+\]|A\])|\b(?:system [ab]|dense rag|structured markdown)\b",answer,re.I):
        raise ValueError("Potential identity disclosure, review before judging")
    for a in alternatives:
        if (type(a) is not dict or set(a)!={"answer","passages"} or not valid(a["answer"])
            or type(a["passages"]) is not list or not all(map(valid,a["passages"]))
            or (not a["passages"] and a["answer"]!="Unanswerable")):
            raise ValueError("Non-neutral reference")
    c=CFG["judge"]
    payload=canonical(dict(question=question,alternatives=alternatives,answer=answer))
    return dict(model=c["model"],system=CFG["judge_instruction"],
                messages=[dict(role="user",content=payload)],max_tokens=c["max_tokens"],
                output_config={"format":{"type":"json_schema","schema":SCHEMA}})


def blind_order(private_ids):
    """Private identifiers must never be included in the judge message."""
    if len(private_ids)!=len(set(private_ids)):
        raise ValueError("Duplicate condition")
    return sorted(private_ids,key=lambda k:fingerprint([CFG["seed"],k]))


def auth_headers(role,env=None):
    """Only for a future authorised transport. Never pass these headers to a logger."""
    if role not in ("generator","judge"):
        raise ValueError("Unknown provider")
    env=os.environ if env is None else env
    key=env.get(CFG[role]["credential_env"])
    if not valid(key) or any(c.isspace() for c in key):
        raise RuntimeError("Missing or malformed provider credential")
    h={"Content-Type":"application/json","Authorization":"Bearer "+key}
    if role=="judge":
        h["anthropic-version"]=CFG[role]["api_version"]
    return h


def http_transport(role,body,timeout):
    """No live route is authorized. Fixed host, no redirects, no automatic SDK retries."""
    if not CFG["live_enabled"] or CFG["status"]!="LIVE_APPROVED":
        raise PermissionError("Offline evaluation only")
    import http.client
    from urllib.parse import urlsplit
    endpoint=urlsplit(CFG[role]["endpoint"])
    host={"generator":"api.openai.com","judge":"api.anthropic.com"}[role]
    if endpoint.scheme!="https" or endpoint.netloc!=host or body["model"]!=CFG[role]["model"]:
        raise ValueError("Endpoint or model changed")
    client=http.client.HTTPSConnection(host,timeout=timeout)
    try:
        client.request("POST",endpoint.path,canonical(body).encode(),auth_headers(role))
        res=client.getresponse()
        return res.status,json.loads(res.read()),{k.lower():v for k,v in res.getheaders()}
    finally:
        client.close()


def unique(pairs):
    d=dict(pairs)
    if len(d)!=len(pairs):
        raise ValueError("Duplicate JSON keys")
    return d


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
    if not valid(value["justification"]) or len(value["justification"])>500:
        raise ValueError("Missing or oversized reason")
    return value


def account(role,u):
    """USD estimate from returned counters. No added charge for reasoning inside output."""
    def n(v):
        if type(v) is not int or v<0:
            raise ValueError("Invalid usage")
        return v
    given=n(u["input_tokens"])
    output=n(u["output_tokens"])
    reasoning=None
    if role=="generator":
        d=u["input_tokens_details"]
        read=n(d["cached_tokens"])
        writes=n(d["cache_write_tokens"])
        detail=d.get("cache_write_tokens_details") or {}
        if writes and not detail:
            # Default Terra write charge without an explicit extended-lifetime request.
            short,long=writes,0
        else:
            short=n(detail.get("ttl_30m_tokens",0))
            long=n(detail.get("ttl_12h_tokens",0))
        base=n(given-read-writes)
        reasoning=n(u["output_tokens_details"]["reasoning_tokens"])
        if given>272000 or reasoning>output or n(u["total_tokens"])!=given+output:
            raise ValueError("Unexpected tariff or counters")
    elif role=="judge":
        base=given
        read=n(u.get("cache_read_input_tokens",0))
        writes=n(u.get("cache_creation_input_tokens",0))
        detail=u.get("cache_creation") or {}
        short=n(detail.get("ephemeral_5m_input_tokens",0))
        long=n(detail.get("ephemeral_1h_input_tokens",0))
    else:
        raise ValueError("Unknown role")
    if short+long!=writes:
        raise ValueError("Unreconciled writes")
    counters=dict(input=base,read=read,short_write=short,long_write=long,output=output)
    prices=CFG[role]["usd_per_million"]
    fee=sum(Decimal(str(prices[k]))*v for k,v in counters.items())/1000000
    return dict(**counters,total_input=base+read+writes,reasoning_in_output=reasoning,
                estimated_usd=format(fee,"f"))
