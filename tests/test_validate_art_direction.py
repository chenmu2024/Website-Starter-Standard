import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from validate_art_direction import validate, contrast

class ArtDirectionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.data={"schema_version":1,"status":"APPROVED","project":"Fixture A","task":"Calculate a ratio","audience":"Fixture users","identity_thesis":"A result-first measurement surface",
          "signature_graphic":{"description":"Geometry","purpose":"Show quantity","source_path":"mark.svg","author":"Fixture author","rights":"Original fixture"},
          "typography":{"display":"System serif","body":"System sans","data":"Mono","labels":"Sans","long_content_fixture":"Large negative number"},
          "semantic_colors":{"page":"#fff","surface":"#ffffff","text":"#222","muted":"#555","action":"#164d3e","on_action":"#fff","border":"#777","focus":"#a03000","error":"#a02020"},
          "composition":{"first_action":"Input","primary_result":"Result","secondary_controls":"Units","mobile_order":["Input","Result"]},
          "motion":{"trigger":"none","purpose":"none","duration_ms":0,"reduced_motion":"none","cancellation":"none"},
          "portfolio_comparisons":[{"project":"Fixture B","difference":"Canvas first"},{"project":"Fixture C","difference":"Board first"}],
          "source_evidence":[{"url":"https://example.org/design","observed":"Fixture hierarchy","limitation":"Synthetic test"}],
          "review":{"status":"APPROVED","reviewer":"Fixture reviewer","date":"2026-01-01","evidence":["approval.md"]}}
        artifacts=[]
        for role,name,content in [("design","DESIGN.md","design"),("prototype","prototype.html","<p>fixture</p>"),("desktop","desktop.png","synthetic desktop"),("mobile","mobile.png","synthetic mobile"),("approval","approval.md","synthetic approval"),("art-direction","art.json",json.dumps(self.data)),("graphic","mark.svg","<svg/>")]:
            p=self.root/name;p.write_text(content,encoding="utf8");artifacts.append({"role":role,"path":name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
        self.lock={"schema_version":1,"status":"APPROVED","direction":"A","designer":"Fixture designer","reviewer":"Fixture reviewer","approved_date":"2026-01-01","artifacts":artifacts}
    def test_valid_fixture(self):
        self.assertEqual(validate(self.data,self.lock,self.root),[])
    def test_short_hex(self):
        self.assertAlmostEqual(contrast("#fff","#000"),21)
    def test_low_contrast(self):
        d=copy.deepcopy(self.data);d["semantic_colors"]["muted"]="#eee"
        self.assertTrue(any("contrast below" in e for e in validate(d,self.lock,self.root)))
    def test_duplicate_comparisons(self):
        d=copy.deepcopy(self.data);d["portfolio_comparisons"][1]["project"]="fixture b"
        self.assertTrue(any("distinct" in e for e in validate(d,self.lock,self.root)))
    def test_unlocked_graphic(self):
        l=copy.deepcopy(self.lock);l["artifacts"]=[x for x in l["artifacts"] if x["role"]!="graphic"]
        self.assertIn("signature graphic must exist inside project and be included in lock",validate(self.data,l,self.root))
    def test_review_mismatch(self):
        d=copy.deepcopy(self.data);d["review"]["reviewer"]="Other reviewer"
        self.assertTrue(any("match design-lock" in e for e in validate(d,self.lock,self.root)))
    def test_unsafe_evidence(self):
        d=copy.deepcopy(self.data);d["review"]["evidence"]=["../outside"]
        self.assertTrue(any("review evidence" in e for e in validate(d,self.lock,self.root)))
    def test_invalid_duration(self):
        d=copy.deepcopy(self.data);d["motion"]["duration_ms"]=-1
        self.assertTrue(any("duration_ms" in e for e in validate(d,self.lock,self.root)))
    def test_changed_file_hash(self):
        (self.root/"art.json").write_text("changed")
        self.assertTrue(any("hash mismatch" in e for e in validate(self.data,self.lock,self.root)))

if __name__=="__main__":
    unittest.main()
