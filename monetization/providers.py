"""Plan provider-specific ownership verification and audit static markup, never activate ads."""
import argparse
import hashlib
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

PROVIDERS={
 "adsense":{"placement":"head","formats":["display","auto"],"source":"https://support.google.com/adsense/answer/7584263?hl=en-GB"},
 "adsterra":{"placement":"before-body-end","formats":["social-bar"],"source":"https://adsterra.com/blog/publishers-guide-to-social-bar/"},
 "monetag":{"placement":"head","formats":["in-page-push","vignette-banner","onclick","push-notifications","multitag"],"source":"https://help.monetag.com/en/articles/6726318-how-do-i-get-started-as-a-publisher-paste-the-ad-tag-into-your-website"},
}
class Markup(HTMLParser):
    def __init__(self):
        super().__init__();self.in_head=False;self.in_body=False;self.meta=[];self.scripts=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=="head":self.in_head=True
        if tag=="body":self.in_body=True
        if tag=="meta":self.meta.append((self.in_head,a))
        if tag=="script" and a.get("src"):self.scripts.append(("head" if self.in_head else "body" if self.in_body else "other",a))
    def handle_endtag(self,tag):
        if tag=="head":self.in_head=False
        if tag=="body":self.in_body=False
def publisher_id(value):
    if not isinstance(value,str) or not re.fullmatch(r"ca-pub-[0-9]{16}",value) or len(set(value[7:]))==1:raise ValueError("supply actual owner-provided AdSense publisher ID, not a placeholder")
    return value
def ownership_plan(config,existing_ads_txt=""):
    provider=config.get("provider")
    if provider not in PROVIDERS:raise ValueError("unknown provider")
    hostname=config.get("hostname","")
    if not isinstance(hostname,str) or not re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]*[a-z0-9])?\.[a-z]{2,63}",hostname) or ".." in hostname or hostname.endswith((".pages.dev",".invalid",".example",".test",".localhost")) or hostname.startswith("www."):
        raise ValueError("explicit final canonical hostname required")
    if config.get("production") is not True or config.get("ownership_authorized") is not True:raise ValueError("production ownership verification must be authorized")
    if config.get("enabled") is not False:raise ValueError("verification-only plan requires ads disabled")
    result={"provider":provider,"hostname":hostname,"status":"REVIEW_REQUIRED","ad_runtime":"DISABLED","source":PROVIDERS[provider]["source"],"meta":None,"ads_txt":None,"manual_steps":[]}
    if provider=="adsense":
        pid=publisher_id(config.get("publisher_id"))
        line="google.com, "+pid[3:]+", DIRECT, f08c47fec0942fa0"
        # Preserve every existing entry; refuse conflicts rather than replace other sellers.
        for row in existing_ads_txt.splitlines():
            cols=[c.strip().lower() for c in row.split(",")]
            if len(cols)>=2 and cols[0]=="google.com" and cols[1]==pid[3:] and row.strip()!=line:raise ValueError("existing Google seller entry conflicts; review manually")
        result["meta"]={"name":"google-adsense-account","content":pid}
        result["ads_txt"]=existing_ads_txt if line in existing_ads_txt.splitlines() else existing_ads_txt.rstrip("\n")+("\n" if existing_ads_txt else "")+line+"\n"
        result["manual_steps"]=["Install exact meta in head and merge ads.txt on canonical site","Verify and request review in publisher dashboard","Configure certified CMP where required before actual ad serving"]
    elif provider=="monetag":
        # Preserve exact ownership token supplied by dashboard; do not guess a meta name.
        meta=config.get("verification_meta")
        if not isinstance(meta,dict) or set(meta)!={"name","content"} or not all(isinstance(v,str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,256}",v) for v in meta.values()) or any("REPLACE_ME" in v.upper() for v in meta.values()):raise ValueError("exact owner-supplied verification meta required")
        result["meta"]=meta
        result["manual_steps"]=["Place verification meta in head on production only","Use dashboard Verify; ownership verification is not an active zone"]
    else:
        result["manual_steps"]=["Register exact domain and select format in publisher dashboard","Wait for Approved; obtain actual site-specific script from dashboard"]
    return result
def check_runtime(config,html_text,preview=False):
    """Static evidence only. Exact vendor-provided script URLs must be reviewed; no execution."""
    provider=config.get("provider")
    if provider not in PROVIDERS:raise ValueError("unknown provider")
    p=Markup();p.feed(html_text)
    urls=config.get("reviewed_script_urls",[])
    if not isinstance(urls,list) or any(not isinstance(u,str) or urlsplit(u).scheme!="https" or not urlsplit(u).hostname or urlsplit(u).username or urlsplit(u).password or urlsplit(u).fragment for u in urls):raise ValueError("invalid reviewed vendor script URLs")
    if len(set(urls))!=len(urls):raise ValueError("duplicate configured script URLs")
    matches=[(pos,a) for pos,a in p.scripts if a["src"] in urls]
    issues=[]
    if preview or config.get("enabled") is not True:
        if matches:issues.append("reviewed ad script present in disabled/preview markup")
    else:
        format=config.get("format")
        if format not in PROVIDERS[provider]["formats"]:issues.append("format not reviewed by this adapter")
        if config.get("production") is not True or config.get("platform_approved") is not True or config.get("privacy_reviewed") is not True or config.get("placement_reviewed") is not True:issues.append("missing production/provider/privacy/placement approval")
        if not urls:issues.append("no actual reviewed script URL")
        if config.get("delivery")=="static-tag":
            if len(matches)!=len(urls) or len({a["src"] for _,a in matches})!=len(urls):issues.append("missing/duplicate reviewed static scripts")
            placement=PROVIDERS[provider]["placement"]
            if any(pos!=("head" if placement=="head" else "body") for pos,_ in matches):issues.append("wrong static script section")
            # Actual static ad tags require separate approved consent implementation.
            if config.get("consent_integration")!="provider-reviewed":issues.append("static tag requires reviewed provider consent integration")
        elif config.get("delivery")=="consent-loader":
            if matches:issues.append("consent-loaded scripts must not be embedded directly")
        else:issues.append("unknown delivery mode")
        if provider=="adsense" and config.get("cmp_reviewed") is not True:issues.append("AdSense CMP integration review missing")
        if provider=="monetag" and format in {"push-notifications","multitag"}:
            issues.append("worker-dependent formats require separate reviewed service worker and scope; not supported by generic adapter")
    return {"status":"FAIL" if issues else "STATIC_CHECK_COMPLETE","issues":issues,"matched_reviewed_scripts":len(matches),"limitations":"Checks exact configured external script URLs and section only; cannot detect hidden loaders, changed vendor behavior, consent, ad quality, actual placement immediately before body end, runtime approval or revenue."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("config",type=Path);p.add_argument("--ads-txt",type=Path);p.add_argument("--html",type=Path);p.add_argument("--preview",action="store_true");a=p.parse_args()
    try:
        c=json.loads(a.config.read_text(encoding="utf8"))
        r=check_runtime(c,a.html.read_text(encoding="utf8"),a.preview) if a.html else ownership_plan(c,a.ads_txt.read_text(encoding="utf8") if a.ads_txt else "")
        print(json.dumps(r,indent=2));return int(r["status"]=="FAIL")
    except (ValueError,KeyError,TypeError,AttributeError,OSError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":raise SystemExit(main())
