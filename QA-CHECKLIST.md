# Website Final QA Checklist

**Delivery priority (V4.1):** Follow [risk-based release gates](RELEASE-GATE-POLICY.md). No duplicate evidence, arbitrary score or external-platform outcome may block development/preview or a safe technically complete launch. Actual required quality and truthful release-state evidence remain mandatory. Use proportionate affected-scope checks; do not add another approval or checklist.

## Research intake and implementation boundary
- [ ] For a new site/major expansion, the owner-approved gefei-seo research-to-build handoff exists, or the documented owner override is explicit.
- [ ] The implemented page/keyword/intent map matches the approved input; unresolved research assumptions are labeled UNVERIFIED.
- [ ] New unrelated keywords and commercial hypotheses were not silently introduced during development.
- [ ] Existing website repairs did not unnecessarily trigger new commercial research or damage approved URLs/functional behavior.

## Product
- [ ] Core user task works end-to-end.
- [ ] Main outputs/results are useful and understandable.
- [ ] Empty/error/loading states exist where necessary.
- [ ] All agreed important pages/features are present; required scope is not deferred behind an unfinished V1.

## P0 calculation and release contracts (when applicable)
- [ ] `CALCULATION-QUALITY-GATE.md` applied: all independent inputs and formula definitions match production behavior, and independent expected normal/boundary/invalid golden cases are reviewed.
- [ ] Actual production calculation engine generated observed JSON and `tools/validate_calculation_cases.py` passed; schema-only validation is NOT marked as numerical verification.
- [ ] CSV/PDF/SVG/table/diagram agree on units, precision, actual outputs; any physical printing/sawing/sewing/teacher review is separately verified or marked NOT RUN.
- [ ] `RELEASE-STATE-CONTRACT.md` used: implemented/CI/preview/live production/GSC-AI/physical states are not collapsed into one PASS.
- [ ] Live custom-domain source commit checked (deployed build-info or equivalent provenance), not inferred from PR merge or Cloudflare preview.
- [ ] Real Cloudflare preview noindex, production HTTP/404/sitemap/robots, actual browser task and zone-level AI/WAF policies verified or marked NOT RUN.
- [ ] Downstream GitHub quality workflow is truly installed, configured and executed; template existence alone is not reported as implementation.

## UI Engineering V2.0 (new sites / substantial redesign)
- [ ] Current frontier research precedes competitor function analysis; dated real references meet 5/3/2 criteria.
- [ ] Three runnable materially different prototypes compared on desktop/mobile and chosen direction frozen in DESIGN.md.
- [ ] Independent screenshot review, state captures, approved baseline comparisons and evidence completeness gate pass; no missing required evidence or P0/P1 defect.

## Design system
- [ ] `DESIGN.md` is project-specific and complete.
- [ ] Pages use shared tokens/components.
- [ ] No unjustified gradients/glow/glass/shadows.
- [ ] No generic AI-template look.
- [ ] `TASTE-UI-PROTOCOL.md` was applied for the page type; design read, variance/motion/density choices, and first-screen task hierarchy are justified.
- [ ] Visitor mode (Operate / Read / Persuade / Experience) was set for each affected surface; tool/task views keep actual controls and results prominent.
- [ ] `IMPECCABLE-UI-QUALITY-GATE.md` was reviewed; false-positive aesthetic preferences have not overridden brand/user intent.
- [ ] Important fonts/color accents/radii/spacing are consistent; existing brand identity is preserved unless owner-approved.
- [ ] For redesigns, a concrete scan/diagnosis and before/after functionality + visual + SEO baseline was reviewed.
- [ ] No needlessly repeated generic card grids, nested containers or stock-image filler; justified exceptions are documented.

## Responsive
- [ ] Small mobile checked.
- [ ] Large mobile checked.
- [ ] Tablet checked.
- [ ] Desktop checked.
- [ ] Wide desktop checked.
- [ ] No horizontal overflow except intentional scrollers.
- [ ] Representative widths around 360/390/768/1024/1440px were visually checked where browser access exists, or skipped checks are marked `not run`.
- [ ] Tool controls and results path remain discoverable on small laptop and mobile viewports.
- [ ] Long localized text, Unicode/diacritics, text zoom, and any custom touch/drag controls were tested where applicable.

## P1 browser, export and localization QA (when applicable)
- [ ] Chromium, Firefox and WebKit were executed against the built application, not just linted or type-checked.
- [ ] Required routes were tested at 360/390/768/1024/1440 CSS-pixel viewports; horizontal overflow, runtime errors, visible broken images and accessible names were checked.
- [ ] Visual snapshot baselines were generated from the approved browser/OS version, visually reviewed and committed; CI did not auto-update expected images.
- [ ] CSV export headers, row count, values, units and numeric tolerances match independently reviewed expected output.
- [ ] PDF exports have readable expected text, expected page count and intended page dimensions; physical paper dimensions are recorded separately.
- [ ] SVG exports parse and preserve expected viewBox/width/height.
- [ ] For multilingual pages, hreflang codes, self-reference, return links, target canonical and all explicit language-group routes pass; external-domain alternates have separate evidence.
- [ ] Unified release report includes required SEO/browser and applicable calculation/export/deployment/manual checks; missing required evidence remains PARTIAL/NOT_RUN.

