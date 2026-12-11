# Production case 001 — Fusion audio workbench, 2026-12-11
Status: OWNER_APPROVED / DEPLOYED_HTTP_VERIFIED / INDEPENDENT_REVIEW_NOT_RUN. Not GOLD_APPROVED. This is a first-party production case, not an external frontier reference. Do not reuse the site's brand, palette or whole shell on unrelated tools. All evidence belongs to the audio product and its tested scope.

## Evidence
- [Rejected CSS refinement](https://github.com/garrison2025/Audio_Effects_Studio/commit/94995f1c28a3e12fa1456c495f70736947b6df96), [passing CI](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48724867679). Owner rejected insufficient visual change.
- [Three structural options and review](https://github.com/garrison2025/Audio_Effects_Studio/blob/1ad053c7c429ef7f75b4979285f1315095e8b22a/docs/qa/ui-v3-production-pilot.md): actual Signal, Sculpt, Flow; all had first-screen task issues.
- [Owner approval](https://github.com/garrison2025/Audio_Effects_Studio/blob/1ad053c7c429ef7f75b4979285f1315095e8b22a/docs/qa/fusion-owner-approval-2026-12-11.md): approved Fusion visual direction from tested a21e5e4. User later authorized production merge.
- [Public-build regression](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48736107104), artifact 16497025806, tested head 9f0678d4bb14b057ceca2ee439aec36c364f0316: 140 PNGs, 12 geometry cases, 46 actual exports (23 tools x 2 widths), 6 route transitions, zero recorded failures. [Chrome/Edge/PWA](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48736113595), [release lab](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48736113898), [extended matrix](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48736113612): success.
- [Merged PR90](https://github.com/garrison2025/Audio_Effects_Studio/pull/90), production commit 1ad053c7c429ef7f75b4979285f1315095e8b22a; rollback baseline 94800d1260bed761afb8ca20aeb19c615a890f6c.
- [Post-merge check](https://github.com/garrison2025/Audio_Effects_Studio/actions/runs/48737061607), [recorded live report](https://github.com/garrison2025/Audio_Effects_Studio/pull/90#issuecomment-7613524458), artifact 16496779769: 80/80 primary-host checks; 29 HTML and 44 runtime assets exact build parity; service worker matched; 8/8 permanent redirects and 48/48 crawler-UA HTTP probes. Not search indexing, actual crawler identity, or live browser interaction evidence.
- [Live product](https://slowedreverbtools.com/). Evidence dated above; website may change. CI artifacts expire; retain approved evidence under target project's evidence policy. No third-party imagery copied.

## What changed and why
| Failure | Correction | Transferable principle |
|---|---|---|
| Passing cosmetic CSS change rejected | Three structural task-complete alternatives | Actual owner acceptance and materiality, not automated aesthetic score |
| Long top chrome and tool rail push play below viewport | Compact source, full-width wave, immediate transport, on-demand library | Primary task outranks navigation and introductory marketing |
| Sculpt mobile play y=1606; Fusion corrected y=585 | Fit real play and two primary sliders within 390x900 | Measure entire control bottom, not just top; historical captures had different state/procedure, not controlled speed evidence |
| Desktop export below fold | Side-by-side quick settings/export | Use available width to complete the task |
| Analysis tools inherit generic waveform-first layout | Move existing analysis/result before waveform for 6 routes | Shared brand, distinct task compositions |
| Full-page capture toggles rail; one-pixel rounding | Stable disclosure state; explicit <=1px tolerance for capture drift only | Capture state and viewport before/after; never relax task threshold to pass |
| In-place navigation retains old composition | Recompute route task order; keep actual loaded audio, no duplicate controls | Test stateful transitions as well as isolated page loads |
| Quick navigation hidden; broad locator matches nested summaries | Restore accessible navigation; direct-child test selector | Fix real UX regression; distinguish runner errors from product defects; retain old assertions |
| Preview only passed | Activate selected design on normal URLs, test public build, verify deployed bytes | Separate design approval, implementation, release and deployment |
| Repeated minor styling after success | Freeze selected design, resolve only evidenced blockers | Stop cosmetic churn after approval and applicable acceptance |

Actual final homepage evidence: 1440x900 play bottom652, sliders bottom834, download bottom821; 390x900 play bottom629, sliders bottom865, download bottom1047. Mobile export requires scrolling; not a hidden failure. Six result-first routes began at approximately y325–343 desktop and y365 mobile in the earlier task-specific run; threshold y<500 is audio-specific. Do not impose these pixel values on all products.

## Limitations / unresolved gates
Owner-approved and deployed, same-agent scoped visual review, NOT independently certified. No claim of full 5/3/2 reference evidence, complete formal design-lock package, physical device/mic or independent listening signoff. Browser tests use synthetic fixtures and local builds; live parity supports deployment identity only. PWA rollback simulated, not actual Cloudflare rollback. No evidence of revenue, search indexing, ad approval or commercial GO. Do not use this historical exception to weaken existing required gates. Future projects must follow current release policy.
