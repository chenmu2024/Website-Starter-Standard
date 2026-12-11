# V4 engineering release scope

This is an engineering standard, not certification of any downstream site's commercial success or visual quality.

## Candidate evidence

At source d07c9e34b86cddced41f08b6c200732d18455266 the eight CI workflows passed: standard, factory, UI contracts, general browser, professional task fixture, 12-family lab, Pitch Detector and Tournament Bracket Maker. The real read-only pilots use pinned public product source, not full downstream adoption. 84 professional task tests were previously confirmed from actual logs; 288 lab screenshots were generated and 48 Chromium first-viewport states visually reviewed by the same agent, not independently approved. Subsequent mobile layout fixes passed three engines.

## Release qualification

Before marking the engineering standard STABLE: generated scaffold must preserve mandatory gates, lock all copied validators, reject incomplete evidence and canonical aliases, and execute copied tools; all eight current-head CI workflows must pass; review migration compatibility for existing projects. Do not mark a standard STABLE based solely on a green historical SHA. The final release decision must record the exact verified commit, known limits, and required follow-up. A stable engineering standard does not make every optional module or candidate UI asset production approved.

| Scope | Status and boundary |
|---|---|
| Scaffold/locked validators | CI regression; actual full downstream workflow and production acceptance remain separate |
| UI design families | Candidate labs, not GOLD; product-specific research, three alternatives and independent visual review still required |
| Domain task harness | Two real pinned read-only projects passed; not proof of physical devices, every route or every family |
| Ads | Verification planner, static checks and generic loader; disabled by default; actual provider/CMP/runtime review per site |
| Remote upgrades | Local/synthetic verification; explicit authorized draft PR only after STABLE, never auto-merge |
| Portfolio | Reviewed local writeback only, no automatic launch qualification or remote ledger write |
| Live acceptance | HTTP checker/opt-in workflow, actual deployment SHA and live browser test per website |
| SEO/GEO | Offline checks, not evidence of indexing, ranking, traffic or revenue |

No private ledger data, ad credentials, fixed paid infrastructure, scheduled remote upgrades, or deployment is introduced. Existing tools and workflows remain until a reviewed site-specific migration is ready. Record a separate production pilot and independent visual approval before claiming full factory adoption.

## RC2 compatibility correction
RC1 compatibility review identified managed-path symlinks resolving before validation and a historical-lock trust gap. RC2 rejects symlinks before path resolution and checks old locked bytes against the immutable original standard. Tests cover internal symlinks, traversal and a locally rewritten lock. Existing P1 seal and workflow must be migrated as a pair; older non-Factory sites remain manual adoption. No new optional feature introduced. Recheck all current-head CI before merge.

## V4.0 engineering release decision — 2026-12-11
RC2 executable source e2748199d8dd120c8c2ab787d79a76e440b8bf7e passed all eight current-head workflows. The final release metadata changes only version and documentation; full final-head CI and merge are still required before use as the published stable standard. Exact source evidence:

| Workflow | Run | Result |
|---|---|---|
| Factory engineering | [48753760023](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753760023) | 167 Python tests; 4 Node tests passed |
| Standard regression | [48753760027](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753760027) | PASS |
| UI contracts | [48753760082](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753760082) | PASS |
| General browser | [48753759976](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753759976) | PASS |
| Task fixture | [48753760005](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753760005) | PASS |
| UI family lab | [48753759956](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753759956) | 288 PNG containers; three engines |
| Pitch Detector | [48753759986](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753759986) | 48 passed |
| Tournament Bracket | [48753759988](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48753759988) | 36 passed |

Release qualification is for the engineering standard only. Independent visual approval, actual production acceptance, complete generated-project end-to-end deployment, authorized remote upgrade publication and real vendor-specific ad runtime verification remain unperformed. The stable label must not be used as website certification. Use only the merged and verified main release; never use an unmerged candidate branch as an authorized remote-upgrade source. No blanket upgrade or deployment. Freeze additional feature changes for this release.
