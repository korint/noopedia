"""Retrospective root-polarity capability screen for the narrow research readers only."""

def accepts(n,view):
    def known(a):
        if a.get("polarity","positive")!="negative":
            return True
        form,p=a["form"],a.get("p")
        if n==9:
            return form=="EVENT" and "by" in a and "participant" in a["roles"]
        if n in (11,12):
            return form=="RELATION" and p=="owns" and a.get("mode") in (None,"believed")
        if n==14:
            return form=="EVENT" and p=="move"
        if n in (15,17):
            return form=="ATTRIBUTE" and p.endswith("_count")
        if n==18:
            return form=="ATTRIBUTE" and p=="holds_original_log" and "by" in a
        return False
    return all(known(x) for x in view["atoms"])
