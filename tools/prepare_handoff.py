"""Produce a dry-run handoff matched to the existing private Portfolio ledger. Never publish or mutate."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
SHA=re.compile(r"[0-9a-f]{40}")
def origin(s):
    u=urlsplit(s)
    if u.scheme!="https" or not u.hostname or u.username or u.password or u.port or u.path not in ("","/") or u.query or u.fragment:
        raise ValueError("expected canonical HTTPS origin")
    return "https://"+u.hostname
def prepare(handoff,sites):
    if handoff.get("schema_version")!=1 or not isinstance(sites,list): raise ValueError("unsupported contract/ledger format")
    site_id=handoff["site_id"]
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9-]{1,63}",site_id): raise ValueError("invalid registered site ID")
    matches=[s for s in sites if s.get("id")==site_id]
    if len(matches)!=1: raise ValueError("site ID must already exist uniquely in Portfolio ledger")
    s=matches[0];repo=handoff["repository"];base=origin(handoff["production_origin"])
    if not re.fullmatch(r"[\w.-]+/[\w.-]+",repo) or repo.casefold()!=str(s.get("repo","")).casefold() or origin(s["url"])!=base or s.get("repo_mapping_verified") is not True:
        raise ValueError("site/repository/origin mismatch or mapping unverified")
    for k in ("research_commit","standard_commit"):
        if not SHA.fullmatch(handoff.get(k,"")): raise ValueError(k+" must be immutable SHA")
    release=handoff["release"];status=release["status"]
    if status not in {"NOT_RUN","IMPLEMENTED","CI_VERIFIED","PREVIEW_VERIFIED","PRODUCTION_VERIFIED"}: raise ValueError("invalid engineering state")
    if status!="NOT_RUN":
        if not SHA.fullmatch(release.get("commit") or "") or not str(release.get("evidence") or "").startswith("https://github.com/"+repo+"/"):
            raise ValueError("traceable commit and project GitHub evidence required")
    b=handoff["backlink_intake"]
    if b.get("status") not in {"awaiting_reports","partial","research_only"}: raise ValueError("Starter cannot certify submission readiness")
    competitors=b.get("competitor_urls");targets=b.get("canonical_targets")
    if not isinstance(competitors,list) or not isinstance(targets,list): raise ValueError("explicit backlink lists required")
    if len(set(competitors))!=len(competitors) or len(set(targets))!=len(targets): raise ValueError("duplicate URLs")
    for u in competitors+targets:
        p=urlsplit(u)
        if p.scheme!="https" or not p.hostname or p.username or p.password or p.query or p.fragment: raise ValueError("unsafe handoff URL")
    for u in targets:
        p=urlsplit(u)
        if p.netloc!=urlsplit(base).netloc: raise ValueError("target outside canonical origin")
    return {"schema_version":1,"status":"REVIEW_REQUIRED","site_id":site_id,"portfolio":{"existing_id":site_id,"repo":repo,"url":base+"/","engineering_evidence":release,"research_commit":handoff["research_commit"],"standard_commit":handoff["standard_commit"]},"backlink":{"site_id":site_id,"status":b["status"],"competitor_urls":competitors,"canonical_targets":targets,"release_state_for_record_only":status},"limitations":["Identity matched to supplied ledger snapshot only; release assertions and evidence must be independently verified","No ledger writes, no launch qualification, no submission authorization or backlink counting","No website acceptance prerequisite added to already screened submissions"]}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--handoff",type=Path,required=True);p.add_argument("--sites",type=Path,required=True);a=p.parse_args()
    try:
        read=lambda path:json.loads(path.read_text(encoding="utf-8"))
        print(json.dumps(prepare(read(a.handoff),read(a.sites)),indent=2,ensure_ascii=False))
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
