# SEO / GEO Release Evidence

> Implementation evidence only. Record research/approved keywords origin under `BUILD-INTAKE-CONTRACT.md` and `SEO-GEO-PROJECT-BRIEF.md`; no independent demand or revenue claim belongs here.

> Fill this for an SEO-sensitive release. Record evidence, not assumptions. Use N/A when a category truly does not apply.

## Release

- Project:
- Production URL:
- Branch/commit:
- Release date:
- Reviewer:

## P0 state/source evidence (record the actual current deployment)

- Release state per RELEASE-STATE-CONTRACT.md (IMPLEMENTED / CI_VERIFIED / PREVIEW_VERIFIED / PRODUCTION_VERIFIED):
- Browser/production environment and exact commit SHA:
- Real downstream workflow run URL (not the starter repo's own unit tests):
- Current Cloudflare deployment ID and custom-domain build identity evidence:
- Preview noindex evidence, including actual X-Robots-Tag if edge-managed:
- Calculation independent golden cases + real runtime comparison (or N/A):
- Production HTTP probe output and explicit missing checks:
- Zone-level AI/WAF policy evidence (or NOT RUN):
- GSC/Bing and AI citation data status (separate, never inferred from crawlable HTML):
- Real hardware/material/print acceptance (or NOT RUN):

## 1. Build and deterministic checks

| Check | Command/tool | Result | Evidence / notes |
|---|---|---|---|
| Type/lint/build | | | |
| Required routes | | | |
| 404/redirect behavior | | | |
| Broken internal links | | | |
| Broken assets | | | |
| Sitemap coverage | | | |
| Canonical/robots parity | | | |
| Duplicate title/description/H1 | | | |
| Structured-data syntax | | | |
| hreflang parity | | | |
| BCP47 hreflang code validity and duplicates | | | |
| Self-reference and reciprocal return links | | | |
| Target canonical and explicit language-group completeness | | | |
| External-domain alternate verification (live crawl) | | | |
| Orphan pages | | | |

## 2. Raw HTML verification

Sample important indexable pages and record whether critical SEO content is present before client JS.

| Route | Title | H1/main answer | Canonical | Robots | Critical links | Schema |
|---|---|---|---|---|---|---|
| | | | | | | | |

## 3. Intent / content quality

- Approved keywords preserved:
- One canonical destination per primary intent:
- No new near-duplicate AI-query pages:
- Programmatic sample reviewed:
- AI-assisted/generated content adds original value:
- Direct answers are useful and not keyword-stuffed:
- Factual/changing claims have valid sources/check dates:

## 4. GEO / AI-search evidence

- Important answer blocks are self-contained:
- Original value present (tool/data/examples/screenshots/analysis):
- Entity naming consistent across copy/metadata/schema:
- No unsupported "AI visibility" claims:
- No unnecessary AI-only markup/files:
- Google-Extended/training crawler policy reviewed separately from Search:
- `llms.txt` present only if there is a real interoperability reason:

### GEO growth evidence (see GEO-GROWTH-STANDARD.md)

| Check | Priority | Result (PASS/FAIL/NOT RUN/N/A) | Evidence / rationale |
|---|---|---|---|
| Task/non-brand prompt to approved canonical map | P1 | | |
| Real proof asset with method/source/date/license and limitations | P1 | | |
| Raw public page answer/example and entity consistency | P1 | | |
| Search/training crawler policy and applicable live CDN/WAF evidence | P1 | | |
| Relevant distribution plan and measurement setup | P1 | | |
| Real external publication / mentions (not merely submissions) | P2 | | |
| Fixed-panel AI mention/citation observations, denominator and evidence | P2 | | |
| Observed AI referrals and conversions, attribution limits | P2 | | |
| Real agent integration/doc tests, security and cost if selected | P3 | | |

Record logs, observed dates, source, production commit and 30/60/90-day follow-up. Attach actual `geo.json` from `tools/geo_audit.py` and separately document human review, live policy and limitations; offline PASS is not AI visibility evidence. External publication or AI traffic is not a release blocker; missing data is NOT RUN, never PASS. Apply relevant P0/P1 rules and release-state boundaries.

## 4A. Page-type trust / structured-data evidence

Follow `TRUST-AND-STRUCTURED-DATA-GATE.md`. Use PASS / FAIL / NOT RUN / N/A and supply reasons for N/A. Do not claim a release passed when applicable P0/P1 checks are unverified.

| Check | Page type / route | Actual test or URL evidence | Severity (or N/A) | Result and rationale |
|---|---|---|---|---|
| Site/operator identity, matching WebSite/Person/Organization/WebApplication schema | | | | |
| Authentic sameAs and editorial author/date fields if applicable | | | | |
| Formula, units, rounding, sample expected outputs and edge cases | | | | |
| Official sources/effective dates for regulatory/financial calculations | | | | |
| Browser/network/storage/analytics/ad data flows match Privacy copy | | | | |
| About/Contact/Privacy/Terms and applicable limitations/disclaimers | | | | |
| Syntax, semantic accuracy and Google schema eligibility checks separately | | | | |
| Vendor GEO issues triaged; optional items N/A or documented | | | | |

P0/P1 errors block affected release; P2 improvements can be documented as owner-approved follow-up. Optional P3/N/A items never independently block release.

## 5. Performance / UX / accessibility

Record actual tools/results when measured.

| Check | Environment | Result | Notes |
|---|---|---|---|
| Chromium / Firefox / WebKit | | | |
| Viewport matrix 360/390/768/1024/1440 | | | |
| Visual snapshot baseline | | | |
| Browser runtime errors / broken images / accessible names | | | |
| Mobile layout | | | |
| Desktop layout | | | |
| LCP lab | | | |
| INP/interactivity lab | | | |
| CLS lab | | | |
| Keyboard/focus | | | |
| Touch targets | | | |
| CSV export content parity | | | |
| PDF text/page count/page dimensions | | | |
| SVG geometry and viewBox | | | |
| Physical print measurement (human evidence only) | | | |
| Reduced motion | | | |

Do not label lab data as CrUX field data.

## 6. Production verification

- Production deploy completed:
- Production commit/version confirmed:
- robots.txt reachable:
- sitemap reachable:
- Canonicals use production host:
- Important routes return expected status:
- Social images/assets reachable:
- No obvious runtime/console failures:

## 7. Search Console / post-launch follow-up

Only fill when data exists.

- Sitemap submitted/accepted:
- Indexation checked:
- Query/page baseline exported:
- Generative-AI Search reporting reviewed:
- Multimodal/image-input reporting reviewed if relevant:
- CrUX field data available:
- Follow-up date:

## 8. Drift baseline

For important routes preserve:

- title/meta
- H1/headings
- canonical
- robots
- hreflang
- schema types
- main-content fingerprint/word count where useful
- critical internal links
- sitemap membership
- status/redirect target
- performance snapshot

Baseline location:

## 9. Findings and exceptions

For each unresolved exception record severity, owner, due date and verification method.

| Severity | Route/component | Finding | Why accepted now | Owner | Verification |
|---|---|---|---|---|---|
| | | | | | |
