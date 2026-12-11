import tempfile
import unittest
from pathlib import Path
from tools.compile_ui_asset_inventory import compile_inventory, BATCHES
class TestAssetInventory(unittest.TestCase):
    def test_missing_capture_cannot_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            with self.assertRaises(ValueError):compile_inventory(p,p,"chromium","a"*40)
    def test_invalid_engine(self):
        with self.assertRaises(ValueError):compile_inventory(Path("."),Path("."),"unknown","a"*40)
    def test_scope(self):
        self.assertEqual(sum(map(len,BATCHES.values())),12)
