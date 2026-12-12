"""The isolated English reader for EXP-18. Input is a JSON array of R2 views."""
import json
import sys


def read(view):
    if set(view) != {"display", "atoms"}:
        raise ValueError("unexpected reader input")

    def label(ref):
        return view["display"][ref["ref"]]["name"]

    def quantity(value):
        if value["unit"] != "1":
            raise ValueError("unsupported unit")
        return value["quantity"]

    def sentence(root):
        form = root["form"]
        p = root.get("p")
        roles = root.get("roles", {})
        if form == "ATTRIBUTE":
            who = label(roles["subject"])
            value = root["v"]
            if p == "seal_code":
                return f"The seal at {who} reads {value}."
            if p == "map_count":
                when = root["ctx"]["as_of"]["date"]
                if value.get("unknown"):
                    report = "unknown"
                else:
                    grade = {"exact": "exactly", "approximate": "about"}[value["exactness"]]
                    report = grade + " " + quantity(value)
                return f"On {when} the number of maps at {who} was {report}."
            if p == "night_admission":
                status = {True: "allows", False: "forbids"}[value]
                return f"{who} {status} entry at night."
            if p == "bell_sequence":
                if not value:
                    return f"The bell at {who} plays no notes."
                return f"The bell at {who} plays " + " then ".join(value) + "."
            if p == "blue_ledger" and value is True:
                return f"{who} keeps a blue ledger."
            if p == "holds_original_log" and value is True:
                positive = root.get("polarity", "positive") == "positive"
                if "by" in root:
                    verb = "affirms" if positive else "denies"
                    return f"{label(root['by'])} {verb} that {who} holds its original log."
                verb = "has" if positive else "lacks"
                return f"{who} {verb} its original log."
        if form == "RELATION" and p == "sends_copies":
            return f"Copies go from {label(roles['sender'])} to {label(roles['recipient'])}."
        if form == "EVENT" and p == "sheet_delivery":
            day = roles["day"]["date"]
            start, end = label(roles["origin"]), label(roles["destination"])
            return f"A delivery of {quantity(roles['sheets'])} sheets went from {start} to {end} on {day}."
        if form == "CONDITIONAL":
            premise, outcome = root["if"], root["then"]
            if (premise["form"], premise["p"], outcome["form"], outcome["p"], outcome["mode"]) == (
                    "EVENT", "closure", "EVENT", "host_readers", "required"):
                closed = label(premise["roles"]["archive"])
                host = label(outcome["roles"]["host"])
                guest = label(outcome["roles"]["home_archive"])
                return f"{host} must host readers from {guest} if {closed} closes."
        if form == "COMPOUND" and root["op"] == "OR":
            args = root["args"]
            if len(args) == 2 and all(x["form"] == "ATTRIBUTE" and
                                     x["p"] == "blue_ledger" and x["v"] is True for x in args):
                first, second = [label(x["roles"]["subject"]) for x in args]
                return f"At least one of {first} and {second} keeps a blue ledger."
        raise ValueError("outside the archive grammar")

    return {"text": "\n".join(sentence(root) for root in view["atoms"])}


if __name__ == "__main__":
    json.dump([read(view) for view in json.load(sys.stdin)], sys.stdout)
