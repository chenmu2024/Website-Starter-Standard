#!/usr/bin/env python3
"""Summarize manually captured GEO observations, never query AI platforms."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

PROMPT_FIELDS = "run_id,prompt_id,tested_at,market,language,platform,model,search_mode,intent_type,exact_prompt,status,brand_mentioned,own_domain_cited,own_cited_urls,external_cited_urls,competitors,recommendation,evidence_ref,notes".split(",")
DISTRIBUTION_FIELDS = "id,channel,community_or_publisher,audience_reason,contribution,target_url,owner_approval,disclosure,cost,currency,status,submitted_at,submission_url,published_at,publication_url,verification_date,evidence_ref,notes".split(",")
METRIC_FIELDS = "period_start,period_end,platform,market,language,intent_type,metric,eligible_n,numerator,value,unit,status,source_report,landing_page,attribution_limit,evidence_ref,notes".split(",")
REFERRERS = {"chatgpt.com":"ChatGPT","chat.openai.com":"ChatGPT","perplexity.ai":"Perplexity","www.perplexity.ai":"Perplexity","gemini.google.com":"Gemini","claude.ai":"Claude","copilot.microsoft.com":"Copilot"}


def host(url):
    try:
        p = urlsplit(url)
        return p.hostname.lower().rstrip(".") if p.scheme in ("http","https") and p.hostname and not p.username and not p.password else None
    except ValueError:
        return None


def classify_referrer(url):
    return REFERRERS.get(host(url), "unattributed" if not url else "other_or_unknown")


def rows(path, fields):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != fields:
            raise ValueError(f"Unexpected CSV header: {path}")
        result = []
        for line, row in enumerate(reader, 2):
            if None in row or any(v is None for v in row.values()):
                raise ValueError(f"Malformed row {line}: {path}")
            result.append({k:v.strip() for k,v in row.items()})
        return result


def unique(items, key):
    values = [r[key] for r in items]
    if any(not v for v in values) or len(set(values)) != len(values):
        raise ValueError(f"Missing or duplicate {key}")


def split(value):
    return [v.strip() for v in value.split(";") if v.strip()]


def rate(n, d):
    return round(n/d, 6) if d else None


def summarize(prompt_rows, own_hosts):
    own = {x.lower().rstrip(".") for x in own_hosts}
    if not own or any(not x or host("https://"+x) != x or "/" in x for x in own):
        raise ValueError("Explicit own host names required")
    unique(prompt_rows,"run_id")
    groups = defaultdict(list)
    prompt_text = {}
    for r in prompt_rows:
        if not all(r[k] for k in ("prompt_id","tested_at","market","language","platform","model","search_mode","exact_prompt")):
            raise ValueError("Missing prompt metadata: "+r["run_id"])
        when = datetime.fromisoformat(r["tested_at"].replace("Z","+00:00"))
        if when.tzinfo is None:
            raise ValueError("Timestamp must include offset")
        if r["intent_type"] not in {"brand","non-brand"} or r["status"] not in {"completed","invalid","not_run"}:
            raise ValueError("Invalid intent/status")
        identity = (r["prompt_id"],r["market"],r["language"])
        value = (r["exact_prompt"],r["intent_type"])
        if identity in prompt_text and prompt_text[identity] != value:
            raise ValueError("Stable prompt ID reused for changed prompt")
        prompt_text[identity] = value
        if r["status"] == "completed":
            if not r["evidence_ref"] or any(r[k] not in {"yes","no","unknown"} for k in ("brand_mentioned","own_domain_cited")):
                raise ValueError("Completed observation requires evidence and explicit flags")
            urls = split(r["own_cited_urls"])
            external = split(r["external_cited_urls"])
            if any(host(u) not in own for u in urls) or any(not host(u) or host(u) in own for u in external):
                raise ValueError("Citation URL host conflicts with own/external classification")
            if (r["own_domain_cited"] == "yes") != bool(urls):
                raise ValueError("Own citation flag/link mismatch")
        key = (r["tested_at"][:10], r["platform"],r["model"],r["market"],r["language"],r["search_mode"],r["intent_type"])
        groups[key].append(r)
    output = []
    for key, group in sorted(groups.items()):
        complete = [r for r in group if r["status"] == "completed"]
        known_m = [r for r in complete if r["brand_mentioned"] != "unknown"]
        known_c = [r for r in complete if r["own_domain_cited"] != "unknown"]
        m = sum(r["brand_mentioned"]=="yes" for r in known_m)
        c = sum(r["own_domain_cited"]=="yes" for r in known_c)
        domains = Counter(h for r in complete for h in {host(u) for u in split(r["external_cited_urls"])})
        competitors = Counter(n for r in complete for n in set(split(r["competitors"])))
        output.append(dict(zip(("date","platform","model","market","language","search_mode","intent_type"),key)) | {
            "runs":len(group),"completed":len(complete),"invalid":sum(r["status"]=="invalid" for r in group),"not_run":sum(r["status"]=="not_run" for r in group),
            "completed_prompt_ids":sorted({r["prompt_id"] for r in complete}),
            "mention_numerator":m,"mention_denominator":len(known_m),"mention_rate":rate(m,len(known_m)),
            "citation_numerator":c,"citation_denominator":len(known_c),"citation_rate":rate(c,len(known_c)),
            "external_domain_run_counts":dict(domains.most_common()),"competitor_run_counts":dict(competitors.most_common())})
    return {"status":"OBSERVED" if any(g["completed"] for g in output) else "NOT_RUN","groups":output,
            "scope":"Daily platform/model/market/language/search-mode/intent cohorts. Unknown flags excluded per metric; compare only matching panels and settings. No causal or population inference."}


def build_report(prompt_file, distribution_file, metrics_file, own_hosts):
    data = summarize(rows(prompt_file,PROMPT_FIELDS),own_hosts)
    distribution = rows(distribution_file,DISTRIBUTION_FIELDS)
    unique(distribution,"id")
    for r in distribution:
        if r["status"] not in {"planned","submitted","published","rejected","withdrawn","not_run"}:
            raise ValueError("Invalid distribution status")
        if r["status"]=="published" and not (host(r["publication_url"]) and r["published_at"] and r["evidence_ref"]):
            raise ValueError("Published contribution requires URL, date and evidence")
    metrics = rows(metrics_file,METRIC_FIELDS)
    for r in metrics:
        if r["status"] not in {"observed","not_run"}:
            raise ValueError("Metric status must be observed or not_run")
        if r["status"]=="not_run" and any(r[k] for k in ("value","numerator","eligible_n")):
            raise ValueError("Unmeasured metric cannot contain numeric values")
        if r["status"]=="observed" and not all(r[k] for k in ("period_start","period_end","metric","value","unit","source_report","attribution_limit","evidence_ref")):
            raise ValueError("Observed metric lacks provenance")
    data["distribution_status_counts"] = dict(Counter(r["status"] for r in distribution))
    data["metrics"] = metrics
    return data


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--logs",type=Path,required=True)
    p.add_argument("--own-host",action="append",required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    try:
        result=build_report(a.logs/"prompt-observations.csv",a.logs/"distribution-log.csv",a.logs/"metrics-log.csv",a.own_host)
    except (OSError,ValueError) as exc:
        result={"status":"FAIL","error":str(exc)}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    return int(result["status"]=="FAIL")


if __name__=="__main__":
    raise SystemExit(main())
