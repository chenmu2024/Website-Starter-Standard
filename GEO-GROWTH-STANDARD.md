# GEO Growth and Distribution Standard

> Mandatory planning and evidence standard for every public website built from Website-Starter-Standard. Technical SEO remains governed by SEO-GEO-QUALITY-GATE.md. This standard extends GEO from on-page readiness to discoverability, citation-worthy assets, external distribution and measured outcomes. It does not guarantee AI citations or traffic. Reviewed 2026-11-28.

## 1. Operating principles

- Optimize for real user tasks and approved markets, not invented AI keywords. Preserve the approved keyword/canonical map and existing functionality; new independent intents require the normal research handoff.
- Default to no additional recurring cost; no paid API, sponsored content, subscription, backend or tracking service without owner approval.
- Separate implementation readiness, actual AI answers/citations, referral visits, and conversions. Do not infer one from another or from crawler visits.
- A small, useful site can launch without a blog, social profile, MCP server or external endorsements. No minimum backlink, word-count, posting, citation or vendor-score target.
- Reference mature competitors' practical functionality and user-task outcomes; document real differences, do not copy their proprietary data or assets.

## 2. Priority and applicability

| Level | Requirement | Acceptance |
|---|---|---|
| P0 | Search/indexability, truthful claims, privacy and licensing, core tool correctness | Existing technical and trust gates; failures block affected release |
| P1 | Task/answer map, original value, evidence provenance, explicit crawler policy, GEO plan and measurement setup | Applicable implementation and documented evidence required; unverified required checks block affected release |
| P2 | Actual third-party distribution, citation/referral monitoring, expanded tutorials and comparisons | Plan and track when useful; no dependence on external publication or ranking to launch |
| P3 | llms.txt, Markdown mirrors, machine-readable docs, OpenAPI, MCP, agent skills | Optional, based on actual integration demand and cost; N/A with reason |

Use PASS / FAIL / NOT RUN / N/A for checks. Use NOT RUN when evidence is missing; N/A requires a reason. No invented PASS. For previews, preserve noindex and privacy controls; test discoverability on the actual production host only.

## 3. Task-to-answer architecture (P1)

Complete the GEO section in SEO-GEO-PROJECT-BRIEF.md before mass production. For each core task, map non-brand discovery questions, comparison/alternative questions, how-to/compatibility questions, and brand verification questions to existing canonical URLs. Start with the highest-value tasks, not arbitrary page quotas.

Evidence sources: approved SERP research, actual Search Console queries, user feedback, support questions, community threads and observed AI answers. Mark untested prompts as hypotheses, not measured demand. Localize prompts by actual market, language, terminology, units, currency and use cases. Never silently change approved keywords.

Each important public route should expose in crawlable initial HTML, where applicable: what the tool does, inputs/outputs, direct answer or definition, a real worked example, limitations, source/date and internal links to related tasks. Keep useful tool functionality prominent. Use structured headings, tables and semantic HTML when helpful; do not add generic filler or duplicate AI-only pages. Comparisons require a real decision task, named criteria and current evidence, including limitations and alternatives. Use one canonical page per intent.

## 4. Citation-worthy assets and first-party proof (P1)

Prefer assets that can be cited without copying an entire product: reviewed golden calculations, original datasets (license permitting), method/algorithm explanations, compatibility matrices, independent sample inputs/outputs, before/after files, test reports, screenshots or short demonstrations. Each important tool should have at least one applicable proof asset or a documented equivalent already present on its page. Reuse the project's calculation/export/browser gates rather than inventing results.

For each asset record canonical public URL, claim supported, source or method, inputs/assumptions, units/precision, version/date, limitations, license, reproduction steps and update trigger. Publish a concise human-readable explanation on the canonical page; offer CSV/JSON/download only when useful and authorized. Keep sensitive user data and private saves out of public evidence. Use fictional synthetic examples only when explicitly labeled. No fake benchmarks, reviews, authors, testimonials, endorsements, or inflated usage numbers. Own-product comparisons must disclose the relationship and methodology; verify competitor facts against current sources and date.

