"""EXP-16. Versioned withdrawals on a finite set of scoped support paths."""
import re
from lab import admit, hashed, need, validate, wire, view_of, raw
from exp15_reports import row_of
from probe import inspect

# X is the target of an amendment, Y its sibling. B independently warrants X.
# Q is a joint check, E a board assessment, H a comment on that assessment.
# C is the corrected count. Expected eligible associations are hand specified.
SCRIPTS = [
    ("Correction with a second witness", [
        ("+B","XYQEHB"),("-X +C","YQEHBC"),("-B","YQEHC")]),
    ("Last witness before correction", [
        ("-X","YQEH"),("+C","YQEHC"),("+B","YQEHBC")]),
    ("Correction withdrawn in turn", [
        ("-X +C","YQEHC"),("-C","YQEH"),("+B","YQEHB")]),
    ("Joint check loses only its own warrant", [
        ("-Q","XYEH"),("-X +C","YEHC"),("-C","YEH")]),
    ("Withdrawal of the sibling", [
        ("-Y","XQEH"),("-X +C","QEHC"),("+B","QEHBC")]),
    ("Board assessment withdrawn", [
        ("-E","XYQH"),("+B","XYQHB"),("-X +C","YQHBC"),("-B","YQHC")]),
    ("A comment withdrawn independently", [
        ("-H","XYQE"),("-X +C","YQEC"),("+B","YQEBC")]),
    ("Two old paths removed together", [
        ("+B","XYQEHB"),("-B -X +C","YQEHC"),("-Y","QEHC"),("-C","QEH")]),
    ("Independent restatement after amendment", [
        ("-X +C","YQEHC"),("+B","YQEHBC"),("-Y","QEHBC"),("-B","QEHC")]),
    ("Exhausted warrants", [
        ("+B","XYQEHB"),("-X +C","YQEHBC"),("-C -B","YQEH"),("-Y -Q -E -H","")]),
]
# Site, measure, original order, assessment targets and first year.
DOMAINS = [
    ("Ash Grove","trees","XY","X",1970),
    ("Glade Pier","boats","YX","Y",1982),
    ("East Hall","seats","XY","XY",1996),
    ("Old Library","volumes","YX","X",2003),
    ("Cloud Hill","nests","YX","XY",2010),
]


def encode(source):
    lines = source["entries"]
    markers = {f"s{k}":s for k,s in enumerate(lines,1)}
    by_year = {}
    series, display, roots = {}, {}, []
    for i, line in enumerate(lines,1):
        m = re.fullmatch(r"([A-Z][A-Za-z ]+) had (\d+) (\w+) in (\d{4})\.",line)
        e = [f"s{i}"]
        if m:
            place, amount, item, year = m.groups()
            subject = place.lower().replace(" ","_")
            if not roots:
                display[subject] = {"name":place}
                roots.append({"id":"a1","form":"ATTRIBUTE","p":item+"_count",
                              "roles":{"subject":{"ref":subject}},"v":{"collection":series}})
            need(roots[0]["p"] == item+"_count" and subject in display and year not in by_year,
                 "one series of distinct years required")
            member = f"v{len(series)+1}"
            by_year[year] = member
            series[member] = {"quantity":amount,"unit":"1","ctx":{"applies":{"date":year}},"e":e}
        elif line == "The two counts were checked together.":
            need(len(series)==2,"must be a pair")
            roots[0]["qual"] = [{"p":"checked_together","on":[[k] for k in series],"e":e}]
        elif line.startswith("The board assessed"):
            years = re.findall(r"\b\d{4}\b",line)
            need(years and len(years) == len(set(years)), "assessment targets")
            refs = {f"v{j}":{"part":["a1",by_year[y]]} for j,y in enumerate(years,1)}
            display["board"] = {"name":"The board"}
            roots.append({"id":"a2","form":"EVENT","p":"assessed_counts","e":e,
                          "roles":{"agent":{"ref":"board"},"inputs":{"collection":refs}}})
        elif line == "The auditor commented on that assessment.":
            display["auditor"] = {"name":"The auditor"}
            roots.append({"id":"a3","form":"EVENT","p":"commented_on","e":e,
                          "roles":{"agent":{"ref":"auditor"},"target":{"atom":"a2"}}})
        else:
            raise ValueError("outside the report grammar")
    return {"atoms":roots,"display":display,"markers":markers,
            "source_pair":[source["work"],source["edition"]]}


