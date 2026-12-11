"""Inventory real lab captures; never promote candidates to approved visual assets."""
import argparse
import hashlib
import json
import re
from pathlib import Path
try:
    from .validate_ui_evidence import png_size
except ImportError:
    from validate_ui_evidence import png_size

BATCHES={
    "full-page":["studio","blueprint","arena"],
    "full-page-batch002":["melody","atlas","classroom","playground"],
    "full-page-batch003":["precision","arcade","canvas","ledger","codex"],
}
def sha(data): return hashlib.sha256(data).hexdigest()
def compile_inventory(root,source,engine,commit):
    if engine not in ("chromium","firefox","webkit") or not re.fullmatch(r"[0-9a-f]{40}",commit):
        raise ValueError("invalid engine or commit")
    assets=[]
    for batch,families in BATCHES.items():
        for family in families:
            src=source/"ui-engineering/prototypes/full-page"/(family+".html")
            captures=[]
            for width in (1440,390):
                for motion in ("no-preference","reduce"):
                    for state in ("initial","result"):
                        relative=f"{batch}/{family}-{width}-{motion}-{state}.png"
                        path=root/relative
                        if path.is_symlink() or not path.is_file(): raise ValueError("missing capture "+relative)
                        raw=path.read_bytes()
                        w,h=png_size(raw)
                        if w!=width or h<400: raise ValueError("unexpected capture dimensions "+relative)
                        captures.append({"file":relative,"width":w,"height":h,"motion":motion,"state":state,"sha256":sha(raw)})
            assets.append({"family":family,"source":src.relative_to(source).as_posix(),"source_sha256":sha(src.read_bytes()),"captures":captures,"status":"LAB_CAPTURED","visual_review":"NOT_RUN","production_approved":False})
    return {"schema_version":1,"engine":engine,"commit":commit,"status":"LAB_EVIDENCE_COMPLETE","assets":assets,"capture_count":sum(len(a["captures"]) for a in assets),"limitations":"Lab-only screenshots and task state checks; no independent visual review or downstream production approval. Repeated reduced-motion static images may legitimately be identical."}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path("release-evidence"));p.add_argument("--source",type=Path,default=Path("."));p.add_argument("--engine",required=True);p.add_argument("--commit",required=True);p.add_argument("--output",type=Path,required=True);a=p.parse_args()
    try:
        report=compile_inventory(a.root,a.source,a.engine,a.commit)
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
        print(f"{len(report['assets'])} candidate families, {report['capture_count']} verified PNG containers; visual review NOT_RUN")
    except (OSError,ValueError,TypeError) as e:p.exit(1,str(e)+"\n")
if __name__=="__main__":main()
