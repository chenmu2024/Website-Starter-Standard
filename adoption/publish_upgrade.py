"""Explicit, opt-in GitHub draft PR publisher for a previously prepared managed-file refresh."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from adoption.prepare_upgrade import git, clean, plan
from adoption.check_lock import check, safe

REPO=re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
SHA=re.compile(r"[0-9a-f]{40}")
BRANCH=re.compile(r"standard-refresh/[A-Za-z0-9][A-Za-z0-9._-]{0,70}")

def policy_check(policy,repo,base,sha):
    if policy.get("schema_version")!=1 or policy.get("upstream_commit")!=sha:
        raise ValueError("explicit pinned standard authorization required")
    allowed=policy.get("targets",[])
    if not isinstance(allowed,list) or sum(x.get("repository")==repo and x.get("base")==base for x in allowed)!=1:
        raise ValueError("target repository/base not authorized")
    if not REPO.fullmatch(repo) or base not in {"main","master"} or not SHA.fullmatch(sha):
        raise ValueError("invalid target identity")

def validate(project,upstream,policy,repo,base,branch):
    if not BRANCH.fullmatch(branch): raise ValueError("invalid refresh branch")
    clean(project);clean(upstream)
    upstream_sha=git(upstream,"rev-parse","HEAD")
    policy_check(policy,repo,base,upstream_sha)
    std=json.loads((upstream/"factory/standard.json").read_text(encoding="utf-8"))
    if std.get("status")!="STABLE": raise ValueError("only STABLE standards may be published remotely")
    if git(project,"branch","--show-current")!=branch: raise ValueError("must be on prepared refresh branch")
    head=git(project,"rev-parse","HEAD")
    parents=git(project,"rev-list","--parents","-n","1",head).split()
    if len(parents)!=2: raise ValueError("refresh must be one non-merge commit")
    parent=parents[1]
    lock=json.loads(safe(project,"standard-lock.json").read_text(encoding="utf-8"))
    before=json.loads(git(project,"show",parent+":standard-lock.json"))
    if lock.get("standard_commit")!=upstream_sha or lock.get("standard_version")!=std["version"]: raise ValueError("lock must match approved stable upstream")
    if subprocess.run(["git","-C",str(upstream),"merge-base","--is-ancestor",before["standard_commit"],upstream_sha],capture_output=True).returncode:
        raise ValueError("old standard not in upstream history")
    if check(project)["status"]!="PASS": raise ValueError("managed file hash mismatch")
    from factory.scaffold import MANAGED
    mapping={dst:src for src,dst in MANAGED.items()}
    if set(lock["files"])!=set(mapping) or set(before["files"])-set(mapping): raise ValueError("managed paths mismatch")
    for path,entry in lock["files"].items():
        src=mapping[path]
        if entry["source"]!=src: raise ValueError("changed managed source mapping")
        original=before["files"].get(path)
        if original and original["source"]!=src: raise ValueError("old source mapping changed")
        import hashlib
        if not git(upstream,"ls-tree",upstream_sha,"--",src).startswith("100644 blob "): raise ValueError("nonregular upstream source")
        blob=subprocess.check_output(["git","-C",str(upstream),"show",upstream_sha+":"+src])
        if hashlib.sha256(blob).hexdigest()!=entry["sha256"]: raise ValueError("content differs from trusted upstream")
        if original:
            original_blob=subprocess.check_output(["git","-C",str(upstream),"show",before["standard_commit"]+":"+src])
            if hashlib.sha256(original_blob).hexdigest()!=original["sha256"]: raise ValueError("old lock differs from trusted source")
            previous=subprocess.check_output(["git","-C",str(project),"show",parent+":"+path])
            if hashlib.sha256(previous).hexdigest()!=original["sha256"]: raise ValueError("base managed file was locally modified")
        elif subprocess.run(["git","-C",str(project),"cat-file","-e",parent+":"+path],capture_output=True).returncode==0:
            raise ValueError("new managed path collides with prior file")
    changed=set(filter(None,git(project,"diff","--name-only","-z",parent,head).split("\x00")))
    if not changed or "standard-lock.json" not in changed or changed-set(mapping)-{"standard-lock.json"}: raise ValueError("refresh includes unmanaged changes")
    # Reject symlinks and executable mode changes in the published managed tree.
    for path in changed:
        entry=git(project,"ls-tree",head,"--",path)
        if not entry.startswith("100644 blob "): raise ValueError("non-regular or removed managed file: "+path)
    return {"status":"DRAFT_PR_PLAN","repository":repo,"base":base,"branch":branch,"base_sha":parent,"head_sha":head,"standard_commit":upstream_sha,"standard_version":std["version"],"paths":sorted(changed)}

def remote_sha(project,url,ref):
    lines=git(project,"ls-remote",url,ref).splitlines()
    if not lines:return None
    if len(lines)!=1:raise ValueError("ambiguous remote ref")
    sha,actual=lines[0].split()
    if actual!=ref or not SHA.fullmatch(sha):raise ValueError("unexpected remote ref")
    return sha

def publish(project,report):
    repo=report["repository"];base=report["base"];branch=report["branch"]
    url="https://github.com/"+repo+".git"
    if remote_sha(project,url,"refs/heads/"+base)!=report["base_sha"]: raise ValueError("remote base moved; rebuild refresh")
    if remote_sha(project,url,"refs/heads/"+branch) is not None: raise ValueError("remote refresh branch exists; review or resume manually")
    # Push only the authorized new branch, never main, never force.
    git(project,"push",url,report["head_sha"]+":refs/heads/"+branch)
    body="Managed-file snapshot refresh to "+report["standard_version"]+" ("+report["standard_commit"]+"). Review project-specific workflows and contracts; run all existing QA. No deployment or full adoption implied. Never auto-merge."
    result=subprocess.run(["gh","pr","create","--repo",repo,"--base",base,"--head",branch,"--draft","--title","chore: refresh Website Factory standard "+report["standard_version"],"--body",body],capture_output=True,text=True)
    if result.returncode: raise ValueError("refresh branch pushed; draft PR creation failed. Inspect that branch; do not repeat blindly.")
    return {**report,"status":"DRAFT_PR_CREATED","pr_url":result.stdout.strip()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("project","upstream","policy"):p.add_argument("--"+arg,type=Path,required=True)
    for arg in ("repo","base","branch"):p.add_argument("--"+arg,required=True)
    p.add_argument("--publish",action="store_true")
    a=p.parse_args()
    try:
        report=validate(a.project,a.upstream,json.loads(a.policy.read_text()),a.repo,a.base,a.branch)
        print(json.dumps(publish(a.project,report) if a.publish else report,indent=2))
    except (OSError,ValueError,TypeError,KeyError,AttributeError,subprocess.CalledProcessError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
