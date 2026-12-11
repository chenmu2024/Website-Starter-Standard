"""Generate guarded engineering files, not an implemented product or release."""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
SHA=re.compile(r"[0-9a-f]{40}")
FAMILIES=set("studio blueprint arena melody atlas classroom playground precision arcade canvas ledger codex".split())
MANAGED={
    **{f"tools/{n}.py":f"tools/{n}.py" for n in (
        "seo_audit","geo_audit","verify_deployment","compile_release_report",
        "validate_export_artifacts","validate_calculation_cases","validate_design_lock",
        "validate_art_direction","validate_ui_evidence","validate_task_layout","seal_release_evidence","validate_task_contract","validate_functional_quality","score_functional_quality","verify_live_functional")},
    "requirements-qa.txt":"requirements-qa.txt",
    "monetization/providers.py":"tools/monetization_provider.py",
    "quality-packs/registry.json":"tests/task-pack-registry.json",
    "templates/playwright/task.config.ts":"playwright.task.config.ts",
    "templates/playwright/task-contract.spec.ts":"tests/e2e/task-contract.spec.ts",
    "adoption/check_lock.py":"tools/check_standard_lock.py",
    "templates/playwright/playwright.config.ts":"playwright.config.ts",
    "templates/playwright/visual.config.ts":"playwright.visual.config.ts",
    "templates/playwright/site-quality.spec.ts":"tests/e2e/site-quality.spec.ts",
    "templates/playwright/visual-baseline.spec.ts":"tests/e2e/visual-baseline.spec.ts",
}
def require(ok,msg):
    if not ok: raise ValueError(msg)
def filled(x):
    return isinstance(x,str) and bool(x.strip()) and "REPLACE_ME" not in x
def validate(d):
    require(isinstance(d,dict) and d.get("schema_version")==1,"schema version 1 required")
    require(d.get("decision")=="GO","only approved GO accepted")
    require(re.fullmatch(r"[a-z0-9][a-z0-9-]{1,62}",d.get("site_id","")) is not None,"invalid site ID")
    a=d["approval"]; r=d["research"]
    require(filled(a.get("by")) and date.fromisoformat(a["date"])<=date.today(),"approval required")
    require(re.fullmatch(r"[\w.-]+/[\w.-]+",r.get("repository","")) is not None,"research repo required")
    require(SHA.fullmatch(r.get("commit","")) is not None,"research SHA required")
    require(filled(r.get("path")) and not Path(r["path"]).is_absolute() and ".." not in r["path"].split("/"),"research path required")
    for k in ("market","language","task"): require(filled(d.get(k)),k+" required")
    require(type(d.get("recurring_usd")) in (int,float) and d["recurring_usd"]==0,"zero recurring cost required")
    require(d.get("product_kind") in {"static","calculator"},"unsupported product kind")
    require(d.get("family") in FAMILIES,"unknown family")
    require(type(d.get("exports")) is bool,"explicit exports policy required")
    registry=json.loads((ROOT/"quality-packs/registry.json").read_text())
    require(d.get("quality_pack") in registry["packs"],"explicit domain quality pack required")
    require(d["product_kind"]!="calculator" or d["quality_pack"] in {"calculator","engineering"},"calculator requires numerical quality pack")
    o=urlsplit(d["production_origin"])
    require(o.scheme=="https" and o.hostname and re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,63}",o.netloc) and not o.hostname.endswith((".invalid",".test",".example")) and o.path in ("","/") and not o.query and not o.fragment,"real HTTPS origin required")
    routes=d["routes"]; seen=set(); intents=set()
    require(isinstance(routes,list) and routes,"routes required")
    for x in routes:
        p=x["path"]
        require(re.fullmatch(r"/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]*",p) is not None and not any(z in (".","..") for z in p.split("/")),"invalid route")
        require(p.rstrip("/") not in {v.rstrip("/") for v in seen},"duplicate canonical route (including trailing slash)")
        require(filled(x.get("intent")) and filled(x.get("keyword")),"intent and keyword required")
        i=x["intent"].strip().casefold()
        require(i not in intents,"duplicate primary intent")
        require(type(x.get("critical")) is bool and type(x.get("indexable")) is bool,"explicit route policy required")
        seen.add(p); intents.add(i)
    require("/" in seen and any(x["critical"] for x in routes) and any(x["indexable"] for x in routes),"homepage, critical and indexable routes required")
    return d
