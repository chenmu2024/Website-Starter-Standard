import copy
import unittest
from tools.prepare_handoff import prepare
def sample():
    h={"schema_version":1,"site_id":"w001","repository":"owner/site","production_origin":"https://tool.example.org","research_commit":"a"*40,"standard_commit":"b"*40,"release":{"status":"NOT_RUN","commit":None,"evidence":None},"backlink_intake":{"status":"awaiting_reports","competitor_urls":[],"canonical_targets":["https://tool.example.org/tool/"]}}
    s=[{"id":"w001","repo":"owner/site","url":"https://tool.example.org/","repo_mapping_verified":True,"qualified_launch":False,"adsense":None}]
    return h,s
class HandoffTests(unittest.TestCase):
    def test_read_only(self):
        h,s=sample();old=copy.deepcopy(s);out=prepare(h,s)
        self.assertEqual(s,old);self.assertEqual(out["status"],"REVIEW_REQUIRED")
        self.assertNotIn("qualified_launch",out["portfolio"]);self.assertEqual(out["backlink"]["status"],"awaiting_reports")
    def test_identity_conflicts(self):
        for field,value in [("repo","other/site"),("repo_mapping_verified",False),("url","https://other.example.org/")]:
            h,s=sample();s[0][field]=value
            with self.subTest(field=field),self.assertRaises(ValueError):prepare(h,s)
    def test_no_unverified_release_or_submission(self):
        h,s=sample();h["release"]["status"]="PRODUCTION_VERIFIED"
        with self.assertRaises(ValueError):prepare(h,s)
        h,s=sample();h["backlink_intake"]["status"]="ready_to_submit"
        with self.assertRaises(ValueError):prepare(h,s)
    def test_wrong_origin(self):
        h,s=sample();h["backlink_intake"]["canonical_targets"]=["https://other.example.org/"]
        with self.assertRaises(ValueError):prepare(h,s)
