"""Validate scenario coverage and browser task definitions; does not run the browser."""
import argparse
import json
import re
from pathlib import Path
ACTIONS={"click","fill","select","press","check","uncheck","reload","upload","assert_text","assert_value","assert_visible","assert_enabled","assert_count"}
ASSERTIONS={x for x in ACTIONS if x.startswith("assert_")}
VALUE_ACTIONS={"fill","select","press","upload","assert_text","assert_value","assert_count"}
def check(data,registry,critical_routes=None):
    errors=[]
    def need(ok,msg):
        if not ok: errors.append(msg)
    if not isinstance(data,dict) or data.get("schema_version")!=1: return ["schema_version 1 required"]
    pack=registry.get("packs",{}).get(data.get("pack"))
    if not pack: return ["unknown domain pack"]
    routes=data.get("critical_routes")
    if not isinstance(routes,list) or not routes or any(not isinstance(r,str) or not re.fullmatch(r"/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]*",r) or any(p in (".","..") for p in r.split("/")) for r in routes): return ["invalid critical routes"]
    if critical_routes is not None: need(set(routes)==set(critical_routes),"critical routes must match project UI intake")
    need(len(set(routes))==len(routes),"duplicate critical route")
    tasks=data.get("tasks")
    if not isinstance(tasks,list) or not tasks: return errors+["tasks required"]
    seen=set(); covered=set(); scenarios=set()
    for t in tasks:
        if not isinstance(t,dict): errors.append("invalid task");continue
        tid=t.get("id"); route=t.get("route"); scenario=t.get("scenario")
        if not isinstance(tid,str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,63}",tid) or tid in seen:
            errors.append("invalid or duplicate task ID");continue
        seen.add(tid)
        need(isinstance(route,str) and route in routes,tid+": route not in critical routes")
        need(isinstance(scenario,str) and scenario in pack["required_scenarios"],tid+": unknown scenario")
        basis=t.get("expected_basis")
        need(isinstance(basis,str) and bool(basis.strip()) and "REPLACE_ME" not in basis,tid+": independent expected basis required")
        steps=t.get("steps")
        if not isinstance(steps,list) or not steps: errors.append(tid+": steps required");continue
        action_seen=False; assertion_seen=False
        for i,s in enumerate(steps):
            label=f"{tid} step {i+1}"
            if not isinstance(s,dict) or s.get("action") not in ACTIONS: errors.append(label+": unsupported action");continue
            a=s["action"]
            if a!="reload": need(isinstance(s.get("selector"),str) and bool(s["selector"].strip()),label+": selector required")
            if a in VALUE_ACTIONS:
                v=s.get("value")
                if a=="assert_count": need(type(v) is int and v>=0,label+": nonnegative count required")
                else: need(isinstance(v,str) and "REPLACE_ME" not in v,label+": string value required")
                if a=="upload": need(isinstance(v,str) and re.fullmatch(r"tests/fixtures/[A-Za-z0-9_.-]+",v) is not None and v.split("/")[-1] not in (".",".."),label+": fixture path required")
            if a in ASSERTIONS:
                if action_seen: assertion_seen=True
            else: action_seen=True
        need(action_seen and assertion_seen and isinstance(steps[-1],dict) and steps[-1].get("action") in ASSERTIONS,tid+": real action followed by terminal assertion required")
        if isinstance(route,str): covered.add(route)
        if isinstance(scenario,str): scenarios.add(scenario)
    need(set(routes)<=covered,"every critical route needs a task")
    need(set(pack["required_scenarios"])<=scenarios,"missing required domain scenarios: "+", ".join(sorted(set(pack["required_scenarios"])-scenarios)))
    return errors
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--contract",type=Path,required=True);p.add_argument("--registry",type=Path,required=True);p.add_argument("--ui-evidence",type=Path)
    a=p.parse_args()
    try:
        load=lambda path:json.loads(path.read_text(encoding="utf-8"))
        critical=load(a.ui_evidence)["critical_routes"] if a.ui_evidence else None
        errors=check(load(a.contract),load(a.registry),critical)
    except (ValueError,TypeError,KeyError,AttributeError,OSError) as e: errors=[str(e)]
    print(json.dumps({"status":"FAIL" if errors else "PASS","errors":errors,"meaning":"contract coverage only; browser execution separate"}))
    return int(bool(errors))
if __name__=="__main__": raise SystemExit(main())
