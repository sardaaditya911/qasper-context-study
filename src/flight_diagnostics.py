"""I23 Windows per-user encrypted diagnostics, extracted from recover23.py."""
import ctypes as ct
from ctypes import wintypes as w
import json,re
class Blob(ct.Structure):
    _fields_=[("size",w.DWORD),("data",ct.c_void_p)]
def protect(raw,decode=False):
    buf=ct.create_string_buffer(raw)
    src=Blob(len(raw),ct.addressof(buf))
    out=Blob()
    lib=ct.WinDLL("crypt32",use_last_error=True)
    fn=lib.CryptUnprotectData if decode else lib.CryptProtectData
    if not fn(ct.byref(src),None,None,None,None,1,ct.byref(out)):
        raise ct.WinError(ct.get_last_error())
    try:return ct.string_at(out.data,out.size)
    finally:ct.windll.kernel32.LocalFree(ct.c_void_p(out.data))
def diagnostic(data,exc,secrets):
    content=data.get("content")
    # Only assistant output blocks, never request headers or credentials.
    blocks=[{k:x[k] for k in ("type","text") if k in x} if isinstance(x,dict) else x for x in content] if isinstance(content,list) else content
    raw=json.dumps(blocks,ensure_ascii=True)
    for token in secrets:
        if token:raw=raw.replace(token,"[REDACTED]")
    raw=re.sub(r"(?i)(?:sk-|bearer +)[a-z0-9._=-]+","[REDACTED]",raw)
    error=type(exc).__name__+": "+str(exc)
    try:
        obj=json.loads(content[0]["text"])
        if isinstance(obj,dict):
            if isinstance(obj.get("justification"),str):error+="; justification_chars="+str(len(obj["justification"]))
            for key in ("correctness","completeness"):
                if type(obj.get(key))!=int or obj[key] not in range(5):error+="; invalid "+key
    except (KeyError,ValueError,TypeError,IndexError):pass
    return error,protect(raw.encode())
