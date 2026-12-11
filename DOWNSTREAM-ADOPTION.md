# Adopt P0 quality gates in a downstream website

This repository is a shared standard, not a magic global GitHub Actions runner. For new sites and major GEO upgrades, apply `GEO-GROWTH-STANDARD.md`; copy the three `templates/geo/` CSV logs (or use equivalent project logs), fill the GEO project brief and release evidence, and run real downstream checks. Do not treat the example headers or a plan as measured visibility. Changes here do not automatically rewrite or enable CI in WoodLayout, Quilt Calculator, Math Works, CSV-QBO or other sites. Each site must adopt the templates and provide real project-specific commands.

## UI Engineering V3.0 adoption

For new sites and substantial UI redesigns, copy `tools/validate_ui_evidence.py`, customize `ui-engineering/templates/ui-evidence.example.json` as `tests/ui-evidence.json`, collect actual reviewed artifacts under `release-evidence/`, and apply the P1 browser workflow with `UI_ENGINEERING_SCOPE=major-ui`. Set real critical routes and reviewed visual routes; set both visual and ui-contract required=true in the release-evidence manifest; keep normal baseline update disabled. A template is not evidence. Narrow maintenance may explicitly use `narrow-fix` with documented scope and existing QA, never for major redesign. See `ui-engineering/qa/RELEASE-GATE.md`.

## A. One-time project integration

1. Preserve project-specific scope, locked keyword/intent/route map and current working calculation behavior.
2. Copy these files into the downstream repository:
   - tools/seo_audit.py
   - tools/validate_calculation_cases.py for any numerical calculator/converter/worksheet generator
   - tools/verify_deployment.py
   - templates/github-actions/website-quality.yml -> .github/workflows/website-quality.yml
   - templates/github-actions/website-post-deploy.yml -> .github/workflows/website-post-deploy.yml
   - templates/indexation-policy.preview.json -> tests/indexation-policy.preview.json
   - templates/indexation-policy.production.json -> tests/indexation-policy.production.json
3. Configure SITE_DIR, BASE_URL, PRODUCT_KIND, BUILD_COMMAND, CORE_TEST_COMMAND and BROWSER_TEST_COMMAND in the downstream CI. A calculator additionally configures CALC_RUNTIME_COMMAND and publishes tests/golden-cases.json based on actual independent calculations.
4. Fill required_routes and indexable_routes for that website, not the sample homepage only. The production list is explicit; a valid Sitemap is not permission to index every random built HTML route.
5. For Cloudflare Pages branch previews, preview_noindex_via=header is permitted in the offline preview policy only if the post-deployment X-Robots-Tag noindex is actually verified. Otherwise choose preview_noindex_via=meta and generate raw preview meta directives for all HTML.
6. Use branch protection or required status checks for the quality job once it is proven stable. The shared standard cannot configure repository branch protection automatically.

## GEO engineering adoption (new sites / major upgrades)

Copy `tools/geo_audit.py` and `templates/geo/contract.example.json` as `tests/geo-contract.json`; replace every placeholder with real project evidence, expected raw snippets, actual artifact paths and a contiguous robots directive block. Both quality templates require the audit; P1 manifest must require type `geo` with file `geo.json`. For SSR use real raw response captures or adapt the harness. Manual review remains required under the growth standard; the offline check cannot establish truth or live access. Use local report/portfolio tools as needed, not mandatory paid analytics. Existing downstream copies are not automatically changed.

## B. Avoid CI that only checks a template

- BUILD_COMMAND must perform an actual production or preview build and leave SITE_DIR with index.html.
- CORE_TEST_COMMAND must execute real application tests.
- BROWSER_TEST_COMMAND must run a real browser suite against the generated build or suitable preview server. Provide browser dependencies in the command or separate steps. A screenshot file without an executed test is NOT a browser pass.
- In calculator mode, CALC_RUNTIME_COMMAND must call the actual runtime engine, write release-evidence/calculation-observed.json and not reuse the expected-output code. The quality gate fails without the file.
- A non-calculator site uses PRODUCT_KIND=static, but still needs meaningful functional and browser tests.
- The sample tests in Website-Starter-Standard validate only the validator scripts themselves; they do not certify downstream websites.

