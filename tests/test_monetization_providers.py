import unittest
from monetization.providers import ownership_plan,check_runtime
class ProviderTests(unittest.TestCase):
    def base(self,provider):
        return {"provider":provider,"hostname":"fixture.example.org","production":True,"ownership_authorized":True,"enabled":False}
    def test_adsense_verification_no_runtime(self):
        c=self.base("adsense");c["publisher_id"]="ca-pub-1234567890123456"
        old="existing.example, seller, RESELLER\n"
        p=ownership_plan(c,old)
        self.assertEqual(p["ad_runtime"],"DISABLED")
        self.assertTrue(p["ads_txt"].startswith(old))
        self.assertEqual(p["meta"]["content"],c["publisher_id"])
        self.assertEqual(ownership_plan(c,p["ads_txt"])["ads_txt"],p["ads_txt"])
        with self.assertRaises(ValueError):ownership_plan(c,"google.com, pub-1234567890123456, RESELLER\n")
        with self.assertRaises(ValueError):ownership_plan({**c,"enabled":True})
    def test_monetag_requires_actual_meta(self):
        c=self.base("monetag")
        with self.assertRaises(ValueError):ownership_plan(c)
        c["verification_meta"]={"name":"fixture-token","content":"synthetic"}
        self.assertEqual(ownership_plan(c)["meta"],c["verification_meta"])
    def test_adsterra_no_invented_tag(self):
        self.assertIsNone(ownership_plan(self.base("adsterra"))["meta"])
    def test_static_runtime_checks(self):
        c=self.base("adsterra")
        c.update(enabled=True,format="social-bar",platform_approved=True,privacy_reviewed=True,placement_reviewed=True,reviewed_script_urls=["https://ads.example.org/script.js"],delivery="static-tag",consent_integration="provider-reviewed")
        h='<html><head></head><body><script src="https://ads.example.org/script.js"></script></body></html>'
        self.assertEqual(check_runtime(c,h)["status"],"STATIC_CHECK_COMPLETE")
        self.assertEqual(check_runtime(c,h,True)["status"],"FAIL")
        self.assertEqual(check_runtime(c,h.replace("</head><body>","").replace("</body>","</head>"))["status"],"FAIL")
        self.assertEqual(check_runtime({**c,"privacy_reviewed":False},h)["status"],"FAIL")
    def test_worker_scope_not_generic(self):
        c=self.base("monetag");c.update(enabled=True,format="multitag",platform_approved=True,privacy_reviewed=True,placement_reviewed=True,reviewed_script_urls=["https://ads.example.org/script.js"],delivery="consent-loader")
        self.assertEqual(check_runtime(c,"<html></html>")["status"],"FAIL")
