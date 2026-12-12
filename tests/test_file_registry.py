"""Offline registry checks using synthetic metadata, files and a ZIP."""

import copy
import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from typing import Any

from docs.architecture import validate_registry as validator

HISTORY = "owner_release_v2.model"
LIVE = "docs.model"
ARCHIVE = "exp12r2.archive"
TEMPLATE = "owner_release_v2.template"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def row(ident: str, path: str, **fields: Any) -> dict[str, Any]:
    return dict.fromkeys(validator.TEXT, "fixture") | {
        "id": ident, "scope": ident.split(".")[0], "stage": "VERIFY", "runtime": "NONE",
        "status": "CENTRAL_DOC", "kind": "DOC", "dependencies": [],
        "location": {"type": "WORKSPACE_FILE", "path": path}, **fields,
    }


class RegistryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        coverage = {scope: {"description": scope, "required": roles.split()}
                    for scope, roles in validator.REQUIRED.items()}
        # One synthetic row per mandatory scope exercises coverage without any real materials.
        self.rows = {f"{scope}.coverage": row(f"{scope}.coverage", f"{scope}.md", covers=info["required"])
                     for scope, info in coverage.items()}
        self.files = {r["location"]["path"]: b"coverage\n" for r in self.rows.values()}
        coverage["owner_release_v2"] = {"description": "Owner release", "required": ["model"]}
        for ident, path, status, blob in (
            (HISTORY, "history/2026/model.md", "HISTORICAL_RECORDED", b"frozen model\n"),
            (LIVE, "docs/model.md", "CENTRAL_DOC", b"revised model\n"),
        ):
            record = row(ident, path, status=status)
            record["location"]["sha256"] = digest(blob)
            self.rows[ident] = record
            self.files[path] = blob
        self.rows[HISTORY]["covers"] = ["model"]
        self.rows[LIVE]["dependencies"] = [HISTORY]
        self.rows[TEMPLATE] = row(TEMPLATE, "", status="GENERATED_TEMPLATE", location={
            "type": "PATH_TEMPLATE", "path": "history/{cut}/model.md", "bindings": {"cut": "Release year"},
            "example_id": HISTORY,
        })
        raw = io.BytesIO()
        with zipfile.ZipFile(raw, "w") as archive:
            for window in "DFHKLO":
                for lane, filename in (("C1", "FROZEN.json"), ("C2", "REQUEST.json")):
                    ident = f"exp12r2.{lane.lower()}_{window.lower()}"
                    member = f"evidence/model/EXP12-R2/{lane}/{window}/{filename}"
                    blob = b"synthetic handoff"
                    archive.writestr(member, blob)
                    self.rows[ident] = row(ident, "", status="FROZEN_ARCHIVE", dependencies=[ARCHIVE], location={
                        "type": "ZIP_MEMBER", "archive_id": ARCHIVE, "member": member, "sha256": digest(blob),
                    })
        pin = digest(raw.getvalue())
        self.rows[ARCHIVE] = row(ARCHIVE, "", status="FROZEN_ARCHIVE", kind="ARCHIVE", location={
            "type": "WORKSPACE_ZIP", "path": "archive.zip", "sha256": pin, "file_members": 12,
            "pin_source": "delivery.txt",
        })
        self.files.update({"archive.zip": raw.getvalue(), "delivery.txt": pin.encode()})
        self.data = {"schema_version": 1, "coverage": coverage, "entries": list(self.rows.values()),
                     "status_enum": list(validator.STATUS_LOCATION), "location_type_enum": list(validator.LOC_FIELDS),
                     "stage_enum": ["VERIFY"], "kind_enum": ["DOC", "ARCHIVE"], "runtime_enum": ["NONE"]}

    def materialize(self):
        for name, blob in self.files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(blob)
        return validator.structure(self.data)

    def test_structure_cli_accepts_underscore_scope_without_materials(self):
        (self.root / "registry.json").write_text(json.dumps(self.data), encoding="utf-8")
        cmd = [sys.executable, "-B", str(Path(validator.__file__).resolve()),
               "--root", str(self.root), "--registry", "registry.json"]
        result = subprocess.run([*cmd, "--structure-only"], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["mode"], "STRUCTURE_ONLY")
        self.assertEqual(report["entries"], len(self.rows))
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing workspace file", result.stderr)

    def test_malformed_ids(self):
        for ident in ("Owner_release_v2.model", "owner-release-v2.model", "owner__release.model",
                      "owner_release_.model", "owner_release_v2.model.child", "owner_release_v2._model",
                      "owner_release_v2.2model", "owner_release_v2.model\n"):
            with self.subTest(ident=ident):
                data = copy.deepcopy(self.data)
                scope = ident.split(".")[0]
                coverage = data["coverage"]
                coverage[scope] = coverage.pop("owner_release_v2")
                next(r for r in data["entries"] if r["id"] == HISTORY).update(id=ident, scope=scope)
                with self.assertRaisesRegex(ValueError, "invalid/duplicate id or scope"):
                    validator.structure(data)

    def test_structural_invariants(self):
        for ident, fields, error in (
            (HISTORY, {"scope": "docs"}, "invalid/duplicate id or scope"),
            (LIVE, {"id": "docs.coverage"}, "invalid/duplicate id or scope"),
            (LIVE, {"dependencies": ["docs.missing"]}, "unregistered dependency"),
            (HISTORY, {"covers": []}, "uncovered roles model"),
            ("exp12r2.c1_d", {"dependencies": []}, "member/archive dependency mismatch"),
        ):
            with self.subTest(ident=ident, fields=fields):
                data = copy.deepcopy(self.data)
                next(r for r in data["entries"] if r["id"] == ident).update(fields)
                with self.assertRaisesRegex(ValueError, error):
                    validator.structure(data)

    def test_registered_paths_and_templates(self):
        for ident, path, error in (
            (LIVE, "../model.md", "noncanonical relative path"),
            (LIVE, "/model.md", "noncanonical relative path"),
            (TEMPLATE, "history/{wrong}/model.md", "invalid template/bindings"),
            (TEMPLATE, "other/{cut}/model.md", "invalid recorded example"),
        ):
            with self.subTest(path=path):
                data = copy.deepcopy(self.data)
                next(r for r in data["entries"] if r["id"] == ident)["location"]["path"] = path
                with self.assertRaisesRegex(ValueError, error):
                    validator.structure(data)

    def test_duplicate_concrete_location_even_with_different_pin(self):
        for ident in (HISTORY, LIVE):
            with self.subTest(ident=ident):
                original = self.rows[ident]
                alias = original | {"id": f"{ident}_alias", "version": "different version",
                                    "location": original["location"] | {"sha256": digest(b"different bytes")}}
                data = self.data | {"entries": [*self.data["entries"], alias]}
                with self.assertRaisesRegex(ValueError, "duplicate location"):
                    validator.structure(data)

    def test_full_check_reads_both_revisions_and_archive(self):
        entries = self.materialize()
        self.assertEqual((self.root / entries[HISTORY]["location"]["path"]).read_bytes(), b"frozen model\n")
        self.assertEqual((self.root / entries[LIVE]["location"]["path"]).read_bytes(), b"revised model\n")
        counts = validator.material(self.root, entries)
        self.assertEqual((counts["pinned_workspace_files"], counts["archives"], counts["pinned_members"]), (2, 1, 12))

    def test_full_rejects_changed_or_missing_material(self):
        for ident, replacement, error in (
            (HISTORY, b"tampered", "workspace SHA-256 mismatch"),
            (LIVE, b"tampered", "workspace SHA-256 mismatch"),
            (LIVE, None, "missing workspace file"),
            (ARCHIVE, b"tampered", "ZIP SHA-256 mismatch"),
        ):
            with self.subTest(ident=ident, replacement=replacement):
                entries = self.materialize()
                path = self.root / entries[ident]["location"]["path"]
                if replacement is None:
                    path.unlink()
                else:
                    path.write_bytes(replacement)
                with self.assertRaisesRegex(ValueError, error):
                    validator.material(self.root, entries)

    def test_full_rejects_workspace_symlink(self):
        entries = self.materialize()
        path = self.root / entries[HISTORY]["location"]["path"]
        target = path.rename(self.root / "actual.md")
        path.symlink_to(target)
        with self.assertRaisesRegex(ValueError, "symlink in registered path"):
            validator.material(self.root, entries)

    def test_full_rejects_pinned_zip_member_mismatch(self):
        entries = self.materialize()
        entries["exp12r2.c1_d"]["location"]["sha256"] = digest(b"incorrect member pin")
        with self.assertRaisesRegex(ValueError, "member SHA-256 mismatch"):
            validator.material(self.root, entries)

    def test_zip_rejects_symlink_member(self):
        raw = io.BytesIO()
        with zipfile.ZipFile(raw, "w") as archive:
            member = zipfile.ZipInfo("symlink")
            member.create_system = 3
            member.external_attr = 0o120777 << 16
            archive.writestr(member, "target")
        with self.assertRaisesRegex(ValueError, "symlink ZIP member"):
            validator.zip_members(raw)
