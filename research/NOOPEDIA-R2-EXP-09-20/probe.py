"""Small independent R2 test oracle. No storage, generation or production admission."""
from datetime import date
from decimal import Decimal
import json
import re

HEAD = set("quantity range date time unknown record collection v ref part atom".split())
STANCE = {"mode", "by", "polarity"}
ANN = STANCE | {"ctx", "e"}
EXTRA = {"quantity": {"unit", "precision", "uncertainty", "exactness"},
         "range": {"unit", "precision", "bounds"}, "unknown": {"unit"},
         "date": {"exactness"}, "time": {"exactness"}, "collection": {"order"}}
SHAPES = {"ATTRIBUTE": {"p", "roles", "v"}, "RELATION": {"p", "roles"},
          "EVENT": {"p", "roles"}, "CONDITIONAL": {"if", "then"},
          "COMPOUND": {"op", "args"}}
TERM = r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*"
IDENT = r"[A-Za-z0-9][A-Za-z0-9_.-]*"
LEX = re.compile(r"[+-]?(?:0|[1-9][0-9]{0,47})(?:\.[0-9]{1,48})?(?:[eE][+-]?[0-9]{1,3})?")


class Finding(ValueError):
    def __init__(self, code, path):
        self.code, self.path = code, path
        super().__init__(f"{code} at {path}")


def need(ok, code, path):
    if not ok:
        raise Finding(code, path)


def strict(raw):
    def pairs(xs):
        result = {}
        for k, v in xs:
            need(k not in result, "duplicate_key", k)
            result[k] = v
        return result

    def reject_number(_):
        raise Finding("native_number", "/")

    try:
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8")
        obj = json.loads(raw, object_pairs_hook=pairs, parse_float=reject_number,
                         parse_constant=reject_number, parse_int=reject_number)
        # Re-encoding checks isolated surrogate escapes, including keys.
        json.dumps(obj, ensure_ascii=False).encode("utf-8")
    except (UnicodeError, json.JSONDecodeError):
        raise Finding("wire", "/") from None
    return obj


def text(x):
    return type(x) is str and bool(x.strip())


def key(x, pattern=IDENT):
    return type(x) is str and len(x) <= 96 and re.fullmatch(pattern, x) is not None


def amount(token, at="/quantity"):
    need(type(token) is str and LEX.fullmatch(token), "decimal", at)
    d = Decimal(token)
    need(abs(d.as_tuple().exponent) <= 256, "exponent", at)
    # abs(Decimal) rounds in the active context. copy_abs() preserves the digits.
    left, _, right = format(d.copy_abs(), "f").partition(".")
    need(len(left) <= 48 and len(right.rstrip("0")) <= 48, "expansion", at)
    return d


def locate(alias, catalog):
    """The test carrier uses Unicode code-point offsets and counts overlapping starts."""
    if type(alias) is str:
        if alias == "source":
            return "document", ()
        return ("fragment" if alias in catalog else "missing"), ()
    tag, phrase = alias["at"], alias["text"]
    if tag not in catalog or tag == "source":
        return "missing", ()
    s = catalog[tag]
    hits = tuple(i for i in range(len(s)) if s.startswith(phrase, i))
    return ("exact" if len(hits) == 1 else "absent" if not hits else "ambiguous"), hits


def descend(root, keys, at="/part"):
    need(root["form"] == "ATTRIBUTE", "target_form", at)
    value = root["v"]
    if list(keys) == ["v1"] and not group(value):
        return value
    for name in keys:
        g = group(value)
        need(g and name in value[g], "target_path", at)
        value = value[g][name]
    return value


def group(x):
    if isinstance(x, dict):
        return "collection" if "collection" in x else "record" if "record" in x else None


