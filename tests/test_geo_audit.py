import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from geo_audit import audit

class GeoAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.html='<html><head><link rel="canonical" href="https://example.org/"></head><body><h1>Example tool</h1><p>Result is 42</p></body></html>'
        (self.root/"index.html").write_text(self.html)
        (self.root/"robots.txt").write_text("User-agent: *\nAllow: /\n")
        self.config={"version":1,"brand":"Example tool","measurement_plan":"manual baseline","distribution_plan":"relevant forum plan","crawler_policy":"reviewed separately","robots_directives":["User-agent: *","Allow: /"],"routes":[{"route":"/","html":"index.html","visible_phrases":["Result is 42"],"proof_assets":[{"url":"https://example.org/","claim":"example result","method":"test case","source_version":"v1","limitations":"example","license":"own","reproduction":"input example","update_trigger":"formula change","visible_excerpt":"Result is 42"}]}]}
    def run_audit(self):
        return audit(self.root,self.config,"https://example.org")["status"]
    def test_pass(self):
        self.assertEqual(self.run_audit(),"PASS")
    def test_hidden_or_script_only(self):
        for markup in ('<script>Result is 42</script>','<p hidden>Result is 42</p>','<p style="display:none">Result is 42</p>'):
            (self.root/"index.html").write_text(self.html.replace("<p>Result is 42</p>",markup))
            self.assertEqual(self.run_audit(),"FAIL")
    def test_missing_proof_file(self):
        self.config["routes"][0]["proof_assets"][0]["url"]="https://example.org/proof.csv"
        (self.root/"index.html").write_text(self.html.replace("</body>",'<a href="/proof.csv">Proof</a></body>'))
        self.assertEqual(self.run_audit(),"FAIL")
        (self.root/"proof.csv").write_text("example")
        self.assertEqual(self.run_audit(),"PASS")
    def test_wrong_robots_or_canonical(self):
        (self.root/"robots.txt").write_text("User-agent: *\nDisallow: /\n")
        self.assertEqual(self.run_audit(),"FAIL")
        (self.root/"robots.txt").write_text("User-agent: *\nAllow: /\n")
        (self.root/"index.html").write_text(self.html.replace("https://example.org/","https://wrong.org/"))
        self.assertEqual(self.run_audit(),"FAIL")
    def test_placeholder_empty_and_escape(self):
        self.config["brand"]="REPLACE_ME"
        self.assertEqual(self.run_audit(),"FAIL")
        self.config["brand"]="Example tool"
        self.config["routes"][0]["html"]="../index.html"
        self.assertEqual(self.run_audit(),"FAIL")
        self.config["routes"]=[]
        self.assertEqual(self.run_audit(),"FAIL")
