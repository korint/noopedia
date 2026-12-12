"""Replay the published experiments, with parallel independent modules and a serial corpus pass."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from importlib import import_module
from pathlib import Path
import tempfile
import os,json,sys,hashlib
from lab import raw,need

HERE=Path(__file__).resolve().parent
SIZES={9:50,10:120,11:500,12:400,13:100,14:30,15:20,16:50,17:30,18:100,19:16,20:9}

def save(file,value):
    file.write_bytes(raw(value)+b"\n")

def perform(n):
    k=f"exp{n:02}"
    val=import_module(k).run()
    rows=val["rows"]
    need(len(rows)==len(set(r["id"] for r in rows))==SIZES[n],k+" size")
    need(all(r["id"].startswith(f"{n:02}") for r in rows),k+" ids")
    save(Path(os.environ["NOO_RESULTS"])/(k+".json"),val)
    return k,val["summary"]

def replay(dest,jobs):
    os.environ["NOO_RESULTS"]=str(dest)
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        out=dict(pool.map(perform,range(9,19)))
    for n in (19,20):
        k,s=perform(n)
        out[k]=s
    from audit import audit
    log=audit()
    save(dest/"audit.json",log)
    from repair_scope import trial
    repaired=trial(json.loads((dest/"exp12.json").read_bytes())["rows"])
    save(dest/"scope_trial.json",repaired)
    out["scope_trial"]=repaired["summary"]
    out["audit"]=log["summary"]
    save(dest/"summary.json",out)
    return out

def digest(f): return hashlib.sha256(f.read_bytes()).hexdigest()

def verify(root):
    official=HERE/"results"
    need(set(f.name for f in root.iterdir())==set(f.name for f in official.glob("*.json")),"output inventory differs")
    for f in sorted(root.glob("*.json")):
        need(digest(f)==digest(official/f.name),"replay differs on "+f.name)
        print("MATCH",f.name,digest(f))
    if (HERE/"SHA256SUMS").exists():
        for line in (HERE/"SHA256SUMS").read_text().splitlines():
            h,fn=line.split("  ",1)
            need(h==digest(HERE/fn),"manifest differs on "+fn)
        print("Matched packaged manifest.")
    print("All regenerated result files are identical.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out",type=Path,help="new or empty results directory")
    mode.add_argument("--verify",action="store_true",help="compare an independent run in a temporary directory")
    p.add_argument("--jobs",type=int,default=5)
    args=p.parse_args()
    if args.verify:
        with tempfile.TemporaryDirectory() as tmp:
            replay(Path(tmp),args.jobs)
            verify(Path(tmp))
    else:
        dst=args.out.resolve()
        dst.mkdir(parents=True,exist_ok=True)
        need(not any(dst.iterdir()),"choose an empty directory")
        print(json.dumps(replay(dst,args.jobs),ensure_ascii=False,indent=2))
