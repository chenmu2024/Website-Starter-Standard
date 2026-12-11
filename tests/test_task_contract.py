import json
import unittest
from pathlib import Path
from tools.validate_task_contract import check
ROOT=Path(__file__).resolve().parents[1]
REG=json.loads((ROOT/"quality-packs/registry.json").read_text())
def valid(pack="calculator"):
    return {"schema_version":1,"pack":pack,"critical_routes":["/"],"tasks":[{"id":"task-"+s,"route":"/","scenario":s,"expected_basis":"Independent fixture","steps":[{"action":"fill","selector":"#input","value":"2"},{"action":"assert_value","selector":"#input","value":"2"}]} for s in REG["packs"][pack]["required_scenarios"]]}
class TestTasks(unittest.TestCase):
    def test_all_packs(self):
        for pack in REG["packs"]:
            with self.subTest(pack=pack): self.assertEqual(check(valid(pack),REG,["/"]),[])
    def test_missing_scenario(self):
        d=valid();d["tasks"].pop()
        self.assertTrue(check(d,REG))
    def test_missing_route(self):
        d=valid();self.assertTrue(check(d,REG,["/","/tool/"]))
    def test_no_action(self):
        d=valid();d["tasks"][0]["steps"].pop(0)
        self.assertTrue(check(d,REG))
    def test_bad_upload(self):
        d=valid("audio");d["tasks"][0]["steps"][0]={"action":"upload","selector":"input","value":"../secret"}
        self.assertTrue(check(d,REG))
    def test_placeholder(self):
        d=valid();d["tasks"][0]["expected_basis"]="REPLACE_ME"
        self.assertTrue(check(d,REG))
