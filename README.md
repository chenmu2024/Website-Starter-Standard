# Website Starter Standard

**Delivery priority (V4.1):** Follow [risk-based release gates](RELEASE-GATE-POLICY.md). No duplicate evidence, arbitrary score or external-platform outcome may block development/preview or a safe technically complete launch. Actual required quality and truthful release-state evidence remain mandatory. Use proportionate affected-scope checks; do not add another approval or checklist.

A reusable **implementation and release standard** for AI-assisted websites: architecture, UI, mobile performance, page quality, technical SEO, accessibility, deployment and verification. For free ad-supported Google SEO tools, [Traffic-Site-Playbook](https://github.com/chenmu2024/Traffic-Site-Playbook) owns opportunity research and GO decisions. [gefei-seo](https://github.com/chenmu2024/gefei-seo) covers other opportunities and existing-site SEO expansion within the owner-approved scope.

## Windows Codex global setup

To apply this repository automatically across **local Windows Codex** website projects, use the one-time [global installer](tools/install-codex-global.ps1) and [installation/verification guide](docs/CODEX-GLOBAL-SETUP.md). It preserves existing Codex user instructions; the private gefei-seo clone requires GitHub authorization. No change occurs on your computer until you run the installer locally.

## Website Factory V4.0

[Factory entrypoint](factory/README.md) generates a locked engineering scaffold from an approved research intake. Use [release scope](factory/RELEASE-SCOPE.md) to distinguish verified tools, candidate UI assets, and downstream-only acceptance. The V4 engineering standard does not replace existing project-specific release gates, approve a website, enable ads, or trigger deployment. Existing sites opt in through reviewed adoption; no automatic migration.

## Functional Quality Engineering (V4.1 candidate)

[Functional Quality Engineering](functional-quality/README.md) adds approved feature-to-task traceability and exact actual browser execution matrix verification, independent of UI gates. Competitor review, full quality scoring and live production tasks remain separate evidence requirements; this candidate does not certify any existing website.

## Purpose

This starter prevents a common failure mode in AI-built websites: development begins before the product, keyword architecture, visual system, SEO/GEO architecture, and QA rules are fixed, so later iterations become inconsistent and expensive.

## Mandatory workflow

1. For a new opportunity, new paid feature or major pivot, read the owner-approved research handoff from the source assigned in `BUILD-INTAKE-CONTRACT.md`. Do **not** independently fabricate or redo demand/KD/SERP research. Existing-site repairs do not require reapproval of the business case.
2. Check the approved handoff against `BUILD-INTAKE-CONTRACT.md`; freeze approved core keywords, key user tasks and existing high-traffic routes. Map one primary intent to one canonical destination in the implementation brief.
3. Apply [UI Engineering V3.0](ui-engineering/README.md): current global frontier UI research first, then competitor tasks, three runnable prototypes and evidence-based selection.
4. Complete the project PRD and full information architecture.
5. Customize `DESIGN.md` for the project.
6. Complete `SEO-GEO-PROJECT-BRIEF.md` and the architecture in `SEO-GEO-QUALITY-GATE.md` before mass page production.
7. Define project-specific tokens/components, select intent-aware landing/conversion layout and apply `TASTE-UI-PROTOCOL.md` and `IMPECCABLE-UI-QUALITY-GATE.md`.
8. Implement the complete planned site, including programmatic/international rules where applicable; proactively use purposeful high-quality motion wherever performance allows, with optional showcase/export governed by `MOTION-SHOWCASE-PROTOCOL.md`.
9. Run L1 checks during development and collect concrete evidence in `SEO-GEO-RELEASE-EVIDENCE.md`.
10. Run the L2 release audit, Visual QA, `IMPECCABLE-UI-QUALITY-GATE.md` and `QA-CHECKLIST.md` before launch; record actual UI checks in `UI-RELEASE-EVIDENCE.md`.
11. Apply [ANALYTICS-STANDARD.md](ANALYTICS-STANDARD.md): default to Cloudflare Web Analytics and Google Search Console; GA4 is optional and off by default. Deploy and verify the production site; record actual analytics receipt or pending account-side verification. GA4 not selected is N/A and never blocks launch.
12. Record a production SEO baseline for later drift/regression checks; use L3 audits when real production data exists.

## P0 executable quality gates (new)

The standard now ships a single canonical offline SEO audit engine, an independently reviewed calculator golden-case contract, a read-only live Cloudflare release checker, and **copyable** GitHub Actions templates. These are standards and utilities, not proof that downstream sites already run them.

- Follow [DOWNSTREAM-ADOPTION.md](DOWNSTREAM-ADOPTION.md) for installation and project-specific setup.
- Apply [CALCULATION-QUALITY-GATE.md](CALCULATION-QUALITY-GATE.md) to numerical tools, including invalid/boundary examples and independent expected results.
- Use [CLOUDFLARE.md](CLOUDFLARE.md) and [RELEASE-STATE-CONTRACT.md](RELEASE-STATE-CONTRACT.md) to keep CI, preview, production, indexing and physical checks distinct.
- Copy templates from [templates/github-actions](templates/github-actions) into each site; fill real commands and enable required checks. The starter does not silently deploy or modify existing sites.
- Run the standard's deterministic validators via `python -m unittest discover -s tests -v`; passing these tests does **not** certify a downstream site's formula or production deployment.

## P1 browser, export and international SEO gates

The P1 layer adds a copyable Playwright suite for Chromium/Firefox/WebKit at 360/390/768/1024/1440px, optional reviewed visual baselines, CSV/PDF/SVG output comparison, explicit multilingual hreflang groups and a unified release-evidence compiler.

- See INTERNATIONAL-SEO-AUTOMATION.md for self/return links, canonical parity and language-group policy.
- See UI-RELEASE-EVIDENCE.md and templates/playwright/ for cross-browser responsive setup; follow VISUAL-REGRESSION-BASELINES.md for collision-safe, pinned-CI visual snapshot generation and approval.
- Use tools/validate_export_artifacts.py with templates/exports/export-manifest.example.json to compare real CSV/PDF/SVG artifacts against reviewed expected content and dimensions.
- Use tools/compile_release_report.py with templates/release-evidence/manifest.example.json to combine SEO, browser, calculation, export, deployment and manual results without inferring missing evidence as PASS.
- Copy templates/github-actions/website-browser-quality.yml for the integrated Node/Playwright P1 workflow. The standard repo also runs the copied browser harness against a controlled HTML fixture in Chromium/Firefox/WebKit; that validates the harness itself, not a downstream site.
- PDF text/page checks require the free QA dependency in requirements-qa.txt. Physical paper measurement still requires a real printer and ruler.

## Files

- `AGENTS.md` — mandatory operating rules for coding/design agents.
- `BUILD-INTAKE-CONTRACT.md` — the research-to-implementation intake, source-of-truth ownership and approval gate.
- `TECHNICAL-SEO-IMPLEMENTATION.md` — framework-aware SEO implementation, testing and performance safeguards.
- `tools/seo_audit.py` — **single canonical** zero-dependency offline SEO audit, with optional explicit preview/production indexation policy; `scripts/seo_static_audit.py` is a legacy compatibility adapter.
- `tests/test_seo_audit.py` — standard-library test cases; `.github/workflows/seo-audit-tests.yml` runs them for script changes.
- `OPC-BUSINESS-GATE.md` / `OPC-BUSINESS-EVIDENCE.md` — **legacy compatibility pointers**; use the research source assigned in `BUILD-INTAKE-CONTRACT.md`.
- `TASTE-UI-PROTOCOL.md` — selective Taste Skill-inspired visual audit, anti-generic design, reference-to-code workflow and UI regression gate.

- `MOTION-SHOWCASE-PROTOCOL.md` — purposeful motion-first/performance-protected behavior, and optional Figma fidelity, MP4/GIF production and export QA.
- `IMPECCABLE-UI-QUALITY-GATE.md` — mandatory UX/a11y/responsive/i18n/performance review derived from Impeccable; optional CLI, hooks and Live mode remain opt-in.
- `UI-RELEASE-EVIDENCE.md` — per-project evidence template for real UI checks, missing checks and P0/P1 release blockers.
- `DESIGN.md` — project-specific design-system template.
- `SEO-GEO.md` — concise search and answer-engine policy.
- [`GEO-GROWTH-STANDARD.md`](GEO-GROWTH-STANDARD.md) — mandatory GEO growth planning, citation-worthy assets, ethical distribution, crawler policy, optional agent interoperability and measurement. [`templates/geo/`](templates/geo/) supplies free prompt, distribution and metrics logs.
- `SEO-GEO-QUALITY-GATE.md` — detailed mandatory SEO/GEO, programmatic SEO, international SEO, audit, and launch gate.
- `TRUST-AND-STRUCTURED-DATA-GATE.md` — page-aware trust, calculator accuracy, privacy, relevant schema, evidence, and third-party GEO-scanner triage.
- `SEO-GEO-PROJECT-BRIEF.md` — project-level keyword, intent, indexation, source, entity, schema, and AI-search plan.
- `SEO-GEO-RELEASE-EVIDENCE.md` — release proof template for route checks, raw HTML, schema, crawlability, performance, and production verification.
- `CLOUDFLARE.md` — Cloudflare deployment, preview/production isolation, AI/WAF account checks and real HTTP acceptance.
- `RELEASE-STATE-CONTRACT.md` — do not confuse implemented, CI-tested, preview, live deployment, search indexed or physically verified states.
- `CALCULATION-QUALITY-GATE.md` and `tools/validate_calculation_cases.py` — independently worked cases and real calculator output comparisons.
- `tools/verify_deployment.py` — read-only live HTTP and deployment SHA verification; never a substitute for a browser or Cloudflare account review.
- `INTERNATIONAL-SEO-AUTOMATION.md` — explicit hreflang group schema, self/return-link and canonical checks with external-domain limitations.
- `templates/playwright/` — copyable Chromium/Firefox/WebKit responsive QA and opt-in reviewed visual baselines.
- `.github/workflows/playwright-template-tests.yml` — executes the copied browser harness against a deterministic fixture on the three browser engines; this does not certify downstream app routes.
- `templates/github-actions/website-browser-quality.yml` — integrated Node P1 workflow for build, SEO, calculation/export, browser and release report.
- `tools/validate_export_artifacts.py` / `templates/exports/` — compare real CSV/PDF/SVG files against expected content and geometry.
- `tools/compile_release_report.py` / `templates/release-evidence/` — fail-closed unified report over required automated and human evidence.
- `requirements-qa.txt` — optional PDF parsing dependency for generated export validation.
- `DOWNSTREAM-ADOPTION.md` and `templates/github-actions/` — optional copied CI and live post-deploy workflows; downstream commands must be supplied.
- `QA-CHECKLIST.md` — final acceptance checklist.
- `.github/PULL_REQUEST_TEMPLATE.md` — change-level compliance checklist.

## UI Engineering V3.0

The integrated [UI engineering module](ui-engineering/README.md) adds frontier research, owner preference feedback, 12 pattern families, runnable prototype comparison, component/motion/mobile guidance, independent visual review and a fail-closed evidence-completeness validator. Existing DESIGN/TASTE/IMPECCABLE/MOTION and Playwright infrastructure remain canonical for their responsibilities. Major UI builds must adopt the contract; the example lab is not certified production UI. No new repository, paid service or runtime dependency.

## Design references

`VoltAgent/awesome-design-md` is a required design-reference source when applicable. Taste Skill's design-read, redesign audit, and conditional image-to-code methods are selectively adapted in `TASTE-UI-PROTOCOL.md` (not blindly installed). Learn and combine appropriate design logic; do not clone a single brand's visual identity. For tool-first websites, usability, crawlability, and performance outrank cinematic art direction.

## AI Design Skills: selective reference and animation principle

[elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) informed the conversion architecture, optional visual token defaults, reference-to-render fidelity workflow and product motion design. This standard **does not** adopt categorical font/gradient bans, fabricated "real-looking" numbers, compulsory animated taglines or forced SaaS marketing sections on SEO tools.

**Motion-first, performance-protected:** use lightweight effective animation on task surfaces, games, products and marketing pages without asking permission for every effect. Keep mobile user-task latency, Core Web Vitals, crawlability, accessibility and reduced-motion/static fallback as hard constraints. Full promotional MP4/GIF showcase is an optional deliverable, not a default website step.

## UI quality reference model

[pbakaus/impeccable](https://github.com/pbakaus/impeccable) informs the review categories and optional deterministic UI detector described in `IMPECCABLE-UI-QUALITY-GATE.md`. For every site, perform the **process and checks** with available tools; installing Impeccable is not required. Do not auto-install its binary, edit hooks, browser extension, or Live server into this starter or downstream projects. If explicitly approved for a trusted project, review/pin its version, start with project-scoped **no-hooks** installation, record actual scan outputs, and treat heuristic findings as diagnostic evidence rather than an automatic redesign mandate.

## Trustworthy tool pages and GEO score reports

Third-party GEO scores are diagnostic, **not** Google ranking scores or required release thresholds. Apply `TRUST-AND-STRUCTURED-DATA-GATE.md` to check truthful entity/schema declarations, verifiable calculation methods, genuine source/update dates, actual privacy behavior and appropriate About/Contact/Terms information by page type. Do not add imaginary author profiles, social accounts, daily date changes or `llms.txt` solely for a high score.

## Current search / AI-search position

Google's generative-AI search features do not require special AI-only markup or a separate GEO stack. The standard therefore treats GEO as an extension of strong SEO: crawlable content, unique value, clear entities, primary-source evidence, useful page structure, and extractable answers. `llms.txt` may be used for interoperability with other systems, but it is not required for Google Search or Google's generative-AI search features.

## GEO engineering toolkit

Use `tools/geo_audit.py` with `templates/geo/contract.example.json` customized to the actual built site; `tools/geo_report.py` analyzes genuine logs; `tools/geo_portfolio.py` consolidates per-site local evidence. Both downstream quality workflow templates now execute the configured offline audit. Read `GEO-PROMPT-RESEARCH.md`, `GEO-DISTRIBUTION-PLAYBOOK.md`, `GEO-ANALYTICS.md` and `templates/geo/README.md` for setup. Offline PASS verifies configured evidence presence only, not source truth, live crawler access or AI visibility. No external outcome is a release prerequisite.

## GEO growth beyond on-page SEO

For new sites and major GEO upgrades, follow `GEO-GROWTH-STANDARD.md` alongside the existing gates. Plan real user-task answers and reproducible evidence, build legitimate external mentions where useful, and distinguish measured AI citations, referrals and conversions. Actual third-party coverage and AI traffic do not block launch. No extra paid service or mandatory agent integration.

## SEO/GEO reference model

`AgriciDaniel/claude-seo` is a useful open-source reference for technical SEO, GEO, programmatic SEO, international SEO, schema, auditing, and drift concepts. This starter distills applicable rules into `SEO-GEO-QUALITY-GATE.md`; downstream projects do not need the plugin installed unless explicitly useful.

Rules from third-party projects are not automatically treated as Google requirements. Primary-source documentation wins, and numeric keyword/SEO data must come from an identified data source.

## Business strategy reference

Historical OPC-inspired screening material has moved out of the implementation gate. The original documents remain available through Git history, and the current research routes are defined in `BUILD-INTAKE-CONTRACT.md`. This repository only consumes the approved decision and enforces production quality; it does not claim access to paid keyword data.

## Website analytics (low-maintenance default)

[ANALYTICS-STANDARD.md](ANALYTICS-STANDARD.md) defines Cloudflare Web Analytics + Google Search Console as the ordinary-site baseline. [templates/analytics/](templates/analytics/) retains the optional GA4 reference adapter for paid/social/growing sites with a clear measurement need. No Google Cloud API, new billing, extra scheduler or GA4 setup is required by default. Existing sites adopt during approved maintenance; preserve working trackers and never claim live data until verified.

## Owner defaults

- [FREE-INFRASTRUCTURE-STANDARD.md](FREE-INFRASTRUCTURE-STANDARD.md) is mandatory for new sites and infrastructure changes: USD 0 recurring infrastructure budget (excluding domain costs), compliant account ownership, current free quotas, build/CI discipline, monthly GitHub maintenance, billing safeguards, and independently recoverable backups. Existing sites adopt incrementally; no automatic account creation, migration, paid upgrades or quota circumvention.
- Approved keywords, search intent and committed functionality from the research handoff must not be silently changed.
- Do not add pages for unapproved demand assumptions; send new opportunity questions to the research source assigned in `BUILD-INTAKE-CONTRACT.md`.
- Prefer zero/freemium infrastructure until traffic or revenue validates paid services.
- Multilingual sites require market-specific keyword validation and international SEO QA.
- Build the complete agreed site rather than using unfinished "V1/V2 later" as a substitute for required scope.

## Key rule

A website is not complete because it builds successfully. It is complete only after product, design-system, SEO/GEO, programmatic/international rules where applicable, responsive, visual, production, and post-deployment verification pass.

## V3 design production

See [Design Lock](ui-engineering/DESIGN-LOCK.md), [asset registry](ui-engineering/assets/registry.json), [design families](ui-engineering/assets/FAMILIES.md), and [runnable design lab](ui-engineering/prototypes/production-lab.html). Seed resources are discovery leads, not reviewed assets. V3 adds a hash-bound design approval check to the existing P1 workflow. No automatic adoption or deployment in downstream repositories.

## Website Factory V4 candidate

See [factory/README.md](factory/README.md) for executable project scaffolding, pinned standard adoption, current CI report binding, optional production HTTP acceptance and monthly checks. Candidate only; no downstream adoption or production quality claim.

## Actions cost control for downstream websites (2026-12-12)

- Public standard-runner CI may retain necessary quality checks. Never publish private research, credentials or operating data merely to save minutes.
- Private repositories: routine research, reports and documentation-only commits must not start full build or browser QA. Restrict automatic checks to relevant runtime code, configuration, dependencies and tests. Use concurrency cancellation for obsolete CI on the same ref, not for active production deployments.
- Run focused tests during implementation and complete the existing release evidence at a meaningful release candidate; use manual dispatch for expensive browser matrices when appropriate. Preserve actual required release checks, calculation correctness, accessibility and SEO/GEO evidence. Do not silently skip a required check or mark missing evidence as PASS.
- Prefer Cloudflare Pages as the sole production build/deployment path where configured; keep CI builds only where needed for independent quality evidence. Avoid repeated production builds and use dependency caching where justified.
- Stable sites: monthly maintenance check or on-demand checks rather than frequent scheduled full suites. This is an execution-cost policy, not a new approval gate. Existing downstream workflows require repository-specific adoption.
- Account planning target: 1,000 included standard Linux runner minutes per month; leave 1,000 minutes headroom on a 2,000-minute plan. Actual billing is authoritative; review usage before consuming more, especially when remaining allowance is below 10%.
