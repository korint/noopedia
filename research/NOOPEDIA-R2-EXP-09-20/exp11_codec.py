"""Small print-archive grammar used by EXP-11 and EXP-12. No case or answer imports."""
import re
from hashlib import sha256
from lab import admit, need, raw


class OutsideGrammar(ValueError):
    pass


# Study register of personal names, including Russian nominative and dative.
_NAMES = {
    "Ada": ("Ада", "Аде"), "Vera": ("Вера", "Вере"), "Mila": ("Мила", "Миле"),
    "Nina": ("Нина", "Нине"), "Anna": ("Анна", "Анне"), "Lina": ("Лина", "Лине"),
    "Eva": ("Ева", "Еве"), "Maya": ("Майя", "Майе"), "Olga": ("Ольга", "Ольге"),
    "Rita": ("Рита", "Рите"),
}
_NOM = {v[0]: k for k, v in _NAMES.items()}
_DAT = {v[1]: k for k, v in _NAMES.items()}
_VERBS = {
    "sent": "send", "dispatched": "send", "a envoyé": "send", "отправила": "send",
    "lent": "lend", "loaned": "lend", "a prêté": "lend", "одолжила": "lend",
    "mailed": "mail", "posted": "mail", "a expédié par la poste": "mail",
    "отправила по почте": "mail",
    "showed": "show", "shown": "show", "displayed": "show",
    "a montré": "show", "показала": "show",
}
_EN = r"([A-Z][a-z]+)"
_RU = r"([А-Я][а-я]+)"
_PT = r"([P][0-9]+)"
_VB = r"(sent|dispatched|lent|loaned|mailed|posted|showed|displayed)"
_YEAR = r"([0-9]{4})"


