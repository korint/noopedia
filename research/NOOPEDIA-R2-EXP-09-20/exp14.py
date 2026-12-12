"""EXP-14. Re-parse every generated passage. No packet can shortcut a step."""
from collections import Counter
import re
from lab import admit, hashed, need, raw, wire

ARMS = ("canonical","one_loss","successive_loss")
N = 20


def author(i):
    """Author source sentences and their independent, scoped scoring keys together."""
    site = ("Elm","Pine","Aspen","Oak","Linden","Spruce")[i//5] + " " + (
            "Archive","Depot","Library","Museum","Store")[i%5]
    town = ("Ridgemont","Stonehaven","Arbor","Chapel")[i%4]
    by = ("Hale","Price","Dunn","West","Patel")[i%5]
    lo, hi = str(1+i%4), str(9+i%7)
    year, n = str(1960+i),str(120+i*7)
    neg, modal = i%3!=0, i%4!=0
    approx = i%5!=1
    route = (("East","South","East"),("North","West","North","West"),
             ("East","West","South"))[i%3]
    sentences, truth = [], []
    def add(sentence,*claim):
        sentences.append(sentence+".")
        truth.append(list(claim))
    add(f"In {year}, {site} held {'about ' if approx else ''}{n} boxes",
        "stock",site,n,"1","boxes",year,"approximate" if approx else "")
    if i%4!=2:
        add(f"At {site}, batch sizes range from {lo} boxes inclusive to {hi} boxes exclusive",
            "batch",site,lo,hi,"1","boxes","[)")
    verb = ("may not have moved" if neg else "may have moved") if modal else (
            "did not move" if neg else "moved")
    add(f"According to {by}, {site} {verb}", "move",site,by,
        "possible" if modal else "", "negative" if neg else "positive")
    add(f"If {site} reopens, {site} may accept donations",
        "permission",site,"reopen",site,"accept","donations","permitted")
    if i%4!=1:
        add(f"{site} uses the annex or the hall or both","use",site,"OR","annex","hall")
    if i%4!=0:
        add(f"The catalog code of {site} is unknown","code",site,True)
    if i%4!=3:
        add(f"At {site}, the tour visits {', '.join(route)} in order","tour",site,list(route))
    add(f"{site} is located in {town}","location",site,town)
    return "\n".join(sentences), truth


