"""Nine paired deletion experiments. All authorship and scoring are local."""
from collections import Counter, defaultdict
from decimal import Decimal
from corpus import corpus
from lab import admit, need, raw, wire, validate, view_of
from probe import ANN


def sites(packet):
    """Count by grammar position, including qualifications and nested expressions.
    Never interpret map keys, exact evidence requests or display labels as syntax.
    """
    def annotations(node):
        for val in node.get("ctx", {}).values():
            yield from value(val, "context")

    def value(v, site):
        if not isinstance(v, dict):
            return
        if ANN & v.keys():
            yield "H", site
        if "polarity" in v:
            yield "C", (site, v["polarity"])
        if "exactness" in v:
            yield "D", v["exactness"]
        if "atom" in v:
            yield "G", site
        yield from annotations(v)
        for key, letter in (("record", "E"), ("collection", "F")):
            if key in v:
                yield letter, site
                if key == "collection" and "order" in v:
                    yield "B", site
                for item in v[key].values():
                    yield from value(item, "member" if site == "binding" else site)

    def expr(node, site="expression"):
        if node.get("form") in ("EVENT", "RELATION"):
            yield "I", (node["p"], node["form"])
        if "polarity" in node:
            yield "C", (site, node["polarity"])
        yield from annotations(node)
        for val in node.get("roles", {}).values():
            yield from value(val, "role")
        if "v" in node:
            yield from value(node["v"], "binding")
        for q in node.get("qual", []):
            yield "A", len(q["on"])
            yield from expr(q, "qualification")
        for k in ("if", "then"):
            if k in node:
                yield from expr(node[k])
        for arg in node.get("args", []):
            yield from expr(arg)

    for atom in packet["atoms"]:
        yield from expr(atom)


def exposure():
    xs = list(corpus())
    count, seen, visible, sample = Counter(), Counter(), Counter(), defaultdict(list)
    uses, outside = defaultdict(set), defaultdict(set)
    other = Counter()
    for cid, packet, view in xs:
        touched = set()
        for letter, site in sites(packet):
            count[letter] += 1
            touched.add(letter)
            if letter == "I":
                uses[site[0]].add(site[1])
                if not cid.startswith("20-"):
                    outside[site[0]].add(site[1])
            if letter == "C" and site[1] == "negative":
                count["negative"] += 1
                if site[0] != "expression":
                    count["nonexpression_negative"] += 1
            if letter == "H" and site in ("member", "role", "context"):
                count["below_direct"] += 1
            if letter == "A" and site > 1:
                count["joint"] += 1
        for letter in sorted(touched):
            seen[letter] += 1
            if not cid.startswith("20-"):
                other[letter] += 1
            if len(sample[letter]) < 3:
                sample[letter].append(cid)
        visible.update(sorted(set(k for k, _ in sites(view))))
    stats = {k: {"inputs":seen[k], "outside_exp20":other[k], "sites":count[k], "views":visible[k],
                 "examples":sample[k]} for k in "ABCDEFGHI"}
    stats["A"]["multi_target"] = count["joint"]
    stats["C"].update(negative=count["negative"], outside_expressions=count["nonexpression_negative"])
    stats["H"]["member_role_or_context"] = count["below_direct"]
    mixed = sorted(k for k,v in uses.items() if len(v) > 1)
    stats["I"].update(distinct_predicates=len(uses), both_forms=mixed,
                      both_forms_outside_exp20=sorted(k for k,v in outside.items() if len(v)>1))
    return len(xs), stats


def ref(key):
    return {"ref":key}


def part(key):
    return {"part":["a1",key]}


def quantity(n, unit="1"):
    return {"quantity":str(n),"unit":unit}


def attr(p, subject, v, **annotations):
    return {"form":"ATTRIBUTE","p":p,"roles":{"subject":ref(subject)},"v":v,**annotations}


def claim(form, p, **roles):
    return {"form":form,"p":p,"roles":roles}


def group(*xs):
    return {"collection":{"v"+str(i):x for i,x in enumerate(xs,1)}}


def roots(*xs):
    return [{"id":"a"+str(i),"e":["s1"],**x} for i,x in enumerate(xs,1)]


