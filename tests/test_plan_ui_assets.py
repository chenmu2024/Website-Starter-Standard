import copy
import hashlib
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from plan_ui_assets import plan,load,REGISTRY

class PlanTests(unittest.TestCase):
    def setUp(self):
        self.brief={"project":"Synthetic converter","task":"Convert length","audience":"Example users","family":"Precision","scope":"new-site","intake_reference":"Synthetic fixture, not a GO decision","capabilities":["calculate","convert"]}
    def test_precise(self):
        p=plan(ROOT,self.brief)
        self.assertEqual(p["status"],"CANDIDATE_PLAN_NOT_APPROVED")
        self.assertEqual(set(p["task_acceptance"]),{"calculate","convert"})
        self.assertEqual({x["id"] for x in p["selected_modules"]},{"instrument-kit","task-motion-kit"})
        self.assertTrue(all(x["status"]=="NOT RUN" for x in p["gates"]))
    def test_print_not_forced_modules(self):
        b={**self.brief,"family":"Classroom","capabilities":["print"]}
        p=plan(ROOT,b)
        self.assertEqual(p["selected_modules"],[])
        self.assertNotIn("generate",p["task_acceptance"])
    def test_no_family_reference(self):
        p=plan(ROOT,{**self.brief,"family":"Arena","capabilities":["bracket"]})
        self.assertEqual(p["reference_leads"],[])
        self.assertIn("research required",p["reference_gap"])
    def test_unknown_capability(self):
        with self.assertRaises(ValueError):
            plan(ROOT,{**self.brief,"capabilities":["invented"]})
    def test_unknown_family(self):
        with self.assertRaises(ValueError):
            plan(ROOT,{**self.brief,"family":"unknown"})
    def test_missing_intake(self):
        with self.assertRaises(ValueError):
            plan(ROOT,{**self.brief,"intake_reference":""})
    def test_duplicate_capability(self):
        with self.assertRaises(ValueError):
            plan(ROOT,{**self.brief,"capabilities":["calculate","calculate"]})
    def test_narrow_fix(self):
        with self.assertRaises(ValueError):
            plan(ROOT,{**self.brief,"scope":"narrow-fix"})
    def test_all_families_assets(self):
        r=load(ROOT,REGISTRY)
        self.assertEqual(len(r["families"]),12)
        for f in r["families"]:
            p=plan(ROOT,{**self.brief,"family":f["family"],"capabilities":f["suggested_capabilities"]})
            for a in p["visual_starters"]+p["required_briefs"]:
                self.assertEqual(a["sha256"],hashlib.sha256((ROOT/a["path"]).read_bytes()).hexdigest())
            for m in p["selected_modules"]:
                for a in m["files"]+[m["guide"]]:
                    self.assertEqual(a["sha256"],hashlib.sha256((ROOT/a["path"]).read_bytes()).hexdigest())

if __name__=="__main__":
    unittest.main()