def document(source):
    product = encode(source)
    packet, view = admit(source,product)
    return {"source":source,"packet":packet,"view":view,"markers":product["markers"]}


def read(view):
    """Read a complete answer to the current fully supported series question."""
    names, roots = view["display"], {a["id"]:a for a in view["atoms"]}
    answer = {"counts":[],"checked":[],"assessed":[],"comment":False}
    lines = []
    if not roots:
        return {"text":"No fully supported counts remain in this view.","data":answer}
    owner = roots["a1"]
    place = names[owner["roles"]["subject"]["ref"]]["name"]
    item = owner["p"].removesuffix("_count")
    by_key = {}
    for key,v in owner["v"]["collection"].items():
        need(v["unit"]=="1","only counts are supported")
        amount, year = v["quantity"],v["ctx"]["applies"]["date"]
        by_key[key] = [year,amount]
        answer["counts"].append([place,item,year,amount])
        lines.append(f"A count for {year} lists {amount} {item} at {place}.")
    answer["counts"].sort()
    def phrase(values):
        return " and ".join(f"{n} in {y}" for y,n in values)
    for q in owner.get("qual",[]):
        need(q["p"]=="checked_together","unknown qualification")
        answer["checked"] = sorted(by_key[k] for k, in q["on"])
        lines.append(f"The counts of {phrase(answer['checked'])} were checked together.")
    for a in roots.values():
        if a["form"] != "EVENT":
            continue
        agent = names[a["roles"]["agent"]["ref"]]["name"]
        if a["p"] == "assessed_counts":
            for ref in a["roles"]["inputs"]["collection"].values():
                root, key = ref["part"]
                need(root == owner["id"], "wrong input root")
                answer["assessed"].append(by_key[key])
            answer["assessed"].sort()
            lines.append(f"{agent} assessed {phrase(answer['assessed'])}.")
        elif a["p"] == "commented_on":
            need(roots[a["roles"]["target"]["atom"]]["p"] == "assessed_counts", "wrong event")
            answer["comment"] = True
            lines.append(f"{agent} commented on that assessment.")
    return {"text":" ".join(lines),"data":answer}


def evidence(inputs):
    """Resolve local aliases and bind each to a pinned target, including the co-targets."""
    original, backup, correction = inputs
    a, event, comment = original["packet"]["atoms"]
    members = a["v"]["collection"]
    old = backup["packet"]["atoms"][0]
    change = correction["packet"]["atoms"][0]
    need(all(a[k] == old[k] == change[k] for k in ("p","roles","form")), "wrong scope")
    revised = change["v"]["collection"]["v1"]
    repeat = old["v"]["collection"]["v1"]
    x, = [k for k,val in members.items()
          if {n:v for n,v in val.items() if n!="e"} == {n:v for n,v in repeat.items() if n!="e"}]
    y, = [k for k in members if k!=x]
    need(revised["ctx"] == members[x]["ctx"] and revised["quantity"]!=members[x]["quantity"],
         "correction correspondence")
    def link(d,obj,path):
        return {"occurrence":[*d["packet"]["source"],obj["e"][0]],"target":path}
    catalog = {"X":link(original,members[x],["a1",x]),"Y":link(original,members[y],["a1",y]),
               "Q":link(original,a["qual"][0],["a1","qual",0]),
               "E":link(original,event,["a2"]),"H":link(original,comment,["a3"]),
               "B":link(backup,repeat,["a1",x]),"C":link(correction,revised,["a1","v3"])}
    required = {"Q":[["a1",*p] for p in a["qual"][0]["on"]],
                "E":[ref["part"] for ref in event["roles"]["inputs"]["collection"].values()],
                "H":[[comment["roles"]["target"]["atom"]]]}
    return catalog,required


