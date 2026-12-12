"""A disposable controlled repair of the modal ownership case from EXP-12."""
import re
from lab import admit,need,wire
from exp11_codec import write as original_writer, read as original_reader

def write(source):
    first,rest=source.split(". ",1)
    m=re.fullmatch(r"It is (not )?(possible|probable) that (\w+) (owns|does not own) print (P[0-9]+)",first)
    need(m,"outside the diagnostic syntax")
    outer,mode,owner,verb,tag=m.groups()
    canonical=f"It is {mode} that {owner} owns print {tag}. "+rest
    prod=original_writer(canonical)
    relation,witness=prod["atoms"]
    need(relation["p"]=="owns" and witness["p"]=="part_of","wrong frame")
    h=relation.pop("id")
    relation.pop("e")
    if verb!="owns": relation["polarity"]="negative"
    root={"form":"COMPOUND","op":"NOT","args":[relation]} if outer else relation
    prod["atoms"][0]=dict(id=h,**root,e=[{"at":"s1","text":first}])
    return prod

def read(view):
    first,sibling=view["atoms"]
    outer=first["form"]=="COMPOUND"
    if outer:
        need(first["op"]=="NOT" and set(first)=={"id","form","op","args"},"unsupported outer scope")
        claim,=first["args"]
    else:
        claim=first
    need(claim["form"]=="RELATION" and claim["p"]=="owns" and claim["mode"] in ("probable","possible"),"not modal ownership")
    need(set(claim)<={"form","id","p","roles","polarity","mode"} and set(claim["roles"])=={"owner","property"},"unknown effect")
    need(set(sibling)=={"id","p","roles","form"} and sibling["p"]=="part_of" and sibling["form"]=="RELATION"
         and set(sibling["roles"])=={"part","whole"},"unsupported sibling")
    def label(role):
        need(set(role)=={"ref"},"local role condition")
        return view["display"][role["ref"]]["name"]
    negative=claim.get("polarity","positive")=="negative"
    name,object_name=(label(claim["roles"][k]) for k in ("owner","property"))
    part,whole=(label(sibling["roles"][k]) for k in ("part","whole"))
    text="It is "+("not " if outer else "")+claim["mode"]+" that "+name
    text+=(" does not own " if negative else " owns ")+object_name+". "+part[0].upper()+part[1:]+" is part of "+whole+"."
    return dict(text=text,outer_not=outer,inner_negative=negative,mode=claim["mode"])

def trial(rows):
    out=[]
    for r in rows:
        a=r["view"]["atoms"][0]
        if a.get("p")!="owns" or a.get("mode") not in ("possible","probable"): continue
        rebuilt=[]
        for outer in (False,True):
            for inner in (False,True):
                source=r["source"]
                if outer: source=source.replace("It is ","It is not ",1)
                if inner: source=source.replace(" owns "," does not own ",1)
                packet,v=admit(source,write(source))
                ans=read(wire(v))
                need(ans==dict(text=source,outer_not=outer,inner_negative=inner,mode=a["mode"]),"scope rendering")
                need(v["atoms"][1]==r["view"]["atoms"][1] and v["display"]==r["view"]["display"],"sibling or names")
                need(admit(ans["text"],write(ans["text"]))[1]==v,"round trip")
                if not outer and not inner: need(v==r["view"],"positive base")
                if not outer and inner:
                    prev=original_reader(v)
                    need(prev["text"]==r["reading"]["text"],"missing silent witness")
                rebuilt.append(dict(source=source,packet=packet,reading=ans))
        need(len({x["reading"]["text"] for x in rebuilt})==4,"collapsed scopes")
        out.append(dict(id=r["id"],forms=rebuilt))
    need(len(out)==20,"wrong sample")
    return dict(summary=dict(families=len(out),readbacks=4*len(out),fixed_inner_negatives=len(out)),rows=out)
