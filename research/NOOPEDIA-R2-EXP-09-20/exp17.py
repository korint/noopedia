"""EXP-17. Documentary multiplicity versus declared independent grounds."""
import re
from string import ascii_uppercase
from lab import need, wire
from exp15_reports import inputs_for, read_single, row_of, read

# A, B, ... designate editions within a row. +r means a reviewed origin r.
# Names alone are assertions of reliance on the listed earlier or later reports.
# Prefix ! changes the number and ~ changes the method. ? is unresolved.
# Each separate hand-keyed column is the expected set of origins per edition.
# Replays in the fourth column use identical packets and never create aliases.
NETWORKS = [
    ("Two direct surveys","+r +b","r b",""),
    ("Three field teams","+r +b +g","r b g",""),
    ("One dispatch, four reprints","+r A A A A","r r r r r",""),
    ("Five-step chain","+r A B C D E","r r r r r r",""),
    ("Two routes to one source","+r A A BC","r r r r",""),
    ("Independent observations and a compilation","+r +b AB C","r b br br",""),
    ("Two lines of descent","+r +b A B CD E","r b r b br br",""),
    ("Two editions of the same field notes","+r +r A B AB","r r r r r",""),
    ("Repeated delivery of one edition","+r","r","AAAA"),
    ("Repeated delivery of a copy","+r A B","r r r","BBCC"),
    ("Duplicate bibliographic links","+r AA AAB","r r r",""),
    ("Two-way circle","B A","- -",""),
    ("Three-way circle with a follower","B C A A","- - - -",""),
    ("Self-citation","A A AB","- - -",""),
    ("Circular pair with an external witness","+r AC B BC","r r r r",""),
    ("Two external witnesses to a cycle","+r +b AD BC CD","r b br br br",""),
    ("A closed circle next to a survey","+r C B A","r - - r",""),
    ("Undeclared origin copied twice","? A B","- - -",""),
    ("Two undeclared origins","? ? AB","- - -",""),
    ("Missing cited edition","Z A B","- - -",""),
    ("Verified and missing antecedents","+r AZ B","r r r",""),
    ("Independent survey and unsigned report","+r ? AB BC","r - r r",""),
    ("One changed digit","+r !A !B A","r - - r",""),
    ("A change of method","+r ~A ~B A","r - - r",""),
    ("Two conflicting survey counts","+r !+b A !B AB !AB","r b r b r b",""),
    ("Two methods, same number","+r ~+b A ~B ~AB AB","r b r b b r",""),
    ("One cited work in the wrong scope","+r !+b !A !BC A","r b - b r",""),
    ("Shared origin and an independent replica","+r +r +b AB AC DE","r r b r br br","AAE"),
    ("Multiple paths through a grounded loop","+r +b AD CE BC CDE","r b br br br br","FF"),
    ("Mixed claims, a circle and unknown credit","+r !+b ? EA D !AC !BF Z","r b - r r - b -","CG"),
]


def document(idx,symbol,recipe):
    method = "sample" if recipe.startswith("~") else "census"
    n = 30 + idx + (1 if recipe.startswith("!") else 0)
    code = recipe.lstrip("!~")
    if code.startswith("+"):
        credit = f"Direct field project {code[1:]}."
    elif code == "?":
        credit = "Origin not specified."
    else:
        credit = "Based on reports " + ", ".join(code) + "."
    source = {"work":f"study17.{idx}.{symbol}","edition":"v1","credit":credit,
              "text":f"Juniper Bay had {n} boats in 1960 under the {method} method."}
    answer = {"place":"Juniper Bay","item":"boats","date":"1960","method":method,
              "holder":None,"sign":"positive","mode":"asserted","exactness":"unspecified","count":str(n)}
    return inputs_for(source), answer


def declarations(inputs):
    """External provenance review. A citation in a mismatched scope supplies no edge."""
    facts = {k:read_single(item) for k,item in inputs.items()}
    direct, edges, warnings, repeated = {}, {}, [], []
    for k,item in inputs.items():
        note = item["source"]["credit"]
        initial = re.fullmatch(r"Direct field project ([a-z])\.",note)
        via = re.fullmatch(r"Based on reports ([A-Z](?:, [A-Z])*)\.",note)
        edges[k] = []
        if initial:
            direct[k] = initial.group(1)
        elif via:
            seen = set()
            for other in via.group(1).split(", "):
                if other in seen:
                    repeated.append([k,other])
                elif other not in facts:
                    warnings.append([k,other,"missing edition"])
                elif facts[k]!=facts[other]:
                    warnings.append([k,other,"scope or content mismatch"])
                else:
                    edges[k].append(other)
                seen.add(other)
        else:
            need(note=="Origin not specified.","malformed credit")
            warnings.append([k,None,"unverified origin"])
    return direct,edges,warnings,repeated


def resolve(direct,edges,withheld=None):
    """Use a finite work list of (edition, origin) pairs. Keep one path as a witness."""
    paths = {k:{} for k in edges}
    for k,root in direct.items():
        if root!=withheld:
            paths[k][root] = [k]
    changed = True
    while changed:
        changed = False
        for report,parents in edges.items():
            for parent in parents:
                for root, trail in sorted(paths[parent].items()):
                    if root not in paths[report]:
                        paths[report][root] = [report,*trail]
                        changed = True
    return {k:dict(sorted(v.items())) for k,v in paths.items()}


def in_cycle(edges):
    result = []
    for s, neighbors in edges.items():
        frontier, seen = list(neighbors),set()
        while frontier:
            k = frontier.pop()
            if k==s:
                result.append(s)
                break
            if k not in seen:
                seen.add(k)
                frontier.extend(edges[k])
    return result


