"""Prepare a local, reviewable managed-file refresh branch; no remote writes."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from adoption.check_lock import check, safe
from factory.scaffold import MANAGED

def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args],stderr=subprocess.PIPE).decode("utf-8").strip()
def clean(root):
    if git(root,"status","--porcelain","--untracked-files=all"): raise ValueError("checkout must be clean: "+str(root))
def digest(data):
    return hashlib.sha256(data).hexdigest()
def plan(project,upstream):
    clean(project);clean(upstream)
    if project.resolve()==upstream.resolve(): raise ValueError("separate project and upstream required")
    old=json.loads(safe(project,"standard-lock.json").read_text(encoding="utf-8"))
    status=check(project,upstream)
    if status["status"]!="PASS": raise ValueError("local changes or missing files: review before upgrading")
    sha=git(upstream,"rev-parse","HEAD")
    if sha==old["standard_commit"]: raise ValueError("already at this standard snapshot")
    if subprocess.run(["git","-C",str(upstream),"merge-base","--is-ancestor",old["standard_commit"],sha],capture_output=True).returncode:
        raise ValueError("old standard SHA is not an ancestor; obtain full trusted history")
    new_version=json.loads((upstream/"factory/standard.json").read_text(encoding="utf-8"))["version"]
    mapping={dst:src for src,dst in MANAGED.items()}
    if set(old["files"])-set(mapping): raise ValueError("managed file removed upstream; manual migration required")
    entries={};changes=[]
    for dst,src in sorted(mapping.items()):
        if dst in old["files"]:
            if old["files"][dst]["source"]!=src: raise ValueError("source mapping changed; manual migration required")
            original=subprocess.check_output(["git","-C",str(upstream),"show",old["standard_commit"]+":"+src])
            if digest(original)!=old["files"][dst]["sha256"]: raise ValueError("old lock does not match upstream source: "+dst)
        source=safe(upstream,src)
        if source.is_symlink() or not source.is_file(): raise ValueError("missing or unsafe upstream file: "+src)
        if not git(upstream,"ls-tree",sha,"--",src).startswith("100644 blob "): raise ValueError("upstream managed source is not a regular non-executable blob: "+src)
        raw=source.read_bytes()
        # Require content to agree with the immutable git blob, not a smudge filter.
        blob=subprocess.check_output(["git","-C",str(upstream),"show",sha+":"+src])
        if raw!=blob: raise ValueError("upstream checkout bytes differ from committed blob: "+src)
        target=safe(project,dst)
        if dst not in old["files"] and (target.exists() or target.is_symlink()):
            raise ValueError("new managed path collides with local file: "+dst)
        h=digest(raw)
        entries[dst]={"source":src,"sha256":h}
        if dst not in old["files"] or h!=old["files"][dst]["sha256"]:
            changes.append({"path":dst,"source":src,"change":"ADD" if dst not in old["files"] else "UPDATE","sha256":h})
    return {"schema_version":1,"status":"REVIEW_REQUIRED","project_head":git(project,"rev-parse","HEAD"),"from_standard":old["standard_commit"],"to_standard":sha,"changes":changes,"lock":{"schema_version":1,"standard_commit":sha,"standard_version":new_version,"files":entries},"limitations":["Managed-file snapshot only","Project-specific workflows, manifests, feature flags and design approvals require manual migration review","No product release or automatic merge"]}
def prepare(project,upstream,output,branch,report):
    if output.exists() or output.is_symlink(): raise ValueError("worktree destination must not exist")
    if not re.fullmatch(r"standard-refresh/[a-zA-Z0-9][a-zA-Z0-9._-]{0,70}",branch): raise ValueError("use standard-refresh/<name> branch")
    # Re-evaluate the complete plan before writing.
    if plan(project,upstream)!=report: raise ValueError("inputs changed after planning")
    git(project,"worktree","add","-b",branch,str(output.resolve()),report["project_head"])
    for row in report["changes"]:
        target=safe(output,row["path"]);target.parent.mkdir(parents=True,exist_ok=True)
        data=safe(upstream,row["source"]).read_bytes()
        if digest(data)!=row["sha256"]: raise ValueError("upstream changed during preparation")
        target.write_bytes(data)
    (output/"standard-lock.json").write_text(json.dumps(report["lock"],indent=2)+"\n",encoding="utf-8")
    # Separate worktree retains changes for explicit review/test/commit; original checkout untouched.
    if check(output)["status"]!="PASS": raise ValueError("prepared lock mismatch")
    return {"status":"LOCAL_BRANCH_PREPARED","branch":branch,"worktree":str(output.resolve()),"files_changed":len(report["changes"])+1,"next":"Review project-specific integration, run all QA, then explicitly commit/push/open PR"}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--project",type=Path,required=True);p.add_argument("--upstream",type=Path,default=ROOT)
    p.add_argument("--worktree",type=Path);p.add_argument("--branch");a=p.parse_args()
    try:
        report=plan(a.project,a.upstream)
        if bool(a.worktree)!=bool(a.branch): raise ValueError("worktree and branch must be supplied together")
        print(json.dumps(prepare(a.project,a.upstream,a.worktree,a.branch,report) if a.worktree else report,indent=2))
    except (OSError,ValueError,TypeError,KeyError,subprocess.CalledProcessError) as e: p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
