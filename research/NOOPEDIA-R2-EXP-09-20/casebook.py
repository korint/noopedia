"""Build the offline R2 casebook from the recorded results. Standard library only."""
import base64
import gzip
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "NOOPEDIA_EXP_09_20_CASEBOOK.html"


def build():
    def read(name):
        return json.loads((HERE / "results" / (name + ".json")).read_bytes())
    summary = read("summary")
    studies = {f"{i:02}":read(f"exp{i:02}") for i in range(9,21)}
    audit = read("audit")
    trial = read("scope_trial")
    if summary["scope_trial"] != trial["summary"]:
        raise ValueError("Stale scope trial")
    studies["12"]["scope_trial"] = {r["id"]:r["forms"] for r in trial["rows"]}
    for number,study in studies.items():
        if summary["exp"+number] != study["summary"]:
            raise ValueError(f"Stale study summary {number}")
    if summary["audit"] != audit["summary"]:
        raise ValueError("Stale audit summary")
    keys = [r["id"] for study in studies.values() for r in study["rows"]]
    if len(set(keys)) != len(keys) or len(keys)!=1425:
        raise ValueError("Case inventory changed")
    for prefix in ("","extra_"):
        for field in ("eligible","unchanged","unchanged_text","changed","hold","forward"):
            name = prefix+field
            if sum(s.get(name,0) for s in audit["by_study"].values()) != audit["summary"].get(name,0):
                raise ValueError("Discrepant mutation count "+name)
    # Include the complete records. Decode locally in a browser with DecompressionStream.
    data = {"studies":studies,"audit":audit}
    raw = json.dumps(data,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
    binary = bytearray(gzip.compress(raw,compresslevel=9,mtime=0))
    binary[9] = 255
    template = (HERE / "casebook_template.html").read_text(encoding="utf-8")
    if template.count("@@DATA@@") != 1:
        raise ValueError("Missing or repeated data carrier")
    OUTPUT.write_bytes(template.replace("@@DATA@@",base64.b64encode(binary).decode()).encode("utf-8"))


if __name__=="__main__":
    build()
    print(OUTPUT.name,OUTPUT.stat().st_size,"bytes")
