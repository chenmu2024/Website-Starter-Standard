# Website Project Agent Rules

**Delivery priority (V4.1):** Follow [risk-based release gates](RELEASE-GATE-POLICY.md). No duplicate evidence, arbitrary score or external-platform outcome may block development/preview or a safe technically complete launch. Actual required quality and truthful release-state evidence remain mandatory. Use proportionate affected-scope checks; do not add another approval or checklist.

These rules are mandatory for every website created from this starter.

**Role boundary:** this repository implements and validates websites. For new free ad-supported Google SEO tools and major pivots into that model, [Traffic-Site-Playbook](https://github.com/chenmu2024/Traffic-Site-Playbook) owns market research, keyword selection, SERP competitiveness, non-brand traffic evidence and GO decisions. Use [gefei-seo](https://github.com/chenmu2024/gefei-seo) for other opportunities and existing-site SEO expansion within the owner-approved scope. Always read `BUILD-INTAKE-CONTRACT.md` for new projects and major expansions. Do not treat a guessed keyword or unverified SEO metric as an approved build requirement. An existing site's urgent repair is not blocked by missing research paperwork.

## 1. Required build order

Do not start page-level UI implementation until the following are complete:

1. User task, site goal, permitted cost and implementation scope understood; for new opportunities and pivots, obtain the approved handoff from the research source assigned in `BUILD-INTAKE-CONTRACT.md`.
2. Read `BUILD-INTAKE-CONTRACT.md`; lock explicitly approved keywords, site scope, existing traffic-critical routes and non-negotiable behaviors. Mark unknown metrics as UNVERIFIED; do not imply research approval.
3. Implement the approved search intent→canonical-page map; resolve any implementation conflict through the owner rather than silently creating competing SEO pages.
4. For new UI or substantial redesign, start design work with current global frontier UI research, then competitor functional/task research; compare three runnable high-fidelity prototypes. Follow [UI Engineering V3.0](ui-engineering/README.md).
5. Full project PRD and information architecture completed.
6. Project-specific `DESIGN.md` completed, including a page-type design read and the task-first controls from `TASTE-UI-PROTOCOL.md`.
7. `SEO-GEO-PROJECT-BRIEF.md` completed with keyword/intent ownership, indexation, sources, entities, schema, and international rules.
8. Applicable SEO/GEO, programmatic SEO, and international architecture from `SEO-GEO-QUALITY-GATE.md` defined.
9. Design tokens and reusable base components defined.

For new sites and major UI, generate the task-led candidate asset plan from the approved scope using [asset selection](ui-engineering/assets/ASSET-SELECTION.md), before project prototypes. Review selected/rejected modules in DESIGN.md; do not adopt an entire candidate shell or inferred capabilities. For major UI, freeze the selected runnable prototype, DESIGN.md and token assets using `ui-engineering/DESIGN-LOCK.md` before production route implementation. A rejected or unreviewed direction cannot be accepted. Reopen the lock on meaningful visual changes; require a real independent reviewer or owner review, never a second label for the same agent.

Then implement the complete planned site, responsive behavior, SEO/GEO, QA, deployment, and production verification.

## 2. DESIGN.md is mandatory

Every project MUST have a project-specific `DESIGN.md` before UI development begins.

The design system must be derived from product context, target users, search intent, brand positioning, and the current frontier research (at least five real products across three domains, two analogous tasks; select the most relevant 2–4 for detailed design decisions). `VoltAgent/awesome-design-md` is a required reference source during design research when applicable, but no site may directly clone a single brand's visual identity.

The design system must define at minimum: visual theme, semantic colors, typography, spacing, grid/layout, radii, core components and states, elevation, responsive behavior, media/icon rules, motion, accessibility, design guardrails, and AI implementation notes.

Read `TASTE-UI-PROTOCOL.md` and `IMPECCABLE-UI-QUALITY-GATE.md` before UI creation or redesign. Its Taste Skill-derived principles are selective, contextual guidance, **not** a mandate to install a Skill, generate images for every change, add heavy motion, enforce specific fonts, or replace the site's existing stack.

## 3. Design-system enforcement

- All pages and components must follow `DESIGN.md`.
- Do not introduce arbitrary colors, radii, spacing, shadows, gradients, glow, blur, glassmorphism, or typography.
- Reuse existing tokens/components first.
- If the visual language must change, update `DESIGN.md` first, then implementation.
- Marketing, tool, content, and utility pages may differ in density but must share one recognizable system.
- Avoid generic AI-SaaS aesthetics unless the product genuinely requires them.
- Apply the `TASTE-UI-PROTOCOL.md` sequence: design read → context-sensitive visual system → implement → multi-viewport visual/user-task review.
- For existing sites, follow scan → diagnose → preserve → fix → verify. Do not silently alter approved keywords, routes, analytics events, form field names/order, brand, navigation labels, legal text, or working calculations.
- For generators, converters, calculators, and games, the core interaction and results path take priority over cinematic heroes, scroll effects, and decorative marketing sections.
- Image-to-code is optional when fidelity matters and real source images/tools exist; never ship fake controls or claim a screenshot was compared unless it was.

## 3A. UI quality gate and verification evidence

- For new sites/major UI redesigns apply `ui-engineering/qa/RELEASE-GATE.md`, actual screenshot review and `tools/validate_ui_evidence.py`; missing required evidence or independent review blocks full UI acceptance. Scope narrow repairs proportionately; preserve all approved requirements.

- Apply the **review process** in `IMPECCABLE-UI-QUALITY-GATE.md` to meaningful new or modified UI; Impeccable software installation itself is **not** mandatory.
- Classify the visitor goal **per surface**: Operate (tool/workspace), Read (article/help), Persuade (marketing), Experience (showcase). A tool's landing page and its interactive workspace may have different priorities.
- For relevant changes, inspect accessibility, functional states, narrow viewports, keyboard/touch, actual long/invalid inputs, Spanish/Portuguese localization and text overflow, visual cohesion, and real measured performance when available.
- Diagnose before editing; record observed issues and severity. Treat P0/P1 blocking defects as release blockers; a clean heuristic detector output does **not** override a broken user task or SEO regression.
- Record test evidence in `UI-RELEASE-EVIDENCE.md` for a release, with `PASS`, `FAIL`, `NOT RUN`, or `NOT APPLICABLE`. Never claim scanner, browser, Lighthouse, responsive or manual checks ran when they did not.
- Optional CLI, downloaded binaries, provider hooks, extension permissions, and Live mode require explicit opt-in after reviewing version, cost, security, and edit behavior. Never silently install, update, enable or invoke an edit-blocking Hook.
- Validate in a bounded batch rather than looping indefinitely on cosmetic details. Follow existing protected keywords, URLs, canonical/hreflang, analytics, calculations and brand constraints.

## 3B. Conversion, motion-first and reference fidelity

- Classify each page/surface as Operate, Read, Persuade or Experience. Use intent-specific conversion design on SaaS/marketing/ad/comparison pages; **do not** force a marketing funnel onto an SEO tool page.
- For Persuade pages, map traffic source, approved offer, primary CTA and destination, user objections, real product demonstration and verifiable proof before producing polished copy. Price, trial, guarantee, performance, testimonial, logo and competitor claims require source/owner/date. Unsupported claims are `UNVERIFIED`, never invented or published as established facts.
- **Motion-first, performance-protected:** proactively implement purposeful, refined motion whenever it improves interaction, comprehension, visual hierarchy or the product experience **without** harming the main task, accessibility, crawlability or measured performance. Tools and games are not motion-free by default; ordinary native animation does not require separate owner approval.
- Prefer CSS, SVG, Canvas, JavaScript and browser Web Animations API. Use third-party animation packages only when justified by licensing, already installed stack and performance. No paid API, server or database is required for ordinary animation.
- Use static/no-JS and `prefers-reduced-motion` fallbacks; no essential text/control hidden until JavaScript fires. Pause ongoing offscreen/hidden-tab motion, avoid layout shifts, degraded input responsiveness and unstable focus. Profile performance-intensive filters.
- `MOTION-SHOWCASE-PROTOCOL.md` covers **optional** complex Figma animation, promotional loops and explicitly requested MP4/GIF export. Regular animated sites do not require videos.
- If there is an approved visual reference, capture matched desktop/mobile reference and rendered images; optional overlay/SSIM/PSNR are diagnostics, never a substitute for functional QA. Record `NOT RUN` for unperformed verification.
- Source of truth remains explicit owner constraints, existing `DESIGN.md`, SEO/GEO gates and protected keywords/URLs/tool logic. Never blindly follow a third-party Skill's absolute design bans.

## 4. SEO / GEO quality gate is mandatory

Read and apply `SEO-GEO-QUALITY-GATE.md` before changing routes, templates, metadata, structured data, multilingual architecture, programmatic pages, or indexation behavior. Apply `TRUST-AND-STRUCTURED-DATA-GATE.md` when building or editing calculators, tool explanations, entity/schema data, privacy/terms/author pages, and when reviewing third-party GEO reports. Assess actual page type and evidence, not a vendor score.

- Preserve explicitly approved core keywords. Do not silently replace, merge, translate, or rewrite them.
- Never fabricate keyword metrics, SERP data, traffic, backlinks, citations, or indexation status.
- Map one primary intent to one canonical destination.
- Maintain crawlable initial content, heading hierarchy, canonical URLs, robots directives, sitemap coverage, internal linking, valid structured data, and real 404 behavior.
- Programmatic pages must provide standalone value and meaningful differentiation; do not mass-publish name/keyword swaps.
- Multilingual sites must pass canonical/hreflang and localization checks.
- GEO work must improve extractability, evidence, clarity, originality, and usefulness; it must not create near-duplicate "AI keyword" pages.
- Read and apply `GEO-GROWTH-STANDARD.md` for new websites, major SEO/GEO upgrades and relevant maintenance. Complete task/canonical and proof-asset mapping, source provenance, legitimate external-distribution plan and AI measurement plan; record in the project brief and release evidence. Use `templates/geo/` or equivalent; for new sites/major GEO upgrades configure and execute `tools/geo_audit.py` against the actual build, require GEO evidence in integrated CI, and use `geo_report.py` / `geo_portfolio.py` only for actual observation logs. No fabricated citations/traffic, spam, paid recurring services or mandatory MCP/llms.txt; actual external placements and AI visibility are not release gates.
- Do not add AI-only files/markup solely because a GEO checklist says so. Google states that its generative-AI Search features use normal Search foundations and do not require special AI markup.
- For calculators, verify the actual formula, units, precision, examples and edge cases. For externally changing payroll/tax/labor rules, cite authoritative local sources and effective dates.
- Verify privacy and data-flow claims against the implementation, including analytics, advertising and local/network storage. Do not fabricate authors, organization status, credentials, social profiles, or modification dates.
- `llms.txt`, Article/author schema on a calculator, `sameAs`, and a third-party GEO-score threshold are not default release blockers; use N/A with reason.
- `Google-Extended` is a model-training/product control, not a Google Search indexing/ranking control. Do not confuse crawler/training permissions with search visibility.
- Treat third-party thresholds as internal heuristics, not search-engine rules.

## 4B. Research-to-development contract

- For **new website / major pivot / independent tool page**, consume the owner-approved handoff from the research source assigned to the task, check `BUILD-INTAKE-CONTRACT.md`, and copy approved keyword/intent ownership into `SEO-GEO-PROJECT-BRIEF.md`.
- A `HOLD` or `REJECT` research result cannot authorize a production build; `TEST` is limited to the explicitly approved experiment. Do not infer GO from missing fields or a successful build.
- For an already approved project, preserve approved scope: do not force fresh business validation for each UI/technical SEO change, and do not silently phase out planned pages.
- If research and technical feasibility conflict (data/privacy, API cost, unsupported feature), report exact trade-offs for owner decision; do not secretly substitute keywords, change target market or introduce recurring charges.
- Do not copy public source material or another repository's business screening rules into the codebase. For implemented SEO, use `TECHNICAL-SEO-IMPLEMENTATION.md` and `SEO-GEO-QUALITY-GATE.md`.
- The old `OPC-BUSINESS-*.md` files are retained as compatibility pointers only; the intake contract defines the current research routes.


## 4C. P0 executable correctness, release parity and real-world scope

- Read `CALCULATION-QUALITY-GATE.md` for calculators, converters, numerical tools and worksheet generators; keep normal/boundary/invalid independent golden cases and compare them to results produced by the actual production engine. A schema-valid fixture is NOT a correctness test.
- Read `RELEASE-STATE-CONTRACT.md` and `CLOUDFLARE.md` when verifying/deploying Cloudflare projects; a successful PR, preview, CI, build or HTTP 200 alone cannot certify the production domain, actual indexation, AI citations or physical printer/material outcomes.
- Use `tools/seo_audit.py` as the single canonical offline scanner. The old `scripts/seo_static_audit.py` is a legacy compatibility wrapper only. Preview/production policies are explicit and site-specific, not inferred from the URL.
- For a downstream project adopting the shared CI templates, follow `DOWNSTREAM-ADOPTION.md`; do not claim CI is active before the workflow is actually copied, configured, triggered and verified in that repository.
- The live HTTP release probe checks production source SHA parity and raw HTTP only. Real Cloudflare zone settings, approved crawlers, Google/Bing indexing, physical calibration and real-device accessibility require separate first-party or human evidence.
- Never relax tests only to make a failing CI run green. Repair stale selectors, inherited CSS min-width, broken generated files or calculation contract drift, then re-run appropriate suites.

## 4D. P1 cross-browser, export, and international SEO quality

- For responsive web applications, copy the P1 Playwright templates and run Chromium, Firefox and WebKit at 360/390/768/1024/1440 CSS-pixel viewports. Record browser versions, route list, test JSON and screenshots; do not describe this as iOS/Android real-device or screen-reader acceptance.
- Visual regression is opt-in: establish baselines on the pinned `ubuntu-24.04` CI/browser environment using the locked Playwright dependency, inspect the images, commit approved snapshots, and only then enable comparison. Windows-generated screenshots are local previews, not Linux CI baselines. Follow `VISUAL-REGRESSION-BASELINES.md`; never auto-update snapshots to make a failed comparison green.
- For exported CSV/PDF/SVG, compare artifacts emitted by the actual app with independent expected rows/text/page geometry. A PDF page size is not proof of physical printer scale; record paper measurements separately.
- For multilingual sites, define real alternate route groups in the explicit hreflang policy. Check BCP47 codes, self-reference, reciprocal links, target canonical and group completeness. External-domain alternates remain unverified by offline scans and need a live cross-domain check.
- Use the release evidence compiler to combine required checks. Missing, schema-only, skipped, flaky or partial evidence must remain NOT_RUN/PARTIAL/FAIL, never be rewritten as PASS.
- Read INTERNATIONAL-SEO-AUTOMATION.md and DOWNSTREAM-ADOPTION.md before copying these P1 tools into a project.

## 4E. Analytics (mandatory baseline, optional GA4)

- Apply [ANALYTICS-STANDARD.md](ANALYTICS-STANDARD.md): Cloudflare Web Analytics and Google Search Console are the default for ordinary sites. Verify production analytics and search property/sitemap where access permits; mark missing account evidence pending/NOT RUN, never infer receipt or indexing. Preserve existing tracking.
- GA4 is OFF by default, optional for paid SaaS, social/referral sites and important growing sites with a clear measurement need. Do not create a GA4 property, copy its adapter, add a Google tag, configure Google Cloud APIs or billing unless selected. GA4 not selected is N/A and never blocks launch. No new cron, server or database.
- Only if GA4 is selected, use one owner Analytics account, independent property/Web stream per website and `templates/analytics/` or equivalent. Enforce consent, production hostname/ID, privacy-safe payloads, no duplicate collection, core functionality with trackers blocked, and actual Realtime/DebugView verification. Missing owner ID/access remains explicitly pending. Preserve working GA4 on existing sites unless owner approves change.

## 4F. Advertising (Adsterra-first, direct loading)

**Mandatory owner rule:** Adsterra is the primary advertising platform for ad-funded traffic sites. When the owner supplies or approves the site-specific production ad code, integrate the original provider snippet directly on eligible public production pages so that it initializes automatically on page load. Do not add a generic visitor activation step, custom consent popup, checkbox, click-to-enable control, unnecessary delay, iframe or wrapper around an approved tag. For Social Bar, place the original code immediately before the closing `</body>` tag as instructed by Adsterra: https://adsterra.com/blog/publishers-guide-to-social-bar/.

- Preserve the exact approved script URL, attributes and zone/placement identifiers; do not invent IDs or reuse another site's placement. Other platforms and ad formats require owner approval and their own official placement instructions. Script initialization does not guarantee an impression; provider-controlled OnClick/Popunder behavior must retain its genuine interaction trigger.
- Direct loading applies where permitted by applicable privacy law, provider policy and the actual data processing of the selected format. Do not bypass legally required consent, user privacy choices or browser protections. If direct loading is not permitted, use a supported compliant configuration or omit the affected placement/market and report the concrete restriction; do not silently impose a site-wide custom consent flow. GA4-specific requirements remain separate and apply only if GA4 is selected.
- Keep sensitive file, microphone, account and credential contexts protected; never weaken isolation or CSP simply to force an ad to appear. Do not obstruct core tool use, create deceptive placements, duplicate script initialization, or simulate live ad clicks. Keep the core site usable if ads fail or are blocked.
- Verify the real production hostname, original tag in built/live HTML, network requests and errors, desktop/mobile behavior and provider dashboard evidence when available. Distinguish code deployed, tag loaded and impressions/revenue verified. Preserve existing working placements and do not retrofit unrelated sites without authorization. No additional paid infrastructure or scheduler.

## 5. Audit levels

- Where static built HTML is available, optionally run `tools/seo_audit.py` from this standard against that build and inspect the JSON report. Run `python -m unittest discover -s tests -v` when changing the audit tool. Treat the tool as a *partial offline audit*, not a substitute for live crawl, browser QA, field CWV or GSC.


- L1 change/commit audit after SEO-sensitive changes.
- L2 release audit before production launch/major release, with evidence recorded in `SEO-GEO-RELEASE-EVIDENCE.md`.
- L3 periodic full audit only when production data or a major review justifies it.

Do not spend full-audit model/API cost on every trivial commit. Prefer deterministic checks for status codes, counts, duplicate ratios, schema syntax, arithmetic, and route coverage.

## 6. Performance and accessibility

- Mobile-first behavior must be validated, not assumed.
- Avoid unnecessary dependencies and heavy client-side JavaScript; add lightweight motion where it benefits the task and measured performance permits.
- Prefer SSG/SSR for public SEO content; do not let CSR hide the only copy of indexable content.
- Optimize images and fonts.
- Preserve keyboard navigation, visible focus, semantic HTML, usable touch targets, readable contrast, reduced-motion behavior and a functional visible no-JS fallback.

## 7. Cost discipline

**Mandatory:** read and apply `FREE-INFRASTRUCTURE-STANDARD.md` before architecture, deployment or infrastructure changes. Default recurring infrastructure budget is USD 0 excluding approved domain costs; no unapproved paid dependencies or quota circumvention. Use static/local computation where possible, actual account-level usage and billing evidence, monthly GitHub-only maintenance where suitable, and independent backup/restore. Do not create extra accounts or migrate live sites automatically. Record missing account checks as NOT RUN; preserve required QA and existing approved scope.

Unless meaningful traffic or revenue is already validated, prefer zero/freemium infrastructure:

- Static or edge hosting where practical.
- Free-tier databases/services where practical.
- No paid SEO API, crawler, fixed monthly server, or other recurring cost without explicit approval.

## 8. Visual QA is mandatory

For new builds and major UI, apply [task-first layout contract](ui-engineering/qa/TASK-LAYOUT-CONTRACT.md) before selecting prototypes. Declare primary controls/results by task and state, measure real viewport geometry, preserve full functional regression including in-place navigation, and verify normal production URLs separately from preview. Freeze an approved design after applicable gates pass; do not continue cosmetic churn. Read [Fusion production case](ui-engineering/cases/FUSION-PRODUCTION-001.md) for lessons, not reusable branding or automatic approval. Existing research, independent review, design-lock and release gates remain mandatory.


A website is not complete until Visual QA checks hero/first-screen hierarchy, tool clarity, desktop/tablet/mobile layouts, typography/spacing/components, CTA hierarchy, contrast, imagery, generic-template smell, unnecessary effects, real user-task efficiency, and SEO content readability.

Use the redesign and evidence matrix in `TASTE-UI-PROTOCOL.md` plus the UX/a11y/i18n/performance quality dimensions in `IMPECCABLE-UI-QUALITY-GATE.md`: include observed screenshots/comparisons where tools permit, interaction states, mobile and small-laptop behavior, and explicit `not run` notes instead of assumed passes.

## 9. Final project QA

Before calling the site complete, verify:

- No broken primary navigation or route 404s.
- Main tools work end-to-end.
- All planned important pages exist.
- Responsive layouts work at representative widths.
- `SEO-GEO-QUALITY-GATE.md` launch acceptance passes.
- Applicable UI quality gates in `IMPECCABLE-UI-QUALITY-GATE.md` pass, with P0/P1 blockers closed and actual checks recorded in `UI-RELEASE-EVIDENCE.md`.
- Internal links and images/assets work.
- No obvious console/build/runtime errors.
- Production build succeeds.
- Cloudflare deployment settings are documented when used.
- Production URL is checked after deployment.
- The final site still follows `DESIGN.md`.
- A post-launch SEO baseline is recorded for important routes.

## 10. Complete-scope rule

Do not use a thin "V1 now, required pages/features later" approach as a substitute for the agreed complete build. Staged implementation is acceptable internally, but all agreed required scope and acceptance gates must be completed before declaring the project finished.

## 11. Default new-site rule

When starting a new website for this owner, treat this repository as the canonical website baseline. Do not wait for reminders about approved keywords, `DESIGN.md`, `awesome-design-md`, `SEO-GEO-QUALITY-GATE.md`, programmatic SEO, international SEO, Cloudflare, mobile QA, cost discipline, complete-scope delivery, or final visual/production QA. Apply them automatically unless explicitly overridden for that project.