## C. Build identity parity on Cloudflare

The live probe requires a deployed /build-info.json with a JSON object of the form:

    {"commit":"FULL_GIT_COMMIT_SHA"}

Generate this at build time from the actual deployed source commit. For Cloudflare Pages CI, CF_PAGES_COMMIT_SHA can supply it; for GitHub Actions, GITHUB_SHA is available (be careful: pull_request workflow SHA may be a synthetic merge commit rather than branch HEAD). Never publish a sample or manually typed made-up SHA.

For a Python-based build script:

    import json, os
    from pathlib import Path
    sha = os.getenv("CF_PAGES_COMMIT_SHA") or os.getenv("GITHUB_SHA")
    if not sha:
        raise RuntimeError("Deployment commit SHA unavailable")
    Path("dist/build-info.json").write_text(json.dumps({"commit": sha}), encoding="utf8")

Run the same site build on Cloudflare, not a different unpublished CI artifact. Check the intended merge SHA against the actual production build identity before marking the production site verified.

## D. Production follow-up

After Cloudflare confirms the authorized deployment:
- Manually launch the copied website-post-deploy.yml workflow with real production URL, intended SHA, preview URL (when applicable) and one critical route.
- Download its JSON HTTP evidence and separately verify actual browser functionality, UX/accessibility, Cloudflare AI/WAF account settings and any needed real physical printing or material tests.
- Complete GSC and Bing property/sitemap verification as independent post-launch tasks.
- Record explicit NOT RUN or NOT APPLICABLE for unavailable evidence; do not label crawler User-Agent spoofing as a real verified bot visit.

## E. P1 cross-browser, export and multilingual adoption

For a Node-based public site that needs the integrated P1 pipeline:

1. Install and lock Playwright: npm install --save-dev @playwright/test, then commit package.json and package-lock.json.
2. Copy templates/playwright/playwright.config.ts to the repository root, site-quality.spec.ts and visual-baseline.spec.ts into tests/e2e/, and visual.config.ts to the root as playwright.visual.config.ts.
3. Copy templates/github-actions/website-browser-quality.yml to .github/workflows/. Set the real build, core-test and preview-server commands, SEO production origin, required same-site route list and any primary-task selector. The workflow installs Chromium, Firefox and WebKit and executes five viewport widths per route.
4. Copy tools/seo_audit.py, tools/compile_release_report.py, tools/validate_export_artifacts.py, requirements-qa.txt, tests/indexation-policy.preview.json, and templates/release-evidence/manifest.example.json (rename to tests/release-evidence-manifest.json). Customize the required check list and all route paths.
5. For a calculator, also copy tools/validate_calculation_cases.py and its independently reviewed golden fixtures; set PRODUCT_KIND=calculator, implement CALC_RUNTIME_COMMAND and mark calculation required in the evidence manifest.
6. If the app exports files, copy templates/exports/export-manifest.example.json, customize expected content and page geometry, set EXPORT_MANIFEST and EXPORT_RUNTIME_COMMAND and mark exports required. The runtime command must create real files in EXPORT_OUTPUT_DIR; do not copy example files into the output directory.
7. Run the browser workflow once with QA_VISUAL_ROUTES_JSON='[]'. For true visual regression, follow [VISUAL-REGRESSION-BASELINES.md](VISUAL-REGRESSION-BASELINES.md): set QA_VISUAL_ROUTES_JSON to the approved routes and temporarily set QA_VISUAL_UPDATE='1' in the downstream GitHub Actions workflow. The explicit baseline-generation step runs on the same pinned ubuntu-24.04 runner, locked Playwright dependency and Chromium revision used by comparison CI. Download the uploaded candidate snapshots, inspect every route/viewport image, and commit only reviewed files from tests/e2e/__screenshots__/. Set QA_VISUAL_UPDATE='0' again before normal comparison CI. Never update snapshots automatically after a visual mismatch.

   On Windows PowerShell, with the local preview server already running, local images are previews only and must not be committed as Linux CI baselines:

       $env:QA_BASE_URL = "http://127.0.0.1:4173"
       $env:QA_VISUAL_ROUTES_JSON = '["/","/calculator/"]'
       npx playwright test --config=playwright.visual.config.ts --update-snapshots

   A developer may use this temporary local snapshot update to inspect a rendering, but those Windows files are not approved CI baselines. If the matching CI environment is unavailable, keep the visual gate NOT RUN rather than committing cross-platform snapshots.