def product(atoms, names, **more):
    return {"atoms":atoms, "display":{k:{"name":k.title()} for k in names.split()}, **more}


# Two independent authored answers per operation. The reader never gets these strings.
def witnesses():
    for other in (False, True):
        item = "B" if other else "A"
        q = {"p":"jointly_reviewed","roles":{"agent":ref("mira")},
             "on":[["v2" if other else "v1"],["v3"]],"e":["s2"]}
        s1,s2 = "Lab logged runs A, B and C.","Mira reviewed "+item+" and C together."
        yield ("A", s1+" "+s2,
               product(roots(attr("run","lab",group("A","B","C"),qual=[q])), "lab mira",
                       markers={"s1":s1,"s2":s2}),
               "Lab runs A, B, C. Mira jointly reviewed "+item+" and C.")

        order = ["v1","v2","v3"] if other else ["v3","v1","v2"]
        sequence = "Elm, Oak, Ash" if other else "Ash, Elm, Oak"
        yield ("B", "The park lists Elm, Oak and Ash. Its visit priority is "+sequence+".",
               product(roots(attr("visit_priority","park",group("Elm","Oak","Ash")|{"order":order})), "park"),
               "Park priority from first to last is "+sequence+".")

        event = claim("EVENT","light",theme=ref("lamp"))|{"by":ref("ada"),"mode":"believed"}
        if not other:
            event["polarity"] = "negative"
        yield ("C", "Ada believes the lamp "+("lit." if other else "did not light."),
               product(roots(event), "ada lamp"),
               "Ada believes that "+("Lamp lit." if other else "Lamp did not light."))

        a,b = ("approximate","exact") if other else ("exact","approximate")
        counts = group(quantity(8)|{"exactness":a}, quantity(9)|{"exactness":b}, quantity(11))
        yield ("D", "Lab counts were "+("about 8, exactly 9" if other else "exactly 8, about 9")+" and 11.",
               product(roots(attr("count","lab",counts)), "lab"),
               "Lab counts include 8 ("+a+"), 9 ("+b+"), 11 (status unstated).")

        def point(lat,lon):
            return {"record":{"latitude":quantity(lat,"degree"),"longitude":quantity(lon,"degree")}}
        points = group(point(10,40 if other else 30), point(20,30 if other else 40))
        locations = "10° N 40° E and 20° N 30° E" if other else "10° N 30° E and 20° N 40° E"
        y = product(roots(attr("position","atlas",points)), "atlas", units=["degree"])
        y["display"]["degree"] = {"name":"degree","symbol":"°"}
        yield ("E", "Atlas gives two positions, "+locations+".", y, "Atlas positions are "+locations+".")

        items = [ref("elm"),ref("ash")]
        review = claim("EVENT","inspect",agent=ref("mira"),items=items if other else group(*items))
        yield ("F", "Mira inspected "+("the list Elm then Ash." if other else "the unordered group Elm and Ash."),
               product(roots(review), "mira elm ash"),
               "Mira inspected "+("the sequence Elm then Ash." if other else "the group Ash and Elm."))

        statement = attr("score","lab",quantity(7))
        objection = claim("RELATION","disputes",agent=ref("ada"),
                          target={"part":["a1"]} if other else {"atom":"a1"})
        yield ("G", "Lab scored 7. Ada disputes "+("the value 7." if other else "the claim about Lab."),
               product(roots(statement,objection), "lab ada"),
               "Lab scored 7. Ada disputes "+("the value 7." if other else "the assertion that Lab scored 7."))

        first,second = ("mira","ada") if other else ("ada","mira")
        s1 = first.title()+" gives Lab a score of 5."
        s2 = second.title()+" says Lab may have scored 6."
        scores = group(quantity(5)|{"by":ref(first),"e":["s2"]},
                       quantity(6)|{"by":ref(second),"mode":"possible","e":["s3"]})
        yield ("H",s1+" "+s2,product(roots(attr("score","lab",scores)),
                                    "lab ada mira",markers={"s1":s1+" "+s2,"s2":s1,"s3":s2}),
               first.title()+" gives Lab 5. "+second.title()+" considers 6 possible for Lab.")

        use = claim("RELATION" if other else "EVENT","uses",agent=ref("ada"),instrument=ref("pump"))
        yield ("I", "Ada uses the pump." if other else "Ada used the pump on one occasion.",
               product(roots(use),"ada pump"),
               "Ada uses Pump." if other else "Ada used Pump on an occasion.")


