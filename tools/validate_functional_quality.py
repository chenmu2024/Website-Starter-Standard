"""Trace approved requirements to exact executed tasks. No fabricated product-quality scores."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from datetime import date
from urllib.parse import urlsplit
try:
    from .validate_task_contract import check as check_tasks
except ImportError:
    from validate_task_contract import check as check_tasks

SHA=re.compile(r"[0-9a-f]{64}")
ENGINES=("chromium","firefox","webkit")
WIDTHS=(390,1440)
def require(ok,msg):
    if not ok:raise ValueError(msg)
def filled(x):
    return isinstance(x,str) and bool(x.strip()) and "REPLACE_ME" not in x and "TODO" not in x
def file_hash(root,name):
    require(isinstance(name,str) and name and not Path(name).is_absolute() and "\\" not in name and all(p not in {"",".",".."} for p in name.split("/")),"unsafe evidence path")
    p=root.resolve()
    for part in name.split("/"):
        p=p/part;require(not p.is_symlink(),"symlink evidence path")
    require(p.is_file() and p.resolve().is_relative_to(root.resolve()),"missing evidence "+name)
    return hashlib.sha256(p.read_bytes()).hexdigest()
def review(d,root):
    source=d["requirements_source"]
    require(filled(source.get("path")) and SHA.fullmatch(source.get("sha256","")) and file_hash(root,source["path"])==source["sha256"],"approved requirement document hash mismatch")
    a=d["review"]
    require(a.get("decision")=="APPROVED" and filled(a.get("author")) and filled(a.get("reviewer")) and a["author"].strip().casefold()!=a["reviewer"].strip().casefold(),"distinct author and reviewer assertions required")
    require(date.fromisoformat(a["date"])<=date.today(),"invalid review date")
    require(SHA.fullmatch(a.get("approval_sha256","")) and file_hash(root,a["approval_path"])==a["approval_sha256"],"approval artifact hash mismatch")

def professional_review(plan,tasks,registry,root):
    pack=registry["packs"][tasks["pack"]]
    checks=pack.get("professional_checks")
    require(isinstance(checks,list) and bool(checks),"professional check registry required")
    expected={x["id"]:x for x in checks}
    rows=plan.get("professional_checks",[])
    require(isinstance(rows,list),"professional checks required")
    seen=set();by_task={t["id"]:t for t in tasks["tasks"]}
    for row in rows:
        cid=row.get("id")
        require(cid in expected and cid not in seen,"unknown/duplicate professional check")
        seen.add(cid)
        disposition=row.get("disposition")
        require(disposition in {"REQUIRED","NOT_APPLICABLE"},"unreviewed professional check: "+cid)
        require(filled(row.get("criterion")) and filled(row.get("independent_basis")),"professional criterion and independent basis required: "+cid)
        ids=row.get("task_ids",[])
        require(isinstance(ids,list) and len(ids)==len(set(ids)) and set(ids)<=set(by_task),"unknown professional task")
        if disposition=="REQUIRED":
            require(bool(ids) and expected[cid]["scenario"] in {by_task[i]["scenario"] for i in ids},"professional scenario not mapped: "+cid)
            require(row.get("reviewer")==plan["review"]["reviewer"],"professional scope reviewer mismatch")
        else:
            require(not ids and filled(row.get("reason")) and row.get("reviewer")==plan["review"]["reviewer"],"explicit independent scope review required for N/A")
            # Cannot waive a domain's existing required scenario or fundamental correctness via this field.
            require(expected[cid]["scenario"] not in pack["required_scenarios"],"mandatory domain check cannot be waived: "+cid)
        require(file_hash(root,row["basis_artifact"])==row.get("basis_sha256"),"professional basis artifact hash mismatch: "+cid)
    require(seen==set(expected),"missing professional check: "+", ".join(sorted(set(expected)-seen)))
    return sorted(seen)

def contract(plan,tasks,registry,root):
    require(plan.get("schema_version")==1 and filled(plan.get("project")),"functional contract version/project required")
    review(plan,root)
    errors=check_tasks(tasks,registry)
    require(not errors,"invalid domain tasks: "+"; ".join(errors))
    require(plan.get("pack")==tasks["pack"],"functional pack mismatch")
    require(set(plan.get("critical_routes",[]))==set(tasks["critical_routes"]),"critical route mismatch")
    by_task={x["id"]:x for x in tasks["tasks"]}
    features=plan.get("features",[])
    require(isinstance(features,list) and features,"complete feature inventory required")
    ids=set();mapped=set();required=0;rows=[]
    for f in features:
        fid=f.get("id")
        require(isinstance(fid,str) and re.fullmatch(r"[A-Z][A-Z0-9-]{1,63}",fid) and fid not in ids,"unique feature ID required")
        ids.add(fid)
        require(filled(f.get("name")) and filled(f.get("source_section")) and filled(f.get("independent_basis")),"feature, PRD section and independently derived basis required: "+fid)
        require(f.get("priority") in {"required","optional"},"explicit feature priority required")
        if f["priority"]=="required":required+=1
        task_ids=f.get("task_ids",[])
        require(isinstance(task_ids,list) and len(set(task_ids))==len(task_ids) and set(task_ids)<=set(by_task),"unknown/duplicate mapped tasks: "+fid)
        scenarios=f.get("required_scenarios",[])
        require(isinstance(scenarios,list) and len(set(scenarios))==len(scenarios) and set(scenarios)<=set(registry["packs"][tasks["pack"]]["required_scenarios"]),"invalid feature scenarios: "+fid)
        if f["priority"]=="required":
            require(bool(task_ids) and bool(scenarios),"required feature must map tasks and scenarios: "+fid)
        require(set(scenarios)<={by_task[t]["scenario"] for t in task_ids},"uncovered feature scenarios: "+fid)
        mapped.update(task_ids)
        rows.append({"id":fid,"priority":f["priority"],"task_ids":task_ids,"coverage":"MAPPED" if task_ids else "NOT_RUN"})
    require(required>0 and mapped==set(by_task),"required features and mapping for every task required")
    if plan.get("professional_schema")==1:
        professional_review(plan,tasks,registry,root)
    return rows

def matrix(report,tasks):
    require(isinstance(report,dict) and report.get("errors")==[],"browser execution errors or missing report")
    expected={(t["id"]+" "+str(w),e) for t in tasks["tasks"] for w in WIDTHS for e in ENGINES}
    seen=set()
    def walk(suites):
        for suite in suites:
            for spec in suite.get("specs",[]):
                for test in spec.get("tests",[]):
                    key=(spec.get("title"),test.get("projectName"))
                    require(key in expected and key not in seen,"unexpected/duplicate task result "+str(key))
                    results=test.get("results",[])
                    require(test.get("status")=="expected" and test.get("expectedStatus")=="passed" and len(results)==1 and results[0].get("status")=="passed","failed/skipped/flaky task "+str(key))
                    seen.add(key)
            walk(suite.get("suites",[]))
    walk(report.get("suites",[]))
    require(seen==expected,"missing executed task/browser/viewport: "+str(sorted(expected-seen)[:10]))
    stats=report.get("stats",{})
    require(stats.get("expected")==len(expected) and all(stats.get(k)==0 for k in ("unexpected","flaky","skipped")),"browser stats mismatch")
    return len(seen)

def evaluate(plan,tasks,registry,root,report=None):
    rows=contract(plan,tasks,registry,root)
    executed=matrix(report,tasks) if report is not None else 0
    return {"schema_version":1,"kind":"functional-quality","status":"PASS" if report is not None else "CONTRACT_READY","features":rows,"required_features":sum(x["priority"]=="required" for x in rows),"executed_tasks":executed,"expected_tasks":len(tasks["tasks"])*6,"errors":[],"scope":"Requirement mapping and exact browser matrix only; reviewer assertions are not proof of independent review, complete inventory, competitive parity or production acceptance."}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("plan","tasks","registry"):p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--require-professional",action="store_true");p.add_argument("--root",type=Path,default=Path("."));p.add_argument("--report",type=Path);p.add_argument("--output",type=Path)
    a=p.parse_args()
    try:
        load=lambda path:json.loads(path.read_text(encoding="utf8"))
        plan=load(a.plan)
        if a.require_professional:require(plan.get("professional_schema")==1,"professional scope required")
        r=evaluate(plan,load(a.tasks),load(a.registry),a.root,load(a.report) if a.report else None)
    except (ValueError,KeyError,TypeError,AttributeError,OSError,RecursionError) as e:r={"schema_version":1,"kind":"functional-quality","status":"FAIL","errors":[str(e)]}
    raw=json.dumps(r,ensure_ascii=False,indent=2)+"\n"
    if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(raw,encoding="utf8")
    print(raw,end="")
    return int(r["status"]=="FAIL")
if __name__=="__main__":raise SystemExit(main())
