"""EXP-19. Semantic positions, growth, curated equivalence and dictionary readback."""
from collections import Counter, defaultdict
import json
from hashlib import sha256
from lab import admit, need, hashed, wire
from corpus import corpus

def shape(value):
    if type(value) is str: return "text"
    if type(value) is bool: return "boolean"
    if type(value) is list: return "array"
    heads=set(value)&{"ref","part","atom","quantity","range","unknown","date","time","record","collection","v"}
    need(len(heads)==1,repr(value)[:100])
    h=next(iter(heads))
    return shape(value["v"]) if h=="v" else h

def vocabulary(packet):
    """Parse by position. 'e' inside a record is a semantic field."""
    def walk(x,owner,expression=False):
        if type(x) is list:
            for a in x: yield from walk(a,owner)
            return
        if type(x) is not dict: return
        if expression:
            form=x.get("form","QUAL")
            owner=x.get("p",form)
            if "p" in x: yield "predicate",owner,form,shape(x["v"]) if "v" in x else "roles"
        for k,pos in [("roles","role"),("record","field"),("ctx","context")]:
            for term,y in x.get(k,{}).items():
                yield pos,term,owner,shape(y)
                yield from walk(y,owner+"."+term)
        for y in x.get("collection",{}).values(): yield from walk(y,owner)
        for k in ["v","by"]:
            if k in x: yield from walk(x[k],owner)
        for k in ["mode","unit"]:
            if k in x: yield k,x[k],owner,"binding"
        for k in ["if","then"]:
            if k in x: yield from walk(x[k],owner,True)
        for k in ["qual","args"]:
            for a in x.get(k,[]): yield from walk(a,owner,True)
    for a in packet["atoms"]: yield from walk(a,"",True)

def inventory(records):
    log=defaultdict(Counter)
    samples=defaultdict(dict)
    counts=Counter()
    for i,p,v in records:
        counts[i[:2]]+=1
        for ns,name,owner,typ in vocabulary(p):
            k=(ns,name)
            log[k][(owner,typ)]+=1
            samples[k].setdefault((owner,typ),i)
    return log,samples,counts
# Approved equivalents exist only inside this experimental dialect.
# The contrasting reading would invalidate a universal string replacement.
CARDS=[
 ("predicate","population","inhabitant_count","Number of people in the specified population with its original basis.", "count","Counts may concern vessels or animals."),
 ("predicate","name","appellation","A name by which the subject is designated.","title","A particular formal title is a narrower claim."),
 ("predicate","located_in","situated_in","The location relation with the same two argument functions.","part_of","Location alone does not establish membership."),
 ("predicate","precedes","comes_before","A precedence relation in the specified ordering.","causes","Order alone supplies no mechanism or cause."),
 ("predicate","temperature","thermal_reading","Temperature on the stated scale for this vocabulary.","temperature_anomaly","A departure from a reference is a different quantity."),
 ("role","subject","property_bearer","The bearer of an attributed property.","agent","An event agent need not bear that property."),
 ("role","recipient","receiver_of_transfer","The receiving participant in a transfer.","beneficiary","The party who benefits need not receive the item."),
 ("role","agent","acting_party","The actor in the stated relation or occurrence.","observer","Observation does not entail participation in the action."),
 ("context","applies","valid_at","The applicability time of the supplied binding.","assertion_time","An assertion about the past can be made later."),
 ("context","observation_time","observed_at","Time of observation.","event_time","The observation can occur after the event."),
 ("context","publication_time","published_at","Publication time of the specified work or edition.","revision_time","Revision can precede release."),
 ("context","counted_entity","counted_class","The population of interest of a count.","basis","The basis is how a count was established."),
 ("field","latitude","lat_angle","Latitude in the given reference frame.","longitude","Longitude uses a different axis."),
 ("field","longitude","lon_angle","Longitude in the given reference frame.","latitude","Latitude uses a different axis."),
 ("field","numerator","top_term","The numerator of the given fraction.","denominator","Exchanging the operands usually changes the number."),
 ("field","start","opening_boundary","Start boundary of the structured value.","end","End and start have distinct functions.")
]

def glossary(card,i):
    space,key,alias,definition,foil,why=card
    source={"use":space,"headword":key,"equivalent":alias,"text":definition}
    subject={"ref":"term_ref"}
    atoms=[{"id":f"a{j}","form":"ATTRIBUTE","p":p,"roles":{"subject":subject},"v":source[field],"e":["s1"]}
           for j,(p,field) in enumerate([("name","headword"),("alternate_name","equivalent"),("definition","text"),("usage","use")],1)]
    packet,view=admit(source,{"atoms":atoms,"display":{"term_ref":{"name":"Term"}}})
    read={a["p"]:a["v"] for a in view["atoms"]}
    need((read["usage"],read["name"],read["alternate_name"],read["definition"])==card[:4],"dictionary")
    return {"id":f"19-{i:03}","title":key+" / "+alias,"source":source,"packet":packet,"view":view,"reading":read,
            "contrast":foil,"detail":why,"checks":{"headword, alias, meaning and site preserved":True}}

