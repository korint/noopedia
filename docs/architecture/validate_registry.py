#!/usr/bin/env python3
"""Validate the Noopedia file registry; never import project code or start a run."""

import argparse
import hashlib
import io
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
STATUS_LOCATION = {
    "CENTRAL_DOC": {"WORKSPACE_FILE"}, "STOCK_CODE": {"WORKSPACE_FILE"},
    "HISTORICAL_RECORDED": {"WORKSPACE_FILE"}, "DEV_LIVING": {"WORKSPACE_FILE"},
    "FROZEN_ARCHIVE": {"WORKSPACE_ZIP", "GIT_ZIP", "ZIP_MEMBER"},
    "GENERATED_TEMPLATE": {"PATH_TEMPLATE"}, "NOT_OBSERVED": {"EXPECTED_ONLY"},
}
LOC_FIELDS = {
    "WORKSPACE_FILE": ({"path"}, {"sha256"}),
    "WORKSPACE_ZIP": ({"path", "sha256", "file_members", "pin_source"}, set()),
    "GIT_ZIP": ({"repo", "commit", "path", "sha256", "file_members", "pin_source"}, set()),
    "ZIP_MEMBER": ({"archive_id", "member", "sha256"}, set()),
    "PATH_TEMPLATE": ({"path", "bindings"}, {"example_id"}),
    "EXPECTED_ONLY": ({"path"}, set()),
}
REQUIRED = {
    "docs": "guide registry index validator lifecycle",
    "stock": "entry input verify extract snapshot support membership compiler verifier",
    "store": "sqlite source_store pg_core pg_typed pg_store identity audit",
    "dev": "authoring consumer results",
    "exp13": "mandate lead transport a_contract b_consumer a_slots results",
    **{f"exp{cut}": "archive manifest reader result" for cut in
       ("02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12", "12r2")},
}
TEXT = ("id", "scope", "stage", "kind", "status", "purpose", "command", "inputs", "outputs",
        "producer", "consumer", "timing", "version", "runtime")
