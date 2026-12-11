import hashlib
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from tools.validate_ui_evidence import png_size, strict_images, reviewed_source_errors
from adoption.prepare_upgrade import git

def png(w,h,marker):
    def chunk(k,p):return struct.pack(">I",len(p))+k+p+struct.pack(">I",zlib.crc32(k+p)&0xffffffff)
    header=struct.pack(">IIBBBBB",w,h,8,0,0,0,0)
    pixels=zlib.compress((b"\0"+bytes([marker])*w)*h)
    return b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",header)+chunk(b"IDAT",pixels)+chunk(b"IEND",b"")

class StrictEvidenceTests(unittest.TestCase):
    def test_png_integrity(self):
        raw=png(390,844,1)
        self.assertEqual(png_size(raw),(390,844))
        for invalid in (b"fake screenshot",raw[:-3],raw[:-1]+bytes([raw[-1]^1])):
            with self.assertRaises(ValueError):png_size(invalid)
    def test_distinct_hashed_images(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);hashes={}
            for name,raw in [("desktop.png",png(1440,900,2)),("mobile.png",png(390,844,3)),("design.md",b"design"),("review.md",b"review")]:
                (root/name).write_bytes(raw);hashes[name]=hashlib.sha256(raw).hexdigest()
            d={"artifact_sha256":hashes,"research":[{"url":"https://site.example.org/","domain":"site.example.org","checked_date":"2020-01-01","desktop":"desktop.png","mobile":"mobile.png"}],"prototypes":[],"captures":[],"design_artifact":"design.md","review_artifact":"review.md"}
            self.assertEqual(strict_images(d,root),[])
            d["captures"].append({"viewport":"desktop","artifact":"desktop.png"})
            self.assertTrue(any("reused" in x for x in strict_images(d,root)))
            d["captures"].clear();(root/"mobile.png").write_bytes(png(390,844,4))
            self.assertTrue(any("SHA-256" in x for x in strict_images(d,root)))
    def test_source_changes_require_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);git(root,"init","-b","main");git(root,"config","user.name","Fixture");git(root,"config","user.email","fixture@example.invalid")
            (root/"app.js").write_text("old")
            git(root,"add",".");git(root,"commit","-m","source")
            reviewed=git(root,"rev-parse","HEAD")
            (root/"tests").mkdir();(root/"tests/ui-evidence.json").write_text("{}")
            git(root,"add",".");git(root,"commit","-m","review metadata")
            current=git(root,"rev-parse","HEAD")
            self.assertEqual(reviewed_source_errors(reviewed,current,root),[])
            (root/"app.js").write_text("new");git(root,"add",".");git(root,"commit","-m","source change")
            self.assertTrue(reviewed_source_errors(reviewed,git(root,"rev-parse","HEAD"),root))
