import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from tools.validate_functional_quality import evaluate,matrix
ROOT=Path(__file__).resolve().parents[1]
class FunctionalTests(unittest.TestCase):
    def test_contract_and_matrix(self):
        tasks=json.loads((ROOT/"tests/fixtures/domain-task-contract.json").read_text())
        reg=json.loads((ROOT/"quality-packs/registry.json").read_text())
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for name in ("PRD.md","approval.md"):(root/name).write_text("synthetic fixture only")
            h=hashlib.sha256((root/"PRD.md").read_bytes()).hexdigest()
            plan={"schema_version":1,"project":"fixture","pack":"calculator","critical_routes":["/"],"requirements_source":{"path":"PRD.md","sha256":h},"review":{"decision":"APPROVED","author":"fixture-author","reviewer":"fixture-reviewer","date":"2020-01-01","approval_path":"approval.md","approval_sha256":h},"features":[{"id":"F-01","name":"Convert length","priority":"required","source_section":"fixture 1","independent_basis":"SI metric conversion","task_ids":[t["id"] for t in tasks["tasks"]],"required_scenarios":["normal","boundary","invalid","units"]}]}
            self.assertEqual(evaluate(plan,tasks,reg,root)["status"],"CONTRACT_READY")
            specs=[{"title":t["id"]+" "+str(w),"tests":[{"projectName":e,"status":"expected","expectedStatus":"passed","results":[{"status":"passed"}]} for e in ("chromium","firefox","webkit")]} for t in tasks["tasks"] for w in (390,1440)]
            report={"errors":[],"stats":{"expected":24,"unexpected":0,"flaky":0,"skipped":0},"suites":[{"specs":specs}]}
            self.assertEqual(evaluate(plan,tasks,reg,root,report)["executed_tasks"],24)
            fake=copy.deepcopy(report);fake["suites"][0]["specs"].pop()
            with self.assertRaises(ValueError):matrix(fake,tasks)
            fake=copy.deepcopy(report);fake["suites"][0]["specs"][0]["tests"][0]["results"].insert(0,{"status":"failed"})
            with self.assertRaises(ValueError):matrix(fake,tasks)
            bad=copy.deepcopy(plan);bad["features"][0]["task_ids"].pop()
            with self.assertRaises(ValueError):evaluate(bad,tasks,reg,root)
            bad=copy.deepcopy(plan);bad["review"]["reviewer"]="fixture-author"
            with self.assertRaises(ValueError):evaluate(bad,tasks,reg,root)
            (root/"PRD.md").write_text("changed")
            with self.assertRaises(ValueError):evaluate(plan,tasks,reg,root)
