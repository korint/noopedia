"""EXP-11. Three-language paraphrase families in a fictional print archive."""
from itertools import combinations
from lab import admit, need
from exp11_codec import OutsideGrammar, cycle, graph, read, signature, write


# Author's inventory and renderings. The parser and reader do not import this module.
PEOPLE = (
    ("Ada", "Ада", "Аде"), ("Mila", "Мила", "Миле"), ("Vera", "Вера", "Вере"),
    ("Nina", "Нина", "Нине"), ("Maya", "Майя", "Майе"), ("Eva", "Ева", "Еве"),
    ("Lina", "Лина", "Лине"), ("Anna", "Анна", "Анне"), ("Rita", "Рита", "Рите"),
    ("Olga", "Ольга", "Ольге"),
)
ACTIONS = (
    ("lend", "lent", "lent", "loaned", "a prêté", "одолжила"),
    ("send", "sent", "sent", "dispatched", "a envoyé", "отправила"),
    ("show", "showed", "shown", "displayed", "a montré", "показала"),
    ("mail", "mailed", "mailed", "posted", "a expédié par la poste", "отправила по почте"),
)
VERSIONS = ("English joined", "English passive", "English reordered synonym", "French", "Russian")


def fixture(i):
    idx = (i * 3 + i // 10) % 10
    a, ar, _ = PEOPLE[idx]
    b, br, bd = PEOPLE[(idx + 1 + (i // 10) % 8) % 10]
    p, year = f"P{101+i}", str(1925+i)
    kind, active, past, other, fr, ru = ACTIONS[i % 4]
    event = dict(kind="transfer", action=kind, sender=a, item="print "+p, recipient=b, year=year)
    if i % 5 == 0:
        series = f"S{10 + i // 5}"
        fact = dict(kind="membership", item="print "+p, series="series "+series)
        extra = (f"print {p} belongs to series {series}", f"Print {p} is part of series {series}",
                 f"Series {series} includes print {p}", f"L’estampe {p} fait partie de la série {series}",
                 f"Гравюра {p} входит в серию {series}")
    elif i % 5 == 1:
        n = str(10 + i // 5)
        degree, word, synonym, ff, rr = (("approximate", "about", "approximately", "environ", "около") if i % 2
                                        else ("exact", "exactly", "exactly", "exactement", "ровно"))
        fact = dict(kind="width", item="print "+p, number=n, unit="cm", degree=degree)
        extra = (f"print {p} is {word} {n} cm wide", f"The width of print {p} is {word} {n} cm",
                 f"Print {p} has a width of {synonym} {n} cm",
                 f"L’estampe {p} mesure {ff} {n} cm de large", f"Ширина гравюры {p} составляет {rr} {n} см")
    elif i % 5 == 2:
        fact = dict(kind="rule", trigger="fade", trigger_item="print "+p, action="restore",
                    restorer=b, patient="print "+p, denied=False)
        extra = (f"if print {p} fades, {b} will restore print {p}",
                 f"{b} will restore print {p} if print {p} fades", f"If print {p} fades, {b} will restore print {p}",
                 f"Si l’estampe {p} pâlit, {b} restaurera l’estampe {p}",
                 f"Если гравюра {p} выцветет, {br} восстановит гравюру {p}")
    elif i % 5 == 3:
        fact = dict(kind="exhibition", first=a, first_item="print "+p, second=b, second_item="print "+p, op="or")
        claim = f"{a} has exhibited print {p} or {b} has exhibited print {p}, or both"
        extra = (claim, f"Print {p} has been exhibited by {a} or print {p} has been exhibited by {b}, or both",
                 claim, f"{a} a exposé l’estampe {p} ou {b} a exposé l’estampe {p}, ou les deux",
                 f"{ar} выставляла гравюру {p} или {br} выставляла гравюру {p}, возможно обе")
    else:
        fact = dict(kind="ownership", owner=b, item="print "+p, holder=a, mode="believed", negation="content")
        claim = f"{a} believes that {b} does not own print {p}"
        extra = (claim, f"{a} believes that print {p} is not owned by {b}", claim,
                 f"{a} pense que {b} ne possède pas l’estampe {p}", f"{ar} считает, что {br} не владеет гравюрой {p}")
    passages = [f"{a} {active} print {p} to {b} in {year}, and {extra[0]}.",
                f"Print {p} was {past} to {b} by {a} in {year}. {extra[1]}.",
                f"{extra[2]}. In {year}, {a} {other} print {p} to {b}.",
                f"En {year}, {a} {fr} l’estampe {p} à {b}. {extra[3]}.",
                f"В {year} году {ar} {ru} гравюру {p} {bd}. {extra[4]}."]
    return [event, fact], passages


def boundary_tests():
    """Additional authored readings of item 1, outside the five counted versions."""
    truth, _ = fixture(0)
    cases = [
        ("other combination", "Series S10 includes print P101. Print P101 was lent to Mila by Ada in 1925."),
        ("new clause order", "Гравюра P101 входит в серию S10. В 1925 году Ада одолжила гравюру P101 Миле."),
        ("mixed language", "En 1925, Ada a prêté l’estampe P101 à Mila. Print P101 belongs to series S10."),
        ("dative alternation", "Ada lent Mila print P101 in 1925. Print P101 is part of series S10."),
        ("pronoun", "Ada lent print P101 to Mila in 1925. It belongs to series S10."),
        ("relative clause", "Print P101, which belongs to series S10, was lent to Mila by Ada in 1925."),
        ("French passive", "En 1925, l’estampe P101 a été prêtée à Mila par Ada. L’estampe P101 fait partie de la série S10."),
        ("Russian fronting", "Миле в 1925 году Ада одолжила гравюру P101. Гравюра P101 входит в серию S10."),
        ("synonym outside lexicon", "In 1925, Ada lent print P101 to Mila. Series S10 contains print P101."),
    ]
    tests = []
    for label, source in cases:
        try:
            row = cycle(source)
            outcome = "matched" if signature(row["reading"]["facts"]) == signature(truth) else "wrong"
        except OutsideGrammar as exc:
            row, outcome = dict(source=source, reason=str(exc)), "abstained"
        tests.append(dict(test=label, outcome=outcome, **row))
    return tests


def swap_control(source, truth):
    product = write(source)
    roles = product["atoms"][0]["roles"]
    roles["agent"], roles["recipient"] = roles["recipient"], roles["agent"]
    packet, view = admit(source, product)
    reading = read(view)
    altered = reading["facts"]
    return dict(packet=packet, reading=reading, rejected_by_oracle=signature(altered) != signature(truth),
                same_participants=sorted(altered[0][k] for k in ("sender", "recipient")) ==
                                  sorted(truth[0][k] for k in ("sender", "recipient")))


def run():
    rows, swaps = [], []
    equal_views = equal_graphs = equal_facts = complete = 0
    for i in range(100):
        expected, passages = fixture(i)
        group = [cycle(s) for s in passages]
        key = f"G{i+1:03}"
        for j, r in enumerate(group):
            checks = dict(oracle=signature(r["reading"]["facts"]) == signature(expected),
                          graph_matches_first=graph(r["view"]) == graph(group[0]["view"]),
                          prose_replay=r["prose_replay"])
            label = VERSIONS[j]
            r.update(id=f"11-{len(rows)+1:03}", title=f"{key} · {label}", group=key, variant=label,
                     oracle=expected, checks=checks,
                     detail=("Both observations match in reversed root order." if j == 2 else
                             "Both observations match in source order.") if all(checks.values()) else "Inspect failed checks.")
            rows.append(r)
        for a, b in combinations(group, 2):
            equal_views += a["view"] == b["view"]
            equal_graphs += graph(a["view"]) == graph(b["view"])
            equal_facts += signature(a["reading"]["facts"]) == signature(b["reading"]["facts"])
        complete += all(all(r["checks"].values()) for r in group)
        swaps.append(dict(base=group[0]["id"], **swap_control(passages[0], expected)))
    need(len({r["source"] for r in rows}) == 500, "duplicate wording")
    probes = boundary_tests()
    return dict(summary=dict(items=100, sources=len(rows), versions_per_item=5, complete_items=complete,
                             oracle_matches=sum(r["checks"]["oracle"] for r in rows),
                             prose_replays=sum(r["prose_replay"] for r in rows),
                             within_item_pairs=1000, equal_ordered_views=equal_views,
                             equal_root_multisets=equal_graphs, equal_readings=equal_facts,
                             swaps_admitted=len(swaps), swaps_detected=sum(t["rejected_by_oracle"] for t in swaps),
                             participant_only_collisions=sum(t["same_participants"] for t in swaps),
                             extra_probes={k: sum(t["outcome"] == k for t in probes)
                                           for k in ("matched", "abstained", "wrong")}),
                rows=rows, swapped_roles=swaps, grammar_probes=probes)
