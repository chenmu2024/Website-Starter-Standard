# UI Release Evidence (Per Project/Release)

For major UI, attach the customized UI Engineering V2.0 evidence manifest, validator report, reviewed prototype selection, current frontier research, independent critic findings, and real screenshots. Missing evidence remains NOT RUN; automated completeness is not aesthetic certification. See `ui-engineering/qa/RELEASE-GATE.md`.

> Copy into each project or release record and fill with **observed facts**. This template is deliberately unfilled. `NOT RUN` is not `PASS`; a report without evidence does not certify an implementation.

## Identity and baseline

- Project / repository:
- Branch / commit SHA:
- Production or preview URL:
- Review date and reviewer:
- Page/route(s), visitor mode (Operate / Read / Persuade / Experience):
- Approved keywords, core task and business invariants confirmed:
- Applicable `DESIGN.md` version or reference:
- Before/after screenshots or recording references, if actually captured:
- Baseline route/SEO data checked and where recorded:
- Visual snapshot environment (runner OS/image, Playwright/browser version, approved route list, snapshot artifact and approval commit):

## Verification ledger

Use `PASS`, `FAIL`, `NOT RUN`, or `NOT APPLICABLE`. For PASS/FAIL, include a reproducible command or browser observation, viewport, route and date.

| Area | Status | Evidence (file/URL/command/result) | Issue/owner |
|---|---|---|---|
| Core user task, valid input to result | NOT RUN | | |
| Empty, invalid, extreme, error/loading/success states | NOT RUN | | |
| Mobile ~360/390px | NOT RUN | | |
| Tablet ~768px | NOT RUN | | |
| Small laptop ~1024px | NOT RUN | | |
| Desktop ~1440px | NOT RUN | | |
| Keyboard/focus/labels/contrast | NOT RUN | | |
| Touch/custom interaction where relevant | NOT RUN | | |
| Spanish/Portuguese Unicode and overflow, if relevant | NOT RUN | | |
| Chromium / Firefox / WebKit on all required routes | NOT RUN | | |
| Responsive viewport matrix 360/390/768/1024/1440 | NOT RUN | | |
| Visual baseline comparison (approved snapshot version) | NOT RUN | | |
| Browser runtime errors / broken visible images / accessible names | NOT RUN | | |
| CSV expected headers, row values, units and tolerance | NOT APPLICABLE | | |
| PDF extracted text, page count and page geometry | NOT APPLICABLE | | |
| SVG XML and viewBox / dimensions | NOT APPLICABLE | | |
| Multilingual hreflang self/return/group parity | NOT APPLICABLE | | |
| Unified release evidence report | NOT RUN | | |
| Design tokens/components and content fidelity | NOT RUN | | |
| Matched reference/render desktop+mobile (when approved reference exists) | NOT APPLICABLE | | |
| Working primary CTA and truthful claims/offer proof (Persuade/ad/comparison) | NOT APPLICABLE | | |
| Purposeful motion and repeated/interrupted interactions (changed UI) | NOT RUN | | |
| Reduced-motion and visible no-JS fallback (applicable animations) | NOT RUN | | |
| Offscreen/hidden-tab pause for continuous motion | NOT APPLICABLE | | |
| Build/type/lint/tests applicable | NOT RUN | | |
| Asset/link/navigation integrity | NOT RUN | | |
| LCP/INP/CLS lab measurements (label field separately) | NOT RUN | | |
| Source scanner `impeccable detect` (optional) | NOT RUN | | |
| Rendered-URL/browser scanner (optional) | NOT RUN | | |
| SEO/GEO nonregression (separate evidence file) | NOT RUN | | |
| Production deployment/user-task verification | NOT RUN | | |

## Optional tooling evidence

- Impeccable installed? (yes/no; by explicit approval only):
- Version + approved source/release:
- Hook installed/enabled? (default no):
- Scanner target/command/exit code (0 clean primary findings, 2 findings, 1 scan error):
- JSON/text output path or summary:
- False positives/brand-approved waivers with explanations:
- Browser/extension/Live used? If so where, permissions, capture evidence:
- Performance tool/environment, lab vs field data, tested device and viewport:
- Commands not executed and why:

## Optional conversion, reference and motion details

- Page source/intent, primary CTA or tool outcome and actual user flow:
- Material claims/price/guarantees/testimonials/client logo/comparisons, owner/source, checked date or `UNVERIFIED`:
- Source/reference capture, permission, viewport, device scale, browser, font/theme/state:
- Desktop/mobile rendered comparison, actual observed discrepancies, optional overlay/SSIM/PSNR:
- Motion purpose/implementation, animation states, accessibility, reduced-motion/no-JS result:
- Continuous loop visibility/background pause, repeated/interrupted input tests:
- Baseline and new actual mobile performance data (lab/field separately) or `NOT RUN`:
- Optional requested exports only: real MP4/GIF path, duration, frame rate, dimensions, command and seam/overflow checks:
- Waivers, remaining P0/P1 issues and decision:

## Findings and disposition

| ID | Severity P0/P1/P2/P3 | Route/component | Repro / evidence | Action / assignee | Status |
|---|---|---|---|---|---|
| | | | | | |

- P0 blockers unresolved:
- P1 blockers unresolved:
- P2 owner-approved deferrals:
- Known missing verification / constraints:
- Rollback plan if meaningful existing behavior changed:
- SEO/GEO release evidence link or artifact:

## Decision

- [ ] Core user tasks verified in real execution.
- [ ] Applicable P0/P1 defects are closed.
- [ ] Scope/keywords/routes/canonical/hreflang/analytics protected or explicitly owner-approved.
- [ ] Required visual/mobile/keyboard/production checks have evidence.
- [ ] `SEO-GEO-QUALITY-GATE.md` and required L1/L2 evidence remain satisfied where applicable.

**Decision:** PENDING (default) / ACCEPTED / BLOCKED

**Basis:** List actual results and any accepted limitations. Do not mark ACCEPTED while the main task/production verification or applicable blockers remain unverified.

## V4.1 lean evidence retention
See [artifact retention policy](ui-engineering/qa/ARTIFACT-RETENTION.md). Rejected prototype binaries and duplicate interim reports are not mandatory repository uploads. Preserve actual selection observations and all selected/current quality evidence. No extra PDF or ZIP required. This changes retention only; no waiver of design exploration or final gates.
