import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from tools.score_functional_quality import score
ROOT=Path(__file__).resolve().parents[1]
class ScoreTests(unittest.TestCase):
    def test_reviewed_scores_and_veto(self):
        tasks=json.loads((ROOT/"tests/fixtures/domain-task-contract.json").read_text())
        reg=json.loads((ROOT/"quality-packs/registry.json").read_text())
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for f in ("PRD.md","approval.md","observation.txt","review.md"):(root/f).write_text("SYNTHETIC TEST ONLY")
            h=hashlib.sha256((root/"PRD.md").read_bytes()).hexdigest()
            plan={"schema_version":1,"project":"fixture","pack":"calculator","critical_routes":["/"],"requirements_source":{"path":"PRD.md","sha256":h},"review":{"decision":"APPROVED","author":"fixture-author","reviewer":"fixture-reviewer","date":"2020-01-01","approval_path":"approval.md","approval_sha256":h},"features":[{"id":"F-01","name":"Convert length","priority":"required","source_section":"fixture 1","independent_basis":"metric units","task_ids":[t["id"] for t in tasks["tasks"]],"required_scenarios":["normal","boundary","invalid","units"]}]}
            specs=[{"title":t["id"]+" "+str(w),"tests":[{"projectName":e,"status":"expected","expectedStatus":"passed","results":[{"status":"passed"}]} for e in ("chromium","firefox","webkit")]} for t in tasks["tasks"] for w in (390,1440)]
            report={"errors":[],"stats":{"expected":24,"unexpected":0,"flaky":0,"skipped":0},"suites":[{"specs":specs}]}
            item={"outcome":"PASS","criterion":"2 cm yields 20 mm","observed":"synthetic fixture observation","artifact":"observation.txt","sha256":h,"date":"2020-01-01"}
            own="https://ours.example.org";competitors=["https://a.example.org","https://b.example.net","https://c.example.com"]
            review={"schema_version":1,"project":"fixture","requirements_sha256":h,"product_commit":"a"*40,"reviewer":"fixture-reviewer","review_status":"REVIEWED","review_artifact":"review.md","review_sha256":h,"date":"2020-01-01","own_url":own,"competitors":competitors,"observations":[dict(item,feature="F-01",dimension=k) for k in ("completeness","correctness","stability","usability")],"comparisons":[{"feature":"F-01","input_id":"metric-2cm","criterion":item["criterion"],"protocol":"same input and expected result","sites":[dict(item,url=url,input_id="metric-2cm") for url in [own]+competitors]}],"defects_reviewed":True,"defects":[]}
            r=score(plan,tasks,reg,root,report,review)
            self.assertEqual(r["score"],100);self.assertEqual(r["status"],"PASS");self.assertEqual(r["production_status"],"NOT_EVALUATED")
            bad=copy.deepcopy(review);bad["defects"]=[{"id":"BUG-01","severity":"P1","state":"OPEN","description":"synthetic blocker"}]
            r=score(plan,tasks,reg,root,report,bad)
            self.assertEqual(r["score"],100);self.assertEqual(r["status"],"BLOCKED")
            bad=copy.deepcopy(review);bad["comparisons"][0]["sites"][0]["outcome"]="FAIL"
            r=score(plan,tasks,reg,root,report,bad)
            self.assertEqual(r["status"],"BLOCKED");self.assertEqual(len(r["competitive_gaps"]),3)
            bad=copy.deepcopy(review);bad["comparisons"][0]["sites"][1]["outcome"]="NOT_RUN"
            self.assertIsNone(score(plan,tasks,reg,root,report,bad)["score"])
            bad=copy.deepcopy(review);bad["observations"].pop()
            with self.assertRaises(ValueError):score(plan,tasks,reg,root,report,bad)
            bad=copy.deepcopy(review);bad["comparisons"][0]["sites"][1]["input_id"]="different-input"
            with self.assertRaises(ValueError):score(plan,tasks,reg,root,report,bad)
            bad=copy.deepcopy(review);bad["observations"][0]["sha256"]="0"*64
            with self.assertRaises(ValueError):score(plan,tasks,reg,root,report,bad)