def write(source):
    """Parse only the passage. Claim order follows discourse order."""
    display = {}
    units = set()

    def obj(name):
        key = "r" + sha256(name.encode()).hexdigest()[:14]
        display[key] = {"name": name}
        return {"ref": key}

    def who(name, case="nom"):
        table = _DAT if case == "dat" else _NOM
        if name in _NAMES:
            return obj(name)
        if name in table:
            return obj(table[name])
        raise OutsideGrammar("personal name or case")

    def art(tag):
        return obj("print " + tag)

    def transfer(actor, verb, tag, recipient, year):
        return {"form": "EVENT", "p": _VERBS[verb],
                "roles": {"agent": who(actor), "theme": art(tag), "recipient": who(recipient, "dat")},
                "ctx": {"event_time": {"date": year}}}

    def ownership(owner, tag, holder=None, mode=None, negative=False):
        expr = {"form": "RELATION", "p": "owns", "roles": {"owner": who(owner), "property": art(tag)}}
        if holder:
            expr["by"] = who(holder)
        if mode:
            expr["mode"] = mode
        if negative:
            expr["polarity"] = "negative"
        return expr

    def clause(s):
        def match(pattern):
            return re.fullmatch(pattern, s)

        m = match(fr"{_EN} {_VB} print {_PT} to {_EN} in {_YEAR}")
        if m:
            return transfer(*m.groups())
        m = match(fr"In {_YEAR}, {_EN} {_VB} print {_PT} to {_EN}")
        if m:
            year, actor, verb, tag, dest = m.groups()
            return transfer(actor, verb, tag, dest, year)
        m = match(fr"Print {_PT} was (sent|lent|mailed|shown) to {_EN} by {_EN} in {_YEAR}")
        if m:
            tag, verb, dest, actor, year = m.groups()
            return transfer(actor, verb, tag, dest, year)
        m = match(fr"En {_YEAR}, {_EN} (a envoyé|a prêté|a expédié par la poste|a montré) l’estampe {_PT} à {_EN}")
        if not m:
            m = match(fr"В {_YEAR} году {_RU} (отправила|одолжила|отправила по почте|показала) гравюру {_PT} {_RU}")
        if m:
            year, actor, verb, tag, dest = m.groups()
            return transfer(actor, verb, tag, dest, year)

        m = (match(fr"[Pp]rint {_PT} (?:is part of|belongs to) series (S[0-9]+)") or
             match(fr"L’estampe {_PT} fait partie de la série (S[0-9]+)") or
             match(fr"Гравюра {_PT} входит в серию (S[0-9]+)"))
        inverse = match(fr"Series (S[0-9]+) includes print {_PT}")
        if m or inverse:
            tag, group = m.groups() if m else inverse.groups()[::-1]
            return {"form": "RELATION", "p": "part_of",
                    "roles": {"part": art(tag), "whole": obj("series " + group)}}

        m = (match(fr"[Pp]rint {_PT} is (exactly|about) ([0-9]+) (cm|mm) wide") or
             match(fr"(?:The width of print {_PT} is|Print (P[0-9]+) has a width of) (exactly|about|approximately) ([0-9]+) (cm|mm)") or
             match(fr"L’estampe {_PT} mesure (exactement|environ) ([0-9]+) (cm|mm) de large") or
             match(fr"Ширина гравюры {_PT} составляет (ровно|около) ([0-9]+) (см|мм)"))
        if m:
            tag, modifier, number, unit = [v for v in m.groups() if v is not None]
            unit = {"см": "cm", "мм": "mm"}.get(unit, unit)
            units.add(unit)
            display[unit] = {"name": {"cm": "centimetre", "mm": "millimetre"}[unit], "symbol": unit}
            exact = modifier in ("exactly", "exactement", "ровно")
            return {"form": "ATTRIBUTE", "p": "width", "roles": {"subject": art(tag)},
                    "v": {"quantity": number, "unit": unit, "exactness": "exact" if exact else "approximate"}}

        m = (match(fr"[Ii]f print {_PT} (fades|tears), {_EN} will( not)? restore print {_PT}") or
             match(fr"Si l’estampe {_PT} (pâlit), {_EN} (restaurera) l’estampe {_PT}") or
             match(fr"Если гравюра {_PT} (выцветет), {_RU} (восстановит) гравюру {_PT}"))
        inverse = match(fr"{_EN} will( not)? restore print {_PT} if print {_PT} (fades|tears)")
        if m or inverse:
            if m:
                tag, change, actor, sign, target = m.groups()
            else:
                actor, sign, target, tag, change = inverse.groups()
            action = {"form": "EVENT", "p": "restore", "roles": {"agent": who(actor), "patient": art(target)}}
            if sign == " not":
                action["polarity"] = "negative"
            return {"form": "CONDITIONAL",
                    "if": {"form": "EVENT", "p": "tear" if change == "tears" else "fade",
                           "roles": {"theme": art(tag)}}, "then": action}

        m = (match(fr"{_EN} has exhibited print {_PT} (or|and) {_EN} has exhibited print {_PT}(, or both)?") or
             match(fr"Print {_PT} has been exhibited by {_EN} (or) print {_PT} has been exhibited by {_EN}, or both") or
             match(fr"{_EN} a exposé l’estampe {_PT} (ou) {_EN} a exposé l’estampe {_PT}, ou les deux") or
             match(fr"{_RU} выставляла гравюру {_PT} (или) {_RU} выставляла гравюру {_PT}, возможно обе"))
        if m:
            a, x, op, b, y, *coda = m.groups()
            if op == "and" and any(coda):
                raise OutsideGrammar("ambiguous connective")
            if s.startswith("Print "):
                a, x, b, y = x, a, y, b

            def exhibit(person, tag):
                return {"form": "EVENT", "p": "exhibit", "roles": {"agent": who(person), "theme": art(tag)}}

            return {"form": "COMPOUND", "op": "AND" if op == "and" else "OR",
                    "args": [exhibit(a, x), exhibit(b, y)]}

        m = (match(fr"{_EN} believes that {_EN} (does not own|owns) print {_PT}") or
             match(fr"{_EN} pense que {_EN} (ne possède pas) l’estampe {_PT}") or
             match(fr"{_RU} считает, что {_RU} (не владеет) гравюрой {_PT}"))
        if m:
            holder, owner, verb, tag = m.groups()
            return ownership(owner, tag, holder, "believed", verb != "owns")
        m = match(fr"{_EN} believes that print {_PT} is not owned by {_EN}")
        if m:
            holder, tag, owner = m.groups()
            return ownership(owner, tag, holder, "believed", True)
        m = match(fr"{_EN} does not believe that {_EN} owns print {_PT}")
        if m:
            holder, owner, tag = m.groups()
            return {"form": "COMPOUND", "op": "NOT", "args": [ownership(owner, tag, holder, "believed")]}
        m = match(fr"{_EN} is( not)? the owner of print {_PT}")
        if m:
            return ownership(m[1], m[3], negative=bool(m[2]))
        m = match(fr"It is (possible|probable) that {_EN} owns print {_PT}")
        if m:
            return ownership(m[2], m[3], mode=m[1])

        m = match(fr"{_EN} (began|finished) restoring print {_PT}")
        mode = match(fr"{_EN} is (required|permitted) to restore print {_PT}")
        if m or mode:
            actor, word, tag = (m or mode).groups()
            result = {"form": "EVENT", "p": "restore", "roles": {"agent": who(actor), "patient": art(tag)}}
            if mode:
                result["mode"] = word
            else:
                result["roles"]["phase"] = {"began": "start", "finished": "completion"}[word]
            return result
        m = match(r"Intake (I[0-9]+) (preceded|followed) review (R[0-9]+)")
        if m:
            earlier, later = obj("intake " + m[1]), obj("review " + m[3])
            if m[2] == "followed":
                earlier, later = later, earlier
            return {"form": "RELATION", "p": "precedes",
                    "roles": {"earlier_event": earlier, "later_event": later}}
        raise OutsideGrammar("unsupported clause")

    if not source.endswith("."):
        raise OutsideGrammar("sentence boundary")
    atoms = []
    for span in re.split(r"\. |, and ", source[:-1]):
        claim = clause(span)
        atoms.append({"id": "a" + str(len(atoms) + 1), **claim, "e": [{"at": "s1", "text": span}]})
    return {"atoms": atoms, "display": display, "units": sorted(units)}


