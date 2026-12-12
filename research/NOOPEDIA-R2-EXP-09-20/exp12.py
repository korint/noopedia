"""EXP-12. Directional edits of one commitment with a second, fixed witness."""
from collections import Counter
import re
from exp11_codec import OutsideGrammar, cycle, graph, read, write
from lab import admit, need


NAMES = ("Vera", "Anna", "Ada", "Mila", "Eva", "Maya", "Rita", "Nina", "Lina", "Olga")
AXES = ("agent", "recipient", "theme", "event year", "predicate", "role reversal",
        "polarity", "epistemic mode", "phase", "holder", "unit", "magnitude", "exactness",
        "connective", "premise", "consequence agent", "consequence polarity", "negation scope",
        "temporal direction", "deontic mode")


def prepare(j, i):
    """The author defines two passages, the directional target and all preserved answers."""
    a, b, c = NAMES[i], NAMES[(i+2) % 10], NAMES[(i+7) % 10]
    case = j * 10 + i
    tag = "print P" + str(case+301)
    other = "print P" + str(case+801)
    year = str(1942 + 3*i)
    width = str(23 + i)
    axis = AXES[j]
    # The unrelated series membership is a separately testable invariant.
    anchor = dict(kind="membership", item=other, series=f"series S{case+41}")
    second = f"Print P{case+801} is part of series S{case+41}."

    if j < 6:
        before = dict(kind="transfer", action="mail", sender=a, recipient=b, item=tag, year=year)
        left = f"{a} mailed {tag} to {b} in {year}"
        right, edits = [
            (f"{c} mailed {tag} to {b} in {year}", dict(sender=c)),
            (f"{a} mailed {tag} to {c} in {year}", dict(recipient=c)),
            (f"{a} mailed {other} to {b} in {year}", dict(item=other)),
            (f"{a} mailed {tag} to {b} in {int(year)+1}", dict(year=str(int(year)+1))),
            (f"{a} lent {tag} to {b} in {year}", dict(action="lend")),
            (f"{b} mailed {tag} to {a} in {year}", dict(sender=b, recipient=a)),
        ][j]
    elif axis == "polarity":
        before = dict(kind="ownership", item=tag, owner=a, holder=None, mode=None, negation="none")
        left, right = f"{a} is the owner of {tag}", f"{a} is not the owner of {tag}"
        edits = dict(negation="content")
    elif axis == "epistemic mode":
        before = dict(kind="ownership", item=tag, owner=a, holder=None, mode="possible", negation="none")
        left, right = f"It is possible that {a} owns {tag}", f"It is probable that {a} owns {tag}"
        edits = dict(mode="probable")
    elif axis == "phase":
        before = dict(kind="restoration", worker=a, item=tag, phase="start", mode=None)
        left, right = f"{a} began restoring {tag}", f"{a} finished restoring {tag}"
        edits = dict(phase="completion")
    elif axis in ("holder", "negation scope"):
        before = dict(kind="ownership", item=tag, owner=b, holder=a, mode="believed", negation="content")
        left = f"{a} believes that {b} does not own {tag}"
        if axis == "holder":
            right, edits = f"{c} believes that {b} does not own {tag}", dict(holder=c)
        else:
            right, edits = f"{a} does not believe that {b} owns {tag}", dict(negation="attitude")
    elif axis in ("unit", "magnitude", "exactness"):
        before = dict(kind="width", item=tag, number=width, unit="cm", degree="exact")
        left = f"Print P{case+301} is exactly {width} cm wide"
        right, edits = {
            "unit": (left.replace(" cm ", " mm "), dict(unit="mm")),
            "magnitude": (left.replace(f" {width} ", f" {int(width)+1} "), dict(number=str(int(width)+1))),
            "exactness": (left.replace("exactly", "about"), dict(degree="approximate")),
        }[axis]
    elif axis == "connective":
        before = dict(kind="exhibition", first=a, first_item=tag, second=b, second_item=tag, op="and")
        left = f"{a} has exhibited {tag} and {b} has exhibited {tag}"
        right, edits = left.replace(" and ", " or "), dict(op="or")
    elif axis in ("premise", "consequence agent", "consequence polarity"):
        before = dict(kind="rule", trigger="fade", trigger_item=tag, action="restore", restorer=a, patient=tag, denied=False)
        left = f"If {tag} fades, {a} will restore {tag}"
        right, edits = {
            "premise": (left.replace("fades", "tears"), dict(trigger="tear")),
            "consequence agent": (left.replace(f", {a} ", f", {c} "), dict(restorer=c)),
            "consequence polarity": (left.replace("will", "will not"), dict(denied=True)),
        }[axis]
    elif axis == "temporal direction":
        before = dict(kind="chronology", earlier=f"intake I{case}", later=f"review R{case}")
        left, right = f"Intake I{case} preceded review R{case}", f"Intake I{case} followed review R{case}"
        edits = dict(earlier=f"review R{case}", later=f"intake I{case}")
    elif axis == "deontic mode":
        before = dict(kind="restoration", worker=a, item=tag, phase=None, mode="required")
        left, right = f"{a} is required to restore {tag}", f"{a} is permitted to restore {tag}"
        edits = dict(mode="permitted")
    else:
        raise ValueError(axis)
    after = {**before, **edits}
    need(all(before[k] != after[k] for k in edits), "trivial target")
    return [left + ". " + second, right + ". " + second], [[before, anchor], [after, anchor]], sorted(edits)