def recode(pkt,dictionary):
    hits=Counter()
    def change(site,key):
        if (site,key) in dictionary:
            hits[(site,key)]+=1
            return dictionary[(site,key)]
        return key
    def walk(x,expr=False):
        if type(x) is list: return [walk(a) for a in x]
        if type(x) is not dict: return x
        out={}
        for k,v in x.items():
            if k=="p" and expr: out[k]=change("predicate",v)
            elif k in ("ctx","roles","record"):
                pos={"ctx":"context","roles":"role","record":"field"}[k]
                out[k]={(name if k=="roles" and name in ("subject","property_bearer") and x.get("form")!="ATTRIBUTE"
                         else change(pos,name)):walk(y) for name,y in v.items()}
                need(len(out[k])==len(v),"semantic key collision")
            elif k=="collection": out[k]={name:walk(y) for name,y in v.items()}
            elif k in ("v","by"): out[k]=walk(v)
            elif k in ("if","then"): out[k]=walk(v,True)
            elif k in ("args","qual"): out[k]=[walk(y,True) for y in v]
            elif k=="part":
                # Path renaming needs typed resolution even when a path looks like a field.
                out[k]=[v[0]]+[change("field",n) if not (n.startswith("v") and n[1:].isdigit()) else n for n in v[1:]]
            elif k=="on": out[k]=[[change("field",n) if not (n.startswith("v") and n[1:].isdigit()) else n for n in path] for path in v]
            else: out[k]=v
        return out
    return dict(pkt,atoms=[walk(a,True) for a in pkt["atoms"]]),hits

def run():
    data=list(corpus())
    need(len(data)==len(set(i for i,_,_ in data)),"duplicate corpus case id")
    log,samples,counts=inventory(data)
    site=defaultdict(set)
    per_group=defaultdict(set)
    detail=[]
    for (ns,term),counter in sorted(log.items()):
        for (frame,head),count in sorted(counter.items()):
            detail.append({"position":ns,"term":term,"frame":frame,"head":head,"occurrences":count,"example":samples[ns,term][frame,head]})
        if ns!="unit": site[term].add(ns)
    for i,p,v in data:
        per_group[i[:2]].update((ns,t) for ns,t,*_ in vocabulary(p) if ns!="unit")
    order=[s for s in ["QC","QM","QX","RC"] if s in counts]+sorted(k for k in counts if k[0].isdigit())
    need(set(order)==set(counts),"unrecognised study "+repr(sorted(counts)))
    def growth(groups):
        known=set()
        records=[]
        for g in groups:
            delta=sorted(per_group[g]-known)
            known.update(per_group[g])
            records.append(dict(group=g,packets=counts[g],new=len(delta),total=len(known),first=delta))
        return records
    forward=growth(order)
    backwards=growth(order[::-1])
    need(forward[-1]["total"]==backwards[-1]["total"],"vocabulary union")
    rows=[glossary(c,i) for i,c in enumerate(CARDS,1)]
    reverse={(r["reading"]["usage"],r["reading"]["alternate_name"]):r["reading"]["name"] for r in rows}
    translate={(ns,t):alias for ns,t,alias,*_ in CARDS}
    need(not(set(log)&set(reverse)),"an alias already means something else")
    protected=("role","subject")
    safe={k:v for k,v in translate.items() if k!=protected}
    protected_hits,other_touched,other_changes=0,0,0
    touched=0
    exchanged=Counter()
    indexes=[]
    for i,p,v in data:
        foreign,hits=recode(p,translate)
        if foreign==p: continue
        touched+=1
        exchanged.update(hits)
        protected_hits+=int(bool(hits[protected]))
        preserved,allowed_hits=recode(p,safe)
        if preserved!=p:
            need(recode(wire(preserved),reverse)[0]==p,"protected path exchange "+i)
            other_touched+=1
            other_changes+=sum(allowed_hits.values())
        recovered,_=recode(wire(foreign),reverse)
        need(recovered==p,"reverse error "+i)
        indexes.append([i,sum(hits.values()),hashed(p),hashed(foreign)])
    for row in rows:
        c=row["reading"]
        row["affected_occurrences_including_paths"]=exchanged[(c["usage"],c["name"])]
        collision=(c["usage"],row["contrast"])
        row["checks"]["contrast stays distinct"]=reverse.get(collision,row["contrast"])!=c["name"]
        need(all(row["checks"].values()),"alias collision")
    forms={term:sorted(set(frame for frame,head in counter)) for (ns,term),counter in log.items() if ns=="predicate"}
    poly={term:forms[term] for term in sorted(forms) if len(forms[term])>1}
    multi={t:sorted(s) for t,s in sorted(site.items()) if len(s)>1}
    # A homograph with the same spelling and site. Require a reviewed meaning.
    contrasts=[["QM-route","stop","ATTRIBUTE","visit on route"],["05-088A","stop","EVENT","cessation"]]
    for i,key,f,meaning in contrasts:
        need(any(a.get("p")==key and a["form"]==f for j,p,v in data if i==j for a in p["atoms"]),"missing stop witness")
    # Independent negative control against a bad spelling-only merge.
    witness={"atoms":[{"p":"event_time","ctx":{"event_time":{"date":"1997"}},"v":{"record":{"event_time":"event_time"}}}]}
    after,_=recode(witness,{("context","event_time"):"occurred_at"})
    need(after["atoms"][0]["p"]=="event_time" and after["atoms"][0]["v"]==witness["atoms"][0]["v"] and "occurred_at" in after["atoms"][0]["ctx"],"map collision")
    return dict(count_trial=count_trial(),summary=dict(packets=len(data),roots=sum(len(p["atoms"]) for i,p,v in data),semantic_positions=forward[-1]["total"],
                     spellings=len(site),across_namespaces=len(multi),predicates_multiple_sites=len(poly),distinct_by_site=dict(sorted(Counter(n for n,t in log).items())),
                     authored_cards=len(rows),with_usage=sum(1 for r in rows if r["affected_occurrences_including_paths"]),
                     affected_packets=touched,reversible_packets=len(indexes),rewritten_occurrences=sum(exchanged.values()),
                     distinct_mapped_terms=len(exchanged),
                     affected_mandatory_subject_packets=protected_hits,required_subject_sites=exchanged[protected],
                     retained_subject_affected=other_touched,retained_subject_occurrences=other_changes,
                     unique_packet_trees=len({sha256(json.dumps(p,sort_keys=True,ensure_ascii=False).encode()).hexdigest() for _,p,v in data}),contrasts_kept=len(rows)),
                rows=rows,usage=detail,forward=forward,reverse=backwards,homographs=multi,
                predicate_frames=poly,same_predicate_different_senses=contrasts,changed_packet_digests=indexes)
