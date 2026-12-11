"""Bind CI reports to checkout identity; not a signature or aesthetic approval."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path
REPORTS={"seo.json","geo.json","playwright-report.json","task-report.json","visual-report.json","ui-contract.json","calculation.json","exports.json","release-summary.json"}
def seal(root,commit,run_id):
    if not re.fullmatch(r"[0-9a-f]{40}",commit) or not run_id: raise ValueError("checkout SHA and run identity required")
    summary=json.loads((root/"release-summary.json").read_text())
    if summary.get("status")!="PASS": raise ValueError("release summary did not pass")
    checks=summary.get("checks",[])
    if not isinstance(checks,list) or not checks: raise ValueError("empty release summary")
    required=[x for x in checks if x.get("required")]
    if not all(x.get("status")=="PASS" for x in required): raise ValueError("required evidence must pass")
    names={x["file"] for x in required}
    if not {"seo.json","geo.json","playwright-report.json"}.issubset(names): raise ValueError("missing core reports")
    names.add("release-summary.json")
    if not names.issubset(REPORTS): raise ValueError("unsupported required report")
    hashes={}
    for name in sorted(names):
        p=root/name
        if p.is_symlink() or not p.is_file(): raise ValueError("missing/unsafe report "+name)
        hashes[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return {"schema_version":1,"commit":commit,"run_id":run_id,"reports":hashes,"status":"CI_REPORTS_BOUND","limitations":"Not a signature, independent review, deployment or aesthetic approval"}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--evidence-dir",type=Path,default=Path("release-evidence"));p.add_argument("--expected-sha",required=True);p.add_argument("--run-id",required=True);a=p.parse_args()
    try:
        actual=subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()
        if actual!=a.expected_sha: raise ValueError("checkout SHA mismatch")
        report=seal(a.evidence_dir,actual,a.run_id)
        (a.evidence_dir/"ci-provenance.json").write_text(json.dumps(report,indent=2)+"\n")
    except (OSError,ValueError,KeyError,TypeError,subprocess.CalledProcessError) as e: p.exit(1,str(e)+"\n")
if __name__=="__main__": main()
