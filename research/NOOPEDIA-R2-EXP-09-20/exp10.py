"""EXP-10. Paired boundary choices on controlled inventory surveys."""
from collections import Counter, defaultdict
from copy import deepcopy
import re
from lab import admit, hashed, need, raw, view_of, wire

ARMS = ("fact", "observation", "topic", "document")
FIELDS = ("count", "capacity", "benchmark")
PLACES = (("Library", "books"), ("Garden", "plants"), ("Depot", "crates"),
          ("Museum", "exhibits"), ("Marina", "boats"))
WINGS = ("East", "South", "North", "West")
NAMES = ("Alder", "Maple", "Birch", "Juniper", "Rowan", "Willow")


def fixture(i):
    """Author a source and an independent list of dated, attributed answers."""
    place, item = PLACES[i % len(PLACES)]
    site = NAMES[i // len(PLACES)] + " " + place
    lines, expected = [], {}
    for j in range(2 + i % 3):
        wing = WINGS[j]
        days = 2 + (i // 3 + j) % 4
        for d in range(days + int(j == 0)):
            day = f"{1990+i}-0{j+1}-0{min(d+1, days)}"
            team = "Survey" if d < days else "Audit"
            count = 10 + i + 2*j + 3*min(d, days-1) + int(team == "Audit" and i % 3 != 1)
            cap = 80 + i + j
            obs = (site, item, wing, day, team)
            lines.append(f"At {site} in {wing} on {day}, {team} recorded {count} {item} with capacity for {cap}.")
            expected[obs + ("count",)] = ["1",str(count)]
            expected[obs + ("capacity",)] = ["1",str(cap)]
            if d == 0:
                opening = obs + ("count",)
            else:
                lines[-1] += f" Its benchmark was {opening[4]}'s count on {opening[3]}."
                expected[obs + ("benchmark",)] = [list(opening), expected[opening]]
    return "\n".join(lines), expected


LINE = re.compile(r"At (.+?) in (\w+) on ([\d-]+), (\w+) recorded (\d+) (\w+) with capacity for (\d+)\."
                  r"(?: Its benchmark was (\w+)'s count on ([\d-]+)\.)?")


def encode(source, arm, doc=None):
    """Parse the same lines afresh under each partition rule."""
    nodes, names, targets, markers = [], {}, {}, {}
    sectors = {}
    def ref(name):
        key = name.lower().replace(" ", "_")
        names[key] = {"name": name}
        return {"ref":key}
    def add(p, value, ctx, attrs):
        a = {"id":"a"+str(len(nodes)+1),"form":"ATTRIBUTE","p":p,
             "roles":{"subject":ref(site),"counted_entity":item},"v":value, **attrs}
        if ctx:
            a["ctx"] = ctx
        nodes.append(a)
        return a
    for n, line in enumerate(source.splitlines(),1):
        site, wing, day, who, qty, item, cap, first, when = LINE.fullmatch(line).groups()
        tag = f"s{n}"
        markers[tag] = line
        local = {"e":[tag], "by":ref(who)}
        ctx = {"section":wing,"applies":{"date":day}}
        entries = {"count":{"quantity":qty,"unit":"1"},"capacity":{"quantity":cap,"unit":"1"}}
        if first:
            entries["benchmark"] = {"part":targets[(wing,when,first)]}
        if arm == "fact":
            for k, val in entries.items():
                a = add(k,val,ctx,local)
                if k == "count":
                    path = [a["id"],"v1"]
        elif arm == "observation":
            a = add("inventory",{"record":entries},ctx,local)
            path = [a["id"],"count"]
        else:
            group = wing if arm == "topic" else "*"
            if group not in sectors:
                shared = {"section":wing} if arm == "topic" else {}
                sectors[group] = add("inventory",{"collection":{}},shared,{})
            a = sectors[group]
            members = a["v"]["collection"]
            key = "v"+str(len(members)+1)
            members[key] = {"record":entries,**local,"ctx":{k:x for k,x in ctx.items() if k not in a.get("ctx",{})}}
            path = [a["id"],key,"count"]
        targets[(wing,day,who)] = path
    pair = [doc or "d"+hashed(source)[:16],"v"+hashed(source)[16:32]]
    return {"atoms":nodes,"display":names,"markers":markers,"source_pair":pair}


def index(view):
    """Translate display and structural paths. Never consult a source, arm, or fixture."""
    out = {}
    display = view["display"]
    for a in view["atoms"]:
        site = display[a["roles"]["subject"]["ref"]]["name"]
        item = a["roles"]["counted_entity"]
        r = (a["id"],)
        v = a["v"]
        for key, node in v.get("collection",{"":v}).items():
            scope = {**a.get("ctx",{}),**node.get("ctx",{})}
            who = display[(a.get("by") or node["by"])["ref"]]["name"]
            group = (site,item,scope["section"],scope["applies"]["date"],who)
            if a["p"] == "inventory":
                for field, val in node["record"].items():
                    path = r + ((key,) if key else ()) + (field,)
                    out[path] = group+(field,),val
            else:
                out[r+("v1",)] = group+(a["p"],),node
    return out


def read(view):
    out = {}
    data = index(view)
    for path, (slot,val) in data.items():
        need(slot not in out,"duplicate scoped fact")
        if "part" in val:
            target, scalar = data[tuple(val["part"])]
            result = [list(target),[scalar["unit"],scalar["quantity"]]]
        else:
            result = [val["unit"],val["quantity"]]
        out[slot] = result
    return out


def tagged(bindings):
    return [[list(k),v] for k,v in sorted(bindings.items())]


def prose(bindings):
    parts = []
    for (place,item,wing,day,by,field), v in sorted(bindings.items()):
        if field == "benchmark":
            target, amount = v
            text = f"used {target[4]}'s {target[-1]} of {amount[1]} {item} on {target[3]} in {target[2]} as a benchmark"
        elif field == "count":
            text = f"recorded {v[1]} {item}"
        else:
            text = f"reported capacity for {v[1]} {item}"
        parts.append(f"In {wing} at {place} on {day}, {by} {text}.")
    return " ".join(parts)


def close(idx, selected, whole):
    expanded = set(selected)
    while True:
        targets = {tuple(idx[p][1]["part"]) for p in expanded if "part" in idx[p][1]}
        if whole:
            roots = {p[0] for p in expanded}
            targets.update(p for p in idx if p[0] in roots)
        if targets <= expanded:
            return expanded
        expanded.update(targets)


def trim(a, paths):
    if a["p"] != "inventory":
        return a
    def subset(rec, keys):
        return {**rec,"record":{k:v for k,v in rec["record"].items() if k in keys}}
    val = a["v"]
    if "collection" in val:
        val = {"collection":{k:subset(v,{p[2] for p in paths if p[1]==k})
              for k,v in val["collection"].items() if any(p[1]==k for p in paths)}}
    else:
        val = subset(val,{p[1] for p in paths})
    return {**a,"v":val}


def answer_key(expected,task):
    # Build exact requested slots from the authored ledger, independently of
    # the runtime lookup on paths. Only one Survey observation per date.
    east = {s:v for s,v in expected.items() if s[2]=="East"}
    latest = max((s[:-1] for s in east if s[4]=="Survey"),key=lambda x:x[3])
    if task=="section":
        return east
    if task=="capacity":
        keys = [latest+("capacity",)]
    elif task=="rivals":
        keys = [latest[:-1]+(by,"count") for by in ("Audit","Survey")]
    else:
        keys = [latest+(k,) for k in FIELDS]
    return {s:east[s] for s in keys}


def query(packet, view, idx, expected, task, day, whole):
    def matches(s):
        return s[2]=="East" and (task=="section" or
            (s[3]==day and ((task=="capacity" and s[4:]==("Survey","capacity")) or
                             (task=="rivals" and s[5]=="count") or
                             (task=="comparison" and s[4]=="Survey"))))
    match = {p for p,(s,v) in idx.items() if matches(s)}
    chosen = close(idx,match,whole)
    owners = {p[0] for p in chosen}
    extra = {p[0] for p in idx if p not in chosen and p[0] in owners}
    payload = [trim(a,[p for p in chosen if p[0]==a["id"]]) for a in packet["atoms"] if a["id"] in owners]
    projection = view_of({"atoms":payload},view["display"])[0]
    envelope = {"snapshot":hashed(packet),"task":task,"section":"East",
                "matches":sorted(match),"context":sorted(chosen-match),
                "partial_owners":sorted(extra),"view":projection}
    if task!="section":
        envelope["day"] = day
    received = wire(envelope)
    got = read(received["view"])
    actual = {s:v for s,v in got.items() if matches(s)}
    want = answer_key(expected,task)
    need(want and actual == want and set(index(received["view"]))==chosen,"query coverage")
    return {"bytes":len(raw(envelope)),"view_bytes":len(raw(projection)),"reads":len(owners),
            "fields":len(chosen),"context_fields":len(chosen-match),
            "owners":sorted(owners),"matches":sorted(match),"context":sorted(chosen-match),
            "partial":sorted(extra),"sha256":hashed(envelope),"answer":tagged(actual)}


def run_case(i,arm):
    source, expected = fixture(i)
    prod = encode(source,arm)
    packet, view = admit(source,prod)
    idx, got = index(view), read(view)
    need(got==expected,"semantic mismatch")
    day = max(s[3] for s in expected if s[2]=="East")
    tasks = ["capacity","rivals","comparison","section"]
    reads = {kind:{q:query(packet,view,idx,expected,q,day,whole) for q in tasks}
             for kind,whole in [("selected",False),("whole",True)]}
    rival = reads["selected"]["rivals"]["answer"]
    conflict = len({v[1] for k,v in rival})>1
    need(len(rival)==2 and conflict==(i%3!=1),"rivals")
    links = [(p,tuple(v["part"])) for p,(_,v) in idx.items() if "part" in v]
    edits = {}
    for kind,field in [("linked","count"),("isolated","capacity")]:
        target = next(p for p,(s,_) in idx.items() if s[2]=="East" and s[5]==field)
        old = idx[target][1]["quantity"]
        change = str(int(old)+1)
        lines = source.splitlines()
        phrase = "recorded " if field=="count" else "capacity for "
        lines[0] = lines[0].replace(phrase+old,phrase+change)
        new_source = "\n".join(lines)
        changed, revised_view = admit(new_source,encode(new_source,arm,packet["source"][0]))
        revised = read(revised_view)
        changed_roots = [a for a,b in zip(changed["atoms"],packet["atoms"]) if a!=b]
        affected = {s for s in got if got[s]!=revised[s]}
        touched = [p for p in idx if p[0]==target[0]]
        need(len(changed_roots)==1 and
             affected == {idx[target][0]} | {idx[p][0] for p,t in links if t==target},"scope of edit")
        revised_packet = {"source":changed["source"],"atoms":[
            changed_roots[0] if a["id"]==target[0] else a for a in packet["atoms"]]}
        need(hashed(revised_packet)==hashed(changed),"delta failed to reproduce revision")
        edits[kind] = {"target":target,"replacement":change,"revised_source":changed["source"],
             "new_line":lines[0],"new_root":changed_roots[0],"packet_sha256":hashed(changed),
             "root_bytes":len(raw(changed_roots[0])),"co_resident_other_fields":len(touched)-1,
             "changed_meanings":len(affected),"dependent_rechecks":len(affected)-1}
    # Substitute a valid address of the wrong property, then admit and read as usual.
    wrong = deepcopy(prod)
    p,t = links[0]
    other = next(q for q,(s,v) in idx.items() if s==idx[t][0][:-1]+("capacity",))
    value = index(wrong)[p][1]
    value["part"] = list(other)
    bad, bad_view = admit(source,wrong)
    diff = {s:v for s,v in read(bad_view).items() if expected.get(s)!=v}
    need(list(diff)==[idx[p][0]],"adverse control")
    whole = reads["whole"]
    root_sets = [set(whole[q]["owners"]) for q in tasks]
    pure = Counter(x for q in reads["selected"].values() for x in set(q["owners"])-set(q["partial"]))
    metrics = {"roots":len(packet["atoms"]),"packet_bytes":len(raw(packet)),"view_bytes":len(raw(view)),
               "recovered_fields":len(got),"links":len(links),
               "cross_root_links":sum(p[0]!=t[0] for p,t in links),
               "repeated_owner_reads":sum(map(len,root_sets))-len(set.union(*root_sets)),
               "reused_without_surplus":sum(n-1 for n in pure.values()),"rival_pairs":1,
               "disagreements":int(conflict)}
    return {"title":f"{next(iter(got))[0]} inventory by {arm}","document":i+1,"arm":arm,
        "source":source,"packet":packet,"markers":prod["markers"],"view":view,
        "reading":{"text":prose(got),"fields":tagged(got)},"oracle":tagged(expected),
        "queries":reads,"metrics":metrics,"edits":edits,
        "adverse":{"path":p,"substitution":other,"valid_packet_hash":hashed(bad),"incorrect":tagged(diff)},
        "checks":{"full_scope":got==expected,"rivals_preserved":len(rival)==2,
                  "eight_reads":sum(map(len,reads.values()))==8,"wrong_property_detected":len(diff)==1,
                  "edits_scoped":len(edits)==2},
        "detail":f"{len(got)} fields recovered from {metrics['roots']} roots. The two counts " +
                  ("disagree." if conflict else "agree.")}


def run():
    rows, totals = [], {}
    for arm in ARMS:
        counts = Counter()
        tasks = defaultdict(Counter)
        for i in range(30):
            r = run_case(i,arm)
            rows.append({"id":f"10-{len(rows)+1:03d}",**r})
            counts.update(r["metrics"])
            for edit,e in r["edits"].items():
                for m in ["root_bytes","co_resident_other_fields","dependent_rechecks"]:
                    counts[edit+"_"+m] += e[m]
            for kind,queries in r["queries"].items():
                for q,v in queries.items():
                    for m in ["bytes","view_bytes","fields","reads"]:
                        tasks[q][kind+"_"+m] += v[m]
                        counts[kind+"_"+m] += v[m]
                    if kind=="selected":
                        counts["selective_smaller"] += int(v["bytes"]<r["queries"]["whole"][q]["bytes"])
        totals[arm] = {**counts,"by_task":dict(tasks)}
    wins = {}
    for q in ["capacity","rivals","comparison","section","combined"]:
        wins[q] = {}
        for kind in ("selected","whole"):
            best = Counter()
            for i in range(1,31):
                costs = {r["arm"]:sum(v["bytes"] for task,v in r["queries"][kind].items()
                          if task==q or q=="combined") for r in rows if r["document"]==i}
                best["+".join(k for k in ARMS if costs[k]==min(costs.values()))] += 1
            wins[q][kind] = dict(best)
    return {"summary":{"documents":30,"cases":len(rows),"paired_queries":4*len(rows),
                        "minimum_bytes_documents":wins,
                        "valid_wrong_target_detected":sum(r["checks"]["wrong_property_detected"] for r in rows),
                        "totals_per_arm":totals},"rows":rows}
