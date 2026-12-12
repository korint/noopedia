"""EXP-18. Fictional archive network, documents, text extraction and blinded reading."""
from collections import Counter
import json
from pathlib import Path
import random
import re
import subprocess
import sys
from lab import admit, hashed, need, raw, wire


# Build denotations before writing any sentences or atoms.
def universe(rng):
    def label():
        return "".join(rng.choice("bdfgklmnprstvz") + rng.choice("aeiou") for _ in range(4)).title()

    names = []
    while len(names) < 100:
        name = label()
        if name not in names:
            names.append(name)

    def cycle():
        order = rng.sample(names, len(names))
        return dict(zip(order, order[1:] + order[:1]))

    route = cycle()
    blue_pair = cycle()
    blue = {}
    here = names[0]
    for i in range(len(names)):
        blue[here] = bool(i % 2)
        here = blue_pair[here]
    known = rng.sample(["unknown"] * 20 + ["approximate"] * 20 + ["exact"] * 60, 100)
    logs = rng.sample([True, False] * 50, 100)
    codes = rng.sample(range(100000, 1000000), 100)
    lengths = rng.sample([0] * 10 + [3, 5, 6] * 30, 100)
    today = lambda: f"{rng.randint(2311,2379)}-{rng.randint(1,12):02d}-{rng.randint(1,28):02d}"
    world = {}
    for i, site in enumerate(names):
        receiver, host, affirmative, negative = rng.sample([n for n in names if n != site], 4)
        number = rng.randint(101, 991)
        if known[i] == "approximate":
            number = (number // 10) * 10 - 1
        world[site] = dict(seal=f"K{codes[i]}", route=route[site], map_day=today(),
                           maps=number, disclosure=known[i], night=rng.choice([True, False]),
                           notes=rng.choices(["low", "middle", "high"], k=lengths[i]),
                           delivery=[receiver, today(), rng.randint(10, 990)],
                           host=host, peer=blue_pair[site], blue=blue[site],
                           holds_log=logs[i], yes=affirmative, no=negative)
    return world


def alternatives(world):
    other, both = wire(world), wire(world)
    for site, state in other.items():
        state["holds_log"] = not state["holds_log"]
        state["blue"] = not state["blue"]
        both[site]["blue"] = True
        if state["disclosure"] != "exact":
            state["maps"] += 2
    return other, both


def commitments(world):
    for site, state in world.items():
        yield ("seal", site, state["seal"])
        grade, n = state["disclosure"], state["maps"]
        quantity = () if grade == "unknown" else (str(round(n, -1) if grade == "approximate" else n),)
        yield ("count", site, state["map_day"], grade, *quantity)
        yield ("night", site, state["night"])
        yield ("notes", site, *state["notes"])
        yield ("route", site, state["route"])
        receiver, date, pages = state["delivery"]
        yield ("delivery", site, receiver, date, str(pages))
        yield ("rule", site, state["host"], site)
        need(state["blue"] or world[state["peer"]]["blue"], "false disjunction")
        yield ("choice", site, state["peer"])
        yield ("witness", site, state["yes"], True)
        yield ("witness", site, state["no"], False)


def publish(fact, variant):
    k, site, *data = fact
    x = data[0] if data else None
    if k == "seal":
        pair = (f"{site} uses seal {x}.", f"Seal {x} belongs to {site}.")
    elif k == "count":
        amount = "unknown" if data[1] == "unknown" else (
            "exactly " if data[1] == "exact" else "roughly ") + data[2]
        pair = (f"As of {x}, the map count at {site} was {amount}.",
                f"The map count for {site} was {amount} on {x}.")
    elif k == "night":
        word = "permitted" if x else "prohibited"
        pair = (f"Night admission is {word} at {site}.",
                f"At {site}, night admission is {word}.")
    elif k == "notes":
        cue = ", ".join(data) or "silence"
        pair = (f"The bell pattern at {site} is {cue}.", f"{site} uses this bell pattern — {cue}.")
    elif k == "route":
        pair = (f"{site} sends copies to {x}.", f"{x} receives copies from {site}.")
    elif k == "delivery":
        _, date, n = data
        pair = (f"On {date}, {site} delivered {n} sheets to {x}.",
                f"{x} took delivery of {n} sheets from {site} on {date}.")
    elif k == "rule":
        pair = (f"If {site} closes, {x} must take in readers from {data[1]}.",
                f"In case of closure at {site}, {x} is required to host readers from {data[1]}.")
    elif k == "choice":
        pair = (f"Either {site} or {x} keeps a blue ledger, possibly both.",
                f"{site} or {x} or both keep a blue ledger.")
    elif k == "witness":
        verb = "affirms" if data[1] else "denies"
        response = "yes" if data[1] else "no"
        pair = (f"{x} {verb} that {site} has its original log.",
                f"Asked whether {site} has its original log, {x} answered {response}.")
    else:
        raise ValueError(k)
    return pair[variant]


def distribute(rng, facts, world):
    # Require two distinct testimony carriers and three different route-query carriers.
    facts = list(facts)
    while True:
        rng.shuffle(facts)
        index = {x: i // 10 for i, x in enumerate(facts)}
        for site, state in world.items():
            first = state["route"]
            second = world[first]["route"]
            if index["witness", site, state["yes"], True] == index["witness", site, state["no"], False]:
                break
            if len({index["route", site, first], index["route", first, second],
                    index["seal", second, world[second]["seal"]]}) != 3:
                break
        else:
            return [facts[i:i + 10] for i in range(0, len(facts), 10)]


# The writer has a vocabulary and a grammar. It has no name list or world state.
def write(source):
    display, roots, markers = {}, [], {}

    def ref(name):
        key = "r" + hashed(name)[:16]
        display[key] = {"name": name}
        return {"ref": key}

    def property_of(p, site, v):
        return dict(form="ATTRIBUTE", p=p, roles={"subject": ref(site)}, v=v)

    def parse(line):
        def match(pattern):
            return re.fullmatch(pattern + r"\.", line)
        if m := match(r"(\w+) uses seal (\w+)"):
            return property_of("seal_code", m[1], m[2])
        if m := match(r"Seal (\w+) belongs to (\w+)"):
            return property_of("seal_code", m[2], m[1])
        if m := match(r"As of ([\d-]+), the map count at (\w+) was (.+)"):
            day, site, magnitude = m.groups()
        elif m := match(r"The map count for (\w+) was (.+) on ([\d-]+)"):
            site, magnitude, day = m.groups()
        else:
            magnitude = None
        if magnitude:
            if magnitude == "unknown":
                v = {"unknown": True, "unit": "1"}
            else:
                modifier, number = magnitude.split()
                v = dict(quantity=number, unit="1", exactness={"roughly": "approximate",
                                                             "exactly": "exact"}[modifier])
            return dict(property_of("map_count", site, v), ctx={"as_of": {"date": day}})
        if m := match(r"Night admission is (permitted|prohibited) at (\w+)"):
            return property_of("night_admission", m[2], m[1] == "permitted")
        if m := match(r"At (\w+), night admission is (permitted|prohibited)"):
            return property_of("night_admission", m[1], m[2] == "permitted")
        if m := match(r"The bell pattern at (\w+) is (.+)") or match(r"(\w+) uses this bell pattern — (.+)"):
            return property_of("bell_sequence", m[1], [] if m[2] == "silence" else m[2].split(", "))
        if m := match(r"(\w+) sends copies to (\w+)"):
            start, end = m.groups()
        elif m := match(r"(\w+) receives copies from (\w+)"):
            end, start = m.groups()
        else:
            start = None
        if start:
            return dict(form="RELATION", p="sends_copies", roles=dict(sender=ref(start), recipient=ref(end)))
        if m := match(r"On ([\d-]+), (\w+) delivered (\d+) sheets to (\w+)"):
            day, sender, n, recipient = m.groups()
        elif m := match(r"(\w+) took delivery of (\d+) sheets from (\w+) on ([\d-]+)"):
            recipient, n, sender, day = m.groups()
        else:
            n = None
        if n:
            return dict(form="EVENT", p="sheet_delivery", roles=dict(
                origin=ref(sender), destination=ref(recipient), sheets=dict(quantity=n, unit="1"),
                day={"date": day}))
        if m := (match(r"If (\w+) closes, (\w+) must take in readers from (\w+)") or
                 match(r"In case of closure at (\w+), (\w+) is required to host readers from (\w+)")):
            return {"form": "CONDITIONAL",
                    "if": dict(form="EVENT", p="closure", roles=dict(archive=ref(m[1]))),
                    "then": dict(form="EVENT", p="host_readers", mode="required",
                                 roles=dict(host=ref(m[2]), home_archive=ref(m[3])))}
        if m := (match(r"Either (\w+) or (\w+) keeps a blue ledger, possibly both") or
                 match(r"(\w+) or (\w+) or both keep a blue ledger")):
            return dict(form="COMPOUND", op="OR",
                        args=[property_of("blue_ledger", site, True) for site in m.groups()])
        if m := match(r"(\w+) (affirms|denies) that (\w+) has its original log"):
            holder, site, positive = m[1], m[3], m[2] == "affirms"
        elif m := match(r"Asked whether (\w+) has its original log, (\w+) answered (yes|no)"):
            site, holder, positive = m[1], m[2], m[3] == "yes"
        else:
            raise ValueError("unparsed sentence")
        a = dict(property_of("holds_original_log", site, True), by=ref(holder))
        if not positive:
            a["polarity"] = "negative"
        return a

    for i, line in enumerate(source.splitlines(), 1):
        marker = f"s{i}"
        markers[marker] = line
        roots.append(dict(parse(line), id=f"a{i}", e=[marker]))
    return dict(atoms=roots, markers=markers, display=display)


def render(views):
    # A fresh isolated interpreter gets the names and semantic expressions only.
    process = subprocess.run([sys.executable, "-B", "-S", "-I", str(Path(__file__).with_name("exp18_reader.py"))],
                             input=raw(views), stdout=subprocess.PIPE, check=True)
    return json.loads(process.stdout)


# Independent inverse of the *output* English. A missing clause, changed word
# or extra sentence cannot disappear in an unchecked shadow representation.
def recover(reading):
    def parse(line):
        def match(pattern):
            return re.fullmatch(pattern + r"\.", line)
        if m := match(r"The seal at (\w+) reads (\w+)"):
            return ("seal", *m.groups())
        if m := match(r"On ([\d-]+) the number of maps at (\w+) was (unknown|exactly|about)(?: (\d+))?"):
            return ("count", m[2], m[1], {"exactly": "exact", "about": "approximate",
                                         "unknown": "unknown"}[m[3]], *((m[4],) if m[4] else ()))
        if m := match(r"(\w+) (allows|forbids) entry at night"):
            return ("night", m[1], m[2] == "allows")
        if m := match(r"The bell at (\w+) plays (.+)"):
            notes = [] if m[2] == "no notes" else m[2].split(" then ")
            return ("notes", m[1], *notes)
        if m := match(r"Copies go from (\w+) to (\w+)"):
            return ("route", *m.groups())
        if m := match(r"A delivery of (\d+) sheets went from (\w+) to (\w+) on ([\d-]+)"):
            return ("delivery", m[2], m[3], m[4], m[1])
        if m := match(r"(\w+) must host readers from (\w+) if (\w+) closes"):
            return ("rule", m[3], m[1], m[2])
        if m := match(r"At least one of (\w+) and (\w+) keeps a blue ledger"):
            return ("choice", *m.groups())
        if m := match(r"(\w+) (affirms|denies) that (\w+) holds its original log"):
            return ("witness", m[3], m[1], m[2] == "affirms")
        if m := match(r"(\w+) keeps a blue ledger"):
            return ("blue", m[1], True)
        if m := match(r"(\w+) (has|lacks) its original log"):
            return ("log", m[1], m[2] == "has")
        return ("unrecognized", line)
    return [parse(line) for line in reading["text"].splitlines()]


def retokenize(views, rng):
    def rename(value, keys):
        if isinstance(value, dict):
            return {k: (keys[v] if k == "ref" else rename(v, keys)) for k, v in value.items()}
        if isinstance(value, list):
            return [rename(v, keys) for v in value]
        return value

    result = []
    for view in views:
        display = view["display"]
        keys = {k: f"q{n}" for k, n in zip(display, rng.sample(range(10000, 99999), len(display)))}
        atoms = rename(view["atoms"], keys)
        rng.shuffle(atoms)
        for a, ident in zip(atoms, rng.sample(range(1000, 9999), len(atoms))):
            a["id"] = f"a{ident}"
        result.append(dict(display={keys[k]: d for k, d in display.items()}, atoms=atoms))
    return result


def perturb(rows, variant):
    result = []
    for row in rows:
        product = dict(atoms=wire(row["packet"]["atoms"]), display=row["view"]["display"], markers=row["markers"])
        for a in product["atoms"]:
            if variant == "first_choice" and a.get("op") == "OR":
                operand = a.pop("args")[0]
                del a["op"]
                a.update(operand)
            if variant == "reverse" and a.get("p") == "sends_copies":
                r = a["roles"]
                r["sender"], r["recipient"] = r["recipient"], r["sender"]
            if variant == "strip_holders" and a.get("p") == "holds_original_log":
                del a["by"]
            if variant == "invent_zero" and a.get("p") == "map_count" and a["v"].get("unknown"):
                a["v"] = dict(quantity="0", unit="1", exactness="exact")
        # Show whether the structural checker can catch wrong but admissible statements.
        _, view = admit(row["source"], product)
        result.append(view)
    return result


def trace(readings):
    """Answer only from the reconstructed sentences. Defer on missing or conflicting data."""
    edges, codes, logs, counts, blue = {}, {}, {}, {}, {}
    for idx, reading in enumerate(readings):
        for fact in recover(reading):
            kind, site, *args = fact
            if kind == "route":
                edges.setdefault(site, []).append((args[0], idx))
            if kind == "seal":
                codes.setdefault(site, []).append((args[0], idx))
            if kind == "log":
                logs.setdefault(site, set()).add(args[0])
            if kind == "count" and args[1] == "exact":
                counts[site] = int(args[2])
            if kind == "blue":
                blue[site] = args[0]

    def answer(site):
        current = site
        path, documents = [], []
        for table in (edges, edges, codes):
            matches = table.get(current, [])
            if len(matches) != 1:
                return dict(seal=None, path=path, documents=documents)
            current, idx = matches[0]
            path.append(current)
            documents.append(f"18-{idx+1:03d}")
        return dict(seal=current, path=path, documents=documents)
    return answer, logs, counts, blue


def score(readings, gold):
    predicted = Counter(x for reading in readings for x in recover(reading))
    return dict(recovered=(predicted & gold).total(), missing=(gold - predicted).total(),
                added=(predicted - gold).total())


def run():
    rng = random.Random(18021)
    world = universe(rng)
    alt, both = alternatives(world)
    facts = list(commitments(world))
    need(facts == list(commitments(alt)) == list(commitments(both)), "latent states leaked")
    documents = distribute(rng, facts, world)
    rows, unseen, variants = [], [], Counter()
    for i, doc in enumerate(documents, 1):
        selections = [rng.randrange(2) for _ in doc]
        variants.update((f[0], j) for f, j in zip(doc, selections))
        source = "\n".join(publish(f, j) for f, j in zip(doc, selections))
        product = write(source)
        packet, view = admit(source, product)
        rows.append(dict(id=f"18-{i:03d}", title=f"Tide archive bulletin {i}", source=source,
                         markers=product["markers"], packet=packet, view=view, oracle=doc))
        for fact in doc:
            if fact[0] == "route":
                unseen.append(f"Copies are sent to {fact[2]} by {fact[1]}.")
    refused = 0
    for line in unseen:
        try:
            write(line)
        except ValueError as exc:
            need(str(exc) == "unparsed sentence", "unrelated exception")
            refused += 1

    views = [row["view"] for row in rows]
    labels = {item["name"] for view in views for item in view["display"].values()}
    need(labels == set(world), "wrong roster")
    readings = render(views)
    changed = retokenize(views, rng)
    controls = {"rekey_shuffle": changed,
                "names_only": [dict(display=v["display"], atoms=[]) for v in changed],
                "no_seals": [dict(display=v["display"], atoms=[a for a in v["atoms"]
                             if a.get("p") != "seal_code"]) for v in changed]}
    for variant in ["reverse", "strip_holders", "invent_zero", "first_choice"]:
        controls[variant] = perturb(rows, variant)
    adverse = {k: render(v) for k, v in controls.items()}
    gold = Counter(facts)
    baseline = score(readings, gold)
    scores = {k: score(r, gold) for k, r in adverse.items()}
    answer, logs, counts, blue = trace(readings)
    without, _, _, _ = trace(adverse["no_seals"])
    reversed_path, _, _, _ = trace(adverse["reverse"])
    _, collapsed, _, _ = trace(adverse["strip_holders"])
    _, _, _, assumed = trace(adverse["first_choice"])
    forms = Counter(a["form"] for v in views for a in v["atoms"])
    query_count = Counter()
    for i, (row, reading) in enumerate(zip(rows, readings)):
        doc = row["oracle"]
        actual = recover(reading)
        queries = []
        for fact in doc:
            if fact[0] != "route":
                continue
            site = fact[1]
            first = world[site]["route"]
            second = world[first]["route"]
            seal = world[second]["seal"]
            predicted = answer(site)
            no_seal, wrong = without(site), reversed_path(site)
            query_count["correct"] += predicted["path"] == [first, second, seal]
            query_count["three_documents"] += len(set(predicted["documents"])) == 3
            query_count["missing_abstained"] += no_seal["seal"] is None
            query_count["reversed_wrong"] += wrong["seal"] is not None and wrong["seal"] != seal
            queries.append(dict(question=f"Starting at {site}, follow two outgoing copy links. Which seal is there?",
                                expected=[first, second, seal], recovered=predicted,
                                withheld_seal=no_seal["seal"], reversed_seal=wrong["seal"]))
        row.update(reading=reading, queries=queries,
                   checks=dict(commitments=Counter(actual) == Counter(doc),
                               marker_alignment=all(root["e"] == [f"s{j+1}"] and actual[j] == doc[j]
                                                    and row["markers"][root["e"][0]] == row["source"].splitlines()[j]
                                                    for j, root in enumerate(row["packet"]["atoms"])),
                               rekey_shuffle=Counter(recover(adverse["rekey_shuffle"][i])) == Counter(doc),
                               names_only_silent=not recover(adverse["names_only"][i]),
                               joins=all(q["expected"] == q["recovered"]["path"] for q in queries)),
                   detail=f"Recovered {len(actual)} commitments. Started {len(queries)} route " +
                          ("query." if len(queries) == 1 else "queries."))
    hidden = dict(
        log_disagreements=sum(state["holds_log"] != alt[n]["holds_log"] for n, state in world.items()),
        blue_disagreements=sum(state["blue"] != alt[n]["blue"] for n, state in world.items()),
        count_disagreements=sum(state["maps"] != alt[n]["maps"] for n, state in world.items()),
        bare_log_claims=len(logs), bare_blue_claims=len(blue),
        unsupported_first_choices=len(assumed),
        first_choices_true_in_base=sum(world[n]["blue"] == value for n, value in assumed.items()),
        first_choices_true_in_both_yes=sum(both[n]["blue"] == value for n, value in assumed.items()),
        exact_counts=len(counts), correct_exact_counts=sum(v == world[n]["maps"] for n, v in counts.items()),
        conflicts_after_holder_removal=sum(values == {True, False} for values in collapsed.values()))
    metrics = dict(objects=len(world), documents=len(rows), commitments=gold.total(), forms=dict(forms),
                   sentence_templates=len(variants), **baseline, controls=scores,
                   queries=dict(query_count), alternative_worlds=hidden,
                   unseen_route_refused=refused, unseen_route_total=len(unseen))
    need(len(world) == len(rows) == 100 and gold.total() == len(gold) == 1000, "experimental scale")
    need(all(all(row["checks"].values()) for row in rows), "round trip check")
    need(list(query_count.values()) == [100] * 4, "failed query controls")
    need(scores["strip_holders"]["added"] == 200 and scores["invent_zero"]["added"] == 20
         and scores["first_choice"]["added"] == 100 and scores["reverse"]["added"] == 100 and scores["names_only"]["recovered"] == 0,
         "weak discrimination")
    need(hidden["first_choices_true_in_base"] == 50 and hidden["first_choices_true_in_both_yes"] == 100,
         "unsupported true statements")
    need(not logs and not blue and hidden["correct_exact_counts"] == 60 and
         hidden["conflicts_after_holder_removal"] == 100, "truth calibration")
    samples = {}
    for k, output in adverse.items():
        idx = next((i for i, r in enumerate(output) if Counter(recover(r)) != Counter(documents[i])), 0)
        samples[k] = dict(id=rows[idx]["id"], reading=output[idx])
    return dict(summary=metrics, rows=rows, private_world=world,
                alternate_latent_values={n: dict(log=alt[n]["holds_log"], blue=alt[n]["blue"],
                                                 maps=alt[n]["maps"]) for n in world},
                control_samples=samples, unseen_example=unseen[0])