def project(inputs,catalog,required,live):
    """Bottom-up closure for this acyclic, three-level fixture only."""
    original, _, correction = inputs
    owner, board, note = wire(original["packet"]["atoms"])
    members = owner["v"]["collection"]
    del owner["qual"]
    members["v3"] = wire(correction["packet"]["atoms"][0]["v"]["collection"]["v1"])
    supported, held = {}, {}
    for s in sorted(live):
        if s not in required:
            supported.setdefault(tuple(catalog[s]["target"]),[]).append(s)
    for s in ["Q","E","H"]:
        if s in live:
            missing = [p for p in required[s] if tuple(p) not in supported]
            if missing:
                held[s] = missing
            else:
                supported[tuple(catalog[s]["target"])] = [s]
    for k in list(members):
        if ("a1",k) in supported:
            members[k]["e"] = supported["a1",k]
        else:
            del members[k]
    if ("a1","qual",0) in supported:
        owner["qual"] = [dict(original["packet"]["atoms"][0]["qual"][0],e=["Q"])]
    atoms = [owner] if members else []
    for event in [board,note]:
        key = (event["id"],)
        if key in supported:
            event["e"] = supported[key]
            atoms.append(event)
    packet = {"atoms":atoms}
    display = original["view"]["display"]
    aliases = {s:next(d["markers"][m] for d in inputs if d["packet"]["source"] == [doc,ver])
               for s in sorted(live) for doc,ver,m in [catalog[s]["occurrence"]]}
    status = inspect(raw(packet),{"objects":sorted(display),"units":{"1":[]},"markers":aliases},review=True)
    need(status[0]=="PASS","invalid aggregate "+str(status))
    view, marks = view_of(packet,display)
    need(sorted(marks)==sorted(live-set(held)), "association mismatch")
    return view, held, {"/".join(map(str,k)):v for k,v in sorted(supported.items(),key=lambda x:str(x[0]))}


def expected(place,item,data,targets,active):
    """Independent question-specific truth table over hand-listed eligible paths."""
    active = set(active)
    x = "B" in active or "X" in active
    y = "Y" in active
    assessed = "E" in active and ("X" not in targets or x) and ("Y" not in targets or y)
    keys = [k for k,keep in (("X",x),("Y",y),("C","C" in active)) if keep]
    return {"counts":sorted([place,item,*data[k]] for k in keys),
            "checked":sorted([data["X"],data["Y"]]) if x and y and "Q" in active else [],
            "assessed":sorted(data[k] for k in targets) if assessed else [],
            "comment":"H" in active and assessed}


def actor_score(view,text,target):
    """Score pinned actor identity and controlled event sentences independently."""
    identities = []
    prose = []
    if target["assessed"]:
        identities.append(["assessed_counts","board"])
        values = " and ".join(f"{n} in {year}" for year,n in target["assessed"])
        prose.append(f"The board assessed {values}.")
    if target["comment"]:
        identities.append(["commented_on","auditor"])
        prose.append("The auditor commented on that assessment.")
    actual = [[a["p"],a["roles"]["agent"]["ref"]] for a in view["atoms"] if a["form"]=="EVENT"]
    # The count and joint-check sentences have separate structured tests.
    sentences = [s for s in re.split(r"(?<=\.) ",text)
                 if not s.startswith(("A count for ","The counts of ","No fully supported counts "))]
    return {"identity":sorted(actual)==sorted(identities),"prose":sentences==prose}


def actor_audit(view,reading,target):
    baseline = actor_score(view,reading["text"],target)
    mutants = []
    for actor, field, alternate in (("board","assessed","Another panel"),("auditor","comment","Another reviewer")):
        if not target[field]:
            continue
        for change in ("display","reference"):
            test = wire(view)
            if change=="display":
                test["display"][actor]["name"] = alternate
            else:
                # A different entity can have the same display name.
                replacement = actor+"_other"
                test["display"][replacement] = test["display"].pop(actor)
                for root in test["atoms"]:
                    if root["form"]=="EVENT" and root["roles"]["agent"]["ref"]==actor:
                        root["roles"]["agent"]["ref"] = replacement
            output = read(test)
            score = actor_score(test,output["text"],target)
            mutants.append({"actor":actor,"changed":change,"old_data_match":output["data"]==target,
                            "text_changed":output["text"]!=reading["text"],**score})
    return {"baseline":baseline,"mutations":mutants}