## 5. Off-site discoverability (P2)

Select channels from actual audience behavior, not generic high-DR lists. Maintain a small distribution log (template supplied); target pages should be useful without the promotional claim.

| Channel | Legitimate contribution | Evidence |
|---|---|---|
| Reddit / niche forums / game communities | Answer an actual question with useful steps and optional relevant link; disclose affiliation and follow rules | Thread URL, date, status, actual text |
| YouTube / creator outreach | Real workflow demonstration, exact input/output and limitations; readable description/transcript when feasible | Published video URL, date, disclosure |
| GitHub / package registries | Useful independently usable code, dataset, examples or integration under a real license | Repository/release URL and license |
| Third-party blogs / resource lists / directories / wikis | Relevant factual resource or independent evaluation; submit through accepted channels | Submission URL, published URL or rejection |
| Product partners | Genuine integration or co-authored tutorial, where appropriate | Public integration documentation |

Avoid fake accounts/reviews, undisclosed sponsorships, link swaps solely for ranking, spam, bulk submissions and editing community resources against their rules. Do not claim submission = acceptance, acceptance = indexation, or mention = AI citation. Dofollow and DR are secondary; relevance, usefulness and independent evidence matter. External outreach/publication must be authorized by the owner and respect platform terms. Not every site needs every channel. Record candidate channels, priority, reason, cost and status; actual placement is never a release blocker.

## 6. Entity consistency and source discovery (P1)

Maintain real brand spelling, canonical production URL, product category, operator/contact and verified profile URLs where applicable. Align public documentation, tool pages, repository descriptions and structured data; do not fabricate sameAs links. Keep pricing, supported platforms, limits, versions and privacy claims consistent with actual behavior. Correct outdated third-party information through legitimate channels if feasible.

Separate search/retrieval bots, training controls and user-initiated fetchers. Review current provider documentation, robots.txt, HTTP status, canonical, noindex, CDN/WAF and rate limits for public pages. Record OAI-SearchBot and GPTBot separately; distinguish Googlebot from Google-Extended; review Bing and other providers when relevant. Robots is not authorization or access control. Do not disable WAF protections globally or expose private pages. User-agent HTTP probes are diagnostics only, not proof that real AI crawlers can access a site or that it is indexed. Record actual verified production policy and unknowns.

## 7. Agent interoperability (P3; conditional)

A simple browser calculator/generator normally needs no MCP, paid API or separate server. Developer/API products may benefit from a real quickstart, task-oriented documentation, Markdown, OpenAPI (actual API only), llms.txt and optional full docs, SDK examples, MCP or agent skills. Fish Audio's documentation ecosystem illustrates this pattern; see references below.

If selected, document user task, consumer, public endpoint, authorization, permissions, abuse/rate limits, cost, privacy, version compatibility and fallback. Validate real requests/results, schema/docs parity, error handling and stale/broken links. Use real public canonical links in llms.txt; don't include secrets, private routes, fabricated capabilities or unsupported ranking claims. Do not require AI-only files or schema for Google Search. Do not implement an MCP wrapper solely for a backlink or imply integration is approved before publication.

## 8. Measurement and iteration

Use templates/geo/prompt-observations.csv, distribution-log.csv and metrics-log.csv as lightweight logs (copy into each site or equivalent). Store dates in ISO 8601, use stable prompt IDs, retain answer/citation evidence with sensitive data removed. Use manual free checks by default; no automatic paid monitoring or terms-violating scraping.

