"""Evidence completeness only. Never certifies aesthetics or actual execution."""
import argparse
import hashlib
import json
import re
import struct
import subprocess
import zlib
from datetime import date
from urllib.parse import urlsplit
from pathlib import Path

REQUIRED = {"browser", "visual_baseline", "accessibility", "interaction", "mobile",
            "normal_motion", "reduced_motion", "performance", "seo", "ads_privacy"}

HISTORICAL_DISPOSITIONS={"OFFLINE_ARCHIVED","SUMMARY_ONLY"}

def historical_prototype(data,prototype):
    """Only rejected directions can use a compact reviewed selection record."""
    return (data.get("prototype_retention")=="SELECTED_ONLY"
            and prototype.get("id")!=data.get("selected_prototype")
            and prototype.get("retention") in HISTORICAL_DISPOSITIONS)

def validate(data, root):
    errors = []
    def need(ok, message):
        if not ok:
            errors.append(message)
    def artifact(value, label, screenshot=False):
        if not isinstance(value, str) or not value:
            errors.append(label + ": missing artifact")
            return
        p = (root / value).resolve()
        ok = not Path(value).is_absolute() and p.is_relative_to(root.resolve()) and p.is_file()
        need(ok and p.stat().st_size > 0 if ok else False, label + ": missing/unsafe/empty artifact")
        if screenshot:
            need(p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}, label + ": expected image")
    need(data.get("schema_version") == 2, "schema_version must be 2")
    need(data.get("scope") == "major-ui", "scope must be major-ui")
    need(bool(re.fullmatch(r"[0-9a-f]{40}", str(data.get("commit", "")))), "commit SHA required")
    research = data.get("research", [])
    need(len({r.get("url") for r in research if str(r.get("url", "")).startswith("https://")}) >= 5, "five distinct HTTPS references required")
    need(len({r.get("domain") for r in research if r.get("domain")}) >= 3, "three research domains required")
    need(len({r.get("url") for r in research if r.get("analogous") is True and r.get("url")}) >= 2, "two analogous references required")
    for i, r in enumerate(research):
        need(bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r.get("checked_date", "")))), f"research {i}: checked date required")
        need(bool(r.get("learning")), f"research {i}: learning required")
        for k in ("desktop", "mobile"):
            artifact(r.get(k), f"research {i} {k}", True)
    prototypes = data.get("prototypes", [])
    ids = {p.get("id") for p in prototypes if p.get("id")}
    need(len(ids) >= 3 and len(ids)==len(prototypes), "three or more unique prototype IDs required")
    need(data.get("selected_prototype") in ids, "selected prototype required")
    retention=data.get("prototype_retention","FULL")
    need(retention in {"FULL","SELECTED_ONLY"},"invalid prototype retention policy")
    for i, p in enumerate(prototypes):
        historical=historical_prototype(data,p)
        if historical:
            need(p.get("reviewed") is True, f"prototype {i}: actual historical review required")
            for k in ("difference","selection_observation","rejection_reason"):
                need(isinstance(p.get(k),str) and bool(p[k].strip()),f"prototype {i}: {k} required")
            try:
                need(date.fromisoformat(p.get("review_date",""))<=date.today(),f"prototype {i}: future review date")
            except (ValueError,TypeError):
                errors.append(f"prototype {i}: actual review date required")
            # Offline locations are optional; do not request personal paths or upload archives.
            # SUMMARY_ONLY expressly means raw rejected artifacts are not retained/available.
        else:
            need(p.get("retention","FULL")=="FULL",f"prototype {i}: selected/current artifacts cannot be waived")
            for k in ("desktop", "mobile", "interaction"):
                artifact(p.get(k), f"prototype {i} {k}", k != "interaction")
            need(bool(p.get("difference")), f"prototype {i}: structural difference required")
    artifact(data.get("design_artifact"), "design")
    artifact(data.get("review_artifact"), "review")
    need(data.get("review_mode") == "INDEPENDENT" and bool(data.get("designer")) and bool(data.get("reviewer")) and data.get("designer") != data.get("reviewer"), "independent review required")
    routes = data.get("critical_routes", [])
    need(bool(routes) and all(isinstance(r, str) and r.startswith("/") for r in routes), "critical routes required")
    captures = data.get("captures", [])
    for route in routes:
        for viewport in ("desktop", "mobile"):
            matching = [c for c in captures if c.get("route") == route and c.get("viewport") == viewport]
            need(bool(matching), f"{route} {viewport}: missing capture")
    for i, c in enumerate(captures):
        need(bool(c.get("state")), f"capture {i}: state required")
        artifact(c.get("artifact"), f"capture {i}", True)
    checks = data.get("checks", {})
    for key in sorted(REQUIRED):
        c = checks.get(key, {})
        if key == "ads_privacy" and c.get("status") == "NOT APPLICABLE":
            need(bool(c.get("reason")), "ads_privacy: reason required")
        else:
            need(c.get("status") == "PASS", key + ": must PASS")
            artifact(c.get("artifact"), key)
    return errors

