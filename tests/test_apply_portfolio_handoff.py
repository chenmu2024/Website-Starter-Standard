import copy
import unittest
from tools.apply_portfolio_handoff import plan
from test_handoff import sample
class WritebackTests(unittest.TestCase):
    def inputs(self):
        h,s=sample()
        h["release"]={"status":"CI_VERIFIED","commit":"c"*40,"evidence":"https://github.com/owner/site/actions/runs/123"}
        v={"decision":"VERIFIED","site_id":"w001","repository":"owner/site","release_commit":"c"*40,"status":"CI_VERIFIED","evidence":h["release"]["evidence"],"research_commit":h["research_commit"],"standard_commit":h["standard_commit"],"reviewer":"synthetic test reviewer","reviewed_at":"2020-01-01T00:00:00+00:00"}
        s[0].update(qualified_launch=False,adsterra="existing",backlink_ready=True)
        return h,s,v
    def test_only_engineering_field(self):
        h,s,v=self.inputs();old=copy.deepcopy(s);new,changed=plan(s,h,v)
        self.assertTrue(changed);self.assertEqual(old,s)
        record=new[0].pop("factory_engineering")
        self.assertEqual(new,old);self.assertEqual(record["status"],"CI_VERIFIED")
    def test_review_and_identity(self):
        h,s,v=self.inputs()
        for k,x in [("release_commit","d"*40),("decision","NOT_RUN"),("reviewer","")]:
            with self.subTest(k=k),self.assertRaises(ValueError):plan(s,h,{**v,k:x})
        s[0]["repo_mapping_verified"]=False
        with self.assertRaises(ValueError):plan(s,h,v)
    def test_existing_record(self):
        h,s,v=self.inputs();new,_=plan(s,h,v)
        self.assertEqual(plan(new,h,v),(new,False))
        with self.assertRaises(ValueError):plan(new,h,{**v,"reviewed_at":"2021-01-01T00:00:00+00:00"})
