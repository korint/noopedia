"""Independent readback and mutation audit across the ten new source suites."""
from collections import Counter,defaultdict
from pathlib import Path
import tempfile,sqlite3,json,os
from lab import need,hashed,inspect,raw,view_of,wire
from corpus import corpus

def reverse_maps(x):
    if type(x)==list: return [reverse_maps(v) for v in x]
    if type(x)==dict: return {k:reverse_maps(v) for k,v in reversed(x.items())}
    return x

def storage():
    cases=list(corpus())
    roots=0
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"replay.db"
        db=sqlite3.connect(path)
        db.executescript("""
        CREATE TABLE envelope(k TEXT PRIMARY KEY,fields BLOB,display BLOB);
        CREATE TABLE atom(k TEXT,idx INTEGER,id TEXT,v BLOB,PRIMARY KEY(k,id),UNIQUE(k,idx));
        """)
        for i,p,v in cases:
            db.execute("INSERT INTO envelope VALUES (?,?,?)",(i,raw({k:x for k,x in p.items() if k!="atoms"}),raw(v["display"])))
            for j,a in enumerate(p["atoms"]):
                db.execute("INSERT INTO atom VALUES (?,?,?,?)",(i,j,a["id"],raw(a)))
                roots+=1
        db.commit()
        db.close()
        db=sqlite3.connect(path.as_uri()+"?mode=ro",uri=True)
        for i,p,v in cases:
            meta,display=db.execute("SELECT fields,display FROM envelope WHERE k=?",(i,)).fetchone()
            payload=json.loads(meta)
            payload["atoms"]=[json.loads(r[0]) for r in db.execute("SELECT v FROM atom WHERE k=? ORDER BY idx",(i,))]
            need(raw(payload["atoms"])==raw(p["atoms"]) and payload==p,"storage "+i)
            projected,_=view_of(payload,json.loads(display))
            need(projected==v,"source-free projection "+i)
        db.close()
    return dict(packets=len(cases),root_reads=roots,matching_views=len(cases))

def audit():
    from guard import accepts
    from exp19 import vocabulary
    from exp09_reader import read as a
    from exp10 import read as b
    from exp11_codec import read as c
    from exp13 import read as d
    from exp14 import read as e
    from exp15_reports import read as f
    from exp16 import read as g
    from exp18_reader import read as h
    readers=[a,b,c,c,d,e,f,g,f,h]
    stats=storage()
    issues=[]
    seeds=[]
    totals=Counter()
    num=Counter()
    grouped={}
    dr=Path(os.environ["NOO_RESULTS"])
    for n,reader in enumerate(readers,9):
        records=json.loads((dr/f"exp{n:02}.json").read_bytes())["rows"]
        stats_n=Counter()
        for row in records:
            for j,item in enumerate(row.get("inputs",[row]),1):
                key=row["id"]+(f"/{j}" if row.get("inputs") else "")
                p,v=item["packet"],item["view"]
                units={u:[] for ns,u,*_ in vocabulary(p) if ns=="unit"}
                src=item["source"]
                markers=item.get("markers",{"s1":src if type(src)==str else raw(src).decode()})
                cat={"objects":list(v["display"]),"markers":markers,"source":p["source"],"units":units}
                need(inspect(raw(p),cat)[0]=="PASS","repeat check "+key)
                stats_n["rechecked"]+=1
                stats_n["original_view_allowed"]+=int(accepts(n,v))
                original=reader(wire(v))
                swapped=reader(reverse_maps(v))
                if swapped!=original:
                    issues.append(dict(case=key,change="map_order"))
                    stats_n["map_change"]+=1
                if isinstance(original,dict) and "text" in original:
                    need(all(swapped[k]==z for k,z in original.items() if k!="text"),"map changed answers "+key)
                else: need(original==swapped,"map order "+key)
                seen=False
                for k,root in enumerate(p["atoms"]):
                    if root.get("polarity","positive")!="positive":continue
                    new=wire(p)
                    new["atoms"][k]["polarity"]="negative"
                    if inspect(raw(new),cat)[0]!="PASS": continue
                    nv,_=view_of(new,v["display"])
                    series="other" if seen else "first"
                    prefix="extra_" if seen else ""
                    stats_n[prefix+"eligible"]+=1
                    seen=True
                    try:
                        other=reader(wire(nv))
                    except (ValueError, KeyError, TypeError, IndexError, AssertionError) as err:
                        kind="exception"
                        other=str(type(err).__name__)
                    else:
                        if other==original: kind="unchanged"
                        elif isinstance(original,dict) and "text" in original and original["text"]==other.get("text"): kind="unchanged_text"
                        else: kind="changed"
                    stats_n[prefix+kind]+=1
                    screen="forward" if accepts(n,nv) else "hold"
                    stats_n[prefix+screen]+=1
                    if screen=="forward" and kind!="changed":
                        stats_n[prefix+"forwarded_without_visible_change"]+=1
                    if screen=="hold" and kind=="changed":
                        stats_n[prefix+"held_despite_change"]+=1
                    if num[(n,series,kind)]==0:
                        def clean(x):
                            return sorted([[list(key),val] for key,val in x.items()]) if n==10 and isinstance(x,dict) else x
                        seeds.append(dict(case=key,kind=kind,series=series,slot=root["id"],first=clean(original),second=clean(other)))
                    num[(n,series,kind)]+=1
                    issues.append(dict(case=key,change="negative",target=root["id"],result=kind,series=series,screen=screen))
                if not seen: stats_n["no_eligible_root"]+=1
        grouped[f"{n:02}"]=dict(stats_n)
        totals.update(stats_n)
    stats.update(totals)
    return dict(summary=stats,by_study=grouped,samples=seeds,outcomes=issues)