def transform(letter, original, repair):
    """Derive comparator solely from the product. A pin table is charged separately."""
    p = wire(original)
    atoms = p["atoms"]
    root = atoms[0]
    v = root.get("v")
    extra = {}
    if letter == "A":
        q, = root.pop("qual")
        if repair:
            targets = group(*({"part":[root["id"],*path]} for path in q["on"]))
            promoted = claim("EVENT",q["p"],reviewed=targets,**q["roles"])
            atoms.append(promoted|{"id":"a2","e":q["e"]})
    elif letter == "B":
        keys = v.pop("order")
        if repair:
            links = [claim("RELATION","immediately_precedes",earlier=part(a),later=part(b))
                     for a,b in zip(keys, keys[1:])]
            p["atoms"] = roots(root,*links)
    elif letter == "C":
        if root.pop("polarity",None) == "negative" and repair:
            wrapped = {k:root.pop(k) for k in ("id","e","by","mode")}
            p["atoms"] = [wrapped|{"form":"COMPOUND","op":"NOT","args":[root]}]
    elif letter == "D":
        for val in v["collection"].values():
            status = val.pop("exactness",None)
            if repair and status:
                val["ctx"] = {"magnitude_status":status}
    elif letter == "E":
        points = [x["record"] for x in v["collection"].values()]
        if repair:
            p["atoms"] = roots(*(claim("RELATION",root["p"],map=root["roles"]["subject"],**pt)
                                  for pt in points))
        else:
            # Marginals preserve each axis. Independent canonicalization cannot preserve pairing.
            p["atoms"] = roots(*(attr(k,root["roles"]["subject"]["ref"],
                                       group(*sorted([pt[k] for pt in points],key=raw)))
                                 for k in ("latitude","longitude")))
    elif letter == "F":
        items = root["roles"]["items"]
        if isinstance(items,dict):
            refs = list(items["collection"].values())
            if repair:
                p["display"]["batch"] = {"name":"Inspected group"}
                root["roles"]["items"] = ref("batch")
                p["atoms"] = roots(root,*(claim("RELATION","member_of",member=x,whole=ref("batch"))
                                           for x in refs))
            else:
                root["roles"]["items"] = refs
    elif letter == "G":
        roles = atoms[1]["roles"]
        if "atom" in roles["target"]:
            handle = roles["target"]["atom"]
            if repair:
                roles["target"] = ref("claim1")
                p["display"]["claim1"] = {"name":"Score statement"}
                extra = {"pins":{"claim1":handle}}
            else:
                roles["target"] = {"part":[handle]}
    elif letter == "H":
        separated = []
        for val in v["collection"].values():
            ann = {k:val.pop(k) for k in sorted(ANN & val.keys())}
            if repair:
                separated.append(attr(root["p"],root["roles"]["subject"]["ref"],val,**ann))
        if repair:
            p["atoms"] = roots(*separated)
    elif letter == "I":
        if repair and root["form"] == "EVENT":
            root["p"] = "use_occurrence"
        root["form"] = "LINK"
    return p, extra


def chain(owner, keys, edges):
    """Recognize a single directed Hamiltonian path. No inference from key order."""
    arrows = {}
    for edge in edges:
        r = edge["roles"]
        a,b = [r[k]["part"] for k in ("earlier","later")]
        need(edge["p"]=="immediately_precedes" and a[0]==b[0]==owner,"wrong chain owner")
        need(a[1] not in arrows,"branched priority")
        arrows[a[1]] = b[1]
    incoming = set(arrows.values())
    start, = set(keys)-incoming
    order = [start]
    while order[-1] in arrows:
        item = arrows[order[-1]]
        need(item not in order, "cycle")
        order.append(item)
    need(set(order)==set(keys) and len(edges)==len(keys)-1, "disconnected priority")
    return order