def compare(expected, actual, keys):
    """Check each endpoint against the authored answer. Count extras as damage too."""
    x, y = actual
    diff = []
    unchanged = []
    wanted = ["claim." + k for k in keys]
    target_ok = True
    for pos, group in enumerate(("claim", "witness")):
        fields = sorted(set(expected[0][pos]) | set(expected[1][pos]) | set(x[pos]) | set(y[pos]))
        for field in fields:
            address = group + "." + field
            if field not in x[pos] or field not in y[pos] or x[pos][field] != y[pos][field]:
                diff.append(address)
            matched = all(field in truth[pos] and field in result[pos] and truth[pos][field] == result[pos][field]
                          for truth, result in zip(expected, actual))
            if address in wanted:
                target_ok = target_ok and matched and address in diff
            else:
                unchanged.append(matched)
    fixed = len(x) == len(y) == 2 and all(unchanged)
    return dict(observed_change=diff, target_ok=target_ok, unaffected_ok=fixed,
                exact_change=target_ok and fixed and wanted == diff, unaffected_fields=len(unchanged))


def tokens(s):
    return re.findall(r"\w+", s.lower())


def distance(a, b):
    row = list(range(len(b)+1))
    for j, x in enumerate(a, 1):
        next_row = [j]
        for k, y in enumerate(b, 1):
            next_row.append(min(row[k]+1, next_row[-1]+1, row[k-1]+int(x != y)))
        row = next_row
    return row[-1]


def edge_probes():
    tests = [
        ("belief scope", "Ada believes that Mila does not own print P991.",
         "Ada does not believe that Mila owns print P991."),
        ("completion denial", "Ada finished restoring print P991.", "Ada did not finish restoring print P991."),
        ("modal scope", "It is possible that Ada owns print P991.", "It is not possible that Ada owns print P991."),
        ("prior transfer", "Ada lent print P991 to Mila in 1910.", "Ada had lent print P991 to Mila by 1910."),
        ("conditional converse", "If print P991 fades, Mila will restore print P991.",
         "Only if print P991 fades will Mila restore print P991."),
        ("inclusive versus exclusive", "Ada has exhibited print P991 or Mila has exhibited print P991, or both.",
         "Ada has exhibited print P991 or Mila has exhibited print P991, but not both."),
        ("interrupted process", "Ada paused while restoring print P991.", "Ada stopped restoring print P991."),
    ]
    result = []
    for name, a, b in tests:
        values = []
        for source in (a, b):
            try:
                values.append(cycle(source))
            except OutsideGrammar as exc:
                values.append(dict(source=source, abstention=str(exc)))
        if any("abstention" in x for x in values):
            verdict = "unknown"
        else:
            verdict = "distinct" if values[0]["reading"]["facts"] != values[1]["reading"]["facts"] else "collision"
        result.append(dict(probe=name, cases=values, verdict=verdict))
    return result


