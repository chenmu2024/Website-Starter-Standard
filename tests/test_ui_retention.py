import copy
import hashlib
import tempfile
import unittest
from pathlib import Path
from test_ui_strict_evidence import png
from tools.validate_ui_evidence import validate,strict_images,REQUIRED
class RetentionTests(unittest.TestCase):
    def test_selected_only_keeps_final_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);hashes={};counter=0
            def artifact(name,viewport=None):
                nonlocal counter
                counter+=1
                raw=png(1440 if viewport=="desktop" else 390,844,counter) if viewport else ("synthetic fixture "+name).encode()
                (root/name).write_bytes(raw);hashes[name]=hashlib.sha256(raw).hexdigest()
                return name
            research=[]
            for i in range(5):
                host=f"research{i}.example.org"
                research.append({"url":"https://"+host,"domain":host,"checked_date":"2020-01-01","learning":"fixture","analogous":i<2,"desktop":artifact(f"rd{i}.png","desktop"),"mobile":artifact(f"rm{i}.png","mobile")})
            selected={"id":"A","difference":"selected fixture","desktop":artifact("ad.png","desktop"),"mobile":artifact("am.png","mobile"),"interaction":artifact("interaction.txt")}
            others=[{"id":k,"difference":"distinct fixture","retention":r,"reviewed":True,"review_date":"2020-01-01","selection_observation":"synthetic reviewed state","rejection_reason":"synthetic selection"} for k,r in (("B","OFFLINE_ARCHIVED"),("C","SUMMARY_ONLY"))]
            d={"schema_version":2,"scope":"major-ui","commit":"a"*40,"research":research,"prototypes":[selected]+others,"selected_prototype":"A","prototype_retention":"SELECTED_ONLY","designer":"fixture A","reviewer":"fixture B","review_mode":"INDEPENDENT","design_artifact":artifact("design.md"),"review_artifact":artifact("review.md"),"critical_routes":["/"],"captures":[{"route":"/","viewport":w,"state":"result","artifact":artifact("current-"+w+".png",w)} for w in ("desktop","mobile")],"checks":{k:{"status":"PASS","artifact":artifact(k+".txt")} for k in REQUIRED},"artifact_sha256":hashes}
            self.assertEqual(validate(d,root),[])
            self.assertEqual(strict_images(d,root),[])
            for change in ("no_mode","selected_waived","no_review","no_current","no_check","no_alternative","bad_date"):
                bad=copy.deepcopy(d)
                if change=="no_mode":bad.pop("prototype_retention")
                if change=="selected_waived":bad["prototypes"][0]["retention"]="SUMMARY_ONLY"
                if change=="no_review":bad["prototypes"][1]["reviewed"]=False
                if change=="no_current":bad["captures"].pop()
                if change=="no_check":bad["checks"]["interaction"]["status"]="NOT RUN"
                if change=="no_alternative":bad["prototypes"].pop()
                if change=="bad_date":bad["prototypes"][1]["review_date"]="not a date"
                with self.subTest(change=change):self.assertTrue(validate(bad,root))
            (root/"ad.png").unlink()
            self.assertTrue(validate(d,root))
            self.assertTrue(strict_images(d,root))