def read(view):
    """Reconstruct English and a list of typed, role-sensitive answers in root order."""
    def label(value):
        return view["display"][value["ref"]]["name"]

    def cap(s):
        return s[0].upper() + s[1:]

    def one(a):
        p = a.get("p")
        roles = a.get("roles")
        form = a["form"]
        if form == "EVENT" and p in ("send", "lend", "mail", "show"):
            actor, theme, dest = (label(roles[r]) for r in ("agent", "theme", "recipient"))
            year = a["ctx"]["event_time"]["date"]
            past = {"send": "sent", "lend": "lent", "mail": "mailed", "show": "showed"}[p]
            return (f"{actor} {past} {theme} to {dest} in {year}",
                    dict(kind="transfer", action=p, sender=actor, item=theme, recipient=dest, year=year))
        if form == "RELATION" and p == "part_of":
            x, y = label(roles["part"]), label(roles["whole"])
            return f"{cap(x)} is part of {y}", dict(kind="membership", item=x, series=y)
        if form == "ATTRIBUTE" and p == "width":
            x, v = label(roles["subject"]), a["v"]
            n, unit, degree = v["quantity"], view["display"][v["unit"]]["symbol"], v["exactness"]
            word = {"exact": "exactly", "approximate": "about"}[degree]
            return f"{cap(x)} is {word} {n} {unit} wide", dict(kind="width", item=x, number=n, unit=unit, degree=degree)
        if form == "CONDITIONAL":
            premise, action = a["if"], a["then"]
            need(action["p"] == "restore", "unknown consequence")
            condition = premise["p"]
            x = label(premise["roles"]["theme"])
            worker, y = label(action["roles"]["agent"]), label(action["roles"]["patient"])
            negative = action.get("polarity") == "negative"
            sign = " not" if negative else ""
            return (f"If {x} {condition}s, {worker} will{sign} restore {y}",
                    dict(kind="rule", trigger=condition, trigger_item=x, action=action["p"],
                         restorer=worker, patient=y, denied=negative))
        if form == "COMPOUND" and a["op"] in ("AND", "OR"):
            left, right = a["args"]
            need(left["p"] == right["p"] == "exhibit", "unknown compound")
            who1, what1 = label(left["roles"]["agent"]), label(left["roles"]["theme"])
            who2, what2 = label(right["roles"]["agent"]), label(right["roles"]["theme"])
            op = a["op"].lower()
            tail = ", or both" if op == "or" else ""
            return (f"{who1} has exhibited {what1} {op} {who2} has exhibited {what2}{tail}",
                    dict(kind="exhibition", first=who1, first_item=what1, second=who2, second_item=what2, op=op))
        if p == "owns" or a.get("op") == "NOT":
            outside = a.get("op") == "NOT"
            claim = a["args"][0] if outside else a
            need(claim["form"] == "RELATION" and claim["p"] == "owns", "ownership frame")
            owner, x = label(claim["roles"]["owner"]), label(claim["roles"]["property"])
            holder = label(claim["by"]) if "by" in claim else None
            mode = claim.get("mode")
            inside = claim.get("polarity") == "negative"
            scope = "attitude" if outside else "content" if inside else "none"
            if mode == "believed":
                verb = "does not believe" if outside else "believes"
                owns = "does not own" if inside else "owns"
                text = f"{holder} {verb} that {owner} {owns} {x}"
            elif mode:
                text = f"It is {mode} that {owner} owns {x}"
            else:
                sign = " not" if inside else ""
                text = f"{owner} is{sign} the owner of {x}"
            return text, dict(kind="ownership", owner=owner, item=x, holder=holder, mode=mode, negation=scope)
        if form == "EVENT" and p == "restore":
            worker, x = label(roles["agent"]), label(roles["patient"])
            phase, mode = roles.get("phase"), a.get("mode")
            if phase:
                verb = {"start": "began", "completion": "finished"}[phase]
                text = f"{worker} {verb} restoring {x}"
            else:
                text = f"{worker} is {mode} to restore {x}"
            return text, dict(kind="restoration", worker=worker, item=x, phase=phase, mode=mode)
        if form == "RELATION" and p == "precedes":
            first, last = label(roles["earlier_event"]), label(roles["later_event"])
            if first.startswith("intake "):
                text = f"{cap(first)} preceded {last}"
            else:
                text = f"{cap(last)} followed {first}"
            return text, dict(kind="chronology", earlier=first, later=last)
        raise OutsideGrammar("unsupported readout")

    answers = [one(root) for root in view["atoms"]]
    return {"text": " ".join(sentence + "." for sentence, _ in answers), "facts": [q for _, q in answers]}


def signature(facts):
    """Root multiset only. Keep ordered fields and duplicates."""
    return sorted(facts, key=lambda x: raw(dict(sorted(x.items()))))


def graph(view):
    roots = [{k: v for k, v in root.items() if k != "id"} for root in view["atoms"]]
    return signature(roots)


def cycle(source):
    product = write(source)
    packet, view = admit(source, product)
    reading = read(view)
    rendered = reading["text"]
    _, replay = admit(rendered, write(rendered))
    return dict(source=source, packet=packet, units=product["units"], view=view, reading=reading,
                prose_replay=graph(replay) == graph(view))
