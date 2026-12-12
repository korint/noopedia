"""Common offline R2 research utilities."""
import hashlib,json
from probe import inspect

def need(val,msg):
    if not val:
        raise ValueError(msg)


def raw(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()


def hashed(value):
    return hashlib.sha256(raw(value)).hexdigest()


def wire(obj):
    return json.loads(raw(obj))


def strip(node, refs, markers, site="expression"):
    """Remove evidence only in the positions declared by R2. Respect map-key collisions."""
    if type(node) is list:
        return [strip(a,refs,markers,"value") for a in node]
    if type(node) is not dict:
        return node
    out={}
    for k,v in node.items():
        if k=="e":
            markers.extend(v)
        elif k in {"record","collection","ctx","roles"}:
            out[k]={name:strip(x,refs,markers,"value") for name,x in v.items()}
        elif k in ("v","by"):
            out[k]=strip(v,refs,markers,"value")
        elif k in ("if","then"):
            out[k]=strip(v,refs,markers)
        elif k in ("args","qual"):
            out[k]=[strip(sub,refs,markers) for sub in v]
        else:
            if k=="ref" or (k=="unit" and v!="1"):
                refs.add(v)
            out[k]=v
    return out["v"] if site=="value" and set(out)=={"v"} else out


def view_of(packet,display):
    refs,markers=set(),[]
    roots=[strip(a,refs,markers) for a in packet["atoms"]]
    missing=refs-set(display)
    need(not missing,"missing names "+str(sorted(missing)))
    shown={k:display[k] for k in sorted(refs)}
    need(all(isinstance(d,dict) and set(d)<={"name","symbol"} and
             isinstance(d.get("name"),str) and d["name"].strip() for d in shown.values()),"display schema")
    return {"atoms":roots,"display":shown},markers


def validate(source,product):
    code=hashed(source)
    pair=product.get("source_pair",["d"+code[:16],"v"+code[16:32]])
    packet={"source":pair,"atoms":product["atoms"]}
    display=product.get("display",{})
    units={k:[] for k in ["1",*product.get("units",[])]}
    markers=product.get("markers",{"s1":source if type(source) is str else raw(source).decode()})
    cat={"source":pair,"objects":sorted(display),"units":units,"markers":markers}
    status=inspect(raw(packet),cat)
    return packet,display,markers,status


def admit(source,product):
    packet,ds,markers,status=validate(source,product)
    need(status[0]=='PASS' and packet['atoms'], "bad packet "+str(status))
    view,marks=view_of(wire(packet),wire(ds))
    need(marks, "missing evidence")
    return wire(packet),wire(view)