def count_trial():
    """Only these two writers declare a closed inventory of explicitly counted classes."""
    import os
    from pathlib import Path
    from lab import raw,view_of,inspect
    from exp15_reports import read
    classes="boats residents nests seats houses volumes trees containers pupils moorings benches wagons lambs looms visitors rooms seedlings ponies lamps pallets"
    table={k+"_count":k for k in classes.split()}
    catalogue={x:k for k,x in table.items()}
    cost_before=cost_after=0
    used=Counter()
    examples=[]
    for n in (15,17):
        path=Path(os.environ["NOO_RESULTS"])/f"exp{n}.json"
        for row in json.loads(path.read_bytes())["rows"]:
            for j,item in enumerate(row["inputs"],1):
                old=item["packet"]
                candidate=wire(old)
                a,=candidate["atoms"]
                material=table[a["p"]]
                if not used[material]: examples.append([row["id"],j,a["p"],material])
                used[material]+=1
                need("counted_entity" not in a["ctx"] and a["v"]["unit"]=="1","unknown count profile")
                a["p"]="count"
                a["ctx"]["counted_entity"]=material
                display=item["view"]["display"]
                catalog=dict(objects=list(display),source=old["source"],markers=item["markers"],units={"1":[]})
                need(inspect(raw(candidate),catalog)[0]=="PASS","count re-encoding")
                selected,_=view_of(candidate,display)
                base=read(item["view"])["data"][0]
                z=selected["atoms"][0]
                frame=z["ctx"]
                names=selected["display"]
                reading=dict(item=frame["counted_entity"],place=names[z["roles"]["subject"]["ref"]]["name"],
                      date=frame["applies"]["date"],method=frame["method"],
                      holder=names[z["by"]["ref"]]["name"] if "by" in z else None,
                      sign=z.get("polarity","positive"),mode=z.get("mode","asserted"),
                      exactness=z["v"].get("exactness","unspecified"),count=z["v"]["quantity"])
                need(reading==base,"changed count interpretation")
                cost_before+=len(raw(old))
                cost_after+=len(raw(candidate))
                a["p"]=catalogue[a["ctx"].pop("counted_entity")]
                need(candidate==old,"inverse with evidence")
    return dict(packets=sum(used.values()),specific_predicates=len(used),generic_predicates=1,classes=dict(used),
                before_bytes=cost_before,after_bytes=cost_after,examples=examples)
