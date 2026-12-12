"""EXP-15. Rebuild five-document answers under every arrival sequence."""
from itertools import permutations
import json
from lab import wire, hashed, need
from exp15_reports import inputs_for, read, row_of, read_single

# Each letter in a plan indexes a controlled variant. Equal codes express
# deliberate equivalences. The final column is a separately keyed answer.
PLANS = [
    ("Norven","residents",25000,"ppqyt","AB C D E","Competing counts across dates"),
    ("East Lake","nests",37,"ppmmp","ABE CD","Different sampling methods"),
    ("Tern Hall","seats",76,"pprrs","AB CD E","Identical numbers with two witnesses"),
    ("Blue Dock","boats",24,"ppnpp","ABDE C","Explicit denial versus repetition"),
    ("Alma","houses",817,"ppapo","ABD C E","Approximation and possibility"),
    ("Red Vault","volumes",418,"ppexp","ABE C D","Precision and a competing attributed count"),
    ("West Island","trees",134,"ttypq","AB C D E","Day and year precision"),
    ("Port Delta","containers",85,"qqpqp","ABD CE","Two supported rivals"),
    ("Kora","pupils",93,"ppppp","ABCDE","Unanimous records"),
    ("North Bay","moorings",120,"pqrsn","A B C D E","Five different commitments"),
    ("Jasper Park","benches",140,"paqae","A BD C E","Exact and approximate counts"),
    ("Echo Depot","wagons",54,"ppmmq","AB CD E","Concurrent count and method change"),
    ("Grey Ridge","lambs",12,"rnrss","AC B DE","Denial and attribution"),
    ("Hazel Mill","looms",65,"oorrp","AB CD E","Possibility and named testimony"),
    ("Stone Arch","visitors",712,"yrmys","AD B C E","Date, witness and method"),
    ("Cedar House","rooms",29,"rrxss","AB C DE","Two witnesses and a hidden disagreement"),
    ("Delta Plot","seedlings",95,"ppqqn","AB CD E","Alternative number and denied baseline"),
    ("Aster Farm","ponies",44,"ynytn","AC BE D","Denied earlier tally"),
    ("Fox Hill","lamps",47,"eaeap","AC BD E","Three degrees of numerical commitment"),
    ("Copper Yard","pallets",235,"mrmqo","AC B D E","Different methods, quantities and stances"),
]


def fixture(place, item, base, code, edition_key):
    # The answer is constructed from design factors, without reading any atoms.
    holder = {"r":"Mira","s":"Joan","x":"Mira"}.get(code)
    n = base + (7 if code in "qx" else 0)
    date = {"y":"1951","t":"1950-08-03"}.get(code,"1950")
    method = "sample" if code == "m" else "census"
    expected = {"place":place,"item":item,"date":date,"method":method,"holder":holder,
                "sign":"negative" if code == "n" else "positive",
                "mode":"possible" if code == "o" else "asserted",
                "exactness":{"a":"approximate","e":"exact"}.get(code,"unspecified"),"count":str(n)}
    prefix = f"{holder} reports that " if holder else ""
    verb = {"o":"may have","n":"did not have"}.get(code,"had")
    degree = {"e":"exactly ","a":"about "}.get(code,"")
    return {"work":edition_key,"edition":"v1",
            "text":f"{prefix}{place} {verb} {degree}{n} {item} in {date} under the {method} method."}, expected


