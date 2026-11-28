# GEO measurement logs

Copy these header-only CSV templates into an authorized downstream site or use equivalent logs. No sample rows are evidence. Use ISO 8601 dates, stable IDs, UTC or explicit offsets, and CSV quoting for commas/newlines. See [GEO-GROWTH-STANDARD.md](../../GEO-GROWTH-STANDARD.md).

- prompt-observations.csv: one row per independent run; intent_type = non-brand or brand, status = completed / invalid / not_run, yes/no/unknown for observations. Only eligible completed non-brand runs enter non-brand rate denominators. Keep evidence links or sanitized saved answers, record all cited URLs (semicolon-separated), model and search mode. An own-domain citation means an explicit verified link to the site, not a textual mention.
- distribution-log.csv: one row per candidate/contribution, status = planned / submitted / published / rejected / withdrawn / not_run; publication URL distinct from submission. Record disclosure and permission. Never call a placement indexed or cited without evidence.
- metrics-log.csv: one row per period/platform/market/metric; use eligible_n and numerator for rates, blank if not applicable, value/units as observed, source/report and attribution caveats. Separate referral sessions, conversions, citations, mentions and search metrics. Unknown values remain blank with status not_run; zero means measured zero. No personal user information.
