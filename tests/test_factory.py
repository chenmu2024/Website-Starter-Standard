import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from factory.scaffold import validate, generate, ROOT
from adoption.check_lock import check
from tools.seal_release_evidence import seal

def intake():
    d=json.loads((ROOT/"contracts/build-intake.example.json").read_text())
    d.update(site_id="fixture-tool",production_origin="https://fixture-tool.org",task="calculate length")
    d["approval"]={"by":"test fixture","date":"2020-01-01"}
    d["research"]["commit"]="a"*40
    d["routes"][0].update(intent="calculate length",keyword="length calculator")
    return d

class FactoryTests(unittest.TestCase):
    def test_invalid_intakes(self):
        for key,value in [("decision","HOLD"),("recurring_usd",1),("production_origin","https://bad.invalid"),("family","unknown")]:
            d=intake();d[key]=value
            with self.subTest(key=key), self.assertRaises(ValueError): validate(d)
    def test_duplicate_and_unsafe_route(self):
        for route in ["/","//bad","/../x","/x"]:
            d=intake();d["routes"].append(dict(d["routes"][0],path=route))
            with self.subTest(route=route),self.assertRaises(ValueError): validate(d)
    def test_scaffold_lock_and_drift(self):
        with tempfile.TemporaryDirectory() as temp:
            target=Path(temp)/"project"
            generate(intake(),target,"b"*40)
            self.assertEqual(check(target)["status"],"PASS")
            self.assertEqual(json.loads((target/"factory-status.json").read_text())["release"],"NOT_RUN")
            self.assertIn("major-ui",(target/".github/workflows/website-browser-quality.yml").read_text())
            self.assertIn("https://fixture-tool.org",(target/".github/workflows/website-browser-quality.yml").read_text())
            with self.assertRaises(ValueError): generate(intake(),target,"b"*40)
            (target/"tools/seo_audit.py").write_text("changed")
            report=check(target,ROOT)
            self.assertEqual(report["status"],"DRIFT")
            self.assertEqual(next(x for x in report["files"] if x["path"]=="tools/seo_audit.py")["status"],"LOCAL_CHANGE")
    def test_calculator_and_export_required(self):
        with tempfile.TemporaryDirectory() as temp:
            d=intake();d.update(product_kind="calculator",exports=True)
            p=Path(temp)/"project";generate(d,p,"b"*40)
            checks={x["id"]:x["required"] for x in json.loads((p/"tests/release-evidence-manifest.json").read_text())["checks"]}
            self.assertTrue(checks["calculation"] and checks["exports"] and checks["visual"] and checks["ui-contract"])
            self.assertTrue((p/"tests/golden-cases.json").is_file())
    def test_evidence_hash_and_missing_report(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);names=["seo.json","geo.json","playwright-report.json"]
            for n in names: (p/n).write_text("{}")
            (p/"release-summary.json").write_text(json.dumps({"status":"PASS","checks":[{"required":True,"status":"PASS","file":n} for n in names]}))
            r=seal(p,"c"*40,"123")
            self.assertEqual(r["reports"]["seo.json"],hashlib.sha256(b"{}").hexdigest())
            (p/"geo.json").unlink()
            with self.assertRaises(ValueError): seal(p,"c"*40,"123")