def scenario(number,domain,script,variant):
    place,item,order,targets,start = domain
    title,actions = script
    year = start+variant
    n = 60+number*3
    data = {"X":[str(year),str(n)],"Y":[str(year+1),str(n+12)],"C":[str(year),str(n+4)]}
    def sentence(k):
        dt, value = data[k]
        return f"{place} had {value} {item} in {dt}."
    labels = " and ".join(data[k][0] for k in targets)
    log = [sentence(k) for k in order] + ["The two counts were checked together.",
           f"The board assessed the {labels} "+("counts." if len(targets)>1 else "count."),
           "The auditor commented on that assessment."]
    work = f"study16.{number}"
    inputs = [document({"work":work,"edition":"v1","entries":log}),
              document({"work":work+".other","edition":"v1","entries":[sentence("X")]}),
              document({"work":work,"edition":"v2","entries":[sentence("C")]})]
    catalog, required = evidence(inputs)
    # Check documentary correspondence separately from eligibility and content.
    old_keys = {k:f"v{order.index(k)+1}" for k in order}
    pins = {"X":[work,"v1","s"+old_keys["X"][1]],"Y":[work,"v1","s"+old_keys["Y"][1]],
            "Q":[work,"v1","s3"],"E":[work,"v1","s4"],"H":[work,"v1","s5"],
            "B":[work+".other","v1","s1"],"C":[work,"v2","s1"]}
    destination = {"X":["a1",old_keys["X"]],"B":["a1",old_keys["X"]],"Y":["a1",old_keys["Y"]],
                   "Q":["a1","qual",0],"E":["a2"],"H":["a3"],"C":["a1","v3"]}
    expected_catalog = {k:{"occurrence":v,"target":destination[k]} for k,v in pins.items()}
    # A missing marker in the amendment cannot borrow s2 from edition 1.
    invalid = encode(inputs[2]["source"])
    invalid["atoms"][0]["v"]["collection"]["v1"]["e"] = ["s2"]
    _,_,_,bad = validate(inputs[2]["source"],invalid)
    before = hashed(inputs)
    history = []
    failed_edition = {}
    live = set("XYQEH")
    for step,(action,approved) in enumerate([("initial","XYQEH"),*actions]):
        if step:
            if "+C" in action:
                # Probe an invalid amendment first, then test the valid transaction.
                staged = (live-{"X"})|{"C"}
                retained = staged if bad[0]=="PASS" else live
                retained_view, _, retained_support = project(inputs,catalog,required,retained)
                failed_edition = {"before_step":step,"marker":"s2","diagnostic":wire(bad),
                                  "retained":hashed([retained_view,read(wire(retained_view)),retained_support])}
                failed_edition["unchanged"] = failed_edition["retained"]==history[-1]["digest"]
            for cmd in action.split():
                op,s = cmd
                if op=="+":
                    need(s not in live,"already active")
                    live.add(s)
                else:
                    live.remove(s)
        view, held, supported = project(inputs,catalog,required,live)
        reading = read(wire(view))
        target = expected(place,item,data,targets,approved)
        # Compare with keeping all eligible dependent claims regardless of lost targets.
        flat = {symbol for symbol in ("Q","E","H") if symbol in live}
        needed = {s for s,name in [("Q","checked"),("E","assessed"),("H","comment")] if target[name]}
        proof = {}
        for label in sorted((set(approved)-{"Q","E","H"})|needed):
            path = "/".join(map(str,destination[label]))
            proof.setdefault(path,[]).append(label)
        history.append({"step":step,"action":action,"eligible":sorted(live),"approved":sorted(approved),
                        "supported":supported,"held":held,"view":view,"reading":reading,
                        "oracle":target,"matches":reading["data"] == target and set(approved)==live and proof==supported,
                        "actor_audit":actor_audit(view,reading,target),
                        "dangling_without_recheck":sorted(flat-needed),
                        "digest":hashed([view,reading,supported])})
    # Rerun past answers after the final edit, using the original version pins.
    replays = []
    for h in history:
        view, held, supported = project(inputs,catalog,required,set(h["eligible"]))
        replays.append(hashed([view,read(wire(view)),supported]) == h["digest"] and held == h["held"])
    # Both local a1/v1 paths resolve, although the two readings differ.
    def local_v1(item):
        a = item["view"]["atoms"][0]
        cell = a["v"]["collection"]["v1"]
        return [cell["ctx"]["applies"]["date"],cell["quantity"]]
    stale = {"path":["a1","v1"],"pinned":local_v1(inputs[0]),"wrong_edition":local_v1(inputs[2])}
    checks = {"Every supported answer":all(h["matches"] for h in history),
              "Every historical read":all(replays) and hashed(inputs)==before,
              "Dependency audit":all(sorted(h["held"])==h["dangling_without_recheck"] for h in history),
              "Verified occurrence pins":catalog==expected_catalog,
              "Unresolved correction held":bad[0]=="HOLD" and bad[1][0][0]=="locator_missing" and failed_edition["unchanged"],
              "Rebinding a1 changes the historical answer":stale["pinned"]!=stale["wrong_edition"]}
    checks["Actor references and event prose"] = all(all(h["actor_audit"]["baseline"].values()) for h in history)
    checks["Actor mutation controls"] = all(m["old_data_match"] and m["identity"]==(m["changed"]=="display")
        and m["prose"]==(m["changed"]=="reference") and m["text_changed"]==(m["changed"]=="display")
        for h in history for m in h["actor_audit"]["mutations"])
    held_steps = sum(bool(h["held"]) for h in history)
    return {"id":f"16-{number:03d}","title":f"{place} · {title}",**row_of(inputs),
            "catalog":catalog,"requires":required,"revision_history":history,"checks":checks,
            "correction":{"retired":"X","replacement":"C","failed_staging":failed_edition},"stale_read":stale,
            "historical_replays":sum(replays),"reading":history[-1]["reading"],"answer_view":history[-1]["view"],
            "detail":f"{len(history)} snapshots. A flat eligibility filter left dependent assertions "
                     f"without all their targets in {held_steps} snapshots."}


