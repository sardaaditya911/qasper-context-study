"""Windows session-only key setup. No network. No key arguments, printing or files."""
import ctypes as ct
from ctypes import wintypes as w
import getpass
import hashlib
from pathlib import Path
import sys
import warnings

PREFIX = "QASPER-Step18-"+hashlib.sha256(str(Path(__file__).resolve().parents[1]).encode()).hexdigest()[:16]+"/"
ROLES = {"generator":"OpenAI","judge":"Anthropic"}
GENERIC, SESSION = 1, 1


class Credential(ct.Structure):
    _fields_=[("Flags",w.DWORD),("Type",w.DWORD),("TargetName",w.LPWSTR),
              ("Comment",w.LPWSTR),("LastWritten",w.FILETIME),("CredentialBlobSize",w.DWORD),
              ("CredentialBlob",ct.c_void_p),("Persist",w.DWORD),("AttributeCount",w.DWORD),
              ("Attributes",ct.c_void_p),("TargetAlias",w.LPWSTR),("UserName",w.LPWSTR)]


lib=ct.WinDLL("advapi32",use_last_error=True)
PC=ct.POINTER(Credential)
for name,args,result in [
        ("CredWriteW",[PC,w.DWORD],w.BOOL),
        ("CredReadW",[w.LPCWSTR,w.DWORD,w.DWORD,ct.POINTER(PC)],w.BOOL),
        ("CredDeleteW",[w.LPCWSTR,w.DWORD,w.DWORD],w.BOOL),
        ("CredFree",[ct.c_void_p],None)]:
    fn=getattr(lib,name)
    fn.argtypes=args
    fn.restype=result


def validate(key):
    if not (key.isascii() and key.isprintable() and 20<=len(key)<=1200 and not any(c.isspace() for c in key)):
        raise ValueError("Unexpected key format. Use the provider's secret key only.")


def put(role,key):
    validate(key)
    raw=key.encode("ascii")
    buf=ct.create_string_buffer(raw)
    c=Credential(Type=GENERIC,TargetName=PREFIX+ROLES[role],UserName=ROLES[role],
                 CredentialBlobSize=len(raw),CredentialBlob=ct.addressof(buf),Persist=SESSION)
    try:
        if not lib.CredWriteW(ct.byref(c),0):
            raise ct.WinError(ct.get_last_error())
    finally:
        ct.memset(buf,0,len(buf))


def read(role):
    p=PC()
    if not lib.CredReadW(PREFIX+ROLES[role],GENERIC,0,ct.byref(p)):
        raise ct.WinError(ct.get_last_error())
    try:
        if p.contents.Persist!=SESSION:
            raise ValueError("Expected a session-only entry")
        key=ct.string_at(p.contents.CredentialBlob,p.contents.CredentialBlobSize).decode("ascii")
        validate(key)
        return key
    finally:
        lib.CredFree(p)


def clear():
    for label in ROLES.values():
        if not lib.CredDeleteW(PREFIX+label,GENERIC,0) and ct.get_last_error()!=1168:
            raise ct.WinError(ct.get_last_error())


def setup():
    if not sys.stdin.isatty():
        raise ValueError("Use an interactive local terminal.")
    warnings.simplefilter("error",getpass.GetPassWarning)
    print("Session-only Windows credentials. Input is hidden. No network requests.")
    values={}
    for role,name in ROLES.items():
        values[role]=getpass.getpass(name+" API key (hidden): ")
        validate(values[role])
    if values["generator"]==values["judge"]:
        raise ValueError("The two keys must be different.")
    for role,key in values.items():
        put(role,key)
        if read(role)!=key:
            raise ValueError("Credential readback failed.")
    print("SETUP COMPLETE. Both keys stored for this Windows sign-in. No API calls made.")


if __name__=="__main__":
    try:
        if sys.argv[1:]==["--clear"]:
            clear()
            print("Step 18 session entries cleared.")
        elif sys.argv[1:]==[]:
            setup()
        else:
            raise ValueError("No credentials on the command line.")
    except (Exception,KeyboardInterrupt) as exc:
        print("Setup or removal failed. No API calls made. Error type:",type(exc).__name__)
        sys.exit(1)
