import copy
import hashlib
import json
import tempfile
import subprocess
import sys
import yaml
import unittest
from pathlib import Path
from factory.scaffold import validate, generate, ROOT
from adoption.check_lock import check
from tools.seal_release_evidence import seal
from tools.compile_release_report import compile_report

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
            p=Path(temp);manifest=p/"manifest.json"
            spec={"version":1,"project":"fixture","checks":[{"id":i,"type":k,"required":True,"file":f} for i,k,f in [("seo","seo","seo.json"),("geo","geo","geo.json"),("browser","playwright","playwright-report.json")]]}
            manifest.write_text(json.dumps(spec))
            reports={"seo.json":{"summary":{"error":0,"warning":0}},"geo.json":{"version":1,"kind":"geo-offline","status":"PASS","checks":[{"id":"fixture","status":"PASS","detail":"fixture"}]},"playwright-report.json":{"stats":{"expected":1,"unexpected":0,"flaky":0,"skipped":0}}}
            for n,d in reports.items():(p/n).write_text(json.dumps(d))
            summary=p/"release-summary.json"
            summary.write_text(json.dumps(compile_report(spec,p)))
            r=seal(p,"c"*40,"123",manifest)
            self.assertEqual(r["reports"]["seo.json"],hashlib.sha256((p/"seo.json").read_bytes()).hexdigest())
            self.assertEqual(r["manifest_sha256"],hashlib.sha256(manifest.read_bytes()).hexdigest())
            (p/"geo.json").write_text("{}")
            with self.assertRaises(ValueError):seal(p,"c"*40,"123",manifest)
            (p/"geo.json").unlink()
            with self.assertRaises(ValueError):seal(p,"c"*40,"123",manifest)
            (p/"geo.json").write_text(json.dumps(reports["geo.json"]))
            summary.write_text(json.dumps({"status":"PASS","checks":[]}))
            with self.assertRaises(ValueError):seal(p,"c"*40,"123",manifest)

    def test_generated_workflow_integration(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)/"project"
            d=intake();d.update(product_kind="calculator",exports=True)
            generate(d,p,"b"*40)
            workflows={f.name:yaml.safe_load(f.read_text()) for f in (p/".github/workflows").glob("*.yml")}
            self.assertEqual(len(workflows),5)
            job=workflows["website-browser-quality.yml"]["jobs"]["quality"]
            self.assertEqual(job["env"]["UI_EVIDENCE_STRICT"],"1")
            self.assertEqual(job["env"]["TASK_CONTRACT"],"tests/task-contract.json")
            self.assertEqual(job["env"]["FUNCTIONAL_QUALITY_PLAN"],"tests/functional-quality.json")
            self.assertEqual(job["env"]["PRODUCT_KIND"],"calculator")
            self.assertEqual(job["env"]["EXPORT_MANIFEST"],"tests/export-manifest.json")
            steps=job["steps"]
            domain=next(i for i,s in enumerate(steps) if s.get("name")=="Run domain-specific browser tasks")
            seal_idx=next(i for i,s in enumerate(steps) if s.get("name")=="Bind current CI evidence to actual checkout")
            self.assertLess(domain,seal_idx)
            names=[s.get("name","") for s in steps]
            self.assertLess(names.index("Build the actual production artifact"),names.index("Validate executable project configuration"))
            self.assertLess(names.index("Run core application regression tests"),names.index("Validate executable project configuration"))
            self.assertLess(domain,names.index("Review selected design and critical route coverage (after actual browser tests)"))
            self.assertIn("!cancelled()",steps[domain]["if"])
            self.assertIn("steps.preview_ready.outcome",steps[domain]["if"])
            self.assertIn('--manifest "$RELEASE_EVIDENCE_MANIFEST"',steps[seal_idx]["run"])
            manifest=json.loads((p/"tests/release-evidence-manifest.json").read_text())
            required={x["id"]:x["file"] for x in manifest["checks"] if x["required"]}
            self.assertEqual(required["domain-tasks"],"task-report.json")
            self.assertEqual(required["functional-quality"],"functional-quality.json")
            self.assertIn("geo",required)
            self.assertIn("ui-contract",required)
            self.assertIn("calculation",required)
            self.assertIn("exports",required)
            self.assertEqual(workflows["website-auto-live.yml"]["jobs"]["live"]["if"],"vars.FACTORY_LIVE_ENABLED == 'true'")
            self.assertIn("FACTORY_LIVE_FUNCTIONAL_ENABLED",workflows["website-live-functional.yml"]["jobs"]["functional"]["if"])
            self.assertFalse(json.loads((p/"config/monetization.example.json").read_text())["enabled"])
            self.assertFalse((p/"public").exists())
            self.assertEqual(check(p)["status"],"PASS")
            # Execute copied validators from the generated project's cwd, not imports from the standard.
            for name in ["seal_release_evidence.py","monetization_provider.py","validate_task_contract.py","check_standard_lock.py"]:
                result=subprocess.run([sys.executable,"tools/"+name,"--help"],cwd=p,capture_output=True,text=True)
                self.assertEqual(result.returncode,0,result.stderr)
            # Incomplete generated task contract must not be accepted as release evidence.
            result=subprocess.run([sys.executable,"tools/validate_task_contract.py","--contract","tests/task-contract.json","--registry","tests/task-pack-registry.json"],cwd=p,capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
    def test_canonical_alias_rejected(self):
        d=intake()
        d["routes"].extend([dict(d["routes"][0],path="/convert",intent="convert",keyword="convert"),dict(d["routes"][0],path="/convert/",intent="conversion alternate",keyword="conversion alternate")])
        with self.assertRaises(ValueError):validate(d)