## SEO / GEO — governance
- [ ] Approved core keywords were preserved exactly unless owner-approved changes are documented.
- [ ] Numeric Volume/KD/CPC/SERP/traffic claims have an identified data source.
- [ ] Intent-to-canonical-page mapping is complete.
- [ ] No obvious cannibalization or near-duplicate intent pages.
- [ ] `SEO-GEO-PROJECT-BRIEF.md` is complete for this project.
- [ ] `SEO-GEO-QUALITY-GATE.md` was reviewed.
- [ ] Time-sensitive factual claims have a source/check-date/refresh rule where appropriate.

## SEO / GEO — technical
- [ ] Titles/descriptions complete and intent-aligned.
- [ ] H1/H2/H3 structure correct.
- [ ] Canonicals correct and consistent with final URLs.
- [ ] Robots directives correct.
- [ ] Sitemap includes canonical indexable URLs only.
- [ ] Important primary content exists in raw HTML where required.
- [ ] Internal links are crawlable and tested.
- [ ] No important orphan pages.
- [ ] Structured data is truthful, valid, and currently applicable.
- [ ] Missing URLs return real 404 behavior.
- [ ] Redirects do not create avoidable chains.
- [ ] No accidental noindex/robots blocking.

## Programmatic SEO
- [ ] Each generated page has standalone value, not only a swapped keyword/name.
- [ ] Template/content differentiation was sampled across sibling pages.
- [ ] Low-value/duplicate variants are consolidated or excluded from indexation.
- [ ] Generated slugs are deterministic and collision-safe.
- [ ] Generated pages enter the correct hubs/internal links/sitemaps only after passing quality review.
- [ ] Large page batches comply with the review/stop heuristics in `SEO-GEO-QUALITY-GATE.md`.

## International SEO (if applicable)
- [ ] Target-market keywords were validated rather than mechanically translated.
- [ ] Language/region codes are intentional.
- [ ] Canonical and hreflang URLs align.
- [ ] Hreflang self-references and return relationships are complete.
- [ ] `x-default` is used only where a real fallback exists.
- [ ] Localized pages differ where market context requires it.

## GEO / trust and accuracy (by page type)
- [ ] `TRUST-AND-STRUCTURED-DATA-GATE.md` applied; any third-party GEO report issues classified by actual evidence/severity, not an arbitrary 90/100 target.
- [ ] Core calculator formulas, units, rounding, local formatting, real examples and error/edge inputs checked where applicable; high-stakes rate/legal claims grounded in official sources and effective dates.
- [ ] Actual WebSite/Organization/Person/WebApplication schema and IDs match visible information; no fabricated operator, credentials or official accounts.
- [ ] Article author/dateModified/sameAs only where genuine and applicable; no automatic daily freshness date changes.
- [ ] Privacy claims verified against actual browser processing, input uploads, third-party requests, analytics/ads, storage and backend behavior; record NOT RUN if unchecked.
- [ ] About/Contact/Privacy and applicable Terms/disclaimers are reachable, accurate and useful; absence of Terms alone is not a Google ranking error.
- [ ] Inapplicable llms.txt, decorative citations, author markup or external social identities marked N/A rather than treated as launch blockers.

## GEO / AI-search readiness
- [ ] Important pages answer/define the core topic early where appropriate.
- [ ] Factual blocks can be understood without surrounding fluff.
- [ ] Tables/examples/questions are used only where useful.
- [ ] Tool assumptions, units, formulas, and limitations are explicit.
- [ ] Changing/factual claims use reliable sources where needed.
- [ ] No near-duplicate pages were created solely for AI-query variants.
- [ ] Important entities/names are consistent across page copy, metadata and schema.
- [ ] No special AI-only markup/files were added without a documented interoperability need.
- [ ] Training-crawler decisions are documented separately from Search crawl/index rules.
- [ ] AI-assisted/generated content adds original value and does not exist merely at scale.

## GEO growth and distribution (scope-aware)
- [ ] `GEO-GROWTH-STANDARD.md` applied: approved canonical task map, original proof asset and provenance, entity/crawler policy, and distribution/measurement plan reviewed (P1).
- [ ] Actual off-site publication, AI mentions/citations and referral/conversion evidence recorded separately, or NOT RUN/N/A with reason (P2).
- [ ] Agent integrations only if justified and verified; no mandatory MCP/llms.txt or new unapproved fixed cost (P3).
- [ ] No fake reviews, unsolicited spam, unsupported competitor claims or invented GEO performance; external outcomes are not release blockers.

## Content / media
- [ ] No placeholder copy.
- [ ] No fabricated statistics, citations, reviews, testimonials, or credentials.
- [ ] No repetitive thin sections.
- [ ] Images are relevant and load.
- [ ] No broken external assets.
- [ ] Image dimensions/aspect ratio prevent obvious layout shift.
- [ ] Alt text is meaningful and not keyword-stuffed.
- [ ] Calls to action match user intent and their destinations work; ad/SaaS/comparison pages have an appropriate primary conversion path.
- [ ] Commercial proof (prices, offers, customer names/logos, guarantees, outcomes and comparisons) is verified with a dated source; unknowns stay `UNVERIFIED` and are not published as fact.

