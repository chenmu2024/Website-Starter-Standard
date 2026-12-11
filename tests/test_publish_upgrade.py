import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from adoption import publish_upgrade as p
from adoption import prepare_upgrade as u

def init(root):
    root.mkdir();u.git(root,"init","-b","main");u.git(root,"config","user.name","Fixture");u.git(root,"config","user.email","fixture@example.invalid")
def commit(root,msg):
    u.git(root,"add",".");u.git(root,"commit","-m",msg);return u.git(root,"rev-parse","HEAD")
class TestPublish(unittest.TestCase):
    def test_authorization(self):
        policy={"schema_version":1,"upstream_commit":"a"*40,"targets":[{"repository":"owner/site","base":"main"}]}
        p.policy_check(policy,"owner/site","main","a"*40)
        with self.assertRaises(ValueError):p.policy_check(policy,"owner/other","main","a"*40)
        with self.assertRaises(ValueError):p.policy_check(policy,"owner/site","main","b"*40)
    def test_prepared_snapshot(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);up=root/"up";pr=root/"project";out=root/"review"
            init(up);init(pr)
            (up/"factory").mkdir();(up/"factory/standard.json").write_text('{"version":"1","status":"STABLE"}')
            (up/"engine.py").write_text("old\n");old=commit(up,"v1")
            (pr/"engine.py").write_text("old\n");(pr/"app.js").write_text("untouched")
            (pr/"standard-lock.json").write_text(json.dumps({"schema_version":1,"standard_version":"1","standard_commit":old,"files":{"engine.py":{"source":"engine.py","sha256":hashlib.sha256(b"old\n").hexdigest()}}}))
            first=commit(pr,"site")
            (up/"engine.py").write_text("new\n");(up/"factory/standard.json").write_text('{"version":"2","status":"STABLE"}')
            latest=commit(up,"v2")
            policy={"schema_version":1,"upstream_commit":latest,"targets":[{"repository":"owner/site","base":"main"}]}
            branch="standard-refresh/test"
            with patch.object(u,"MANAGED",{"engine.py":"engine.py"}),patch("factory.scaffold.MANAGED",{"engine.py":"engine.py"}):
                u.prepare(pr,up,out,branch,u.plan(pr,up))
                commit(out,"refresh")
                result=p.validate(out,up,policy,"owner/site","main",branch)
                self.assertEqual(result["base_sha"],first)
                self.assertEqual(result["paths"],["engine.py","standard-lock.json"])
                with patch.object(p,"remote_sha",return_value="b"*40),patch.object(p,"git") as g:
                    with self.assertRaises(ValueError):p.publish(out,result)
                    g.assert_not_called()
                (out/"app.js").write_text("changed")
                u.git(out,"add",".");u.git(out,"commit","--amend","--no-edit")
                with self.assertRaises(ValueError):p.validate(out,up,policy,"owner/site","main",branch)