def parse(text):
    """A closed English grammar. No access to the oracle or previous view."""
    atoms, display, markers = [], {}, {}
    def ref(name):
        key = name.lower().replace(" ","_")
        display[key] = {"name":name}
        return {"ref":key}
    def prop(site,p,v,**args):
        return {"form":"ATTRIBUTE","p":p,"roles":{"subject":ref(site),**args},"v":v}
    def event(site,p,**args):
        return {"form":"EVENT","p":p,"roles":{"agent":ref(site),**args}}
    def use(site,obj):
        return {"form":"RELATION","p":"uses","roles":{"user":ref(site),"resource":obj}}
    for j,line in enumerate(text.splitlines(),1):
        need(line.endswith("."),"incomplete sentence")
        sentence = line[:-1]
        def match(pattern):
            return re.fullmatch(pattern,sentence)
        if m:=match(r"(?:In (\d{4}), )?(.+?) held (about )?(\d+) boxes(?: in (\d{4}))?"):
            front,site,approx,n,back = m.groups()
            need(not(front and back),"duplicate date")
            v = {"quantity":n,"unit":"1"}
            if approx:
                v["exactness"]="approximate"
            a = prop(site,"count",v,counted_entity="boxes")
            if front or back:
                a["ctx"] = {"applies":{"date":front or back}}
        elif m:=match(r"At (.+?), batch sizes range from (\d+) boxes inclusive to (\d+) boxes (inclusive|exclusive)"):
            site,lo,hi,bound = m.groups()
            a = prop(site,"batch_size",{"range":[lo,hi],"unit":"1",
                "bounds":"[]" if bound=="inclusive" else "[)"},counted_entity="boxes")
        elif m:=match(r"(?:According to (\w+), )?(.+?) (moved|did not move|may (?:not )?have moved)(?: according to (\w+))?"):
            front,site,verb,back = m.groups()
            need(not(front and back),"duplicate holder")
            a = event(site,"move")
            if front or back:
                a["by"]=ref(front or back)
            if verb.startswith("may"):
                a["mode"]="possible"
            if "not" in verb:
                a["polarity"]="negative"
        elif m:=match(r"(?:If (.+?) reopens, )?(.+?) may accept donations(?: if (.+?) reopens)?"):
            front,site,back = m.groups()
            need(not(front and back),"duplicate condition")
            a = {**event(site,"accept",theme="donations"),"mode":"permitted"}
            if front or back:
                a = {"form":"CONDITIONAL","if":event(front or back,"reopen"),"then":a}
        elif m:=match(r"(.+?) uses the annex (or the hall or both|and the hall)"):
            site,op = m.groups()
            a = {"form":"COMPOUND","op":"OR" if op.startswith("or") else "AND",
                 "args":[use(site,"annex"),use(site,"hall")]}
        elif m:=match(r"The catalog code of (.+?) is unknown"):
            a = prop(m[1],"catalog_code",{"unknown":True})
        elif m:=match(r"At (.+?), the tour visits (.+?) in order"):
            a = prop(m[1],"tour_route",m[2].split(", "))
        elif m:=match(r"(.+?) is (?:located )?in (\w+)"):
            a = {"form":"RELATION","p":"located_in","roles":{"located_entity":ref(m[1]),"container":ref(m[2])}}
        else:
            raise ValueError("outside grammar "+sentence)
        markers[f"s{j}"] = line
        atoms.append({"id":f"a{j}",**a,"e":[f"s{j}"]})
    return {"atoms":atoms,"markers":markers,"display":display}


def names(view):
    return lambda ref: view["display"][ref["ref"]]["name"]


def read(view):
    """A deterministic source-free controlled-English writer."""
    name = names(view)
    lines = []
    for a in view["atoms"]:
        p = a.get("p")
        roles = a.get("roles",{})
        if "subject" in roles:
            site,v = name(roles["subject"]),a["v"]
        if p=="count":
            date = a.get("ctx",{}).get("applies",{}).get("date")
            text = site+" held "+("about " if v.get("exactness")=="approximate" else "")+v["quantity"]
            text += " "+roles["counted_entity"]+(" in "+date if date else "")
        elif p=="batch_size":
            lo,hi = v["range"]
            item = roles["counted_entity"]
            text = f"At {site}, batch sizes range from {lo} {item} inclusive to {hi} {item} "
            text += "exclusive" if v["bounds"][1]==")" else "inclusive"
        elif p=="move":
            neg = a.get("polarity")=="negative"
            if "mode" in a:
                verb = "may not have moved" if neg else "may have moved"
            else:
                verb = "did not move" if neg else "moved"
            text = name(roles["agent"])+" "+verb
            if "by" in a:
                text += " according to "+name(a["by"])
        elif p=="accept" or a["form"]=="CONDITIONAL":
            consequent = a.get("then",a)
            need(consequent["mode"]=="permitted" and consequent["p"]=="accept","permission")
            text = name(consequent["roles"]["agent"])+" may accept "+consequent["roles"]["theme"]
            if "if" in a:
                need(a["if"]["p"]=="reopen","condition")
                text += " if "+name(a["if"]["roles"]["agent"])+" reopens"
        elif a["form"]=="COMPOUND":
            left,right = [x["roles"] for x in a["args"]]
            need(left["user"]==right["user"],"separate users")
            disj = a["op"]=="OR"
            text = name(left["user"])+" uses the "+left["resource"]+(" or the " if disj else " and the ")
            text += right["resource"]+(" or both" if disj else "")
        elif p=="catalog_code":
            need(v["unknown"],"unknown code")
            text = f"The catalog code of {site} is unknown"
        elif p=="tour_route":
            text = f"At {site}, the tour visits {', '.join(v)} in order"
        elif p=="located_in":
            text = name(roles["located_entity"])+" is in "+name(roles["container"])
        else:
            raise ValueError("unsupported term")
        lines.append(text+".")
    return "\n".join(lines)