def read(view):
    """Restricted query renderer. No source, operation identifier or expected answer."""
    atoms = view["atoms"]
    table = {a["id"]:a for a in atoms}
    supporting = {"disputes","immediately_precedes","member_of","jointly_reviewed"}
    root = next(x for x in atoms if x.get("p") not in supporting)
    others = [x for x in atoms if x["id"]!=root["id"]]
    roles = root.get("roles",{})
    p = root.get("p")
    v = root.get("v",{})
    members = v.get("collection",{})
    def name(x):
        return view["display"][x["ref"]]["name"]

    if p == "run":
        if "qual" in root:
            q, = root["qual"]
            paths = q["on"]
        else:
            q, = others
            refs = q["roles"]["reviewed"]["collection"].values()
            paths = []
            for item in refs:
                owner,*path = item["part"]
                need(owner == root["id"], "wrong target")
                paths.append(path)
        need(q["p"]=="jointly_reviewed","unknown review")
        targets = sorted(members[k] for k, in paths)
        return (name(roles["subject"])+" runs "+", ".join(sorted(members.values()))+". "+
                name(q["roles"]["agent"])+" jointly reviewed "+" and ".join(targets)+".")
    if p == "visit_priority":
        order = v["order"] if "order" in v else chain(root["id"],members,others)
        return name(roles["subject"])+" priority from first to last is "+", ".join(members[k] for k in order)+"."
    if p == "light" or root.get("op") == "NOT":
        def event(x, negated=False):
            if x.get("op") == "NOT":
                child, = x["args"]
                body = ("it is false that "+event(child) if "mode" in child else event(child,True))
            else:
                need(x["p"]=="light","unexpected event")
                negative = negated or x.get("polarity")=="negative"
                body = name(x["roles"]["theme"])+(" did not light." if negative else " lit.")
            if "mode" in x:
                need(x["mode"]=="believed","unexpected mode")
                body = name(x["by"])+" believes that "+body
            return body
        return event(root)
    if p == "count":
        observations = []
        for x in members.values():
            status = x.get("exactness",x.get("ctx",{}).get("magnitude_status","status unstated"))
            need(status in ("exact","approximate","status unstated") and
                 (status!="exact" or Decimal(x.get("uncertainty","0"))==0),"incompatible magnitude status")
            observations.append(x["quantity"]+" ("+status+")")
        return name(roles["subject"])+" counts include "+", ".join(sorted(observations,key=lambda s:int(s.split()[0])))+"."
    if p == "position":
        if members:
            who = name(roles["subject"])
            pts = [x["record"] for x in members.values()]
        else:
            pts = [a["roles"] for a in atoms]
            who, = {name(x["map"]) for x in pts}
        def angle(x):
            return x["quantity"]+view["display"][x["unit"]]["symbol"]
        coords = sorted(angle(pt["latitude"])+" N "+angle(pt["longitude"])+" E" for pt in pts)
        return who+" positions are "+" and ".join(coords)+"."
    if p == "inspect":
        items = roles["items"]
        if isinstance(items,list):
            what = "the sequence "+" then ".join(name(x) for x in items)
        else:
            if "ref" in items:
                refs = [a["roles"]["member"] for a in others
                        if a["p"]=="member_of" and a["roles"]["whole"]==items]
            else:
                refs = items["collection"].values()
            what = "the group "+" and ".join(sorted(name(x) for x in refs))
        return name(roles["agent"])+" inspected "+what+"."
    if p == "score":
        if any(a["p"]=="disputes" for a in others):
            objection, = others
            r = objection["roles"]
            t = r["target"]
            def score(x):
                return name(x["roles"]["subject"])+" scored "+x["v"]["quantity"]
            if "part" in t:
                handle, = t["part"]
                disputed = "the value "+table[handle]["v"]["quantity"]
            else:
                handle = t["atom"] if "atom" in t else view["pins"][t["ref"]]
                disputed = "the assertion that "+score(table[handle])
            return score(root)+". "+name(r["agent"])+" disputes "+disputed+"."
        entries = ([(x["quantity"],x,roles) for x in members.values()] if members else
                   [(a["v"]["quantity"],a,a["roles"]) for a in atoms])
        output = []
        for n,scope,r in sorted(entries,key=lambda x:int(x[0])):
            who = name(scope["by"])
            theme = name(r["subject"])
            if scope.get("mode") == "possible":
                output.append(who+" considers "+n+" possible for "+theme+".")
            else:
                output.append(who+" gives "+theme+" "+n+".")
        return " ".join(output)
    if p in ("uses","use_occurrence"):
        form = root["form"]
        if form=="LINK":
            form = {"uses":"RELATION","use_occurrence":"EVENT"}[p]
        who,tool = name(roles["agent"]),name(roles["instrument"])
        return who+" used "+tool+" on an occasion." if form=="EVENT" else who+" uses "+tool+"."
    raise ValueError("outside the reader grammar")