TOKEN = re.compile(r"\{([a-z][a-z0-9_]*)\}")
ID = re.compile(r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*\.[a-z][a-z0-9_]*")
HEX = re.compile(r"[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")


def need(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def pairs_no_duplicate(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, f"duplicate JSON key {key!r}")
        out[key] = value
    return out


def safe_relative(value):
    need(isinstance(value, str) and value and not any(ord(ch) < 32 or ord(ch) == 127 for ch in value)
         and not any(ch in value for ch in "\\:~"), f"unsafe relative path {value!r}")
    path = PurePosixPath(value)
    need(not path.is_absolute() and path.as_posix() == value and
         all(part not in {"..", "."} for part in path.parts), f"noncanonical relative path {value!r}")
    return path


def secret_like(value):
    return any(part in {".git", ".ssh", ".netrc", "credentials", "secrets", "id_rsa", "id_ed25519"}
               or part == ".env" or part.startswith(".env.") for part in PurePosixPath(value).parts)


def strings(items):
    return isinstance(items, list) and all(isinstance(s, str) and s.strip() for s in items) and len(items) == len(set(items))


def hash_ok(value):
    return isinstance(value, str) and HEX.fullmatch(value) is not None


def checked_location(row):
    ident, status, loc = row["id"], row["status"], row["location"]
    need(isinstance(loc, dict), f"{ident}: location must be object")
    kind = loc.get("type")
    need(kind in STATUS_LOCATION.get(status, ()), f"{ident}: invalid status/location pair")
    required, optional = LOC_FIELDS[kind]
    need(required <= set(loc) - {"type"} <= required | optional, f"{ident}: invalid location fields")
    for field in ("path", "member", "repo"):
        if field in loc:
            safe_relative(loc[field])
            need(not secret_like(loc[field]), f"{ident}: protected location")
    if "sha256" in loc:
        need(hash_ok(loc["sha256"]), f"{ident}: invalid SHA-256")
    if kind in {"WORKSPACE_ZIP", "GIT_ZIP"}:
        need(row["kind"] == "ARCHIVE" and Path(loc["path"]).suffix == ".zip" and
             type(loc["file_members"]) is int and loc["file_members"] > 0 and
             isinstance(loc["pin_source"], str) and bool(loc["pin_source"].strip()), f"{ident}: malformed archive pin")
        if kind == "WORKSPACE_ZIP":
            safe_relative(loc["pin_source"])
    if kind == "GIT_ZIP":
        need(isinstance(loc["commit"], str) and COMMIT.fullmatch(loc["commit"]), f"{ident}: exact Git commit required")
    if kind == "PATH_TEMPLATE":
        path = loc["path"]
        keys = set(TOKEN.findall(path))
        need(keys and isinstance(loc["bindings"], dict) and keys == set(loc["bindings"]) and
             all(isinstance(v, str) and v.strip() for v in loc["bindings"].values()) and
             not re.search(r"[{}]", TOKEN.sub("x", path)), f"{ident}: invalid template/bindings")
    else:
        for field in ("path", "member", "repo"):
            need(not re.search(r"[{}]", loc.get(field, "")), f"{ident}: template token in exact location")
    return kind


def template_match(template, value):
    chunks = []
    start = 0
    seen = set()
    for token in TOKEN.finditer(template):
        field = token[1]
        chunks += [re.escape(template[start:token.start()]),
                   f"(?P={field})" if field in seen else f"(?P<{field}>[A-Za-z0-9_.-]+)"]
        seen.add(field)
        start = token.end()
    return re.fullmatch("".join(chunks) + re.escape(template[start:]), value) is not None


def structure(data):
    need(type(data["schema_version"]) is int and data["schema_version"] == 1, "unsupported schema version")
    need(set(data["status_enum"]) == set(STATUS_LOCATION) and set(data["location_type_enum"]) == set(LOC_FIELDS),
         "registry enum drift")
    enums = {f: data[f + "_enum"] for f in ("stage", "kind", "runtime")}
    need(all(strings(val) for val in enums.values()), "malformed enums")
    coverage = data["coverage"]
    need(REQUIRED.keys() <= coverage.keys(), "missing mandatory scopes")
    for key, description in coverage.items():
        required = description["required"]
        need(strings(required) and description["description"].strip() and
             set(REQUIRED.get(key, "").split()) <= set(required), f"{key}: malformed/incomplete role list")
    entries = {}
    exact_locs = set()
    role_have = {scope: set() for scope in coverage}
    for row in data["entries"]:
        need(set(row) <= {*TEXT, "location", "dependencies", "covers"}, "unexpected row field")
        need(all(isinstance(row.get(f), str) and row[f].strip() for f in TEXT), "missing/nontext row field")
        ident, scope = row["id"], row["scope"]
        need(ID.fullmatch(ident) and ident not in entries and ident.split(".")[0] == scope and scope in coverage,
             f"invalid/duplicate id or scope {ident}")
        need(all(row[k] in vals for k, vals in enums.items()), f"{ident}: unknown stage/kind/runtime")
        kind = checked_location(row)
        loc = row["location"]
        # Same concrete byte role may not be registered twice under different IDs.
        key = (kind if kind in ("GIT_ZIP", "ZIP_MEMBER", "PATH_TEMPLATE") else "WORKSPACE", loc.get("repo"),
               loc.get("commit"), loc.get("path"), loc.get("archive_id"), loc.get("member"))
        need(key not in exact_locs, f"{ident}: duplicate location")
        exact_locs.add(key)
        covers = row.get("covers", [])
        need(strings(covers) and set(covers) <= set(coverage[scope]["required"]), f"{ident}: unknown coverage role")
        if kind != "EXPECTED_ONLY":
            role_have[scope].update(covers)
        need(strings(row["dependencies"]) and ident not in row["dependencies"], f"{ident}: malformed dependencies")
        entries[ident] = row
    for scope, description in coverage.items():
        missing = set(description["required"]) - role_have[scope]
        need(not missing, f"{scope}: uncovered roles {', '.join(sorted(missing))}")
    for ident, row in entries.items():
        loc = row["location"]
        need(set(row["dependencies"]) <= entries.keys(), f"{ident}: unregistered dependency")
        if loc["type"] == "ZIP_MEMBER":
            archive = loc["archive_id"]
            need(archive in row["dependencies"] and entries[archive]["kind"] == "ARCHIVE" and
                 entries[archive]["scope"] == row["scope"], f"{ident}: member/archive dependency mismatch")
        if "example_id" in loc:
            example = entries.get(loc["example_id"])
            need(example and example["status"] == "HISTORICAL_RECORDED" and
                 template_match(loc["path"], example["location"]["path"]), f"{ident}: invalid recorded example")
    for window in "DFHKLO":
        for lane, filename in (("C1", "FROZEN.json"), ("C2", "REQUEST.json")):
            ident = f"exp12r2.{lane.lower()}_{window.lower()}"
            need(ident in entries and entries[ident]["location"].get("member") ==
                 f"evidence/model/EXP12-R2/{lane}/{window}/{filename}", f"missing exact R2 handoff {ident}")
    return entries


def within(root, value):
    path = root / safe_relative(value)
    need(path.resolve().is_relative_to(root), f"path escapes root: {value}")
    for parent in (path, *path.parents):
        if parent == root:
            break
        need(not parent.is_symlink(), f"symlink in registered path: {value}")
    return path


def hash_stream(stream):
    h = hashlib.sha256()
    while chunk := stream.read(1024 * 1024):
        h.update(chunk)
    return h.hexdigest()


def zip_members(raw):
    with zipfile.ZipFile(raw) as z:
        names = {}
        for item in z.infolist():
            safe_relative(item.filename.rstrip("/") if item.is_dir() else item.filename)
            name = item.filename.rstrip("/")
            need(name not in names and (item.external_attr >> 16) & 0o170000 != 0o120000,
                 f"duplicate/symlink ZIP member: {name}")
            names[name] = item.is_dir()
        bad = z.testzip()
        need(bad is None, f"invalid ZIP CRC: {bad}")
        return {name for name, directory in names.items() if not directory}


def material(root, entries):
    archives = {}
    counts = {"workspace_files": 0, "pinned_workspace_files": 0, "archives": 0, "pinned_members": 0}
    for ident, row in entries.items():
        loc = row["location"]
        kind = loc["type"]
        if kind == "WORKSPACE_FILE":
            p = within(root, loc["path"])
            need(p.is_file(), f"{ident}: missing workspace file {loc['path']}")
            counts["workspace_files"] += 1
            if "sha256" in loc:
                with p.open("rb") as f:
                    need(hash_stream(f) == loc["sha256"], f"{ident}: workspace SHA-256 mismatch")
                counts["pinned_workspace_files"] += 1
        elif kind == "EXPECTED_ONLY":
            need(not within(root, loc["path"]).exists(), f"{ident}: expected-only path now present; review and update")
        elif kind in {"WORKSPACE_ZIP", "GIT_ZIP"}:
            if kind == "GIT_ZIP":
                command = ["git", "-C", str(within(root, loc["repo"])), "show", f"{loc['commit']}:{loc['path']}"]
                proc = subprocess.run(command, capture_output=True, check=False, timeout=15)
                need(proc.returncode == 0, f"{ident}: Git commit/blob unavailable")
                need(hashlib.sha256(proc.stdout).hexdigest() == loc["sha256"], f"{ident}: Git ZIP SHA-256 mismatch")
                raw = io.BytesIO(proc.stdout)
            else:
                raw = within(root, loc["path"])
                with raw.open("rb") as f:
                    need(hash_stream(f) == loc["sha256"], f"{ident}: ZIP SHA-256 mismatch")
                with within(root, loc["pin_source"]).open(encoding="utf-8") as source:
                    need(loc["sha256"] in source.read(), f"{ident}: external delivery file does not record ZIP digest")
            names = zip_members(raw)
            need(len(names) == loc["file_members"], f"{ident}: ZIP member count mismatch")
            archives[ident] = raw, names
            counts["archives"] += 1
    members_by_archive: dict[str, list[tuple[str, dict]]] = {}
    for ident, row in entries.items():
        loc = row["location"]
        if loc["type"] == "ZIP_MEMBER":
            members_by_archive.setdefault(loc["archive_id"], []).append((ident, loc))
    for archive, members in members_by_archive.items():
        raw, names = archives[archive]
        with zipfile.ZipFile(raw) as z:
            for ident, loc in members:
                member = loc["member"]
                need(member in names, f"{ident}: absent ZIP member {member}")
                with z.open(member) as f:
                    need(hash_stream(f) == loc["sha256"], f"{ident}: member SHA-256 mismatch")
                counts["pinned_members"] += 1
    return counts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=ROOT, help="project/snapshot root; defaults to this script's project")
    p.add_argument("--registry", default="docs/FILE_REGISTRY.json", help="registry path relative to --root")
    p.add_argument("--structure-only", action="store_true", help="metadata/references only; no byte or presence verification")
    args = p.parse_args()
    try:
        root = args.root.resolve()
        with within(root, args.registry).open(encoding="utf-8") as f:
            data = json.load(f, object_pairs_hook=pairs_no_duplicate)
        entries = structure(data)
        counts = {"mode": "STRUCTURE_ONLY" if args.structure_only else "WORKSPACE_BYTES",
                  "scopes": len(data["coverage"]), "entries": len(entries),
                  "templates": sum(r["status"] == "GENERATED_TEMPLATE" for r in entries.values()),
                  "not_observed": sum(r["status"] == "NOT_OBSERVED" for r in entries.values())}
        if not args.structure_only:
            counts.update(material(root, entries))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError, zipfile.BadZipFile,
            subprocess.TimeoutExpired) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(counts, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
