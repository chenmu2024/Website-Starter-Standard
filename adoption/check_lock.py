"""Read-only drift and upgrade planner."""
import argparse
import hashlib
import json
import re
from pathlib import Path
def safe(root,name):
    if not isinstance(name,str) or not name or "\\" in name or ":" in name or any(part in ("",".","..") for part in name.split("/")) or Path(name).is_absolute():
        raise ValueError("unsafe managed path: "+str(name))
    p=root.resolve()
    # Reject links before resolving; links inside the repo can overwrite unrelated files.
    for part in name.split("/"):
        p=p/part
        if p.is_symlink(): raise ValueError("symbolic link in managed path: "+name)
    if not p.resolve().is_relative_to(root.resolve()): raise ValueError("unsafe path: "+name)
    return p
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
def check(project,upstream=None):
    lock=json.loads(safe(project,"standard-lock.json").read_text(encoding="utf8"))
    if lock.get("schema_version")!=1 or not re.fullmatch(r"[0-9a-f]{40}",lock.get("standard_commit","")) or not lock.get("files"): raise ValueError("invalid standard lock")
    rows=[]
    for dst,entry in sorted(lock["files"].items()):
        old=entry["sha256"]
        if not re.fullmatch(r"[0-9a-f]{64}",old): raise ValueError("invalid digest")
        actual=digest(safe(project,dst))
        candidate=digest(safe(upstream,entry["source"])) if upstream else None
        status="MISSING" if actual is None else "LOCAL_CHANGE" if actual!=old else "MATCH"
        update="NOT_CHECKED" if upstream is None else "UPSTREAM_MISSING" if candidate is None else "UNCHANGED" if candidate==old else "REVIEW_REQUIRED" if status!="MATCH" else "SAFE_UPDATE_CANDIDATE"
        rows.append({"path":dst,"status":status,"update":update,"locked":old,"actual":actual,"candidate":candidate})
    return {"status":"PASS" if all(r["status"]=="MATCH" for r in rows) else "DRIFT","standard_commit":lock["standard_commit"],"files":rows,"meaning":"local managed-file integrity only; upstream comparison advisory"}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--project",type=Path,default=Path("."));p.add_argument("--upstream",type=Path);a=p.parse_args()
    try: report=check(a.project,a.upstream)
    except (ValueError,KeyError,TypeError,OSError) as e: p.exit(1,str(e)+"\n")
    print(json.dumps(report,indent=2));return int(report["status"]!="PASS")
if __name__=="__main__": raise SystemExit(main())
