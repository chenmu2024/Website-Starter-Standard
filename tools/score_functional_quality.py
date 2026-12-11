"""Score reviewed feature observations and matched competitor tasks. Evidence assertions are not independently verified by code."""
import argparse
import json
import math
import re
from datetime import date
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlsplit
try:
    from .validate_functional_quality import require, filled, file_hash, evaluate
except ImportError:
    from validate_functional_quality import require, filled, file_hash, evaluate

WEIGHTS={"completeness":25,"correctness":25,"competition":20,"stability":15,"usability":10,"compatibility":5}
MANUAL=("completeness","correctness","stability","usability")
OUTCOMES={"PASS","FAIL","NOT_RUN"}
def evidence(row,root):
    require(filled(row.get("observed")),"actual observation or reason required")
    if row.get("outcome")!="NOT_RUN":
        require(file_hash(root,row["artifact"])==row.get("sha256"),"evidence hash mismatch")
    require(date.fromisoformat(row["date"])<=date.today(),"future observation date")
def https_url(value):
    p=urlsplit(value)
    require(p.scheme=="https" and p.hostname and not p.username and not p.password and not p.fragment,"valid HTTPS observation URL required")
    return p.hostname.removeprefix("www.").lower()
def score(plan,tasks,registry,root,browser,review):
    fqe=evaluate(plan,tasks,registry,root,browser)
    require(review.get("schema_version")==1 and review.get("project")==plan["project"],"score project mismatch")
    require(review.get("requirements_sha256")==plan["requirements_source"]["sha256"],"score requirement revision mismatch")
    require(review.get("reviewer")==plan["review"]["reviewer"] and filled(review.get("reviewer")),"reviewer must match approved independent reviewer assertion")
    require(review.get("review_status")=="REVIEWED","review not complete")
    require(file_hash(root,review["review_artifact"])==review.get("review_sha256"),"score review artifact mismatch")
    require(date.fromisoformat(review["date"])<=date.today(),"future review date")
    require(re.fullmatch(r"[0-9a-f]{40}",review.get("product_commit","")) is not None,"reviewed product SHA required")
    own=review["own_url"]; ownhost=https_url(own)
    competitors=review.get("competitors",[])
    require(isinstance(competitors,list) and 3<=len(competitors)<=5,"3–5 actual competitor URLs required")
    hosts=[https_url(x) for x in competitors]
    require(len(set(hosts))==len(hosts) and ownhost not in hosts,"distinct competitor hosts required")
    features={x["id"]:x for x in plan["features"]}
    expected={(fid,dimension) for fid in features for dimension in MANUAL}
    seen=set();values={k:[] for k in WEIGHTS};blockers=[];unknown=[];gaps=[]
    def record(dimension,fid,outcome,reason):
        values[dimension].append(outcome)
        if outcome=="NOT_RUN":unknown.append({"feature":fid,"dimension":dimension,"reason":reason})
        if features[fid]["priority"]=="required" and outcome!="PASS":blockers.append({"feature":fid,"dimension":dimension,"reason":reason})
    for row in review["observations"]:
        key=(row["feature"],row["dimension"])
        require(key in expected and key not in seen,"duplicate or unexpected feature observation")
        seen.add(key)
        require(row.get("outcome") in OUTCOMES and filled(row.get("criterion")),"explicit outcome and acceptance criterion required")
        evidence(row,root)
        record(key[1],key[0],row["outcome"],row["observed"])
    require(seen==expected,"every feature/dimension must be reviewed or explicitly NOT_RUN")
    seen=set()
    for row in review["comparisons"]:
        fid=row["feature"]
        require(fid in features and fid not in seen,"unexpected or duplicate competition feature")
        seen.add(fid)
        require(all(filled(row.get(k)) for k in ("input_id","criterion","protocol")),"matched input/criterion/protocol required")
        observations=row["sites"]
        require(isinstance(observations,list) and len(observations)==len(competitors)+1 and {x["url"] for x in observations}==set([own]+competitors),"matched observations for every comparison site required")
        for observation in observations:
            require(observation.get("outcome") in OUTCOMES and observation.get("input_id")==row["input_id"] and observation.get("criterion")==row["criterion"],"comparison not matched")
            evidence(observation,root)
        ours=next(x for x in observations if x["url"]==own)
        others=[x for x in observations if x["url"]!=own]
        outcome="NOT_RUN" if any(x["outcome"]=="NOT_RUN" for x in observations) else ours["outcome"]
        record("competition",fid,outcome,"matched feature task: "+ours["observed"])
        for x in others:
            if x["outcome"]=="PASS" and ours["outcome"]=="FAIL":
                gaps.append({"feature":fid,"competitor":x["url"],"required":features[fid]["priority"]=="required","observed":ours["observed"]})
    require(seen==set(features),"every feature needs a matched competitor comparison")
    for row in fqe["features"]:
        record("compatibility",row["id"],"PASS" if row["task_ids"] else "NOT_RUN","three engines × two widths; not physical device certification")
    # Defect list must be reviewed; empty means a reviewed no-known-defect assertion, not proof of zero defects.
    require(review.get("defects_reviewed") is True and isinstance(review.get("defects"),list),"review defect register")
    defect_ids=set()
    for d in review["defects"]:
        require(filled(d.get("id")) and d["id"] not in defect_ids and d.get("severity") in {"P0","P1","P2","P3"} and d.get("state") in {"OPEN","VERIFIED_FIXED"} and filled(d.get("description")),"invalid defect")
        defect_ids.add(d["id"])
        if d["state"]=="VERIFIED_FIXED":
            require(file_hash(root,d["retest_artifact"])==d.get("retest_sha256"),"fixed defect needs retest evidence")
        elif d["severity"] in {"P0","P1"}:blockers.append({"defect":d["id"],"reason":d["description"]})
    components={}
    total=Fraction()
    for k,weight in WEIGHTS.items():
        count=len(values[k]);passed=values[k].count("PASS");failed=values[k].count("FAIL");missing=values[k].count("NOT_RUN")
        require(count==len(features),"score denominator mismatch")
        part=Fraction(weight*passed,count)
        total+=part
        components[k]={"weight":weight,"passed":passed,"failed":failed,"not_run":missing,"points":None if missing else round(float(part),2)}
    # Exact fractions determine threshold; rounding is display only.
    numeric=None if unknown else round(float(total),2)
    status="BLOCKED" if blockers else "EVIDENCE_INCOMPLETE" if unknown else "PASS" if total>=90 else "BELOW_THRESHOLD"
    return {"schema_version":1,"kind":"functional-score","project":plan["project"],"product_commit":review["product_commit"],"status":status,"score":numeric,"classification":None if status!="PASS" else "EXCELLENT" if total>=95 else "ACCEPTABLE","dimensions":components,"unknown":unknown,"blockers":blockers,"competitive_gaps":gaps,"browser_matrix":fqe["executed_tasks"],"production_status":"NOT_EVALUATED","scope":"Reviewed matched feature tasks; no automatic claim of best-in-class, independently verified observations, or production acceptance."}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("plan","tasks","registry","browser","review"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."));p.add_argument("--output",type=Path)
    a=p.parse_args()
    try:
        load=lambda x:json.loads(x.read_text(encoding="utf8"))
        r=score(load(a.plan),load(a.tasks),load(a.registry),a.root,load(a.browser),load(a.review))
    except (ValueError,KeyError,TypeError,AttributeError,OSError,RecursionError) as e:r={"schema_version":1,"kind":"functional-score","status":"FAIL","score":None,"errors":[str(e)]}
    raw=json.dumps(r,ensure_ascii=False,indent=2)+"\n"
    if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(raw,encoding="utf8")
    print(raw,end="")
    return int(r["status"]!="PASS")
if __name__=="__main__":raise SystemExit(main())
