import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from tools.validate_functional_quality import professional_review
ROOT=Path(__file__).resolve().parents[1]
class ProfessionalTests(unittest.TestCase):
    def test_all_ten_domain_packs_have_executable_scope(self):
        registry=json.loads((ROOT/"quality-packs/registry.json").read_text())
        self.assertEqual(len(registry["packs"]),10)
        ids=[]
        for name,pack in registry["packs"].items():
            checks=pack["professional_checks"]
            self.assertEqual({x["scenario"] for x in checks},set(pack["required_scenarios"]))
            self.assertTrue(all(x["criterion"] for x in checks))
            ids.extend(x["id"] for x in checks)
        self.assertEqual(len(ids),40)
        self.assertEqual(len(set(ids)),40)
    def test_calculator_mandatory_scope(self):
        registry=json.loads((ROOT/"quality-packs/registry.json").read_text())
        tasks=json.loads((ROOT/"tests/fixtures/domain-task-contract.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"basis.txt").write_text("Synthetic independent fixture: 1 cm equals 10 mm.")
            h=hashlib.sha256((root/"basis.txt").read_bytes()).hexdigest()
            plan={"review":{"reviewer":"fixture reviewer"},"professional_checks":[{"id":x["id"],"disposition":"REQUIRED","criterion":x["criterion"],"independent_basis":"synthetic metric reference","reviewer":"fixture reviewer","basis_artifact":"basis.txt","basis_sha256":h,"task_ids":[t["id"] for t in tasks["tasks"] if t["scenario"]==x["scenario"]]} for x in registry["packs"]["calculator"]["professional_checks"]]}
            self.assertEqual(len(professional_review(plan,tasks,registry,root)),4)
            bad=copy.deepcopy(plan);bad["professional_checks"].pop()
            with self.assertRaises(ValueError):professional_review(bad,tasks,registry,root)
            bad=copy.deepcopy(plan);bad["professional_checks"][0]["task_ids"]=["length-invalid"]
            with self.assertRaises(ValueError):professional_review(bad,tasks,registry,root)
            bad=copy.deepcopy(plan);bad["professional_checks"][0].update(disposition="NOT_APPLICABLE",task_ids=[],reason="avoid a difficult test")
            with self.assertRaises(ValueError):professional_review(bad,tasks,registry,root)
            bad=copy.deepcopy(plan);bad["professional_checks"][0]["basis_sha256"]="0"*64
            with self.assertRaises(ValueError):professional_review(bad,tasks,registry,root)
