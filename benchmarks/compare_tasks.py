"""Compare matched observed tasks; no aesthetic scores or invented competitor values."""
import argparse
import json
import math
import statistics
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
def check_url(s):
    p=urlsplit(s)
    return p.scheme=="https" and bool(p.hostname) and not p.username and not p.password
def compare(d):
    if d.get("schema_version")!=1: raise ValueError("schema_version 1 required")
    if not isinstance(d.get("task"),str) or not d["task"].strip() or not isinstance(d.get("input_id"),str) or not d["input_id"].strip(): raise ValueError("same task and input ID required")
    for k in ("viewport","environment","success_criterion","operator_protocol"):
        if not d.get(k): raise ValueError(k+" required")
    if not isinstance(d["viewport"],dict) or any(type(d["viewport"].get(k)) is not int or d["viewport"][k]<=0 for k in ("width","height")): raise ValueError("viewport dimensions required")
    sites=d.get("sites",[])
    if not isinstance(sites,list) or len(sites)<2 or sum(x.get("role")=="ours" for x in sites)!=1: raise ValueError("one ours and at least one competitor required")
    seen=set(); rows=[]
    for s in sites:
        url=s.get("url","")
        if not check_url(url) or url in seen or s.get("role") not in ("ours","competitor"): raise ValueError("distinct real HTTPS URLs and roles required")
        seen.add(url)
        trials=s.get("trials",[])
        if not isinstance(trials,list) or len(trials)<3: raise ValueError("at least 3 observed trials per site")
        times=[]; actions=[]; evidence=set(); successes=0
        for t in trials:
            if type(t.get("success")) is not bool or not isinstance(t.get("evidence"),str) or not t["evidence"].strip() or t["evidence"] in evidence or "REPLACE_ME" in t["evidence"]: raise ValueError("unique trial evidence and real outcome required")
            evidence.add(t["evidence"])
            date.fromisoformat(t["date"])
            if t["success"]:
                sec=t.get("seconds"); steps=t.get("actions")
                if type(sec) not in (float,int) or not math.isfinite(sec) or sec<=0 or type(steps) is not int or steps<0: raise ValueError("positive observed duration and nonnegative action count required")
                successes+=1;times.append(sec);actions.append(steps)
            elif not t.get("failure_reason"): raise ValueError("failed trial requires actual reason")
        rows.append({"url":url,"role":s["role"],"trials":len(trials),"successes":successes,"success_rate":successes/len(trials),"median_success_seconds":statistics.median(times) if times else None,"median_success_actions":statistics.median(actions) if actions else None})
    if len({x["trials"] for x in rows})!=1: raise ValueError("matched trial counts required")
    ours=next(x for x in rows if x["role"]=="ours")
    comparisons=[]
    for x in rows:
        if x["role"]!="competitor":continue
        comparable=ours["success_rate"]==x["success_rate"]==1
        comparisons.append({"competitor":x["url"],"success_rate_delta":ours["success_rate"]-x["success_rate"],"seconds_saved_median":x["median_success_seconds"]-ours["median_success_seconds"] if comparable else None,"actions_saved_median":x["median_success_actions"]-ours["median_success_actions"] if comparable else None,"comparison_note":"Matched successful trials only" if comparable else "Failure differences reported; speed comparison withheld"})
    return {"status":"OBSERVATION_SUMMARY","task":d["task"],"rows":rows,"comparisons":comparisons,"limitations":["Evidence references are assertions until inspected","Small sample, no statistical or aesthetic superiority claim","Do not infer commercial demand or rankings"]}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("input",type=Path);a=p.parse_args()
    try: print(json.dumps(compare(json.loads(a.input.read_text(encoding="utf8"))),indent=2))
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