def dump(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
def copy(root,src,out,dst):
    p=out/dst; p.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(root/src,p)
def generate(d,output,source_sha,root=ROOT):
    validate(d)
    require(SHA.fullmatch(source_sha) is not None,"standard SHA required")
    require(not output.exists() and not output.is_symlink(),"refusing existing output")
    output.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        out=Path(temp)/"project"; out.mkdir()
        for src,dst in MANAGED.items(): copy(root,src,out,dst)
        dump(out/"standard-lock.json",{"schema_version":1,"standard_version":json.loads((root/"factory/standard.json").read_text())["version"],"standard_commit":source_sha,"files":{dst:{"source":src,"sha256":hashlib.sha256((out/dst).read_bytes()).hexdigest()} for src,dst in MANAGED.items()}})
        dump(out/"build-intake.json",d)
        # Disabled ownership template only: no network scripts copied into public assets.
        copy(root,"monetization/provider.example.json",out,"config/monetization.example.json")
        copy(root,"monetization/PROVIDERS.md",out,"docs/MONETIZATION.md")
        routes=[x["path"] for x in d["routes"]]; critical=[x["path"] for x in d["routes"] if x["critical"]]
        dump(out/"tests/indexation-policy.preview.json",{"mode":"preview","preview_noindex_via":"header","required_routes":routes})
        dump(out/"tests/indexation-policy.production.json",{"mode":"production","required_routes":routes,"indexable_routes":[x["path"] for x in d["routes"] if x["indexable"]]})
        manifest=json.loads((root/"templates/release-evidence/manifest.example.json").read_text())
        manifest["project"]=d["site_id"]
        for c in manifest["checks"]:
            if c["id"] in ("visual","ui-contract") or c["id"]=="calculation" and d["product_kind"]=="calculator" or c["id"]=="exports" and d["exports"]: c["required"]=True
        manifest["checks"].append({"id":"domain-tasks","type":"playwright","required":True,"file":"task-report.json"})
        manifest["checks"].append({"id":"functional-quality","type":"functional-quality","required":True,"file":"functional-quality.json"})
        dump(out/"tests/release-evidence-manifest.json",manifest)
        fqe=json.loads((root/"functional-quality/contract.example.json").read_text());fqe.update(project=d["site_id"],pack=d["quality_pack"],critical_routes=critical,professional_schema=1)
        pack=json.loads((root/"quality-packs/registry.json").read_text())["packs"][d["quality_pack"]]
        fqe["professional_checks"]=[{"id":x["id"],"disposition":"NOT_RUN","criterion":x["criterion"],"independent_basis":"","task_ids":[],"reviewer":"","basis_artifact":"","basis_sha256":""} for x in pack["professional_checks"]]
        dump(out/"tests/functional-quality.json",fqe)
        copy(root,"functional-quality/score-review.example.json",out,"tests/functional-score-review.example.json")
        copy(root,"functional-quality/live-approval.example.json",out,"tests/live-functional-approval.example.json")
        dump(out/"tests/task-contract.json",{"schema_version":1,"pack":d["quality_pack"],"critical_routes":critical,"tasks":[]})
        ui=json.loads((root/"ui-engineering/templates/ui-evidence.example.json").read_text());ui["critical_routes"]=critical
        dump(out/"tests/ui-evidence.json",ui)
        for src,dst in {"templates/geo/contract.example.json":"tests/geo-contract.json","ui-engineering/templates/design-lock.example.json":"tests/design-lock.json","ui-engineering/art-direction/ART-DIRECTION.example.json":"tests/art-direction.json"}.items(): copy(root,src,out,dst)
        if d["product_kind"]=="calculator": copy(root,"templates/calculations/cases.example.json",out,"tests/golden-cases.json")
        if d["exports"]: copy(root,"templates/exports/export-manifest.example.json",out,"tests/export-manifest.json")
        wf=(root/"templates/github-actions/website-browser-quality.yml").read_text()
        changes={"SEO_BASE_URL":d["production_origin"].rstrip("/"),"QA_ROUTES_JSON":json.dumps(routes),"QA_VISUAL_ROUTES_JSON":json.dumps(critical),"PRODUCT_KIND":d["product_kind"],"TASK_CONTRACT":"tests/task-contract.json","UI_EVIDENCE_STRICT":"1","FUNCTIONAL_QUALITY_PLAN":"tests/functional-quality.json"}
        if d["exports"]: changes["EXPORT_MANIFEST"]="tests/export-manifest.json"
        for k,v in changes.items():
            wf,n=re.subn(r"(?m)^      "+k+r": .*$",lambda _: "      "+k+": "+json.dumps(v),wf)
            require(n==1,"workflow key mismatch: "+k)
        p=out/".github/workflows/website-browser-quality.yml";p.parent.mkdir(parents=True);p.write_text(wf,encoding="utf-8")
        for name in ("website-auto-live","website-post-deploy","website-monthly-maintenance","website-live-functional"):
            copy(root,f"templates/github-actions/{name}.yml",out,f".github/workflows/{name}.yml")
        schedule=out/".github/workflows/website-monthly-maintenance.yml"
        n=int(hashlib.sha256(d["site_id"].encode()).hexdigest()[:8],16)
        schedule.write_text(schedule.read_text().replace("17 3 1 * *",f"{n%60} {n%24} {n%28+1} * *"),encoding="utf-8")
        dump(out/"factory-status.json",{"site_id":d["site_id"],"status":"SCAFFOLDED","release":"NOT_RUN","required_next":["Verify owner and research source","Implement actual app and locked npm dependencies","Complete PRD, UI design approval and project-specific task tests","Replace GEO and calculator/export examples","Configure build and runtime commands and reviewed visual baselines","Enable live gate only after deployment setup"]})
        (out/"README-FACTORY.md").write_text("# Engineering scaffold — NOT RELEASE READY\n\nRead factory-status.json. Complete all original Starter gates. No sample or intake assertion proves approval. Do not publish this scaffold. Project-specific workflows and manifests are not automatically overwritten.\n",encoding="utf-8")
        out.rename(output)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("intake",type=Path);p.add_argument("output",type=Path);a=p.parse_args()
    try:
        sha=subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip()
        require(not subprocess.check_output(["git","-C",str(ROOT),"status","--porcelain","--untracked-files=all"],text=True).strip(),"standard checkout must be clean")
        generate(json.loads(a.intake.read_text(encoding="utf-8")),a.output,sha)
    except (ValueError,TypeError,KeyError,OSError,AttributeError,subprocess.CalledProcessError) as e: p.exit(1,str(e)+"\n")
    print("SCAFFOLDED — not a release")
if __name__=="__main__": main()