def png_size(raw):
    """Check PNG signature, chunk structure, CRC and declared dimensions; not pixel authenticity."""
    if len(raw)<45 or raw[:8]!=b"\x89PNG\r\n\x1a\n": raise ValueError("not a PNG")
    pos=8; dims=None; image_data=False
    while pos+12<=len(raw):
        length=struct.unpack_from(">I",raw,pos)[0]
        end=pos+12+length
        if end>len(raw): raise ValueError("truncated PNG chunk")
        kind=raw[pos+4:pos+8]; payload=raw[pos+8:pos+8+length]
        if zlib.crc32(kind+payload)&0xffffffff!=struct.unpack_from(">I",raw,pos+8+length)[0]: raise ValueError("PNG CRC mismatch")
        if dims is None:
            if kind!=b"IHDR" or length!=13: raise ValueError("missing PNG header")
            dims=struct.unpack_from(">II",payload)
            if not (1<=dims[0]<=10000 and 1<=dims[1]<=50000): raise ValueError("invalid PNG dimensions")
        elif kind==b"IHDR": raise ValueError("duplicate PNG header")
        if kind==b"IDAT" and length: image_data=True
        if kind==b"IEND":
            if length or end!=len(raw) or not image_data: raise ValueError("invalid PNG end or missing image data")
            return dims
        pos=end
    raise ValueError("missing PNG end")