8. Read INTERNATIONAL-SEO-AUTOMATION.md and copy templates/indexation-policy.multilingual.example.json only when the listed pages are genuine language/region equivalents. Use live verification for external-domain alternate links.
9. The unified report requires SEO and browser evidence. Required calculation/export checks must be enabled for the relevant product. Physical printer measurements, real-device screen readers, search indexing and Cloudflare account settings remain separate manual/first-party evidence.

The P1 workflow is a Node/Playwright template and pins Ubuntu 24.04 because browser dependency support must not drift with ubuntu-latest. The standard repository separately executes the copied browser harness against a deterministic fixture on all three engines; that validates the harness but does not certify downstream routes. Non-Node projects can reuse the Python validators and adapt their browser runner; do not force an unsuitable package manager or framework.

## F. Local checks on this standard itself

    python -m unittest discover -s tests -v

To review the canonical offline scanner without a policy:

    python tools/seo_audit.py --site-dir dist --base-url https://example.com --output report.json --fail-on error

For a site-specific preview/production policy, add --policy-json tests/indexation-policy.production.json (or the preview policy). The old scripts/seo_static_audit.py remains a compatibility adapter, not a separate implementation.

The new release probe makes real HTTP requests only when actually invoked in an environment with network access. It does not log into Cloudflare, buy domains, deploy sites, change WAF policies or use paid APIs.

## V3 design-lock adoption

Copy `tools/validate_design_lock.py` and `ui-engineering/templates/design-lock.example.json` into `tools/` and `tests/design-lock.json`. Keep real prototype source, DESIGN.md, token files and reviewed desktop/mobile captures and approval record in repository-relative paths. Populate each SHA-256 using `python tools/validate_design_lock.py --hash path/to/file`. Run `python tools/validate_design_lock.py --manifest tests/design-lock.json --root .`. The P1 template requires this for major UI, including baseline generation. Do not turn `narrow-fix` into a bypass. Enable required checks per repository and keep preview noindex until acceptance; this standard cannot configure deployment protections automatically.

## Task-first production transfer

Read `ui-engineering/qa/TASK-LAYOUT-CONTRACT.md` and case 001 before new major UI. Define task/state measurements before design selection. Optionally copy `tools/validate_task_layout.py` and `ui-engineering/templates/task-layout.example.json` as `tests/task-layout.json`, replace synthetic examples and wire actual browser measurements into the release manifest/checks where applicable. Preserve original browser assertions; add stateful navigation and normal public URL checks. This helper does not run a browser, certify evidence or replace existing mandatory gates. Avoid site-wide theme reuse. Record approved commit, release/rollback baseline and actual host parity separately.

## V4 engineering standard

For new Node static/SSG projects see [factory/README.md](factory/README.md). When manually adopting the updated P1 workflow also copy `tools/seal_release_evidence.py`. Existing project-specific checks and reviewed design assets remain mandatory. Do not replace working workflows blindly.

### V4 migration compatibility
Refresh only locked, unmodified managed files; RC2 rejects symlinks at any managed path component and validates the old lock against the historical standard blob. Do not treat manually customized files as safe replacements. Projects without a standard-lock.json must adopt by reviewed manual mapping, not the refresh tool. Existing P1 copies must migrate seal_release_evidence.py and its workflow invocation together: pass `--manifest "$RELEASE_EVIDENCE_MANIFEST"`; preserve project-specific checks. The refreshed validators do not automatically migrate customized workflows. Keep the old workflow and validators together until the new paired migration passes real project CI. No remote write from candidate versions.
