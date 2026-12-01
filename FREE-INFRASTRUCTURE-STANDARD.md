# Free infrastructure and website portfolio operations standard

Mandatory for new sites and infrastructure changes; adopt incrementally for existing sites without disrupting production. Owner baseline: USD 0 recurring infrastructure spend, excluding approved domain registration/renewal. No paid plan, billing activation, chargeable API, or quota-overage exposure without explicit owner approval. Free tiers are not a permanent guarantee or SLA.

## 1. Architecture (P0)

- Default: GitHub repository + Cloudflare Pages, one production project per independently branded website, main production branch, static/SSG public pages and client-side tools (JS/WASM), local JSON/versioned data, localStorage/IndexedDB where appropriate. No unnecessary server, database, API, login or always-on process.
- Prefer portable static output, lockfiles, documented runtime/build commands, reproducible builds, independently hosted or vendored permitted assets, and no hard dependency on a proprietary backend. Preserve SEO/GEO, accessibility, calculation accuracy, privacy and existing URLs.
- Workers/Pages Functions, KV, D1, R2, third-party APIs and scheduled services are opt-in technical exceptions: document necessity, free-plan quota, expected peak and abuse exposure, billing requirements, exhaustion behavior, fallback and maintenance cost. Do not put a Function on every static request. Scope routes and test whether static assets bypass dynamic execution.
- Keep features useful without optional network services; handle quota exhaustion safely, not by silently switching to paid infrastructure. No automatic upgrades or paid fallbacks. Domain renewal and registrar lock are tracked separately.
- Do not force public repositories just to save Actions charges; preserve existing visibility and protect licensed data, secrets, and private business information. Use GitHub Organizations when legitimate ownership/team separation warrants them; do not use accounts/organizations to evade limits.

## 2. Accounts and ownership (P0)

- One personal GitHub identity per person under current GitHub terms (permitted machine-account exception is not a quota workaround). Do not register extra free identities to multiply quotas. If existing ownership is fragmented, inventory it and propose an orderly, authorized consolidation; never transfer/delete repositories without owner approval.
- Cloudflare supports additional standalone Free accounts for eligible users. Use one secure login, existing account first; create business-separated accounts only when justified by genuine ownership, security or operational isolation. Suggested grouping: General Tools, Gaming Tools, Development Lab. No mandatory new accounts, automatic creation, or quota circumvention. Confirm eligibility and terms before changes; grouping does not guarantee separate protection against user-level suspension or independent quotas.
- Do not migrate live domains, DNS, email routing, Pages projects, registrar or GitHub ownership merely for organizational neatness. A migration requires explicit approval, backed-up DNS/records, rollback and live verification.
- Enable 2FA/passkeys with a recovery method on GitHub, Cloudflare, registrar and recovery email; store recovery codes securely offline, not in repositories. Use an independently accessible recovery email (avoid sole dependence on a hosted domain). Prefer scoped expiring tokens, minimum repository/zone permissions and separate deploy credentials per project where supported. Never store tokens, user data or recovery codes in public manifests/logs. Verify account-level settings from authorized dashboard evidence, not source code.

## 3. Free quota reference and portfolio thresholds

Snapshot checked 2026-12-02; official linked docs and actual plan/account meters take precedence. Recheck before every new infrastructure service and at monthly portfolio review.

| Resource | Free reference | Internal warning / action |
| --- | --- | --- |
| Pages projects | 100/account, not routinely increased | 60 / 80 |
| Pages Git builds | 500/month, 1 concurrent/account, 20 min timeout | 300 / 400 |
| Pages static files | 20,000/project; individual asset 25 MiB | 10,000 / 16,000 files |
| Pages custom domains | 100/project | 60 / 80 |
| Workers projects | 100 on Free, separate from Pages | 60 / 80 |
| Workers + Pages Functions | 100,000 requests/day on Workers Free; 10 ms CPU/invocation | 50,000 / 80,000 daily requests |
| GitHub Actions private compute | USD 12/month included on Free (approx. 2,000 standard Linux minutes at USD 0.006/min; verify rates) | 60% / 80% |
| GitHub Actions storage | 500 MB included on Free | 60% / 80% |
| Git LFS | 10 GB storage and 10 GB bandwidth/month included on Free | 60% / 80% |
| Codespaces | 120 core-hours and 15 GB-month storage on personal Free | 60% / 80% |

Static asset requests without Functions/Workers execution are free/unmetered under current applicable product rules; this is not an unconditional bandwidth/SLA promise or permission to abuse service. Standard hosted runners for public GitHub repositories are free, but other metered products may incur charges. Actual plan limits, reset times, storage accounting, shared consumption, regional/rate and product-specific limits must be checked. Do not sum multiple accounts as an entitlement.