def run():
    rows = [scenario(10*d+j+1,domain,script,j) for d,domain in enumerate(DOMAINS)
            for j,script in enumerate(SCRIPTS)]
    frames = [h for r in rows for h in r["revision_history"]]
    mutants = [m for h in frames for m in h["actor_audit"]["mutations"]]
    actor_stats = {"baseline_matches":sum(all(h["actor_audit"]["baseline"].values()) for h in frames)}
    for actor in ("board","auditor"):
        cases = [m for m in mutants if m["actor"]==actor]
        display = [m for m in cases if m["changed"]=="display"]
        refs = [m for m in cases if m["changed"]=="reference"]
        actor_stats[actor] = {"active_views":len(display),
             "display_changed_text_old_data_matched":sum(m["text_changed"] and m["old_data_match"] for m in display),
             "display_errors_detected":sum(not m["prose"] for m in display),
             "other_ref_same_text_old_data_matched":sum(not m["text_changed"] and m["old_data_match"] for m in refs),
             "ref_errors_detected":sum(not m["identity"] for m in refs)}
    return {"summary":{"scenarios":len(rows),"actor_audit":actor_stats,"source_packets":sum(len(r["inputs"]) for r in rows),
                       "snapshots":len(frames),"matches":sum(h["matches"] for h in frames),
                       "retained_historical_reads":sum(r["historical_replays"] for r in rows),
                       "snapshots_with_dangling_flat_reads":sum(bool(h["dangling_without_recheck"]) for h in frames),
                       "holds_by_dependency":{s:sum(s in h["held"] for h in frames) for s in "QEH"},
                       "backup_only_old_count":sum("B" in h["eligible"] and "X" not in h["eligible"] for h in frames),
                       "empty_current_answers":sum(not h["reading"]["data"]["counts"] for h in frames),
                       "bad_corrections_held":sum(r["checks"]["Unresolved correction held"] for r in rows)},
            "rows":rows}