def score_keys(view):
    """Audit the typed output independently of the writer. Compare entire commitments."""
    name = names(view)
    keys = []
    for a in view["atoms"]:
        p = a.get("p")
        r = a.get("roles",{})
        v = a.get("v")
        if a["form"]=="ATTRIBUTE":
            subject = name(r["subject"])
            if p=="count":
                year = a.get("ctx",{}).get("applies",{}).get("date","")
                keys.append(["stock",subject,v["quantity"],v["unit"],r["counted_entity"],year,v.get("exactness","")])
            elif p=="batch_size":
                keys.append(["batch",subject,*v["range"],v["unit"],r["counted_entity"],v["bounds"]])
            elif p=="catalog_code":
                keys.append(["code",subject,v["unknown"]])
            elif p=="tour_route":
                keys.append(["tour",subject,v])
            else:
                raise ValueError(p)
        elif p=="move":
            keys.append(["move",name(r["agent"]),name(a["by"]) if "by" in a else "",
                         a.get("mode",""),a.get("polarity","positive")])
        elif a["form"]=="CONDITIONAL" or p=="accept":
            cond,act = a.get("if"),a.get("then",a)
            keys.append(["permission",name(cond["roles"]["agent"]) if cond else "",
                         cond["p"] if cond else "",name(act["roles"]["agent"]),act["p"],
                         act["roles"]["theme"],act["mode"]])
        elif a["form"]=="COMPOUND":
            first,second = a["args"]
            need(first["p"]==second["p"]=="uses" and first["roles"]["user"]==second["roles"]["user"],"pair")
            keys.append(["use",name(first["roles"]["user"]),a["op"],
                         first["roles"]["resource"],second["roles"]["resource"]])
        elif p=="located_in":
            keys.append(["location",name(r["located_entity"]),name(r["container"])])
        else:
            raise ValueError(p)
    return keys


def weaken(text):
    """Scripted faults in the generated prose. Apply at most one per invocation."""
    rules = [
        ("remove_approximation",r" held about "," held "),
        ("remove_holder",r" according to \w+(?=\.)",""),
        ("close_upper_bound",r" boxes exclusive\."," boxes inclusive."),
        ("erase_condition",r" if [A-Za-z ]+ reopens\.","."),
        ("assert_event",r" may (not )?have moved\.",lambda m:" did not move." if m[1] else " moved."),
        ("reverse_sign",r" did not move\."," moved."),
        ("replace_or_with_and",r" or the hall or both\."," and the hall."),
        ("omit_unknown",r"The catalog code of [A-Za-z ]+ is unknown\.\n",""),
        ("erase_year",r" boxes in \d{4}\."," boxes."),
    ]
    for tag,pat,repl in rules:
        result,n = re.subn(pat,repl,text,count=1)
        if n:
            return result,tag
    for m in re.finditer(r"the tour visits (.+?) in order",text):
        deduped = ", ".join(dict.fromkeys(m[1].split(", ")))
        if deduped!=m[1]:
            return text[:m.start(1)]+deduped+text[m.end(1):],"collapse_repetitions"
    return text,"none"


def multiset(claims):
    return Counter(raw(c).decode() for c in claims)


def minus(left,right):
    gaps = multiset(left)-multiset(right)
    diff = []
    for c in left:
        k = raw(c).decode()
        if gaps[k]:
            gaps[k] -= 1
            diff.append(c)
    return diff