- Baseline: select a small fixed panel (e.g. 10–20 if useful; smaller for a single-task site) with actual non-brand tasks, comparisons, how-to and separate brand prompts. Record country, language, platform/model, search enabled, test date and exact prompt. Repeat in independent sessions under reasonably consistent settings; report unavailable platforms NOT RUN. Preserve comparable denominator and record changes to prompts/method. Don't prompt the system to recommend the target brand or prime the result.
- Observe: for each valid run, record explicit brand mention, direct linked citation to own canonical site (verify URL), external citation domains/URLs, recommendation and competitors, if any. Distinguish linked citations from plain text mentions and third-party mentions. Retain evidence reference. Invalid/errors excluded and reported, not silently marked negative.
- Metrics: non-brand mention rate = runs mentioning brand / eligible completed non-brand runs; own-domain citation rate = runs linking own domain / eligible completed non-brand runs; report n, platform, market, period and separate branded results. Compare only equivalent panels. Treat small/noisy samples as directional, not population estimates. Never combine vendor visibility scores with referral analytics.
- Traffic: record actual measured AI referrer visits, landing pages, conversions and attribution limitations separately from Search Console/Bing search data; missing referrers or direct visits cannot be assigned to AI. Record available analytics coverage and consent requirements. Third-party estimates must be labeled, dated and not presented as first-party data.
- Cadence: baseline before launch if meaningful or first production week; review after 30/60/90 days, then monthly or when meaningful changes occur. Start with low-cost manual checks, choose actions from gaps: wrong facts → fix source/entity; missing answers → improve canonical task page; missing independent sources → legitimate contributions; weak traffic/conversion → inspect landing page and task completion. Record what changed and its deployment date, not causal claims.

## 9. Release and maintenance

New site / major SEO-GEO upgrade: complete task map, original asset/provenance, channel plan (or justified N/A), measurement plan, crawler policy and real page verification in SEO-GEO-RELEASE-EVIDENCE.md. Small maintenance changes: review only affected requirements, mark unrelated checks N/A. Production-only verification may be NOT RUN prelaunch; do not claim PRODUCTION_VERIFIED before actual checks. P2/P3 outcomes are not gating requirements; P0/P1 applicable implementation evidence uses existing release-state and severity rules.

Do not modify downstream repositories or deploy automatically from changes to this shared standard. Apply during each site's authorized build/maintenance; use real downstream checks. Do not chase arbitrary completeness beyond mature competitor task utility and verified scope.

### Engineering implementation

For new sites and major GEO upgrades customize `templates/geo/contract.example.json` as `tests/geo-contract.json`, copy `tools/geo_audit.py`, and execute against actual built HTML via the downstream quality workflow. Required offline GEO evidence joins the release manifest; source correctness, real visibility, live CDN/bot policy and manual review are separate evidence, not established by string checks. For projects without static HTML artifacts adapt the harness to captured raw server HTML and record the limitation. Do not weaken preview noindex to pass. Use `GEO-PROMPT-RESEARCH.md`, `GEO-DISTRIBUTION-PLAYBOOK.md`, `GEO-ANALYTICS.md`, `templates/geo/CONTENT-ASSET-TEMPLATE.md`, `tools/geo_report.py`, and `tools/geo_portfolio.py`. No automatic external posting or AI queries.

## 10. Reference links and case-study limits

- Google Search AI features: https://developers.google.com/search/docs/appearance/ai-features
- Google Search robots controls: https://developers.google.com/search/docs/crawling-indexing/robots/intro
- OpenAI crawler documentation: https://platform.openai.com/docs/bots
- Google spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Fish Audio product: https://fish.audio/
- Fish Speech code: https://github.com/fishaudio/fish-speech
- Fish Audio documentation source: https://github.com/fishaudio/docs
- Fish Audio models: https://huggingface.co/fishaudio

Fish Audio is a qualitative reference for task-specific pages, developer docs, open-source distribution, real demos, comparisons and partner integrations. Its paid-product resources and third-party traffic/visibility estimates do not establish causality or a ranking formula. Do not copy its costs, proprietary data, strategy claims or numerical targets into the starter. Provider guidance and competitor facts can change; check current sources during real implementation.