class Probe:
    """One packet per probe, with all trusted test inputs supplied out of band."""
    def __init__(self, catalog, *, review=False):
        self.cat = catalog
        self.objects = set(catalog["objects"]) | set(catalog["units"]) - {"1"}
        self.roots, self.links, self.mentions = {}, [], []
        self.pending = []
        self.review = review

    def evidence(self, v, path):
        need(type(v) is list and v, "evidence_shape", path)
        seen = set()
        for i, marker in enumerate(v):
            at = f"{path}/{i}"
            if type(marker) is dict:
                need(set(marker) == {"at", "text"} and key(marker["at"]) and
                     text(marker["text"]), "evidence_shape", at)
                token = marker["at"], marker["text"]
            else:
                need(key(marker), "evidence_shape", at)
                token = marker, None
            need(token not in seen, "duplicate_evidence", at)
            seen.add(token)
            result, _ = locate(marker, self.cat["markers"])
            if result in ("absent", "ambiguous", "missing") or (result == "document" and self.review):
                self.pending.append(("locator_" + result, at))

    def obj(self, ref, at):
        need(isinstance(ref, dict) and set(ref) == {"ref"} and key(ref["ref"])
             and ref["ref"] != "unknown", "bare_object", at)
        need(ref["ref"] in self.objects, "unknown_object", at)

    def plain(self, x, at):
        if text(x) or type(x) is bool:
            return
        need(type(x) is list, "plain", at)
        if all(text(i) for i in x):
            return
        need(all(type(i) is dict for i in x), "sequence", at)
        for i in x:
            self.obj(i, at)

    def annotations(self, obj, at, inherited=frozenset()):
        if "by" in obj:
            self.obj(obj["by"], at + "/by")
        if "mode" in obj:
            need(key(obj["mode"], TERM) and obj["mode"] not in
                 {"asserted", "positive", "negative", "denied", "conditional",
                  "reported", "approximate"}, "mode", at)
        if "polarity" in obj:
            need(obj["polarity"] in ("positive", "negative"), "polarity", at)
        if "e" in obj:
            self.evidence(obj["e"], at + "/e")
        ctx = obj.get("ctx", {})
        need(type(ctx) is dict and ("ctx" not in obj or ctx), "context", at)
        need(not (inherited & ctx.keys()), "context_override", at)
        for name, val in ctx.items():
            need(key(name, TERM), "term", at)
            if name == "quantity_kind":
                self.obj(val, at + "/ctx/quantity_kind")
                need("unit" in obj or "part" in obj, "kind_site", at)
            self.value(val, at + "/ctx/" + name, "context")
        return set(ctx) | inherited

    def scalar(self, v, h, at):
        x = v[h]
        if h in ("range", "quantity") or "unit" in v:
            need(type(v.get("unit")) is str and v["unit"] in self.cat["units"], "unit", at)
            kind = v.get("ctx", {}).get("quantity_kind", {}).get("ref")
            if kind:
                need(kind in self.cat["units"][v["unit"]], "kind_mismatch", at)
        if "precision" in v:
            need(text(v["precision"]), "precision", at)
        if "exactness" in v:
            need(v["exactness"] == "approximate" or
                 h == "quantity" and v["exactness"] == "exact", "exactness", at)
        if h == "quantity":
            amount(x, at)
            if "uncertainty" in v:
                u = amount(v["uncertainty"], at + "/uncertainty")
                need(u >= 0 and (v.get("exactness") != "exact" or u == 0), "uncertainty", at)
        elif h == "range":
            need(type(x) is list and len(x) == 2 and
                 v.get("bounds") in ("[]", "[)", "(]", "()"), "bounds", at)
            lo, hi = [amount(item, at) for item in x]
            need(lo < hi or lo == hi and v["bounds"] == "[]", "interval", at)
        elif h == "date":
            need(text(x) and re.fullmatch(r"[0-9]{4}(?:-[0-9]{2}(?:-[0-9]{2})?)?", x), "date", at)
            try:
                date(*(list(map(int, x.split("-"))) + [1, 1])[:3])
            except ValueError:
                raise Finding("date", at) from None
        elif h == "time":
            need(text(x) and re.fullmatch(r"(?:[01][0-9]|2[0-3])(?::[0-5][0-9])?", x), "time", at)
        elif h == "unknown":
            need(x is True, "unknown_marker", at)

    def value(self, v, at, site, keys=frozenset(), covered=False, shared=False, risky=False):
        if type(v) is not dict:
            self.plain(v, at)
            if site == "binding" and not covered:
                self.pending.append(("uncovered", at))
            return
        heads = HEAD & v.keys()
        need(len(heads) == 1, "head", at)
        h = next(iter(heads))
        allowed = {"binding": ANN, "role": {"ctx", "e"}, "context": {"e"}}[site]
        need(v.keys() <= {h} | allowed | EXTRA.get(h, set()), "value_fields", at)
        keys = self.annotations(v, at, keys)
        need(not (shared and "by" in v), "double_holder", at)
        covered = covered or "e" in v
        x = v[h]
        if h in ("record", "collection"):
            need(type(x) is dict and x, "group", at)
            if h == "collection":
                need(not {"mode", "polarity"} & v.keys(), "collection_stance", at)
                if "order" in v:
                    order = v["order"]
                    need(type(order) is list and all(type(k) is str for k in order)
                         and sorted(order) == sorted(x), "order", at)
                    if site == "binding" and not covered:
                        self.pending.append(("order_support", at))
            for k, item in x.items():
                need(key(k, TERM if h == "record" else r"v[1-9][0-9]*"), "member", at)
                self.value(item, f"{at}/{h}/{k}", site, keys, covered,
                           h == "collection" and (shared or "by" in v))
            return
        if site == "binding" and not covered:
            self.pending.append(("uncovered", at))
        if h == "ref":
            self.obj({"ref": x}, at)
        elif h == "v":
            need(v.keys() & ANN, "empty_wrapper", at)
            self.plain(x, at)
        elif h == "part":
            need(type(x) is list and x and key(x[0], r"a[1-9][0-9]*") and
                 all(key(k, TERM) for k in x[1:]), "part", at)
            self.links.append((v, at, site == "binding" and (risky or bool(STANCE & v.keys()))))
        elif h == "atom":
            need(key(x, r"a[1-9][0-9]*"), "atom", at)
            self.mentions.append((x, at))
        else:
            self.scalar(v, h, at)

    def roles(self, r, at, form):
        need(type(r) is dict and r, "roles", at)
        if form == "ATTRIBUTE":
            need("subject" in r, "subject", at)
        for k, v in r.items():
            need(key(k, TERM), "term", at)
            at_k = at + "/" + k
            if form == "ATTRIBUTE" and k == "subject":
                seq = v if type(v) is list else [v]
                need(seq, "subject", at_k)
                for obj in seq:
                    self.obj(obj, at_k)
            elif form == "RELATION" and len(r) == 1:
                need(type(v) is list, "symmetric", at_k)
                for obj in v:
                    self.obj(obj, at_k)
                need(len({x["ref"] for x in v}) >= 2, "symmetric", at_k)
            else:
                self.value(v, at_k, "role")

    def qual(self, root, q, at):
        need(type(q) is dict and {"on", "p"} <= q.keys() <= ANN | {"on", "p", "roles"}
             and key(q["p"], TERM), "qualification", at)
        self.annotations(q, at)
        if "e" not in q:
            self.pending.append(("missing_qual_e", at))
        if "roles" in q:
            self.roles(q["roles"], at + "/roles", "QUAL")
        paths = q["on"]
        need(type(paths) is list and paths, "on", at)
        seen = set()
        for p in paths:
            need(type(p) is list and all(key(k, TERM) for k in p)
                 and tuple(p) not in seen, "on", at)
            need(p or (len(paths) == 1 and group(root["v"])), "on", at)
            seen.add(tuple(p))
            descend(root, p, at)

    def expression(self, a, at, root=True):
        need(type(a) is dict and type(a.get("form")) is str and a["form"] in SHAPES, "form", at)
        f = a["form"]
        fields = SHAPES[f] | {"form"} | ({"id"} if root else set())
        need(fields <= a.keys() <= fields | ANN |
             ({"qual"} if root and f == "ATTRIBUTE" else set()), "shape", at)
        keys = self.annotations(a, at)
        if root and f != "ATTRIBUTE" and "e" not in a:
            self.pending.append(("missing_root_e", at))
        if "p" in a:
            need(key(a["p"], TERM), "term", at)
            self.roles(a["roles"], at + "/roles", f)
        if f == "ATTRIBUTE":
            v = a["v"]
            if group(v) == "collection":
                need(root and not STANCE & a.keys(), "collection_scope", at)
            elif isinstance(v, dict):
                need(not (STANCE & a.keys() and STANCE & v.keys()), "split_stance", at)
            self.value(v, at + "/v", "binding", keys, "e" in a or not root,
                       risky=(not root or bool(STANCE & a.keys())))
            if "qual" in a:
                need(type(a["qual"]) is list and a["qual"], "qualification", at)
                for n, q in enumerate(a["qual"]):
                    self.qual(a, q, f"{at}/qual/{n}")
        if f == "CONDITIONAL":
            for k in ("if", "then"):
                self.expression(a[k], at + "/" + k, False)
        if f == "COMPOUND":
            op, args = a["op"], a["args"]
            need(type(args) is list and (op == "NOT" and len(args) == 1 or
                 op in ("OR", "AND") and len(args) >= 2), "operator", at)
            for i, child in enumerate(args):
                self.expression(child, f"{at}/args/{i}", False)
    def resolve(self):
        for name, at in self.mentions:
            need(name in self.roots, "unresolved", at)

        finished = set()

        def endpoint(link, at):
            head, *path = link["part"]
            need(head in self.roots, "unresolved", at)
            return descend(self.roots[head], path, at)

        def acyclic(v, visiting, at):
            if type(v) is not dict or id(v) in finished:
                return
            need(id(v) not in visiting, "expansion_cycle", at)
            visiting.add(id(v))
            if "part" in v:
                acyclic(endpoint(v, at), visiting, at)
            if group(v):
                for val in v[group(v)].values():
                    acyclic(val, visiting, at)
            visiting.remove(id(v))
            finished.add(id(v))

        for v, at, risky in self.links:
            acyclic(v, set(), at)
            kinds = set()
            while type(v) is dict:
                k = v.get("ctx", {}).get("quantity_kind")
                if k:
                    kinds.add(k["ref"])
                if "part" not in v:
                    break
                v = endpoint(v, at)
            if kinds:
                need(type(v) is dict and "unit" in v, "kind_site", at)
                need(len(kinds) == 1 and kinds <= set(self.cat["units"][v["unit"]]), "kind_mismatch", at)
            if risky and group(v) == "collection":
                # A research hold, never a claim that R2 already forbids this alias.
                self.pending.append(("indirect_scope", at))

    def packet(self, raw):
        data = strict(raw)
        required = {"atoms"} if self.review else {"atoms", "source"}
        need(type(data) is dict and required <= data.keys() <= required | {"objects"}
             and type(data["atoms"]) is list, "packet", "/")
        if not self.review:
            s = data["source"]
            need(type(s) is list and len(s) == 2 and all(key(i) for i in s), "source_id", "/source")
            if s != self.cat["source"]:
                self.pending.append(("source_version", "/source"))
        objs = data.get("objects", {})
        need(type(objs) is dict and ("objects" not in data or objs), "declarations", "/objects")
        for name, declaration in objs.items():
            at = "/objects/" + name
            need(key(name) and name != "unknown" and type(declaration) is dict and
                 text(declaration.get("label")), "declaration", at)
            fields = set(declaration) - {"e"}
            if "scope" in declaration:
                need(declaration["scope"] == "local" and name not in self.objects
                     and fields <= {"label", "scope", "ref"} and
                     declaration.get("ref", "unknown") == "unknown", "shadow", at)
                self.objects.add(name)
            else:
                need(fields == {"label"} and name in self.objects, "mention", at)
            if "e" in declaration:
                self.evidence(declaration["e"], at + "/e")
            else:
                self.pending.append(("missing_object_e", at))
        for i, a in enumerate(data["atoms"]):
            need(type(a) is dict and key(a.get("id"), r"a[1-9][0-9]*")
                 and a["id"] not in self.roots, "root_id", f"/atoms/{i}")
            self.roots[a["id"]] = a
        for i, a in enumerate(data["atoms"]):
            self.expression(a, f"/atoms/{i}")
        self.resolve()
        return data


def inspect(raw, catalog, review=False):
    """Report the first coded structural failure or every mechanical review hold."""
    check = Probe(catalog, review=review)
    try:
        check.packet(raw)
    except Finding as err:
        return "REJECT", [(err.code, err.path)]
    return ("HOLD", check.pending) if check.pending else ("PASS", [])
