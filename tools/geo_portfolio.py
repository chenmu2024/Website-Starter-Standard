#!/usr/bin/env python3
"""Local multi-site GEO summary. No cross-market pooling or network access."""
import argparse
import json
from pathlib import Path


def summarize(manifest, root):
    root = Path(root).resolve()
    if not isinstance(manifest,dict) or manifest.get("version")!=1 or not isinstance(manifest.get("sites"),list) or not manifest["sites"]:
        raise ValueError("Nonempty version=1 portfolio required")
    result=[]
    seen=set()
    for site in manifest["sites"]:
        if not isinstance(site,dict) or not isinstance(site.get("id"),str) or not site["id"] or site["id"] in seen:
            raise ValueError("Unique site ID required")
        seen.add(site["id"])
        row={"id":site["id"],"domain":site.get("domain"),"next_action":site.get("next_action"),"review_date":site.get("review_date")}
        for name,allowed in (("audit",{"PASS","FAIL"}),("report",{"OBSERVED","NOT_RUN","FAIL"})):
            rel=site.get(name)
            if not isinstance(rel,str) or not rel or Path(rel).is_absolute():
                raise ValueError("Relative evidence path required")
            path=(root/rel).resolve()
            if not path.is_relative_to(root):
                raise ValueError("Evidence path escapes portfolio")
            if not path.is_file():
                row[name]={"status":"NOT_RUN"}
                continue
            try:
                evidence=json.loads(path.read_text(encoding="utf8"))
                if not isinstance(evidence,dict) or evidence.get("status") not in allowed:
                    raise ValueError("Invalid evidence status")
                row[name]={"status":evidence["status"],"groups":evidence.get("groups",[]) if name=="report" else []}
            except (OSError,ValueError) as exc:
                row[name]={"status":"FAIL","error":str(exc)}
        result.append(row)
    return {"sites":result,"scope":"Per-site evidence status; no missing data inferred as success or zero and no pooled visibility rates."}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    try:
        result=summarize(json.loads(a.manifest.read_text(encoding="utf8")),a.manifest.parent)
    except (OSError,ValueError) as exc:
        result={"error":str(exc)}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    return int("error" in result or any(s[x]["status"]=="FAIL" for s in result.get("sites",[]) for x in ("audit","report")))


if __name__=="__main__":
    raise SystemExit(main())
