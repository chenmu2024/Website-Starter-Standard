# Design First / Design Lock V3
Mandatory for new sites and major UI changes. Keep the existing V2 research and release gates. A shared standard is not a downstream adoption receipt.

## Production sequence
1. Task/SEO contract: approved routes, behavior, input/output and mobile task. Keep ads secondary.
2. Select design family from assets/FAMILIES.md; inspect actual current reference UI (5/3/2 rule); record source, date, desktop/mobile states, useful pattern and license. Discovery seeds are not evidence.
3. Complete the [art-direction brief](art-direction/ART-DIRECTION.md) for the project, including a product-specific visual thesis, original graphic provenance, typography and semantic colors, mobile composition and motion. Include the brief and defining assets in the design lock when approved. Produce three structurally distinct runnable prototypes with identical realistic content and successful task. No theme-only variants. Show matched 1440px and 390px captures, normal and reduced motion where relevant. Compare primary task and information hierarchy, not decoration.
4. An actual independent reviewer or owner reviews the captures and approves one direction in a dated record. Rejected, provisional, unavailable or unreviewed = NOT APPROVED. Do not invent reviewer identities. Existing release independent-review requirement remains.
5. Freeze selected prototype source, DESIGN.md, all local CSS/assets that define the prototype, and approved desktop/mobile captures and approval record. Use the design lock template. Hash all files; do not hash the manifest itself. Record explicit list of owned design source files; external references are not production dependencies.
6. Implement the actual representative core tool, compare real browser captures with approved design at matched viewport/state, fix deviations, then expand other approved routes. Preserve SEO/logic. Reopen lock for structural, brand, token or interaction-model changes. Minor implementation fixes that restore fidelity need no new design direction.
7. Final independent visual review per qa/VISUAL-REVIEW.md, existing browser/a11y/performance/SEO/ads and release gate. Candidate screenshots do not become approved baselines automatically.
8. Release full scope together after gates. Preview routes noindex, no paid runtime service, no automatic redesign during maintenance.

## Evidence and enforcement
Copy template to tests/design-lock.json and validator to tools/. Hash exact bytes with `python tools/validate_design_lock.py --hash path`. Commit the approved artifacts and manifest, then run `python tools/validate_design_lock.py --manifest tests/design-lock.json --root .`. Required artifact roles: design, prototype, desktop, mobile, approval; optional tokens and asset files must be included when used. Distinct real image files and unique paths are required. Reviewer, designer, date, selected direction, and approval status are required. Reviewer must differ from designer. A hash match demonstrates integrity only, not review authenticity, beauty or implementation fidelity. Rehashing without actual reapproval is prohibited. Retain review evidence and required CI; ensure branch protection/deployment policy separately.

## V4.1 lean evidence retention
See [artifact retention policy](qa/ARTIFACT-RETENTION.md). Rejected prototype binaries and duplicate interim reports are not mandatory repository uploads. Preserve actual selection observations and all selected/current quality evidence. No extra PDF or ZIP required. This changes retention only; no waiver of design exploration or final gates.