def answer(inputs, order, lossy=False):
    """Temporary buckets. Keep source-local occurrence addresses separate."""
    buckets, display = {}, {}
    for symbol in order:
        doc = inputs[symbol]
        a = doc["view"]["atoms"][0]
        body = {k:v for k,v in a.items() if k != "id"}
        # Only exact matches inside the controlled, shared vocabulary coalesce.
        key = json.dumps([body["p"],body["roles"]] if lossy else body, sort_keys=True)
        if lossy or key not in buckets:
            buckets[key] = [body,{}]
        links = buckets[key][1]
        packet = doc["packet"]
        occurrence = [*packet["source"],packet["atoms"][0]["id"],packet["atoms"][0]["e"][0]]
        links[tuple(occurrence)] = symbol
        for ref, label in doc["view"]["display"].items():
            need(display.setdefault(ref,label) == label, "conflicting display")
    roots, paths = [], []
    for key in sorted(buckets):
        body, links = buckets[key]
        roots.append({"id":"a"+str(len(roots)+1), **body})
        paths.append({links[k]:list(k) for k in sorted(links)})
    view = {"atoms":roots,"display":{k:display[k] for k in sorted(display)}}
    reading = read(wire(view))
    bound = [{"claim":claim,"support":p} for claim,p in zip(reading["data"],paths,strict=True)]
    return view, reading, bound


def run():
    rows = []
    for i,(place,item,base,codes,classes,title) in enumerate(PLANS,1):
        inputs, expected = {}, {}
        names = "ABCDE"
        for label, code in zip(names,codes,strict=True):
            doc, target = fixture(place,item,base,code,f"study15.{i}.{label}")
            inputs[label] = inputs_for(doc)
            expected[label] = target
        target = {group:{"claim":expected[group[0]],
                         "support":{s:[f"study15.{i}.{s}","v1","a1","s1"] for s in group}}
                  for group in classes.split()}
        need(all(expected[s] == d["claim"] for g,d in target.items() for s in g), "oracle groups")
        view, reading, outcome = answer(inputs,names)
        baseline = hashed(outcome)
        trials, losers = [], set()
        for order in permutations(names):
            _, _, result = answer(inputs,order)
            _, _, overwrite = answer(inputs,order,True)
            key = hashed(result)
            losers.add(hashed(overwrite[0]["claim"]))
            grouped = {"".join(sorted(r["support"])):r for r in result}
            unique = len(result) == len(grouped)
            correct = unique and grouped == target
            trials.append({"order":"".join(order),"answer":key,"matches":correct,
                           "overwrite_loses":overwrite != outcome})
        # Same documentary version replayed twice must contribute only once.
        replay = answer(inputs,names+"A")[2]
        # Removing scope at the alias level conflates all five distinct addresses.
        aliases = {p[-1] for r in outcome for p in r["support"].values()}
        checks = {"Individual meanings":all(read_single(inputs[k]) == expected[k] for k in names),
                  "All permutations":len({x["order"] for x in trials}) == 120,
                  "All scoped answers":all(t["matches"] for t in trials),
                  "One content and support digest":all(t["answer"] == baseline for t in trials),
                  "Replay contributes once":replay == outcome,
                  "Overwrite loses content or provenance":all(t["overwrite_loses"] for t in trials),
                  "Alias collision detected":len(aliases) == 1 and len(inputs) == 5}
        n = len(outcome)
        rows.append({"id":f"15-{i:03d}","title":f"{place} · {title}",**row_of(list(inputs.values())),
                     "reading":reading, "answer_view":view,"answer":outcome,"oracle":target,
                     "outcomes":trials, "distinct_overwrite_meanings":len(losers),"checks":checks,
                     "detail":f"Five versioned reports yielded {n} distinct commitments. "
                              f"Keeping only the last report produced {len(losers)} possible meanings."})
    trials = [t for row in rows for t in row["outcomes"]]
    return {"summary":{"sets":len(rows),"source_packets":sum(len(r["inputs"]) for r in rows),
                       "orders":len(trials),"ordered_answers_matching_oracle":sum(t["matches"] for t in trials),
                       "invariant_sets":sum(len({x["answer"] for x in r["outcomes"]})==1 for r in rows),
                       "distinct_claims_within_sets":sum(len(r["answer"]) for r in rows),
                       "overwrite_loses_support_or_content":sum(t["overwrite_loses"] for t in trials),
                       "sets_with_order_dependent_overwrite_meaning":sum(r["distinct_overwrite_meanings"]>1 for r in rows),
                       "idempotent_replays":sum(r["checks"]["Replay contributes once"] for r in rows)},
            "rows":rows}
