"""Check a documentation overlay or emit it with locally maintained registry entries preserved."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

def need(ok,message):
    if not ok:
        raise ValueError(message)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def distinct(pairs):
    need(len(dict(pairs))==len(pairs),"Duplicate JSON key")
    return dict(pairs)

def prepare(root,archive):
    record=json.loads(Path(__file__).with_name("documentation_changes.json").read_bytes())
    need(sha(archive.read_bytes())==record["overlay_sha256"],"Different overlay archive")
    with ZipFile(archive) as z:
        need(len(z.namelist())==record["changed_files"] and z.testzip() is None,"Bad overlay")
        targets={m["path"]:z.read(m["path"]) for m in record["files"]}
    pending={}
    for m in record["files"]:
        key=m["path"]
        need(sha(targets[key])==m["after"],"Mismatch in "+key)
        if key=="docs/FILE_REGISTRY.json":continue
        fingerprint=sha((root/key).read_bytes())
        need(fingerprint in (m["before"],m["after"]),"Merge the newer page first, "+key)
        if fingerprint!=m["after"]: pending[key]=targets[key]
    reg="docs/FILE_REGISTRY.json"
    old=(root/reg).read_bytes()
    doc=json.loads(old,object_pairs_hook=distinct)
    lookup={r["id"]:r for r in doc["entries"]}
    need(len(lookup)==len(doc["entries"]),"Repeated registry ID")
    text=old
    for m in record["registry_rows"]:
        loc=lookup[m["id"]]["location"]
        need(loc.get("path")==m["path"] and loc["sha256"] in (m["before"],m["after"]), "Conflicting registry row "+m["id"])
        if loc["sha256"]==m["after"]:continue
        need(text.count(m["before"].encode())==1,"Review shared digest "+m["id"])
        text=text.replace(m["before"].encode(),m["after"].encode())
        loc["sha256"]=m["after"]
    need(json.loads(text,object_pairs_hook=distinct)==doc,"Unrelated registry change")
    if old!=text:pending[reg]=text
    return pending

if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("project",type=Path,help="project root containing docs")
    a.add_argument("archive",type=Path,help="original EXP-09 to 20 delta")
    a.add_argument("--out",type=Path,help="optional new ZIP path outside the project")
    args=a.parse_args()
    files=prepare(args.project,args.archive)
    print("Pending",len(files),"files. No change to the project.")
    for k in sorted(files):print(k)
    if files and args.out:
        need(not args.out.resolve().is_relative_to(args.project.resolve()),"Choose an output outside the project")
        with ZipFile(args.out,"x") as z:
            for k,v in sorted(files.items()):
                z.writestr(ZipInfo(k,(2026,12,12,0,0,0)),v,compress_type=ZIP_DEFLATED,compresslevel=9)
