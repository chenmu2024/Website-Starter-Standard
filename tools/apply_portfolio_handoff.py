"""Prepare or explicitly apply one verified engineering handoff to a private ledger checkout."""
import argparse
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
try:
    from .prepare_handoff import prepare
except ImportError:
    from prepare_handoff import prepare

SHA=re.compile(r"[0-9a-f]{40}")
LEVELS={"IMPLEMENTED":1,"CI_VERIFIED":2,"PREVIEW_VERIFIED":3,"PRODUCTION_VERIFIED":4}
def digest(raw):return hashlib.sha256(raw).hexdigest()
def plan(sites, handoff, verification):
    result=prepare(handoff,sites)
    row=result["portfolio"]
    release=row["engineering_evidence"]
    status=release["status"]
    if status not in LEVELS:raise ValueError("No verified engineering result to write")
    # Independent reviewer assertion; never claim this tool performed source verification.
    required={"site_id":result["site_id"],"repository":row["repo"],"release_commit":release["commit"],"status":status,"evidence":release["evidence"],"research_commit":row["research_commit"],"standard_commit":row["standard_commit"]}
    if any(verification.get(k)!=v for k,v in required.items()) or verification.get("decision")!="VERIFIED":
        raise ValueError("Independent review must identify exact handoff and evidence")
    reviewer=verification.get("reviewer")
    if not isinstance(reviewer,str) or not reviewer.strip():raise ValueError("reviewer required")
    from datetime import datetime, timezone
    reviewed=datetime.fromisoformat(verification["reviewed_at"])
    if reviewed.tzinfo is None or reviewed>datetime.now(timezone.utc):raise ValueError("valid past review time required")
    new=copy.deepcopy(sites)
    item=next(s for s in new if s["id"]==row["existing_id"])
    if item.get("repo_mapping_conflict") or item.get("promotion_blocked") or item.get("lifecycle") in {"暂停","下线","已暂停","已下线"}:raise ValueError("site blocked or mapping conflicted")
    previous=item.get("factory_engineering")
    entry={"schema_version":1,**required,"reviewer":reviewer,"reviewed_at":verification["reviewed_at"]}
    if previous is not None:
        if previous==entry:return new,False
        if not isinstance(previous,dict) or previous.get("schema_version")!=1:raise ValueError("unknown prior engineering record")
        if previous.get("release_commit")==release["commit"] and LEVELS.get(previous.get("status"),99)>LEVELS[status]:raise ValueError("cannot regress state for the same release")
        old_time=datetime.fromisoformat(previous["reviewed_at"])
        if old_time.tzinfo is None or reviewed<=old_time:raise ValueError("stale review")
        # A different release may supersede only after review of its exact predecessor.
        if verification.get("supersedes")!=digest(json.dumps(previous,sort_keys=True,ensure_ascii=False).encode()):
            raise ValueError("prior engineering record changed; re-review")
    item["factory_engineering"]=entry
    return new,True

def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args],text=True).strip()
def ledger_file(root):
    root=root.resolve()
    if git(root,"rev-parse","--show-toplevel")!=str(root):raise ValueError("ledger repository root required")
    p=root/"config/sites.json"
    if p.parent.is_symlink() or p.is_symlink() or not p.is_file():raise ValueError("unsafe ledger path")
    return p
def apply(root, handoff, verification, expected_sha, expected_hash, write=False):
    path=ledger_file(root)
    if not SHA.fullmatch(expected_sha) or git(root,"rev-parse","HEAD")!=expected_sha:raise ValueError("ledger checkout SHA mismatch")
    if git(root,"status","--porcelain","--untracked-files=all"):raise ValueError("ledger checkout must be clean; put inputs outside repo")
    raw=path.read_bytes()
    if digest(raw)!=expected_hash:raise ValueError("ledger content changed")
    updated,changed=plan(json.loads(raw),handoff,verification)
    report={"status":"REVIEW_REQUIRED" if changed else "NO_CHANGE","site_id":handoff["site_id"],"base_sha":expected_sha,"base_sha256":expected_hash,"changed":changed,"field":"factory_engineering","limitations":"Reviewer assertion only; no automatic launch qualification or remote push"}
    if write and changed:
        if git(root,"branch","--show-current") in ("","main","master"):raise ValueError("use a separate review branch")
        # This is an isolated local checkout, not a shared network filesystem.
        if path.read_bytes()!=raw or git(root,"rev-parse","HEAD")!=expected_sha:raise ValueError("ledger changed after planning")
        out=(json.dumps(updated,ensure_ascii=False,indent=2)+"\n").encode()
        fd,temp=tempfile.mkstemp(prefix=".sites-",dir=path.parent)
        try:
            with os.fdopen(fd,"wb") as f:f.write(out)
            if path.read_bytes()!=raw:raise ValueError("ledger changed before replacement")
            os.replace(temp,path)
        finally:
            if os.path.exists(temp):os.unlink(temp)
        report["status"]="LOCAL_REVIEW_BRANCH_UPDATED"
        report["updated_sha256"]=digest(out)
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("ledger","handoff","verification"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--expected-sha",required=True);p.add_argument("--expected-hash",required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args()
    try:
        print(json.dumps(apply(a.ledger,json.loads(a.handoff.read_text()),json.loads(a.verification.read_text()),a.expected_sha,a.expected_hash,a.write),indent=2))
    except (ValueError,KeyError,TypeError,AttributeError,OSError,subprocess.CalledProcessError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
