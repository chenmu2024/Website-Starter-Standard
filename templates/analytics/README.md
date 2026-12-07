# GA4 reference adapter

Optional module: GA4 is OFF by default. Ordinary websites use Cloudflare Web Analytics and Search Console; do not copy this adapter or create a GA4 property unless GA4 is explicitly selected. For selected projects, copy ga4.mjs. It is a reference for safe public pages, not an automatic consent manager or a complete analytics integration. See ../../ANALYTICS-STANDARD.md for conditional requirements. No Google Cloud API or billing is required for manual GA4 setup.

Example environment variables (leave empty until provisioned):
```dotenv
PUBLIC_GA4_MEASUREMENT_ID=
PUBLIC_GA4_HOSTNAME=
```

At build time pass your framework's public variables into createAnalytics. Instantiate once per browser document. Define a reviewed static page map and enumerated tool IDs/formats, e.g. pages: { home: { path: "/", title: "Home" } }, tools: ["calculator"], formats: ["pdf"]. Only call start({ consent: true, pageKey: "home" }) after a valid positive choice. Call page(key) once on each reviewed SPA route transition, and event("tool_complete", {tool_id: "calculator"}) only upon actual success. For withdrawal, persist denied, call stop(), handle relevant cookies and reload without tags. Do not use in mixed sensitive SPAs unless their full transitions and auto-event payloads are proven safe. Never supply user-controlled page titles, route strings, tool IDs or other payloads. Referrer is intentionally suppressed in manual events; attribution may be incomplete. Do not add another GA/GTM tag. Disable automatic history pageviews and unreviewed enhanced measurement in the actual property. Confirm actual payloads and receipt; the adapter does not guarantee privacy or GA4 acceptance.

For SSG/MPA integrate in the shared public layout; for SPA use one stable instance. Do not collect on preview, localhost or private routes. Cloudflare Web Analytics remains independent. No package dependencies or paid service. The starter ships a copyable reference, not a claim of downstream deployment.
