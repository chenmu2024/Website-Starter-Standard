# UI Engineering V3.0 — mandatory design-to-release workflow

This module is the canonical UI **process** for new sites and substantial redesigns. Root DESIGN.md remains the project visual truth; TASTE, IMPECCABLE, MOTION and VISUAL-REGRESSION policies govern implementation and QA. Do not maintain duplicate engines or fork SEO standards. Small bug fixes use proportionate existing-site checks, not mandatory redesign.

1. After approved build intake, begin UI work with current global frontier research (not competitors): research/FRONTIER-UI.md.
2. Read preferences/UI-PREFERENCES.md and prior approved feedback; analyze competitor tasks, functionality and UX friction separately. Never equate traffic with design excellence.
3. Define product task map, mobile-first success, page kinds and 3 distinct runnable high-fidelity prototypes using identical content, representative data and interactions. Compare desktop/mobile captures; use prototypes/PROTOCOL.md. No production route expansion.
4. Select one direction with explicit tradeoffs and independent visual critique where available. Lock the project DESIGN.md, tokens, route patterns and motion rules before mass implementation. Research may precede prototype code; prototypes are isolated, not production pages.
5. Build the real core tool page; compare against selected prototype, then complete all approved routes. Use design-patterns, components, motion and mobile guidance. Do not copy reference brand assets or install a UI library just because it is fashionable.
6. Capture real states, assess accessibility, task success, mobile, performance, ads and SEO, then review screenshots independently of implementer. Run existing Playwright and approved visual baselines. Use qa/RELEASE-GATE.md and the evidence validator.
7. Release only after required evidence passes; persist accepted DESIGN.md, snapshots and feedback. No automatic redesign during monthly maintenance. Apply RELEASE-STATE-CONTRACT.md; CI PASS does not mean deployment or subjective beauty certification.

For every substantial new build or redesign, copy templates/ui-evidence.example.json to tests/ui-evidence.json and customize, copy tools/validate_ui_evidence.py, store evidence in the target project's reviewed evidence directory, and wire the existing website-browser-quality workflow. See qa/RELEASE-GATE.md. Inability to use real browsers or independent review must be recorded honestly; no invented PASS. Reference source URLs are discovery seeds, not timeless quality endorsements. No paid services, runtime APIs, or new hosting required. 

## V3.0 production layer (2026-12-11)

- [Design lock](DESIGN-LOCK.md): freeze actual reviewed design assets before implementation; separate approval from final visual review.
- [Asset registry](assets/registry.json) and [families](assets/FAMILIES.md): reusable product-specific visual patterns, not a universal theme.
- [Production lab](prototypes/production-lab.html): three original interactive starter examples; illustrative, not approved project prototypes.
- [Review rubric](qa/VISUAL-REVIEW.md) and [feedback log](preferences/feedback.example.json): observable defects and genuine owner feedback; no fabricated scores or approvals.
- Adopt `tools/validate_design_lock.py` and `templates/design-lock.example.json` with the existing evidence gate. The lock is necessary but not sufficient; all previous gates remain.

### Reusable assets batch 001

[12 reference candidates](assets/REFERENCE-BATCH-001.md), [8 original runnable interaction patterns](components/component-lab.html), [6 motion specifications](motion/PATTERNS-001.md). The component-lab workflow tests real interactions and generates desktop/mobile screenshots; screenshot inspection and approval remain separate. Candidates are not reviewed assets.

### Full-page prototype batch 001

[Open the prototype catalog](prototypes/full-page/index.html) (download and open locally). Three runnable product-specific studies: Studio, Blueprint and Arena. See [scope and evidence](prototypes/full-page/README.md). Chromium CI exercises actual task flows at 1440/390 and normal/reduced motion; visual approval remains separate.

### Full-page prototype batch 002

[Catalog](prototypes/full-page/index.html) now contains seven full-page candidate studies. Melody, Atlas, Classroom and Playground add real note-frequency selection, schematic region selection, worksheet generation and local random draws. Separate browser smoke exercises both viewports and reduced motion. No visual approval or production deployment is inferred.

### Full-page prototype batch 003

[Catalog](prototypes/full-page/index.html) now contains 12 full-page candidate studies, one for each design family. Precision, Arcade, Canvas, Ledger and Codex add conversion, a playable puzzle, SVG editing/export, mathematical projection and fictional item search. Candidate assets remain unapproved pending real visual review. No downstream deployment.