At warning: inspect actual portfolio usage, project counts, unnecessary previews and build/test duplication. At action: forecast next month's and peak usage; prune obsolete resources after confirming no live dependencies, batch deployments, optimize build paths/static files, request an official limit adjustment if available, or evaluate a compliant alternative host. Do not bypass quota or disable required tests/security. At a hard limit, stop nonessential new deploys/resources, preserve live sites, and escalate with evidence. No paid upgrade without approval.

## 4. Billing, CI and deployment discipline (P0)

- GitHub: for each billable scope/product configure zero incremental spending and stop-on-budget where supported; verify coverage and actual settings. A notification-only budget or unverified dashboard is NOT a hard spending cap. Do not enable new billing/payment methods without approval. Cloudflare: keep Free and do not activate chargeable services without approval; validate actual product plan and billing risks separately from zone plan.
- Production only from approved main commits. Preview deployments disabled by default when not needed; explicitly retain scoped previews for changes needing preview QA. Use branch/build-watch paths and CI path filters with safe dependency coverage; group/cancel superseded non-production CI jobs, use Linux standard runners, timeouts, bounded matrix/parallelism, short nonessential artifact retention (3–7 days) and dependency caches within quota. Preserve required QA and rollback evidence.
- One monthly scheduled GitHub Actions maintenance workflow per site where needed, preferably deterministic, read-only checks of dependencies/security, core tool smoke, links/robots/sitemap, deployment parity and meaningful performance drift. Spread runs across the month. Do not create daily rebuilds, scheduled content rewrites, paid AI/API checks, duplicate Cron/Codex tasks or Workers cron solely for routine maintenance. No deployment for unchanged content; urgent failures/security fixes may trigger targeted unscheduled work.
- Do not assume that an Actions success or preview implies production release; verify via CLOUDFLARE.md and RELEASE-STATE-CONTRACT.md. Keep previous known-good production artifacts outside Cloudflare's finite deployment retention where practical.

## 5. Backup and recovery (P0/P1)

- Monthly independent local backup of owned repositories with full Git refs/history (git clone --mirror / git remote update --prune, or git bundle create ... --all); verify repository integrity and restore into a separate directory. Include Git LFS objects and submodules separately where applicable; Git mirrors alone do not capture issues, release attachments, Actions artifacts, secrets or platform settings.
- Back up verified production artifacts and build metadata, lockfiles, data versions/licensing, configuration, DNS zone exports plus DNS proxy status, DNSSEC, email routing/MX/TXT, redirect/WAF rules, domain expiry and registrar ownership, account/project mappings, analytics/search property identifiers and deployment settings. Store private evidence encrypted/offline or in separately secured storage; never copy raw secrets into backups or public docs. Use separate secure secret recovery and rotation process.
- Optional independent private Git hosting backup (e.g. GitLab) if terms, permissions and free limits fit; not a mandatory second provider or fixed fee. Do not rely on a second repository in the same account alone.
- Restore drill at initial production readiness and at least quarterly for representative sites, plus after major architecture changes: clean checkout, install locked dependencies, generate static artifact, verify core task/SEO, deploy to authorized non-indexed test environment or locally, record timings and rollback. A simulated/local restore is not a verified live alternate-host failover. Never cut live DNS during an unapproved exercise.
- If GitHub access is lost: restore from independent backup; if Cloudflare service/access is lost: recover legitimate account or deploy portable artifact to an alternative suitable host, restore DNS via legitimate registrar controls and verify HTTPS, URLs, canonical/robots/sitemap, ads.txt and email. No guarantee of zero downtime or free alternate capacity.

## 6. Monthly portfolio inventory (owner/private storage)

Maintain one private record per site: repository/owner/visibility, Cloudflare account/Pages project, production domain/registrar/renewal date, production commit/build command/output, services/plans/paid exposure, monthly builds/Actions compute and storage, daily Workers peak if applicable, static file count, last backup + restore evidence, status, exception and next action. Record account-level quotas once per actual billing scope rather than summing duplicated per-site totals. Use a spreadsheet or Markdown; no paid dashboard or mandatory new system. Keep secrets out.

## 7. Required evidence and release acceptance

For new sites/infrastructure changes: document cost plan and exceptions, confirm expected free fit, actual Free settings and spending protection where available, project ownership, deployment trigger policy, monthly maintenance strategy and recovery procedure. Record statuses PASS / FAIL / NOT RUN / NOT APPLICABLE with date, evidence and next action. Missing dashboard access is NOT RUN, never an inferred PASS; distinguish code readiness from account-level financial/recovery verification. Block unapproved billable dependencies or quota bypass; do not claim account-level zero-cost verification until observed. Existing sites can adopt this gate at the next planned maintenance without destructive migration.

## Official references

- [GitHub Terms of Service](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)
- [GitHub included usage](https://docs.github.com/en/billing/reference/product-usage-included)
- [Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [Cloudflare Pages limits](https://developers.cloudflare.com/pages/platform/limits/)
- [Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
- [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- [Cloudflare account creation](https://developers.cloudflare.com/fundamentals/account/create-account/)
- [Cloudflare terms](https://www.cloudflare.com/policies/terms/)
