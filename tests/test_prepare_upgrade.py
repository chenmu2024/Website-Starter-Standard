import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from adoption import prepare_upgrade as u

def init(p):
    p.mkdir();u.git(p,"init","-b","main");u.git(p,"config","user.name","Fixture");u.git(p,"config","user.email","fixture@example.invalid")
def commit(p,msg):
    u.git(p,"add",".");u.git(p,"commit","-m",msg);return u.git(p,"rev-parse","HEAD")

class TestUpgrade(unittest.TestCase):
    def test_prepare_separate_worktree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);up=root/"upstream";pr=root/"project";out=root/"review"
            init(up);init(pr)
            (up/"factory").mkdir();(up/"factory/standard.json").write_text('{"version":"1"}')
            (up/"engine.py").write_text("old\n")
            old=commit(up,"initial")
            (pr/"engine.py").write_text("old\n")
            lock={"schema_version":1,"standard_version":"1","standard_commit":old,"files":{"engine.py":{"source":"engine.py","sha256":hashlib.sha256(b"old\n").hexdigest()}}}
            (pr/"standard-lock.json").write_text(json.dumps(lock))
            (pr/"product.txt").write_text("preserve")
            commit(pr,"project")
            (up/"engine.py").write_text("new\n")
            (up/"addon.py").write_text("added\n")
            (up/"factory/standard.json").write_text('{"version":"2"}')
            commit(up,"upgrade")
            with patch.object(u,"MANAGED",{"engine.py":"engine.py","addon.py":"addon.py"}):
                report=u.plan(pr,up)
                self.assertEqual(len(report["changes"]),2)
                result=u.prepare(pr,up,out,"standard-refresh/test",report)
                self.assertEqual(result["status"],"LOCAL_BRANCH_PREPARED")
                self.assertEqual((out/"engine.py").read_text(),"new\n")
                self.assertEqual((out/"product.txt").read_text(),"preserve")
                self.assertEqual((pr/"engine.py").read_text(),"old\n")
                self.assertEqual(u.git(pr,"status","--porcelain"),"")
                (pr/"engine.py").write_text("local\n")
                with self.assertRaises(ValueError): u.plan(pr,up)

    def test_managed_path_rejects_internal_symlink_and_traversal(self):
        from adoption.check_lock import safe
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/"other").mkdir();(root/"other"/"file.py").write_text("untouched")
            (root/"managed").symlink_to(root/"other",target_is_directory=True)
            (root/"alias.py").symlink_to(root/"other"/"file.py")
            for name in ("managed/file.py","alias.py","managed/new.py","../outside","other/../alias.py","other//file.py","C:\\outside"):
                with self.subTest(name=name),self.assertRaises(ValueError):safe(root,name)
            self.assertEqual(safe(root,"other/file.py"),root/"other"/"file.py")
            self.assertEqual((root/"other"/"file.py").read_text(),"untouched")
    def test_lock_must_match_historical_standard(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);up=root/"up";pr=root/"project"
            init(up);init(pr)
            (up/"factory").mkdir();(up/"factory/standard.json").write_text('{"version":"1"}')
            (up/"engine.py").write_text("old");old=commit(up,"initial")
            (pr/"engine.py").write_text("local altered")
            (pr/"standard-lock.json").write_text(json.dumps({"schema_version":1,"standard_commit":old,"standard_version":"1","files":{"engine.py":{"source":"engine.py","sha256":hashlib.sha256(b"local altered").hexdigest()}}}))
            commit(pr,"altered lock")
            (up/"engine.py").write_text("new");commit(up,"update")
            with patch.object(u,"MANAGED",{"engine.py":"engine.py"}):
                with self.assertRaisesRegex(ValueError,"old lock does not match upstream source"):u.plan(pr,up)