def namesake_control(base, i):
    """External disambiguation supplies another person with the same visible name."""
    actor, tail = base["source"].split(" mailed ", 1)
    args, date = tail.split(" in ", 1)
    year, rest = date.split(". ", 1)
    source = f"In {year}, {actor} mailed {args}. {rest}"
    product = write(source)
    agent = product["atoms"][0]["roles"]["agent"]
    previous = agent["ref"]
    agent["ref"] = f"namesake{i}"
    product["display"][agent["ref"]] = product["display"].pop(previous)
    packet, view = admit(source, product)
    reading = read(view)
    return dict(base=base["id"], source=source, packet=packet, view=view, reading=reading,
                different_objects=graph(base["view"]) != graph(view),
                answer_collision=base["reading"] == reading)


def run():
    rows, collateral, stats = [], [], {}
    field_count = 0
    distances = Counter()
    for j, name in enumerate(AXES):
        hits = 0
        for i in range(10):
            sources, truth, targets = prepare(j, i)
            readings = [cycle(s) for s in sources]
            facts = [r["reading"]["facts"] for r in readings]
            result = compare(truth, facts, targets)
            words = [tokens(s) for s in sources]
            edits = distance(*words)
            distances[edits] += 1
            same_bag = Counter(words[0]) == Counter(words[1])
            field_count += result["unaffected_fields"]
            hits += result["exact_change"]
            pair = f"C{j*10+i+1:03}"
            for k, r in enumerate(readings):
                side = "AB"[k]
                checks = dict(oracle=facts[k] == truth[k], prose_replay=r["prose_replay"],
                              graph_distinct=graph(readings[0]["view"]) != graph(readings[1]["view"]),
                              target=result["target_ok"], unchanged_fields=result["unaffected_ok"],
                              only_target_changes=result["exact_change"])
                path = ", ".join(result["observed_change"])
                r.update(id=f"12-{len(rows)+1:03}", title=f"{pair} · {name} · {side}", pair=pair, side=side,
                         change=name, oracle=truth[k], targets=targets, comparison=result,
                         token_edits=edits, equal_token_bags=same_bag, checks=checks,
                         detail=f"Compared A to B. The changed fields were {path}.")
                rows.append(r)

            # A second, independently parsed alteration preserves the intended edit and corrupts the witness.
            extra = sources[1].replace(truth[1][1]["series"], f"series S{900+j*10+i}")
            need(extra != sources[1], "missing extra edit")
            altered = cycle(extra)
            comparison = compare(truth, [facts[0], altered["reading"]["facts"]], targets)
            collateral.append(dict(pair=pair, source=extra, reading=altered["reading"], comparison=comparison))
        stats[name] = hits
    need(len({r["source"] for r in rows}) == 400, "duplicate source")
    pairs = rows[::2]
    probes = edge_probes()
    aliases = [namesake_control(r, i) for i, r in enumerate(pairs[:10])]
    summary = dict(pairs=len(pairs), inputs=len(rows), exact_changes=sum(stats.values()), by_axis=stats,
                   oracle_matches=sum(r["checks"]["oracle"] for r in rows),
                   prose_replays=sum(r["prose_replay"] for r in rows),
                   target_correct=sum(r["checks"]["target"] for r in pairs),
                   all_other_fields_correct=sum(r["checks"]["unchanged_fields"] for r in pairs),
                   unaffected_fields=field_count,
                   distinct_graphs=sum(r["checks"]["graph_distinct"] for r in pairs),
                   token_edit_distances={str(k): v for k, v in sorted(distances.items())},
                   word_bag_collisions=sum(r["equal_token_bags"] for r in pairs),
                   extra_edit_target_pass=sum(r["comparison"]["target_ok"] for r in collateral),
                   extra_edit_detected=sum(not r["comparison"]["exact_change"] for r in collateral),
                   namesake_distinct_graphs=sum(t["different_objects"] for t in aliases),
                   namesake_collisions=sum(t["answer_collision"] for t in aliases),
                   additional_probes={k: sum(t["verdict"] == k for t in probes)
                                      for k in ("distinct", "unknown", "collision")})
    return dict(summary=summary, rows=rows, collateral_controls=collateral, construction_probes=probes,
                namesake_controls=aliases)
