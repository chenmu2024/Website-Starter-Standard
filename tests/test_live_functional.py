import json
import unittest
from pathlib import Path
from unittest.mock import patch
from tools.verify_live_functional import origin,preflight,finish,digest
ROOT=Path(__file__).resolve().parents[1]
class LiveFunctionalTests(unittest.TestCase):
    def test_scope_and_drift(self):
        tasks=json.loads((ROOT/"tests/fixtures/domain-task-contract.json").read_text())
        plan={"project":"fixture","pack":"calculator","professional_schema":1,"review":{"reviewer":"fixture reviewer"}}
        intake={"site_id":"fixture","quality_pack":"calculator","production_origin":"https://fixture.example.org","routes":[{"path":"/","critical":True}]}
        a={"schema_version":1,"decision":"APPROVED","project":"fixture","origin":"https://fixture.example.org","task_sha256":digest(tasks),"plan_sha256":digest(plan),"reviewer":"fixture reviewer","date":"2020-01-01","artifact":"fixture.txt","artifact_sha256":"a"*64,"local_only":True,"synthetic_data_only":True,"no_account_no_payment_no_submission":True,"third_party_network_blocked":True,"tasks":[{"id":t["id"],"decision":"SAFE_LOCAL_ONLY","reason":"synthetic fixture"} for t in tasks["tasks"]]}
        for o in ("http://site.org","https://site.org:443","https://site.org/a","https://site.pages.dev","https://127.0.0.1","https://user@site.org","https://site.org?q=1"):
            with self.assertRaises(ValueError):origin(o)
        sha="b"*40
        with patch("tools.verify_live_functional.contract"),patch("tools.verify_live_functional.file_hash",return_value="a"*64):
            base=preflight(intake,plan,tasks,{},a,ROOT,sha)
            for k,v in [("decision","NOT_RUN"),("local_only",False),("task_sha256","wrong"),("tasks",[])]:
                with self.assertRaises(ValueError):preflight(intake,plan,tasks,{},dict(a,**{k:v}),ROOT,sha)
        probe={"commit":sha,"url":base+"/build-info.json"}
        specs=[{"title":t["id"]+" "+str(w),"tests":[{"projectName":e,"status":"expected","expectedStatus":"passed","results":[{"status":"passed"}]} for e in ("chromium","firefox","webkit")]} for t in tasks["tasks"] for w in (390,1440)]
        r={"errors":[],"stats":{"expected":24,"unexpected":0,"skipped":0,"flaky":0},"suites":[{"specs":specs}]}
        self.assertEqual(finish(base,sha,tasks,r,probe,probe,"fixture:1")["executed_tasks"],24)
        with self.assertRaises(ValueError):finish(base,sha,tasks,r,probe,dict(probe,commit="c"*40),"fixture:1")
        r["suites"][0]["specs"].pop()
        with self.assertRaises(ValueError):finish(base,sha,tasks,r,probe,probe,"fixture:1")