def cycle_case(i):
    source, truth = author(i)
    prod = parse(source)
    packet, initial = admit(source,prod)
    initial_exact = multiset(truth)==multiset(score_keys(initial))
    need(initial_exact,"initial extraction")
    states, traces = {}, {}
    initial_hash = hashed(packet)
    for arm in ARMS:
        view, prior_text, prior_keys, prior_id = wire(initial),source,truth,initial_hash
        steps = []
        for j in range(1,N+1):
            # Only the previous documentary-free view is available to reconstruction.
            clean = read(view)
            sentence,tag = (weaken(clean) if arm=="successive_loss" or (arm=="one_loss" and j==1)
                            else (clean,"none"))
            nxt = parse(sentence)
            after, view = admit(sentence,nxt)
            claims = score_keys(view)
            identifier = hashed(after)
            if identifier not in states:
                states[identifier] = {"text":sentence,"packet":after,"markers":nxt["markers"],
                    "display":view["display"],"view_sha256":hashed(view),
                    "lost":minus(truth,claims),"invented":minus(claims,truth)}
            state = states[identifier]
            need(state["text"]==sentence and state["view_sha256"]==hashed(view),"state key")
            steps.append({"cycle":j,"input_packet":prior_id,"output_packet":identifier,
                        "output_text_sha256":hashed(sentence),"edit":tag,
                        "retained":len(truth)-len(state["lost"]),"lost":len(state["lost"]),
                        "invented":len(state["invented"]),"step_lost":len(minus(prior_keys,claims)),
                        "step_invented":len(minus(claims,prior_keys)),
                        "same_text_as_original":source==sentence,"same_text_as_previous":sentence==prior_text})
            prior_text,prior_keys,prior_id = sentence,claims,identifier
        traces[arm] = steps
    stable = all(s["retained"]==len(truth) and not s["invented"] for s in traces["canonical"])
    isolated = all(not s["step_lost"] and not s["step_invented"] for s in traces["one_loss"][1:])
    last = traces["successive_loss"][-1]
    need(stable and isolated and last["lost"]>1 and last["invented"]>0,"contrast")
    return {"id":f"14-{i+1:03d}","title":truth[0][1]+" repeated reconstruction","source":source,
            "packet":packet,"markers":prod["markers"],"view":initial,
            "reading":{"text":read(initial),"cycle":1,"arm":"canonical"},
            "oracle":truth,"initial_packet_sha256":initial_hash,"traces":traces,"states":states,
            "checks":{"initial_oracle":initial_exact,"controlled_preservation":stable,
                      "isolated_loss_persists":isolated and traces["one_loss"][-1]["lost"]==1,
                      "repeated_loss_visible":last["lost"]>1,"all_reparsed":all(len(t)==N for t in traces.values())},
            "detail":f"At pass 20 the canonical arm retained all {len(truth)} claims. Successive edits retained {last['retained']} and introduced {last['invented']} unmatched claims."}


def run():
    rows = [cycle_case(i) for i in range(30)]
    summary = {"sets":len(rows),"cycles_per_set_per_arm":N,"transitions":len(rows)*N*len(ARMS),
               "original_claims":sum(len(r["oracle"]) for r in rows),
               "stored_output_states":sum(len(r["states"]) for r in rows),"arms":{}}
    for arm in ARMS:
        curve = []
        for j in range(N):
            results = [r["traces"][arm][j] for r in rows]
            curve.append({"cycle":j+1,**{k:sum(s[k] for s in results) for k in [
                          "retained","lost","invented","step_lost","step_invented",
                          "same_text_as_original","same_text_as_previous"]},
                          "sets_exact":sum(not s["lost"] and not s["invented"] for s in results)})
        edits = Counter(s["edit"] for r in rows for s in r["traces"][arm] if s["edit"]!="none")
        terminal = [r["states"][r["traces"][arm][-1]["output_packet"]] for r in rows]
        topics = Counter(c[0] for r in rows for c in r["oracle"])
        lost = Counter(c[0] for state in terminal for c in state["lost"])
        added = Counter(c[0] for state in terminal for c in state["invented"])
        by_type = {k:{"original":count,"lost":lost[k],"invented":added[k]}
                   for k,count in topics.items()}
        summary["arms"][arm] = {"by_cycle":curve,"final":curve[-1],"edits":dict(edits),
                "terminal_by_claim":by_type,
                "last_semantic_change":max((s["cycle"] for s in curve if s["step_lost"] or s["step_invented"]),default=0)}
    return {"summary":summary,"rows":rows}