# Each row names added interpretation rules. Existing R2 operators cost no new rule.
SPECS = {
 "A":("Remove qual","promote the joint review to an EVENT",
      ["The reviewed role takes one set of scoped occurrences."],
      "The event preserves joint review and separate support. A unary property of a reading need not be an event."),
 "B":("Remove order","assert adjacency with two RELATION roots",
      ["Read immediate precedence inside a single owner.","Require a spanning directed path."],
      "A broken chain fails. A singleton produces no edges and needs another signal to distinguish explicit order."),
 "C":("Remove polarity","wrap a positive expression with NOT under the original holder and mode",[],
      "The scope works on an expression. A signed collection member has no local expression slot for NOT."),
 "D":("Remove exactness","put magnitude_status on each marked quantity",
      ["Reserve a context function for magnitude status.","Check its domain and compatibility with uncertainty."],
      "The status survives in a local convention. Generic context validation misses invalid exact magnitudes."),
 "E":("Remove record","express one position per RELATION",
      ["Treat one position relation as one coordinate pair."],
      "Two relations recover both pairs. A part link cannot address a latitude inside an ordinary role."),
 "F":("Remove collection","reify the group and assert its membership",
      ["Interpret membership as a complete group for this input."],
      "Bare lists impose order. The group object works for distinct members. Repeated occurrences require identities."),
 "G":("Remove atom","use a claim object with a fixed local pin",
      ["Resolve a claim object to a whole expression in this fixed view."],
      "A part reaches the score. Naming the assertion requires a separate binding that must survive revision."),
 "H":("Remove annotations on values","split attributed bindings into independent roots",[],
      "Both scores retain their own holders and evidence. The original owner and its member paths disappear."),
 "I":("Merge EVENT and RELATION","use LINK and disjoint predicate vocabulary",
      ["Classify predicates by occurrence or relation.","Apply the correct role constraints after classification."],
      "The same two roles fit both readings. A vocabulary distinction can carry the choice under a new grammar.")
}


def depth(node):
    if type(node) not in (dict,list):
        return 0
    values = node.values() if type(node) is dict else node
    return 1+max(map(depth,values), default=0)


def costs(packet,view):
    return {"packet_bytes":len(raw(packet)), "view_bytes":len(raw(view)),
            "depth":depth(packet), "roots":len(packet["atoms"]),
            "object_names":sum(1 for x in view["display"].values() if "symbol" not in x),
            "pin_bytes":len(raw({"pins":view["pins"]})) if "pins" in view else 0}


def reverse_maps(node):
    if isinstance(node,dict):
        return {k:reverse_maps(v) for k,v in reversed(list(node.items()))}
    if isinstance(node,list):
        return [reverse_maps(x) for x in node]
    return node


def rehandle(view):
    """Permute roots and change their handles while retaining all reference targets."""
    v = wire(view)
    v["atoms"].reverse()
    new = {x["id"]:"a"+str(i) for i,x in enumerate(v["atoms"],21)}
    def relink(node):
        if isinstance(node,list):
            for x in node:
                relink(x)
        if isinstance(node,dict):
            if "id" in node:
                node["id"] = new[node["id"]]
            if "part" in node:
                node["part"][0] = new[node["part"][0]]
            if "atom" in node:
                node["atom"] = new[node["atom"]]
            for x in node.values():
                relink(x)
    relink(v["atoms"])
    if "pins" in v:
        v["pins"] = {name:new[handle] for name,handle in v["pins"].items()}
    return v


