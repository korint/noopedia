"""Primary R2 corpus for vocabulary and grammar studies. Never load a scoring oracle."""
import json
import os
from pathlib import Path

BASE=Path(__file__).resolve().parent

def corpus():
    base=json.loads((BASE/"baseline.json").read_bytes())
    for i,packet,view in base["records"]:
        yield i,packet,view
    res=Path(os.environ.get("NOO_RESULTS", BASE/"results"))
    for n in range(9,19):
        f=res/f"exp{n:02}.json"
        if not f.exists():
            if os.environ.get("NOO_RESULTS"):
                raise FileNotFoundError(f)
            continue
        for row in json.loads(f.read_bytes())["rows"]:
            cases=row["inputs"] if n in [15,16,17] and row.get("inputs") else [row]
            for j,item in enumerate(cases,1):
                if item.get("packet") and item["packet"]["atoms"]:
                    suffix="" if len(cases)==1 else f"/{j}"
                    yield row["id"]+suffix,item["packet"],item["view"]
            if n==14:
                from lab import view_of,need,hashed
                for revision,state in sorted(row["states"].items()):
                    new=state["packet"]
                    view=view_of(new,state["display"])[0]
                    need(hashed(view)==state["view_sha256"],"invalid archived view")
                    yield row["id"]+"/state/"+revision[:16],new,view
    # These are generated from primary fixtures, never from their aggregate results.
    from exp19 import CARDS,glossary
    from exp20 import witnesses
    from lab import admit
    for j,c in enumerate(CARDS,1):
        row=glossary(c,j)
        yield row["id"],row["packet"],row["view"]
    letters={}
    for k,source,product,expected in witnesses():
        j=letters.get(k,0)+1
        letters[k]=j
        yield f"20-{ord(k)-64:03}/{j}",*admit(source,product)
