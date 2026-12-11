"""Validate declared task geometry from real browser measurements; no visual certification.
Measurements schema: {"schema_version":1,"commit":"<tested commit>","cases":[
 {"id":"example-desktop-result","width":1440,"height":900,"state":"result",
  "scroll_x":0,"scroll_y":0,"elements":[{"id":"primary-action","visible":true,
  "x":20,"y":40,"width":120,"height":44}]}]}.
Use actual viewport-relative bounding client rectangles. The runner is responsible for
settled state, visibility/occlusion and evidence provenance. This checks records only.
"""
import argparse
import json
import math
from pathlib import Path

def number(x):
    return type(x) in (int, float) and math.isfinite(x)

def indexed(items):
    if not isinstance(items, list) or not items:
        raise ValueError("expected nonempty list")
    out = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("expected object")
        key = item.get("id")
        if not isinstance(key, str) or not key.strip() or key in out:
            raise ValueError("missing or duplicate id")
        out[key] = item
    return out

def validate(contract, measurements):
    failures = []
    try:
        if contract.get("schema_version") != 1 or measurements.get("schema_version") != 1:
            raise ValueError("schema_version must be 1")
        commit = measurements.get("commit")
        if not isinstance(commit, str) or not commit.strip():
            raise ValueError("missing tested commit identifier")
        expected, actual = indexed(contract["cases"]), indexed(measurements["cases"])
        if expected.keys() != actual.keys():
            failures.append("case coverage mismatch")
        for key, case in expected.items():
            if key not in actual:
                continue
            m = actual[key]
            w,h = case["width"],case["height"]
            if not all(number(v) and v > 0 for v in (w,h)):
                raise ValueError("invalid viewport")
            if not isinstance(case["state"],str) or not case["state"].strip():
                raise ValueError("missing state")
            if (m.get("width"),m.get("height"),m.get("state")) != (w,h,case["state"]) or m.get("scroll_x") != 0 or m.get("scroll_y") != 0:
                failures.append(key+": viewport/state/scroll mismatch")
            specs, rects = indexed(case["elements"]), indexed(m["elements"])
            if specs.keys() != rects.keys():
                failures.append(key+": element coverage mismatch")
            for eid,spec in specs.items():
                if eid not in rects:
                    continue
                r=rects[eid]
                x,y,rw,rh=(r.get(n) for n in ("x","y","width","height"))
                prefix=key+"/"+eid
                if r.get("visible") is not True or not all(number(v) for v in (x,y,rw,rh)) or rw<=0 or rh<=0:
                    failures.append(prefix+": invalid or invisible rectangle")
                    continue
                if spec["rule"] == "within-viewport":
                    ok=x>=0 and y>=0 and x+rw<=w and y+rh<=h
                elif spec["rule"] == "starts-before":
                    limit=spec["max_top"]
                    if not number(limit) or not 0<limit<=h:
                        raise ValueError("invalid max_top")
                    ok=x>=0 and x+rw<=w and 0<=y<limit
                else:
                    raise ValueError("unknown rule")
                if not ok:
                    failures.append(prefix+": task geometry outside declared bounds")
    except (AttributeError,KeyError,ValueError,TypeError) as e:
        failures.append("invalid contract or measurements: "+str(e))
    return {"status":"PASS" if not failures else "FAIL","scope":"record consistency and declared task geometry only","failures":failures}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--contract",type=Path,required=True)
    p.add_argument("--measurements",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    try:
        report=validate(json.loads(a.contract.read_text(encoding="utf8")),json.loads(a.measurements.read_text(encoding="utf8")))
    except (OSError,ValueError) as e:
        report={"status":"FAIL","scope":"record validation only","failures":[str(e)]}
    a.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
    return 0 if report["status"]=="PASS" else 1
if __name__=="__main__":
    raise SystemExit(main())
