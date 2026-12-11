"""Manual exact-version live browser acceptance of reviewed local-only tasks."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import date,datetime,timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import build_opener,HTTPRedirectHandler,Request
try:
    from .validate_functional_quality import require,filled,file_hash,contract,matrix
except ImportError:
    from validate_functional_quality import require,filled,file_hash,contract,matrix

def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
def origin(value):
    p=urlsplit(value)
    require(p.scheme=="https" and p.hostname and p.netloc==p.hostname and p.path in ("","/") and not p.query and not p.fragment and not p.hostname.endswith((".pages.dev",".invalid",".test",".example",".localhost")),"canonical HTTPS production domain required")
    require(re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+",p.hostname) and not re.fullmatch(r"[0-9.]+",p.hostname),"named production host required")
    return "https://"+p.hostname
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        raise ValueError("version endpoint redirects")
def probe(base,sha):
    url=origin(base)+"/build-info.json"
    req=Request(url,headers={"Cache-Control":"no-cache","Accept":"application/json"})
    with build_opener(NoRedirect()).open(req,timeout=15) as r:
        require(r.status==200 and r.geturl()==url,"version response mismatch")
        raw=r.read(65537)
        require(len(raw)<=65536 and json.loads(raw).get("commit")==sha,"deployed SHA mismatch")
    return {"commit":sha,"url":url,"checked_at":datetime.now(timezone.utc).isoformat(),"response_sha256":hashlib.sha256(raw).hexdigest()}
def preflight(intake,plan,tasks,registry,approval,root,sha):
    base=origin(intake["production_origin"])
    require(re.fullmatch(r"[0-9a-f]{40}",sha),"exact commit required")
    require(plan.get("professional_schema")==1,"professional scope required")
    contract(plan,tasks,registry,root)
    require(plan["project"]==intake["site_id"] and plan["pack"]==intake["quality_pack"],"project/pack mismatch")
    require(set(tasks["critical_routes"])=={x["path"] for x in intake["routes"] if x["critical"]},"route mismatch")
    require(approval.get("schema_version")==1 and approval.get("decision")=="APPROVED" and approval.get("origin")==base and approval.get("project")==plan["project"],"specific live approval required")
    require(approval.get("task_sha256")==digest(tasks) and approval.get("plan_sha256")==digest(plan),"approval does not bind current tasks/plan")
    require(approval.get("reviewer")==plan["review"]["reviewer"] and date.fromisoformat(approval["date"])<=date.today(),"reviewer/date mismatch")
    require(file_hash(root,approval["artifact"])==approval.get("artifact_sha256"),"approval artifact mismatch")
    for key in ("local_only","synthetic_data_only","no_account_no_payment_no_submission","third_party_network_blocked"):
        require(approval.get(key) is True,"missing safety declaration: "+key)
    rows=approval["tasks"]
    require(len(rows)==len(tasks["tasks"]) and {r["id"] for r in rows}=={t["id"] for t in tasks["tasks"]},"every task must be reviewed")
    require(all(r.get("decision")=="SAFE_LOCAL_ONLY" and filled(r.get("reason")) for r in rows),"unsafe/unreviewed task")
    return base
def finish(base,sha,tasks,report,before,after,run_id):
    require(before.get("commit")==after.get("commit")==sha,"deployment changed")
    require(before.get("url")==after.get("url")==base+"/build-info.json","probe origin mismatch")
    require(filled(run_id),"run identifier required")
    count=matrix(report,tasks)
    return {"schema_version":1,"kind":"live-functional","status":"PASS","origin":base,"commit":sha,"run_id":run_id,"task_sha256":digest(tasks),"report_sha256":digest(report),"before":before,"after":after,"executed_tasks":count,"scope":"Restricted local-only production browser tasks; not physical device, ad, security or full release certification."}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("intake","plan","tasks","registry","approval"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--sha",required=True);p.add_argument("--run-id",required=True)
    a=p.parse_args()
    try:
        root=Path.cwd().resolve()
        require(subprocess.check_output(["git","rev-parse","HEAD"],text=True).strip()==a.sha,"checkout SHA mismatch")
        require(not subprocess.check_output(["git","status","--porcelain","--untracked-files=all"],text=True).strip(),"clean checkout required")
        load=lambda p:json.loads(p.read_text(encoding="utf8"))
        tasks=load(a.tasks);plan=load(a.plan)
        base=preflight(load(a.intake),plan,tasks,load(a.registry),load(a.approval),root,a.sha)
        out=root/"live-functional-evidence";out.mkdir()
        before=probe(base,a.sha)
        env={**os.environ,"QA_BASE_URL":base,"TASK_CONTRACT":str(a.tasks.resolve()),"TASK_LIVE_SAFE":"1","TASK_EXPECTED_SHA":a.sha,"TASK_CAPTURE_SCREENSHOTS":"1","TASK_REPORT_PATH":str(out/"task-report.json"),"TASK_RESULTS_DIR":str(out/"task-results")}
        binary=root/"node_modules/@playwright/test/cli.js"
        require(binary.is_file(),"locked Playwright dependency required")
        subprocess.run(["node",str(binary),"test","--config=playwright.task.config.ts"],env=env,check=True)
        after=probe(base,a.sha)
        r=finish(base,a.sha,tasks,load(out/"task-report.json"),before,after,a.run_id)
        (out/"live-functional.json").write_text(json.dumps(r,indent=2)+"\n",encoding="utf8")
        print(json.dumps(r,indent=2));return 0
    except (ValueError,KeyError,TypeError,AttributeError,OSError,subprocess.CalledProcessError,RecursionError) as e:
        print("LIVE FUNCTIONAL NOT VERIFIED: "+str(e),file=sys.stderr);return 1
if __name__=="__main__":raise SystemExit(main())
