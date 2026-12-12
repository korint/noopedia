"""Small controlled-language counts used in EXP-15 and EXP-17."""
import re
from lab import admit, need, wire

COUNT = re.compile(
    r"(?:(\w+) reports that )?([A-Z][A-Za-z ]+) (had|may have|did not have) "
    r"(?:(about|exactly) )?(\d+) ([a-z ]+) in (\d{4}(?:-\d\d(?:-\d\d)?)?)"
    r" under the (\w+) method\."
)


def key(label):
    return label.lower().replace(" ", "_")


def write(source):
    """The documentary header stays outside the semantic claim."""
    match = COUNT.fullmatch(source["text"])
    need(match, "outside the count grammar")
    holder, place, verb, modifier, magnitude, item, date, method = match.groups()
    v = {"quantity":magnitude,"unit":"1"}
    if modifier:
        v["exactness"] = {"about":"approximate","exactly":"exact"}[modifier]
    a = {"id":"a1","form":"ATTRIBUTE","p":key(item)+"_count",
         "roles":{"subject":{"ref":key(place)}}, "v":v,
         "ctx":{"applies":{"date":date},"method":method},"e":["s1"]}
    display = {key(place):{"name":place}}
    if holder:
        a["by"] = {"ref":key(holder)}
        display[key(holder)] = {"name":holder}
    if verb == "may have":
        a["mode"] = "possible"
    elif verb == "did not have":
        a["polarity"] = "negative"
    return {"atoms":[a],"display":display,"markers":{"s1":source["text"]},
            "source_pair":[source["work"],source["edition"]]}


def inputs_for(source):
    product = write(source)
    packet, view = admit(source,product)
    return {"source":source,"packet":packet,"view":view,"markers":product["markers"]}


def read(view):
    """No documentary headers, support counts or origin information enter the reading."""
    data, lines = [], []
    names = view["display"]
    for a in view["atoms"]:
        need(a["form"] == "ATTRIBUTE" and a["p"].endswith("_count") and
             a["v"]["unit"] == "1", "outside the count reader")
        place = names[a["roles"]["subject"]["ref"]]["name"]
        item = a["p"][:-6].replace("_"," ")
        holder = names[a["by"]["ref"]]["name"] if "by" in a else None
        dt, method = a["ctx"]["applies"]["date"], a["ctx"]["method"]
        n = a["v"]["quantity"]
        status = a["v"].get("exactness","unspecified")
        sign = a.get("polarity","positive")
        mode = a.get("mode","asserted")
        data.append({"place":place,"item":item,"date":dt,"method":method,"holder":holder,
                     "sign":sign,"mode":mode,"exactness":status,"count":n})
        preface = f"{holder} says the" if holder else "The"
        verb = ("may be" if mode == "possible" else "was")
        negative = " not" if sign == "negative" else ""
        mod = {"exact":"exactly ","approximate":"about ","unspecified":""}[status]
        lines.append(f"{preface} number of {item} at {place} in {dt} under the {method} method "
                     f"{verb}{negative} {mod}{n}.")
    intro = "The available reports make several claims. " if len(lines)>1 else ""
    return {"text":intro+" ".join(lines),"data":data}


def row_of(inputs):
    return {**inputs[0],"inputs":inputs}


def read_single(item):
    return read(wire(item["view"]))["data"][0]
