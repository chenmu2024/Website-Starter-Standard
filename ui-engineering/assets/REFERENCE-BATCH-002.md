# Batch 002 — Official published image inspection
Reviewed 2026-12-11: 5 products, 9 actual official published image files, individually opened and visually inspected. Some images are documentation annotations, app-store-style marketing frames or older screenshots. The date is inspection date, not screenshot date. No live browser/mobile viewport validation or independent review. No images are rehosted here. 

## Penpot / Canvas
- [Desktop-style light workspace; framed documentation image](https://github.com/penpot/penpot-docs/blob/main/img/interface/workspace-light.webp) — Git blob `83606806debf8341b9e8ea8f75d08b8738a1ef4d`
- [Desktop-style dark workspace; annotated documentation image](https://github.com/penpot/penpot-docs/blob/main/img/interface/workspace-dark.webp) — Git blob `6c15bb526e272f8d4a3f377bc4a0e8feae5ec416`

**Observed pattern:** Keep the edited artifact central; contextual inspector and selected object share a clear selection signal. Separate neutral application chrome from document color. A compact floating toolbar and fixed ruler/palette preserve workspace.

**Do not transfer:** Do not copy its panels to simple calculators; small dense inspector controls need a distinct mobile interaction design.

## Excalidraw / Canvas
- [Mobile marketing frame: editing state](https://github.com/excalidraw/excalidraw/blob/master/public/screenshots/virtual-whiteboard.png) — Git blob `6a99fbc78dfb309fbe2b2807c183ee115226db3c`
- [Mobile marketing frame: export state](https://github.com/excalidraw/excalidraw/blob/master/public/screenshots/export.png) — Git blob `b25253a71dc38f42f3756b4f2dcfc1d015ef7f49`

**Observed pattern:** Keep a mobile canvas uncluttered; place common commands on compact toolbars and move export settings into a distinct task surface with a real preview and explicit output choices.

**Do not transfer:** Historical framed images do not establish current touch sizes or responsiveness. Do not clone hand-drawn brand identity or assume hidden controls are discoverable.

## Windows Calculator / Precision
- [Desktop application standard calculation state](https://github.com/microsoft/calculator/blob/main/docs/Images/CalculatorScreenshot.png) — Git blob `257ffd15d94e381ef30db544acae2e2f16539d0c`

**Observed pattern:** Make result typography dominant, visually group equivalent actions, reserve one vivid accent for the definitive action and distinguish unavailable memory operations.

**Do not transfer:** Desktop native interface is not mobile web evidence. A keypad is unnecessary in many typed-input calculators; use task-specific compact layout.

## Squoosh / Studio
- [Narrow portrait-format onboarding showcase](https://github.com/GoogleChromeLabs/squoosh/blob/dev/src/static-build/assets/screenshot1.png) — Git blob `53c76947aa4d720ce7d117cb3a34626dfbd4a072`
- [Narrow portrait-format split comparison showcase](https://github.com/GoogleChromeLabs/squoosh/blob/dev/src/static-build/assets/screenshot2.jpg) — Git blob `35b54540ee312fd218082c00b4d9a3ae6aa78ec7`
- [Wide onboarding showcase](https://github.com/GoogleChromeLabs/squoosh/blob/dev/src/static-build/assets/screenshot4.png) — Git blob `5aab356dc364b54ab73775a0cb32bd44fdeefdcf`

**Observed pattern:** Make import a single clear focal action with sample inputs, then switch to the artifact as the workspace. Use an aligned before/after comparison and contextual exact result metrics rather than a generic before/after marketing illustration.

**Do not transfer:** Historical promotional images are not fresh viewport captures; do not copy branded shapes, sample imagery or colors. Floating controls must not conceal task-critical content at small widths.

## Bruno generated API documentation / Codex
- [Wide generated documentation example, not primary API client editor](https://github.com/usebruno/bruno/blob/main/packages/bruno-app/src/components/Sidebar/Collections/Collection/GenerateDocumentation/demo.png) — Git blob `bced392e4f0e3b80e3761000d8588768be9c80c3`

**Observed pattern:** Make hierarchy explicit with selected navigation, plain-language operation title, metadata and aligned executable examples. Let the technical content itself provide visual interest.

**Do not transfer:** This is generated documentation, not the full Bruno app. Not evidence of mobile usability or live requests; demo data is not actual credentials.

Registry counts: 16 unique candidates; 5 partial published-image reviews / 9 image records; 0 full gate-qualified reference products. The prior three audio references remain in the audio pilot research README and are not double-counted in the registry. No product ranking or gold certification is implied.
