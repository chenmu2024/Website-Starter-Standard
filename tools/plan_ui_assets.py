"""Select candidate UI assets from explicit task capabilities. No implementation or approval."""
import argparse
import hashlib
import json
import re
from pathlib import Path

REGISTRY = "ui-engineering/assets/SELECTION-REGISTRY.json"
REFERENCES = "ui-engineering/assets/registry.json"

def load(root, name):
    return json.loads((root / name).read_text(encoding="utf8"))

def artifact(root, name):
    p = (root / name).resolve()
    if Path(name).is_absolute() or not p.is_relative_to(root) or not p.is_file():
        raise ValueError("Unsafe or missing asset: " + name)
    return {"path":name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}

def plan(root, brief):
    root = root.resolve()
    if not isinstance(brief, dict):
        raise ValueError("brief must be an object")
    for k in ("project","task","audience","family","scope","intake_reference"):
        if not isinstance(brief.get(k), str) or not brief[k].strip():
            raise ValueError(k + " required")
    if brief["scope"] not in ("new-site","major-ui"):
        raise ValueError("Use only for new-site or major-ui; narrow maintenance is not a redesign")
    r=load(root,REGISTRY)
    f=next((x for x in r["families"] if x["family"]==brief["family"]),None)
    if f is None:
        raise ValueError("Unknown explicit family")
    requested=brief.get("capabilities")
    if not isinstance(requested,list) or not requested or any(not isinstance(x,str) for x in requested):
        raise ValueError("Explicit nonempty capability list required")
    if len(requested)!=len(set(requested)):
        raise ValueError("Duplicate capability")
    if set(requested)-r["capabilities"].keys():
        raise ValueError("Unknown capability: "+", ".join(sorted(set(requested)-r["capabilities"].keys())))
    refs=load(root,REFERENCES)
    sources=[{"id":x["id"],"name":x.get("name",x["id"]),"url":x["url"],"status":x.get("status","UNVERIFIED"),"use":"Discovery only; conduct actual task-state research"} for x in refs["reference_candidates"] if x.get("family")==f["family"]]
    modules=[]
    for m in r["modules"]:
        matching=[x for x in requested if x in m["capabilities"]]
        if matching:
            modules.append({"id":m["id"],"matches":matching,"files":[artifact(root,p) for p in m["files"]],"guide":artifact(root,m["guide"]),"limits":m["limits"],"decision":"REVIEW_BEFORE_ADOPTION"})
    return {"schema_version":1,"status":"CANDIDATE_PLAN_NOT_APPROVED","input":brief,
            "registry":artifact(root,REGISTRY),"reference_registry":artifact(root,REFERENCES),
            "design_principle":f["principle"],"family_suggestions_not_scope":[x for x in f["suggested_capabilities"] if x not in requested],
            "reference_leads":sources,"reference_gap": "No same-family lead in registry; research required" if not sources else "All leads require current task-state research; no approval inferred",
            "visual_starters":[artifact(root,f[k]) for k in ("example","visual_registry","candidate_mark")],
            "required_briefs":[artifact(root,"ui-engineering/art-direction/ART-DIRECTION.example.json"),artifact(root,"ui-engineering/templates/design-lock.example.json"),artifact(root,"ui-engineering/templates/ui-evidence.example.json")],
            "selected_modules":modules,"task_acceptance":{x:r["capabilities"][x]["acceptance"] for x in requested},
            "gates":[{"requirement":x,"status":"NOT RUN"} for x in r["gates"]],
            "limits":["No new route, commercial approval, visual approval or production deployment inferred.","No palette, mark, prototype shell or source code automatically applied to target site.","Select and review portable modules; do not copy demo pages to production.","Missing domain capability implementation stays explicit. Preserve SEO, task correctness and cost constraints."]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--brief",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument("--output",type=Path)
    a=p.parse_args()
    try:
        result=plan(a.root,json.loads(a.brief.read_text(encoding="utf8")))
        content=json.dumps(result,indent=2,ensure_ascii=False)+"\n"
        if a.output:
            # Never overwrite an existing project decision record.
            with a.output.open("x",encoding="utf8") as out:
                out.write(content)
        else:
            print(content,end="")
    except (OSError,ValueError,TypeError,KeyError) as e:
        p.exit(1,"Asset plan failed: "+str(e)+"\n")

if __name__=="__main__":
    main()
