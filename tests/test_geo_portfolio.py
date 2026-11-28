import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from geo_portfolio import summarize
from compile_release_report import classify

class PortfolioTests(unittest.TestCase):
    def test_missing_and_existing_separate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"audit.json").write_text(json.dumps({"status":"PASS"}))
            result=summarize({"version":1,"sites":[{"id":"a","audit":"audit.json","report":"missing.json"},{"id":"b","audit":"missing.json","report":"missing.json"}]},root)
            self.assertEqual(result["sites"][0]["audit"]["status"],"PASS")
            self.assertEqual(result["sites"][0]["report"]["status"],"NOT_RUN")
            self.assertEqual(result["sites"][1]["audit"]["status"],"NOT_RUN")
    def test_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                summarize({"version":1,"sites":[{"id":"a","audit":"../a.json","report":"b.json"}]},tmp)
    def test_release_geo_does_not_accept_empty_or_failed_checks(self):
        self.assertEqual(classify("geo",{"status":"PASS"})[0],"FAIL")
        evidence={"version":1,"kind":"geo-offline","status":"PASS","checks":[{"id":"x","status":"PASS","detail":"test"}]}
        self.assertEqual(classify("geo",evidence)[0],"PASS")
        evidence["checks"][0]["status"]="FAIL"
        self.assertEqual(classify("geo",evidence)[0],"FAIL")
