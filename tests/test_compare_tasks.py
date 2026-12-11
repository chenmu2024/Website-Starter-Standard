import unittest
from benchmarks.compare_tasks import compare
def sample():
    def site(role,url,seconds):
        return {"role":role,"url":url,"trials":[{"success":True,"seconds":s,"actions":3,"date":"2020-01-01","evidence":role+str(i)} for i,s in enumerate(seconds)]}
    return {"schema_version":1,"task":"convert length","input_id":"fixture-1","viewport":{"width":390,"height":844},"environment":"fixture","success_criterion":"correct length","operator_protocol":"matched procedure","sites":[site("ours","https://ours.example.org",[3,4,5]),site("competitor","https://other.example.org",[5,6,7])]}
class TestCompare(unittest.TestCase):
    def test_median(self):
        self.assertEqual(compare(sample())["comparisons"][0]["seconds_saved_median"],2)
    def test_failure_withholds_speed(self):
        d=sample();d["sites"][1]["trials"][0].update(success=False,failure_reason="incorrect")
        self.assertIsNone(compare(d)["comparisons"][0]["seconds_saved_median"])
    def test_incomplete_or_reused_evidence(self):
        d=sample();d["sites"][0]["trials"].pop()
        with self.assertRaises(ValueError):compare(d)
        d=sample();d["sites"][0]["trials"][1]["evidence"]=d["sites"][0]["trials"][0]["evidence"]
        with self.assertRaises(ValueError):compare(d)
