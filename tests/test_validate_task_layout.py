import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from validate_task_layout import validate
class LayoutTests(unittest.TestCase):
    def setUp(self):
        self.c={"schema_version":1,"cases":[{"id":"mobile","width":390,"height":900,"state":"result","elements":[{"id":"action","rule":"within-viewport"},{"id":"result","rule":"starts-before","max_top":500}]}]}
        self.m={"schema_version":1,"commit":"synthetic-fixture","cases":[{"id":"mobile","width":390,"height":900,"state":"result","scroll_x":0,"scroll_y":0,"elements":[{"id":"action","visible":True,"x":12,"y":856,"width":100,"height":44},{"id":"result","visible":True,"x":12,"y":499,"width":366,"height":800}]}]}
    def status(self): return validate(self.c,self.m)["status"]
    def test_valid(self): self.assertEqual(self.status(),"PASS")
    def test_bottom_not_top(self):
        self.m["cases"][0]["elements"][0]["y"]=857
        self.assertEqual(self.status(),"FAIL")
    def test_result_threshold(self):
        self.m["cases"][0]["elements"][1]["y"]=500
        self.assertEqual(self.status(),"FAIL")
    def test_scroll(self):
        self.m["cases"][0]["scroll_y"]=1
        self.assertEqual(self.status(),"FAIL")
    def test_hidden(self):
        self.m["cases"][0]["elements"][0]["visible"]=False
        self.assertEqual(self.status(),"FAIL")
    def test_missing(self):
        self.m["cases"][0]["elements"].pop()
        self.assertEqual(self.status(),"FAIL")
    def test_duplicate(self):
        self.m["cases"].append(copy.deepcopy(self.m["cases"][0]))
        self.assertEqual(self.status(),"FAIL")
    def test_unexpected(self):
        self.m["cases"].append({"id":"other"})
        self.assertEqual(self.status(),"FAIL")
    def test_nonfinite(self):
        self.m["cases"][0]["elements"][0]["x"]=float("nan")
        self.assertEqual(self.status(),"FAIL")
    def test_unknown_rule(self):
        self.c["cases"][0]["elements"][0]["rule"]="invented"
        self.assertEqual(self.status(),"FAIL")
    def test_wrong_state(self):
        self.m["cases"][0]["state"]="empty"
        self.assertEqual(self.status(),"FAIL")
    def test_missing_commit(self):
        del self.m["commit"]
        self.assertEqual(self.status(),"FAIL")
if __name__=="__main__":
    unittest.main()
