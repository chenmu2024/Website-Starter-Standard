# Website Factory V4.0 — engineering standard

**Delivery priority (V4.1):** Follow [risk-based release gates](../RELEASE-GATE-POLICY.md). No duplicate evidence, arbitrary score or external-platform outcome may block development/preview or a safe technically complete launch. Actual required quality and truthful release-state evidence remain mandatory. Use proportionate affected-scope checks; do not add another approval or checklist.

This adds an executable scaffold for Node static/SSG sites, not a universal theme, completed product, SEO outcome or release authorization. Existing BUILD-INTAKE, UI Engineering, SEO/GEO and QA gates remain mandatory. Source approval assertions must be reviewed against the actual immutable source. No network or paid runtime services required for generation.

1. Copy contracts/build-intake.example.json OUTSIDE the clean standard checkout, replace every placeholder with real approved GO evidence, and retain one canonical primary intent per route.
2. From a clean standard checkout run `python factory/scaffold.py ../approved-intake.json ../new-site`. Destination must not exist. No existing site is modified. Output has route policies, locked validators, browser harness, mandatory major UI configuration, separate calculator/export examples and CI templates. Actual app, package lock, design artifacts, approved evidence and project-specific tests still required. The output is not deployable.
3. Configure preview and production build policies correctly; enable FACTORY_LIVE_ENABLED only after actual Cloudflare deployment and build-info setup. The HTTP acceptance job polls the exact main SHA, not just HTTP 200; it does not prove live browser interactions or gate Cloudflare's native deployment. Keep authorized deployment protection.
4. Adopt the monthly job instead of duplicate monthly schedules. It checks managed file hashes, npm audit and core tests, and optionally live HTTP. It does not deploy or auto-fix. Live version without an expected SHA is unverified; monthly artifact is separate from release.
5. Run `python tools/check_standard_lock.py --upstream ../Website-Starter-Standard` from generated project to identify upstream changes and local conflicts. Compare only a trusted clean upstream checkout. The lock protects copied validators and browser harness; customized workflows/manifests are deliberately outside auto-overwrite. Remote draft PR publishing is available as an explicitly authorized STABLE-only command; see adoption README.
6. Generated CI clears known generated reports before actual tests, then binds successful report hashes to the exact checkout and CI run. Review artifacts are still governed by design-lock and independent review; a report seal is not a signature or certification of screenshot truth.

## Remaining downstream work (not claimed completed)
- Verified design asset promotion and task-specific production pilot across families.
- Actual provider-specific runtime approval, live-browser acceptance and authorized remote PR execution; tools already exist but are not full downstream integration.
- Exercise the reviewed local Portfolio handoff and approved remote workflow on an authorized target; no automatic backlink readiness or qualification.
- Review the exact candidate SHA and [release scope](RELEASE-SCOPE.md); complete production-specific acceptance separately. No blanket migration, theme, domain purchase, deployment or paid service.

## Domain tasks (candidate 2)
Select explicit quality_pack in intake. Factory now copies the domain task contract runner and registry, requires scenario definitions on critical routes, and requires the actual three-engine/two-width task report. See [quality packs](../quality-packs/README.md). The fixture workflow exercises the harness; not a downstream product certification.

## Managed-file refresh
[Adoption tool](../adoption/README.md) now supports a clean-history, conflict-safe local review branch/worktree, including newly managed files when paths do not collide. No remote writes. Customized workflow/manifest migrations and full adoption remain explicit.

## Monetization and operating handoff (candidate 3)
[Monetization](../monetization/README.md) provides an optional disabled-by-default consent-gated script primitive and synthetic tests. [Contracts](../contracts/README.md) provides a read-only identity-checked handoff proposal matched to existing private Portfolio fields and Backlink Engine responsibilities. Neither modifies downstream sites or ledgers. Vendor approval, actual privacy/browser acceptance, and remote integration remain separate.

## Matched task benchmark
[Benchmark tool](../benchmarks/README.md) summarizes real observed matched task trials and withholds speed claims when either product fails. No fabricated measurements or independent visual approvals. Existing UI families remain candidate assets until actual review.

## Strict UI evidence (candidate 4)
Factory major UI enables strict validation by default: distinct PNG structure/dimensions, recorded artifact hashes, reviewed commit ancestry and no app changes after review. The legacy completeness API remains available for earlier integrations. Actual independent review remains mandatory. See UI Engineering release gate. No gold asset promotion based on this check alone.

## Real product pilots
Pitch Detector (audio) passed 48 actual browser tasks in [run 48749387486](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48749387486) at pinned source 8fdc4c4c53a1c82868a7d5d82c6008ef7cf0681f. Tournament Bracket Maker (tournament) passed 36 browser tasks in [run 48750671048](https://github.com/chenmu2024/Website-Starter-Standard/actions/runs/48750671048) at pinned source f8b0901f8683ddfea75cf9394cec7dbf10076778. Neither is complete adoption, independent UI approval or production authorization.

## Remote refresh proposal
The explicit stable-only publisher validates an isolated committed refresh and private allowlist, then optionally pushes a new branch and opens a draft PR. Never auto-merge, never run as a recurring service. Not exercised on a real target yet; no site has been changed.

## Recompiled CI report provenance (candidate 5)
The seal now requires the configured manifest, independently recompiles source reports, rejects mismatched summaries, incorrect core mappings, reused/unsafe paths, and hashes the manifest plus all available listed reports. A seal is consistency evidence only, not a signature or proof of honest test execution. Update copied workflow invocation and seal script together.

Generated projects now include the optional disabled provider configuration example, provider verification planner and instructions, with no injected advertising runtime. Regression checks inspect the actual generated YAML/manifest and execute copied CLI validators; a generated incomplete task contract must fail. This is not a full generated-site deployment test.
