# GEO measurement logs

Copy these header-only CSV templates into an authorized downstream site or use equivalent logs. No sample rows are evidence. Use ISO 8601 dates, stable IDs, UTC or explicit offsets, and CSV quoting for commas/newlines. See [GEO-GROWTH-STANDARD.md](../../GEO-GROWTH-STANDARD.md).

- prompt-observations.csv: one row per independent run; intent_type = non-brand or brand, status = completed / invalid / not_run, yes/no/unknown for observations. Only eligible completed non-brand runs enter non-brand rate denominators. Keep evidence links or sanitized saved answers, record all cited URLs (semicolon-separated), model and search mode. An own-domain citation means an explicit verified link to the site, not a textual mention.
- distribution-log.csv: one row per candidate/contribution, status = planned / submitted / published / rejected / withdrawn / not_run; publication URL distinct from submission. Record disclosure and permission. Never call a placement indexed or cited without evidence.
- metrics-log.csv: one row per period/platform/market/metric; use eligible_n and numerator for rates, blank if not applicable, value/units as observed, source/report and attribution caveats. Separate referral sessions, conversions, citations, mentions and search metrics. Unknown values remain blank with status not_run; zero means measured zero. No personal user information. Use metric status `observed` or `not_run`.

## Local commands

Copy the tools and real logs into your project. Customize `contract.example.json` as `tests/geo-contract.json`; placeholder text intentionally fails. Choose actual built HTML paths, visible answer and proof excerpts, canonical URLs, provenance, and contiguous exact robots directive lines. Optional `llms_path` checks absolute Markdown links and local files only. This is not a robots parser, CSS renderer, external link checker or truth test. Keep live and manual checks separate.

```sh
python tools/geo_audit.py --site-dir dist --base-url https://YOUR-DOMAIN --contract tests/geo-contract.json --output release-evidence/geo.json
python tools/geo_report.py --logs geo-logs --own-host YOUR-DOMAIN --output release-evidence/observations.json
python tools/geo_portfolio.py --manifest portfolio.json --output portfolio-report.json
```

Copy the portfolio example and use relative paths to each site's real reports. Header-only logs yield NOT_RUN. Prompt report groups by recorded local date, platform/model/market/language/search mode and intent; unknown flags excluded separately per rate. Actual external citation URLs are manually verified; no live AI calls. See [prompt research](../../GEO-PROMPT-RESEARCH.md), [distribution](../../GEO-DISTRIBUTION-PLAYBOOK.md), [analytics](../../GEO-ANALYTICS.md) and [asset template](CONTENT-ASSET-TEMPLATE.md).
