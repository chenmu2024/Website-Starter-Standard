# Risk-based release gates — lean delivery policy (V4.1 candidate)

**Product quality before process completeness.** This policy governs the application and ordering of the existing standards. It is not a blanket waiver or new checklist, report, workflow, repository, approval step or scheduled job. Use existing evidence and issue records once; never require a duplicate PDF, archive, dashboard or identical re-test merely for format. Explicit owner-approved scope and non-negotiable safety, accuracy, privacy and release constraints remain binding.

## Decisions by milestone

| Milestone | Actual blocker | Does not block |
|---|---|---|
| Develop / fix | Missing authorization for a new commercial scope; destructive changes or unsafe assumptions | Missing historical files, review signature, competitor score, analytics setup, deployment, indexing or ad approval |
| Preview / test | Cannot build or safely run; preview not protected from indexing or unsafe data | Final review, full release dossier, minor defects, external platform outcomes |
| Public launch (ad-free if necessary) | Missing or wrong required core feature/result, material P0/P1 defect, unsafe/privacy-violating behavior, broken critical user task/route, material mobile/accessibility/performance or intended technical SEO defect; missing essential actual tests/review for those risks | Cosmetic P2/P3, rejected prototypes/duplicate evidence, arbitrary numerical aesthetic/vendor score, external review/traffic outcomes, optional tool not installed, additional nonessential specialist evidence |
| Ads activation | Actual applicable provider approval, consent/privacy, safe placement and policy compliance | Ads disabled does not block launch |
| Qualification / operating evidence | Only claim verified milestones when supported by actual evidence | Search indexing, AI referrals, external backlink/ad review, revenue and field data can be pending without delaying technical launch |

Never publish a known serious defect, disable a real test, auto-update a visual baseline to hide regression, weaken privacy, or label NOT_RUN as PASS. Separate evidence/tool failure from observed product failure: fix an invalid test, reuse already valid evidence of the same release and scope, or use an equivalent documented test that demonstrates the same criterion. Do not require an unavailable external service or diagnostic score where equivalent first-party evidence exists. A required core behavior without credible evidence is not verified. Production-only evidence cannot logically be required before a production deployment; complete actual post-deploy verification immediately afterward, and withhold production/qualified status until passed. Keep preview noindex and never claim public acceptance based on preview only.

## Apply only relevant checks

- New site/major redesign: approved scope, actual independent core correctness, actual browser tasks, design selection/review and current visual/mobile checks, intended technical SEO, applicable privacy/security and deployment. Full product scope, no unfinished mandatory feature deferred to a later phase.
- Existing site narrow repair: reproduce defect, targeted regression, affected routes/data/security/SEO invariants; no new market research, three new prototypes, full competitor audit or repeated approval solely because a file changed. Expand scope if actual risk demands it.
- Reuse approved design/research and existing valid test cases where current and applicable; review the differences. Actual design exploration is needed for unresolved major visual decisions, not every page or ordinary implementation adjustment. Retain selected/current evidence and compact historical selection record per ARTIFACT-RETENTION.md.
- Competitor capability research: reuse actual approved intake observations, test representative core tasks against relevant competitors and investigate material gaps. Three to five competitors and all-feature scoring are a deep diagnostic option, not a launch prerequisite. No new research solely to satisfy a numerical quota; no fabricated observations. Score unknown if evidence insufficient; 90/95 are improvement targets, not independent release vetoes. Actual essential competitive deficiency affecting agreed core behavior is a product defect.
- Professional categories apply to the chosen product family and promised features, not all ten families or every listed example. Reuse one independent fixture/task and original report across multiple criteria where it genuinely proves each; do not duplicate runs solely for reporting. No paid tooling or recurring schedules added.
- Minor P2/P3 findings may be recorded in an existing issue or release summary with reason and priority; do not create extra signoff forms. Review only affected requirements when repairing a defect. If a genuine P0/P1 is found, fix and rerun the failed test plus relevant regression; no automatic production bypass.

## CI execution

Build and run actual core tests before document/review checks. Independent executable quality checks should continue after another check fails when prerequisites exist, so one round reveals the batch of defects. Final report and seal still fail closed for applicable required evidence. This is a developer feedback optimization, not a new launch gate. Do not turn CI green by using continue-on-error for product failures. Existing project-specific workflows may opt in to the updated template deliberately; no bulk overwrite.

This policy supersedes inconsistent wording about timing, duplicate evidence, optional scores and external dependencies, not substantive mandatory final product quality or truthful milestone reporting. Use the existing release-state contract; no invented qualified-launch status.
