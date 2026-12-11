import copy
import tempfile
import unittest
from pathlib import Path
from tools.validate_design_lock import validate, digest

class DesignLockTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data = dict(schema_version=1, status="APPROVED", direction="Test fixture", designer="fixture designer", reviewer="fixture reviewer", approved_date="2026-12-11", artifacts=[])
        for role, name in (("design","design.md"), ("prototype","index.html"), ("desktop","desktop.png"), ("mobile","mobile.png"), ("approval","review.md")):
            p = self.root / name
            p.write_bytes(("fixture:" + role).encode())
            self.data["artifacts"].append(dict(role=role, path=name, sha256=digest(p)))
    def test_valid_fixture(self):
        self.assertEqual(validate(self.data,self.root), [])
    def test_changed_prototype(self):
        (self.root/"index.html").write_text("changed")
        self.assertTrue(validate(self.data,self.root))
    def test_missing_review(self):
        self.data["artifacts"].pop()
        self.assertTrue(validate(self.data,self.root))
    def test_unapproved(self):
        self.data["status"]="NOT APPROVED"
        self.assertTrue(validate(self.data,self.root))
    def test_self_review(self):
        self.data["reviewer"]=" FIXTURE DESIGNER "
        self.assertTrue(validate(self.data,self.root))
    def test_path_escape(self):
        self.data["artifacts"][0]["path"]="../outside.md"
        self.assertTrue(validate(self.data,self.root))
    def test_same_screenshot(self):
        p=self.root/"mobile.png"
        p.write_bytes((self.root/"desktop.png").read_bytes())
        self.data["artifacts"][3]["sha256"]=digest(p)
        self.assertTrue(validate(self.data,self.root))
    def test_invalid_date(self):
        self.data["approved_date"]="2026-02-30"
        self.assertTrue(validate(self.data,self.root))
