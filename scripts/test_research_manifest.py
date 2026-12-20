import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("research_manifest", ROOT / "scripts/review_research_manifest.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class ResearchManifestTests(unittest.TestCase):
    def make_root(self):
        root = Path(tempfile.mkdtemp())
        (root / "research").mkdir()
        (root / "scripts").mkdir()
        return root

    def write_csv(self, root, name="sample.csv", body="id,label\n1,ok\n"):
        path = root / "research" / name
        path.write_text(body, encoding="utf-8")
        return path

    def write_manifest(self, root, path, body):
        header, digest = MODULE.inspect_csv(path)
        (root / "scripts" / "reviewed_research.json").write_text(
            json.dumps({path.relative_to(root).as_posix(): {"header": header, "sha256": digest}})
        )

    def test_missing_and_stale_entries_fail(self):
        root = self.make_root()
        path = self.write_csv(root)
        (root / "scripts" / "reviewed_research.json").write_text("{}")
        self.assertTrue(any("missing reviewed" in x for x in MODULE.check(root)))
        self.write_manifest(root, path, path.read_text())
        path.write_text("id,label\n1,changed\n")
        self.assertTrue(any("SHA-256 differs" in x for x in MODULE.check(root)))

    def test_record_requires_explicit_reviewer_and_updates_checked_hash(self):
        root = self.make_root()
        path = self.write_csv(root)
        (root / "scripts" / "reviewed_research.json").write_text("{}")
        MODULE.record(root, "research/sample.csv", "reviewer-code", "2026-12-20", False)
        data = json.loads((root / "scripts" / "reviewed_research.json").read_text())
        self.assertEqual(data["research/sample.csv"]["reviewed_by"], "reviewer-code")
        self.assertEqual(MODULE.check(root), [])

    def test_unsafe_cells_and_orphan_entries_fail(self):
        root = self.make_root()
        path = self.write_csv(root, body="id,label\n1,=FORMULA()\n")
        (root / "scripts" / "reviewed_research.json").write_text(
            json.dumps({"research/missing.csv": {"header": ["id"], "sha256": "0"*64}})
        )
        issues = MODULE.check(root)
        self.assertTrue(any("unsafe" in x for x in issues))
        self.assertTrue(any("no repository CSV" in x for x in issues))

if __name__ == "__main__":
    unittest.main()