def boundary(letter, original, substitute):
    """Apply one stressor to each constructive alternative."""
    original, substitute = wire(original), wire(substitute)
    def disposition(p):
        status, errors = validate("Mechanical challenge",p)[-1]
        return status if status=="PASS" else status+" "+errors[0][0]

    def comparison(note, expected):
        actual = [disposition(original),disposition(substitute)]
        need(actual==expected,letter+" boundary "+str(actual))
        return {"test":note,"r2_before_and_after":actual}

    if letter=="A":
        # Unary qualification of a binding, as a simple relation with only one role.
        original["atoms"][0]["qual"] = [{"p":"provisional","on":[["v1"]],"e":["s1"]}]
        substitute["atoms"][1] = claim("RELATION","provisional",item=part("v1"))|{"id":"a2","e":["s1"]}
        return comparison("Try to promote a unary property to a one-role relation.",["PASS","REJECT symmetric"])
    if letter=="B":
        v = original["atoms"][0]["v"]
        v.update(group("Elm"),order=["v1"])
        a = transform(letter,original,True)[0]
        v.pop("order")
        need(a==original,"singleton order")
        return {"test":"Remove explicit order from a singleton.","same_as_edge_encoding":True}
    if letter=="C":
        outer = substitute["atoms"][0]
        inner, = outer["args"]
        inner.update({k:outer.pop(k) for k in ("by","mode")})
        _,view = admit("Mechanical challenge",substitute)
        text = read(view)
        need(text=="it is false that Ada believes that Lamp lit.","outer negation")
        worlds = [True,False]
        answers = [all(not w for w in worlds), not all(worlds)]
        need(answers==[False,True],"scope")
        return {"test":"Move belief inside NOT.","wrong_reading":text,
                "considered_light_states":worlds,"believes_negative_then_negated_belief":answers}
    if letter=="D":
        for candidate in (original,substitute):
            candidate["atoms"][0]["v"]["collection"]["v1"]["uncertainty"]="1"
        answer = comparison("Give the exact count nonzero uncertainty.",["REJECT uncertainty","PASS"])
        _,view = admit("Mechanical challenge",substitute)
        try:
            read(view)
        except ValueError as exc:
            need(str(exc)=="incompatible magnitude status","context check")
            return answer | {"convention_reader":"REJECT"}
        raise ValueError("missed magnitude contradiction")
    if letter in ("E","H"):
        path = ["a1","v1","latitude"] if letter=="E" else ["a1","v2"]
        for candidate in (original,substitute):
            candidate["atoms"].append(claim("EVENT","verify",reading={"part":path})|{"id":"a3","e":["s1"]})
        code = "target_form" if letter=="E" else "target_path"
        return comparison("Carry forward the original part link "+"/".join(path)+".",["PASS","REJECT "+code])
    if letter=="F":
        members = original["atoms"][0]["roles"]["items"]["collection"]
        members["v3"] = members["v1"]
        repeated = transform(letter,original,True)[0]
        need(disposition(repeated)=="PASS","repeat")
        facts = lambda p: {raw(a["roles"]) for a in p["atoms"][1:]}
        need(facts(repeated)==facts(substitute),"set membership")
        return {"test":"Add another occurrence of Elm and compare extensional membership.",
                "occurrences":len(members),"distinct_membership_facts":len(facts(repeated))}
    if letter=="G":
        _,view = admit("Mechanical challenge",substitute)
        try:
            read(view)
        except KeyError as exc:
            need(exc.args==("pins",),"wrong failure")
            return {"test":"Withhold the pin table.","r2":"PASS","result":"Unresolvable claim object."}
        raise ValueError("unbound pin read")
    if letter=="I":
        original["atoms"] = roots(claim("EVENT","uses",agent=ref("ada")))
        substitute = wire(original)
        substitute["atoms"][0]["form"] = "RELATION"
        need(transform(letter,original,False)==transform(letter,substitute,False),"arity")
        return comparison("Try the same one-person role under each old form before merging.",
                          ["PASS","REJECT symmetric"])