### First real prototype visual review

[Review 001](qa/PROTOTYPE-REVIEW-001.md) documents observed defects from actual downloaded browser captures and six corrective changes. All twelve candidates remain unapproved; neither reviewer independence nor elite aesthetics is claimed.

### Same-task audio pilot

[Three comparable audio design directions](prototypes/audio-pilot/index.html) with shared local audio effect processing and WAV export. [Scope and reference research](prototypes/audio-pilot/README.md). Candidate only, no approved design or production modification.

### Instrument kit — candidate reusable primitives

[Portable CSS and DOM helpers](components/instrument-kit/README.md) with Studio/Paper demonstration, actual local import and timer. Six patterns are grounded in audio pilot review; reusable variants may overlap batch 001 and are not independent approval. New cross-browser workflow generates original demo screenshots. [Audio pilot review 004](qa/AUDIO-PILOT-REVIEW-004.md).

### Published-image visual research

[Batch 002](assets/REFERENCE-BATCH-002.md) records five products and nine actual official published images inspected, with source blob identities and limits. [Transfer patterns](assets/TRANSFER-PATTERNS-001.md) turn findings into task-specific acceptance experiments. [Evidence levels](assets/EVIDENCE-STATUS.md) distinguish partial image inspection from full live-reference review and gold approval.

### Domain reference batch 003

[Six domain references / ten published images](assets/REFERENCE-BATCH-003.md) expand Atlas, Blueprint, Ledger, Classroom, Arcade and Melody coverage. [Domain-specific transfer patterns](assets/TRANSFER-PATTERNS-002.md) define practical test experiments. Several screenshots are explicitly historical or partial; do not use as contemporary art direction or count them as live reviewed references.

### Art direction protocol and original specimen lab

[Production art-direction protocol](art-direction/ART-DIRECTION.md), [draft brief](art-direction/ART-DIRECTION.example.json), and [three original functional specimens](art-direction/index.html) translate official design-case research into product-specific identity choices. Design Lock now requires the brief; no gold asset claim or new live-reference credit. Specimen browser tests verify functional state, selected contrast pairs, reduced motion and no external requests.

### Twelve-family visual starting assets

[Catalog](art-direction/family-assets/index.html) and [registry](art-direction/family-assets/registry.json) contain twelve original candidate vector marks and product-specific visual roles. No approved identity, trademark clearance or downstream release. Corrected prior contrast-test parsing of three-digit CSS hexadecimal colors; rerun the complete art-direction browser suite before accepting.

### Art-direction contract gate

Major-UI downstream workflow template now invokes [validate_art_direction.py](../tools/validate_art_direction.py) after the design-lock check. Approved art-direction brief, original graphic and review evidence are bound by hashes, and completeness and selected contrast pairs are checked. New unit tests use synthetic fixtures only. No existing website workflows were updated; adopt deliberately.

### Task motion kit / batch 002

[Runnable task-motion studies](motion/task-motion-kit/README.md), [motion pattern contract](motion/PATTERNS-002.md) and portable WAAPI helper. Six task studies with explicit immediate state, cancellation, reduced motion and actual local processing. One is intentionally direct without animation. Candidate only; overlap with prior patterns not double counted. New browser tests and captures require review.

### Task-led production asset selection

[Asset selection](assets/ASSET-SELECTION.md), [12-family capability registry](assets/SELECTION-REGISTRY.json), [intake template](templates/ui-asset-intake.example.json) and [planner](../tools/plan_ui_assets.py) generate a project-specific candidate asset plan before prototypes. No forced module use, no automatic deployment or approval. Unit tests cover all twelve families and explicit scope constraints.

### First deployed V3 production case

[Fusion production case 001](cases/FUSION-PRODUCTION-001.md) records actual owner rejection, three structural alternatives, task geometry corrections, approval, public-build regression and live HTTP parity. Owner approved and deployed; independent review not run, not gold. [Task-first layout contract](qa/TASK-LAYOUT-CONTRACT.md) and portable geometry checker convert lessons into downstream project-specific acceptance. No forced theme reuse; no new runtime service.

## V4.1 lean evidence retention
See [artifact retention policy](qa/ARTIFACT-RETENTION.md). Rejected prototype binaries and duplicate interim reports are not mandatory repository uploads. Preserve actual selection observations and all selected/current quality evidence. No extra PDF or ZIP required. This changes retention only; no waiver of design exploration or final gates.