## Performance / accessibility
- [ ] Images optimized.
- [ ] Fonts minimized/optimized.
- [ ] LCP/INP/CLS checked at least with an appropriate lab tool; field data labeled separately when available.
- [ ] Keyboard navigation works.
- [ ] Focus visible.
- [ ] Contrast acceptable.
- [ ] Touch targets usable.
- [ ] Reduced-motion respected where applicable.
- [ ] Purposeful animation was considered and used where beneficial, including on task-focused interfaces, without delaying the task.
- [ ] Added motion handles reduced-motion, static/no-JS content, keyboard/touch, repeated actions and loop pausing where relevant.
- [ ] Dynamic effects justify measured performance cost; native CSS/SVG/JS or existing libraries were considered first.
- [ ] Approved visual references were compared with matched-viewport screenshots where available, otherwise marked `NOT RUN`/`NOT APPLICABLE`.
- [ ] Measurements are recorded when run; unmeasured Web Vitals are explicitly labeled as unverified, not passed.
- [ ] Form labels, accessible errors and complete empty/loading/invalid/disabled/success state behavior were exercised where applicable.
- [ ] P0/P1 interaction, accessibility, layout, SEO or functionality blockers are closed before release acceptance.

## P0 free infrastructure and portfolio operations (new sites / infrastructure changes)
- [ ] `FREE-INFRASTRUCTURE-STANDARD.md` applied; cost budget, required services, free-tier quota and graceful exhaustion documented; no unapproved paid dependencies or quota bypass.
- [ ] Actual account/plan, spending protection, quota usage and scoped deployment permissions verified or explicitly NOT RUN with follow-up.
- [ ] Production/preview and CI triggers are bounded without weakening required checks; routine maintenance is monthly via GitHub Actions where applicable, with no unchanged-content deployment.
- [ ] Independent backup and portable restore procedure documented; actual backup/restore evidence distinguished from simulation and NOT RUN.
- [ ] Private portfolio inventory updated without secrets, with account-level usage, domain renewal and recovery status.

## Analytics (new sites / analytics changes)
- [ ] Cloudflare Web Analytics baseline configured for canonical production site where supported/privacy-appropriate, with beacon/dashboard receipt verified or pending account access; no duplicate beacon.
- [ ] Search Console property and sitemap submission recorded, or pending owner access; do not infer indexing. Actual ad network revenue reports used where applicable.
- [ ] GA4 decision recorded: default OFF / N/A; no GA4 property, Google Cloud API, billing or extra scheduler required. GA4 absence does not block launch; preserve any existing working integration.
- [ ] If GA4 selected only: verify correct property/stream/host/ID, consent allow/deny/withdraw, no tag on preview/private/invalid config, safe payloads, no duplicate pageviews, core function with tracker blocked, and production receipt in Realtime/DebugView; otherwise mark these checks N/A.

## Technical / production
- [ ] Production build succeeds.
- [ ] No primary-route 404s.
- [ ] No obvious console/runtime errors.
- [ ] Environment variables documented.
- [ ] Cloudflare configuration documented when used.
- [ ] Real production URL was checked after deployment.
- [ ] robots.txt and sitemap are reachable in production.

## Audit / drift
- [ ] Applicable L1 checks passed for SEO-sensitive changes.
- [ ] L2 release audit passed before launch/major release.
- [ ] `SEO-GEO-RELEASE-EVIDENCE.md` contains concrete evidence for this release.
- [ ] `UI-RELEASE-EVIDENCE.md` contains actual UI checks, scope, viewport and failures or explicit `NOT RUN` (do not invent pass results).
- [ ] If Impeccable CLI was used, its exact version, command, exit status (0/1/2), findings and waivers were documented; if unused, that fact is not a failure.
- [ ] A production baseline was recorded for important routes after acceptance.
- [ ] L3 full audit is performed when production data or a major review justifies it.
- [ ] Search Console AI/multimodal reporting is reviewed when the site has enough relevant data.

## Final visual review
- [ ] Hero is clear within seconds.
- [ ] Tool controls are obvious.
- [ ] Results are visually dominant when they should be.
- [ ] Mobile hierarchy remains strong.
- [ ] The site has a distinct brand language.
- [ ] The site still matches `DESIGN.md`.
- [ ] Existing functional controls and core calculations behave as before any visual redesign; keyboard, touch, and loading/error/empty states checked.
- [ ] Browser before/after screenshots or written visual evidence are recorded when available; unavailable captures are labeled `not run`.
- [ ] If image-to-code was used: major desktop/mobile discrepancies were reviewed, UI controls are implemented (not fake images), and assets are real.
- [ ] If optional animation showcase/export was explicitly required, its actual media capture/output and loop/fidelity checks were recorded; otherwise exports are not required.