def measure(letter,source,product,expected):
    packet,view = admit(source,product)
    reading = read(wire(view))
    need(reading==expected, "answer key "+letter)
    need(read(reverse_maps(view))==reading,"map order")
    need(read(rehandle(view))==reading,"handles")
    row = {"source":source,"packet":packet,"view":view,"reading":{"text":reading},
           "expected":expected,"cost":costs(packet,view)}
    for k in ("markers","units"):
        if k in product:
            row[k] = product[k]
    for repair,key in ((False,"naive"),(True,"substitute")):
        carrier,sidecar = transform(letter,product,repair)
        alt,ds,_,(status,errors) = validate(source,carrier)
        need(status==("REJECT" if letter=="I" else "PASS"), str(errors))
        if letter=="I":
            need(errors[0][0]=="form","LINK profile")
        sent,_ = view_of(wire(alt),ds)
        sent.update(sidecar)
        need(all(tag!=letter for tag,_ in sites(alt)), "feature survived "+letter)
        result = {"encoding":alt, "r2_probe":status, "view":sent, "cost":costs(alt,sent)}
        if repair:
            result["reading"] = {"text":read(wire(sent))}
            need(result["reading"]["text"]==expected, "substitute answer "+letter)
            need(read(reverse_maps(sent))==expected, "substitute order")
            need(read(rehandle(sent))==expected,"substitute handles")
        row[key] = result
    return row


SHORTCUTS = {
    "A":"Drop the qualification.",
    "B":"Drop the explicit permutation.",
    "C":"Omit the negative sign.",
    "D":"Erase both status labels.",
    "E":"Keep two independently sorted lists of components.",
    "F":"Replace a group with a plain reference sequence.",
    "G":"Target the whole value with part.",
    "H":"Remove member annotations and retain the root support.",
    "I":"Rename the two forms LINK without distinguishing predicates."
}


def run():
    n, stats = exposure()
    pairs = defaultdict(list)
    for letter,source,p,answer in witnesses():
        pairs[letter].append((p,measure(letter,source,p,answer)))
    rows = []
    for i,(k,(title,strategy,rules,note)) in enumerate(SPECS.items(),1):
        (original,row),(_,foil) = pairs[k]
        repaired = transform(k,original,True)[0]
        checks = {"distinct_r2_answers":row["reading"]!=foil["reading"],
                  "indistinguishable_naive_views":row["naive"]["view"]==foil["naive"]["view"],
                  "both_recovered":all(x["substitute"]["reading"]["text"]==x["expected"]
                                       for x in (row,foil)),
                  "feature_removed":all(t!=k for t,_ in sites(row["substitute"]["encoding"])),
                  "map_reversal_verified":True,"fresh_handles_and_root_reversal_verified":True}
        need(all(checks.values()),"contrast "+k)
        b,m = row["cost"],row["substitute"]["cost"]
        results = {"id":f"20-{i:03d}","title":k+" · "+title,**row,
                   "checks":checks,"detail":note,"contrast":foil,"shortcut":SHORTCUTS[k],
                   "strategy":strategy,"additional_rules":rules,"added_object_ids":
                       sorted(set(repaired["display"])-set(original["display"])),
                   "change":{key:m[key]-b[key] for key in b},
                   "boundary":boundary(k,original,repaired),"corpus":stats[k]}
        rows.append(results)
    return {"summary":{"pairs":len(rows),"r2_inputs":2*len(rows),
                        "shortcut_collisions":sum(r["checks"]["indistinguishable_naive_views"] for r in rows),
                        "recovered_pairs":sum(r["checks"]["both_recovered"] for r in rows),
                        "primary_substitutes_r2_pass":sum(r["substitute"]["r2_probe"]=="PASS" for r in rows),
                        "primary_packet_growth":sum(r["change"]["packet_bytes"]>0 for r in rows),
                        "primary_new_objects":sum(len(r["added_object_ids"]) for r in rows),
                        "primary_packet_bytes":sum(r["cost"]["packet_bytes"] for r in rows),
                        "substitute_packet_bytes":sum(r["substitute"]["cost"]["packet_bytes"] for r in rows),
                        "outside_exp20":{k:x["outside_exp20"] for k,x in stats.items()},
                        "corpus_inputs":n, "affected_inputs":{k:x["inputs"] for k,x in stats.items()}},
            "rows":rows}