def strict_images(data,root):
    errors=[]; seen=set(); paths=set()
    hashes=data.get("artifact_sha256",{})
    if not isinstance(hashes,dict): return ["artifact_sha256 mapping required"]
    def inspect(value,viewport,label):
        try:
            if not isinstance(value,str) or not value: raise ValueError("missing capture")
            p=(root/value).resolve()
            if Path(value).is_absolute() or not p.is_relative_to(root.resolve()) or not p.is_file() or p.suffix.lower()!=".png": raise ValueError("strict mode requires a PNG file inside evidence directory")
            if p.stat().st_size>50*1024*1024: raise ValueError("PNG exceeds 50 MiB evidence bound")
            raw=p.read_bytes(); h=hashlib.sha256(raw).hexdigest(); w,height=png_size(raw)
            if viewport=="desktop" and not 1024<=w<=2560: raise ValueError("desktop capture width outside 1024–2560 CSS pixels")
            if viewport=="mobile" and not 320<=w<=600: raise ValueError("mobile capture width outside 320–600 CSS pixels")
            if height<400: raise ValueError("capture height below 400 pixels")
            if hashes.get(value)!=h: raise ValueError("missing or mismatched reviewed SHA-256")
            if h in seen or p in paths: raise ValueError("reused screenshot content/path")
            seen.add(h);paths.add(p)
        except (OSError,ValueError,TypeError) as e: errors.append(label+": "+str(e))
    for group in ("research","prototypes"):
        for i,item in enumerate(data.get(group,[])):
            if group=="research":
                try:
                    host=urlsplit(item["url"]).hostname
                    if not host or item.get("domain","").lower().removeprefix("www.")!=host.lower().removeprefix("www."): raise ValueError("reference domain does not match URL host")
                    if date.fromisoformat(item["checked_date"])>date.today(): raise ValueError("reference date is in future")
                except (ValueError,TypeError,KeyError,AttributeError) as e: errors.append(f"{group} {i}: {e}")
            if group=="prototypes" and historical_prototype(data,item): continue
            for viewport in ("desktop","mobile"): inspect(item.get(viewport),viewport,f"{group} {i} {viewport}")
    for i,item in enumerate(data.get("captures",[])):
        viewport=item.get("viewport")
        if viewport not in {"desktop","mobile"}: errors.append(f"capture {i}: invalid viewport class")
        else: inspect(item.get("artifact"),viewport,f"capture {i}")
    for key in ("design_artifact","review_artifact"):
        try:
            name=data[key]; p=(root/name).resolve()
            if Path(name).is_absolute() or not p.is_relative_to(root.resolve()) or not p.is_file(): raise ValueError("unsafe review artifact")
            if hashes.get(name)!=hashlib.sha256(p.read_bytes()).hexdigest(): raise ValueError("missing or mismatched reviewed SHA-256")
        except (OSError,ValueError,TypeError,KeyError) as e: errors.append(key+": "+str(e))
    return errors

def reviewed_source_errors(reviewed,current,repo):
    """Allow approval metadata and stored evidence after reviewed source commit, not app changes."""
    if not all(isinstance(s,str) and re.fullmatch(r"[0-9a-f]{40}",s) for s in (reviewed,current)): return ["reviewed and current commit SHA required"]
    def git(*args):
        return subprocess.check_output(["git","-C",str(repo),*args],stderr=subprocess.PIPE)
    try:
        if git("rev-parse","HEAD").decode().strip()!=current: return ["current SHA does not match checkout"]
        git("merge-base","--is-ancestor",reviewed,current)
        changed=git("diff","--name-only","-z",reviewed,current).decode().split("\x00")
        forbidden=[p for p in changed if p and p!="tests/ui-evidence.json" and not p.startswith("release-evidence/")]
        if forbidden: return ["reviewed source changed; re-review required: "+", ".join(forbidden[:20])]
    except (OSError,subprocess.CalledProcessError,UnicodeError) as e: return ["reviewed source cannot be verified: "+str(e)]
    return []

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--evidence-dir", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--strict", action="store_true")
    p.add_argument("--current-sha")
    p.add_argument("--repo", type=Path, default=Path("."))
    a = p.parse_args()
    try:
        data=json.loads(a.manifest.read_text(encoding="utf-8"))
        errors = validate(data, a.evidence_dir)
        if a.strict:
            errors.extend(strict_images(data,a.evidence_dir))
            errors.extend(reviewed_source_errors(data.get("commit"),a.current_sha,a.repo))
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as exc:
        errors = ["Invalid evidence contract: " + str(exc)]
    report = {"status": "FAIL" if errors else "PASS", "meaning": "Evidence completeness only; not visual quality certification", "errors": errors, "strict": a.strict, "prototype_retention": data.get("prototype_retention","FULL") if isinstance(locals().get("data"),dict) else None, "historical_prototypes": [{"id": p.get("id"),"retention":p.get("retention")} for p in data.get("prototypes",[]) if isinstance(p,dict) and historical_prototype(data,p)] if isinstance(locals().get("data"),dict) and isinstance(data.get("prototypes"),list) else [], "reviewed_commit": data.get("commit") if isinstance(locals().get("data"),dict) else None, "current_commit": a.current_sha}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report))
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
