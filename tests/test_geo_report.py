import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from geo_report import summarize, classify_referrer, build_report

def row(i, **kw):
    r=dict(run_id=str(i),prompt_id="p1",tested_at="2026-11-28T12:00:00+00:00",market="US",language="en",platform="ChatGPT",model="model",search_mode="on",intent_type="non-brand",exact_prompt="Which tool?",status="completed",brand_mentioned="yes",own_domain_cited="yes",own_cited_urls="https://example.org/",external_cited_urls="https://source.org/a;https://source.org/b",competitors="Other;Other",recommendation="",evidence_ref="saved answer",notes="")
    r.update(kw)
    return r

class GeoReportTests(unittest.TestCase):
    def test_rates_unknown_invalid_and_distinct_domain_runs(self):
        out=summarize([row(1),row(2,brand_mentioned="unknown",own_domain_cited="no",own_cited_urls=""),row(3,status="invalid")],["example.org"])["groups"][0]
        self.assertEqual((out["mention_denominator"],out["citation_denominator"],out["citation_rate"],out["invalid"]),(1,2,.5,1))
        self.assertEqual(out["external_domain_run_counts"],{"source.org":2})
        self.assertEqual(out["competitor_run_counts"],{"Other":2})
    def test_duplicate_and_false_citation(self):
        for items in ([row(1),row(1)],[row(1,own_cited_urls="https://example.org.evil.test/")],[row(1),row(2,exact_prompt="changed")]):
            with self.assertRaises(ValueError):
                summarize(items,["example.org"])
    def test_separate_platform_market_and_brand(self):
        items=[row(1),row(2,market="BR"),row(3,platform="Gemini"),row(4,prompt_id="p2",intent_type="brand")]
        self.assertEqual(len(summarize(items,["example.org"])["groups"]),4)
    def test_empty_logs_are_not_run(self):
        logs=Path(__file__).resolve().parents[1]/"templates"/"geo"
        self.assertEqual(build_report(logs/"prompt-observations.csv",logs/"distribution-log.csv",logs/"metrics-log.csv",["example.org"])["status"],"NOT_RUN")
    def test_referrers_exact_hosts(self):
        self.assertEqual(classify_referrer("https://chatgpt.com/"),"ChatGPT")
        self.assertEqual(classify_referrer("https://chatgpt.com.evil.test/"),"other_or_unknown")
        self.assertEqual(classify_referrer(""),"unattributed")
