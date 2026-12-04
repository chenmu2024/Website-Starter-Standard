import json
import tempfile
import unittest
from pathlib import Path
from tools.validate_ui_evidence import validate, REQUIRED
from tools.compile_release_report import classify

class UIEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in ("image.png", "review.txt"):
            (self.root / name).write_text("synthetic fixture; not real evidence")
        self.data = {
            "schema_version": 2, "scope": "major-ui", "commit": "a"*40,
            "research": [{"url": f"https://example{i}.invalid", "domain": str(i%3),
                          "analogous": i < 2, "checked_date":"2026-12-04", "learning":"fixture",
                          "desktop":"image.png","mobile":"image.png"} for i in range(5)],
            "prototypes": [{"id":str(i), "difference":"fixture","desktop":"image.png",
                            "mobile":"image.png","interaction":"review.txt"} for i in range(3)],
            "selected_prototype":"0", "designer":"A", "reviewer":"B", "review_mode":"INDEPENDENT",
            "review_artifact":"review.txt","design_artifact":"review.txt","critical_routes":["/"],
            "captures":[{"route":"/","viewport":v,"state":"result","artifact":"image.png"} for v in ("desktop","mobile")],
            "checks":{k:{"status":"PASS","artifact":"review.txt"} for k in REQUIRED}
        }
    def tearDown(self):
        self.tmp.cleanup()
    def test_complete_fixture(self):
        self.assertEqual(validate(self.data,self.root), [])
    def test_same_reviewer(self):
        self.data["reviewer"]="A"
        self.assertTrue(validate(self.data,self.root))
    def test_empty_template_fails(self):
        template=Path(__file__).resolve().parents[1]/"ui-engineering/templates/ui-evidence.example.json"
        self.assertTrue(validate(json.loads(template.read_text()),self.root))
    def test_missing_capture(self):
        self.data["captures"].pop()
        self.assertTrue(validate(self.data,self.root))
    def test_path_escape(self):
        self.data["review_artifact"]="../outside.txt"
        self.assertTrue(validate(self.data,self.root))
    def test_not_run(self):
        self.data["checks"]["visual_baseline"]["status"]="NOT RUN"
        self.assertTrue(validate(self.data,self.root))
    def test_compiler_contract(self):
        evidence = {'status':'PASS','errors':[], 'meaning':'Evidence completeness only; not visual quality certification'}
        self.assertEqual(classify('ui-contract', evidence)[0], 'PASS')
        evidence['errors']=['missing']
        self.assertEqual(classify('ui-contract', evidence)[0], 'FAIL')
    def test_duplicate_references(self):
        for r in self.data["research"]: r["url"]="https://same.invalid"
        self.assertTrue(validate(self.data,self.root))