def group_by_claim(inputs,paths):
    """Deduplicate for display by complete decoded content. Count evidence separately."""
    classes = []
    for s,item in inputs.items():
        fact = read_single(item)
        group = next((g for g in classes if g["claim"] == fact),None)
        if group is None:
            group = {"claim":fact,"editions":[],"origins":[]}
            classes.append(group)
        group["editions"].append(s)
        group["origins"] = sorted(set(group["origins"])|set(paths[s]))
    roots,display = [],{}
    for i,g in enumerate(classes,1):
        v = inputs[g["editions"][0]]["view"]
        display.update(v["display"])
        roots.append(dict(v["atoms"][0],id=f"a{i}"))
    view = {"atoms":roots,"display":display}
    return classes, view, read(wire(view))


def scenario(idx,plan):
    title,recipe,oracle,replay = plan
    sources = recipe.split()
    names = ascii_uppercase[:len(sources)]
    inputs,expected = {},{}
    for s,code in zip(names,sources,strict=True):
        inputs[s],expected[s] = document(idx,s,code)
    target = {s:list(answer.replace("-","")) for s,answer in zip(names,oracle.split(),strict=True)}
    # Intake preserves each arrival but reuses an existing scoped occurrence on exact replay.
    receipts,unique = [],{}
    for label in names+replay:
        item = inputs[label]
        root = item["packet"]["atoms"][0]
        address = (*item["packet"]["source"],root["id"],root["e"][0])
        receipts.append({"edition":label,"address":list(address),"repeat":address in unique})
        need(unique.setdefault(address,label)==label,"conflicting occurrence")
    corpus = {s:inputs[s] for s in unique.values()}
    direct,edges,warnings,repeated = declarations(corpus)
    paths = resolve(direct,edges)
    observed = {s:list(v) for s,v in paths.items()}
    cycles = in_cycle(edges)
    classes,view,reading = group_by_claim(corpus,paths)
    accidental = sum(len(c["editions"])-len(c["origins"]) for c in classes)
    discarded = []
    for origin in sorted(set(direct.values())):
        after = {s:list(v) for s,v in resolve(direct,edges,origin).items()}
        answer = {s:[r for r in roots if r!=origin] for s,roots in target.items()}
        discarded.append({"withdrawn_origin":origin,"observed":after,"matches":after==answer})
    valid_paths = all(trail[0]==s and len(trail)==len(set(trail)) and direct[trail[-1]]==origin
                      and all(b in edges[a] for a,b in zip(trail,trail[1:]))
                      for s,record in paths.items() for origin,trail in record.items())
    # Independent editions per scope, each counted once even in a diamond or grounded loop.
    grouped_ok = all(g["editions"]==[s for s in names if expected[s]==g["claim"]]
                     and g["origins"]==sorted({o for s in names if expected[s]==g["claim"] for o in target[s]})
                     for g in classes)
    checks = {"Source-free reports":all(read_single(corpus[k])==expected[k] for k in names),
              "Origin sets at every edition":target==observed,
              "All credited paths terminate in matching direct evidence":valid_paths,
              "Aggregation stays scoped":grouped_ok and [c["claim"] for c in classes]==reading["data"],
              "Replay receipts":sum(x["repeat"] for x in receipts)==len(replay),
              "Every origin withdrawal":all(x["matches"] for x in discarded)}
    return {"id":f"17-{idx:03d}","title":title,**row_of(list(inputs.values())),
            "receipts":receipts,"direct":direct,"dependencies":edges,"cycle_members":cycles,
            "warnings":warnings,"duplicate_citations":repeated,"oracle":target,"paths":paths,
            "claims":classes,"withdrawals":discarded,"checks":checks,"reading":reading,
            "answer_view":view,"edition_overcount":accidental,
            "detail":f"{len(corpus)} editions, {len(receipts)} deliveries and {len(set(direct.values()))} "
                     f"declared independent origins. {sum(not x for x in paths.values())} editions "
                     "have no verified path to an origin."}


def run():
    rows = [scenario(i,plan) for i,plan in enumerate(NETWORKS,1)]
    paths = [record for row in rows for record in row["paths"].values()]
    classes = [g for row in rows for g in row["claims"]]
    return {"summary":{"networks":len(rows),"source_packets":len(paths),
                       "deliveries":sum(len(r["receipts"]) for r in rows),
                       "duplicate_receipts":sum(x["repeat"] for r in rows for x in r["receipts"]),
                       "duplicate_citations":sum(len(r["duplicate_citations"]) for r in rows),
                       "distinct_scoped_claims":len(classes),
                       "declared_origins_within_claims":sum(len(c["origins"]) for c in classes),
                       "matched_edition_origins":sum(list(r["paths"][s])==o for r in rows for s,o in r["oracle"].items()),
                       "editions_without_verified_path":sum(not x for x in paths),
                       "networks_with_cycles":sum(bool(r["cycle_members"]) for r in rows),
                       "ungrounded_cycle_members":sum(not r["paths"][s] for r in rows for s in r["cycle_members"]),
                       "grounded_cycle_members":sum(bool(r["paths"][s]) for r in rows for s in r["cycle_members"]),
                       "networks_overcounted_by_editions":sum(r["edition_overcount"]>0 for r in rows),
                       "claims_with_two_or_more_origins":sum(len(c["origins"])>=2 for c in classes),
                       "claims_with_zero_verified_origins":sum(not c["origins"] for c in classes),
                       "origin_withdrawals":sum(len(r["withdrawals"]) for r in rows),
                       "matched_withdrawals":sum(x["matches"] for r in rows for x in r["withdrawals"])},
            "rows":rows}
