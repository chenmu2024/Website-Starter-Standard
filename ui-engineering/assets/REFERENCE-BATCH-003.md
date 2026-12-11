# Batch 003 — domain-specific published evidence, not modern aesthetic endorsements
Inspected 2026-12-11: six products/sub-surfaces, ten actual official repository image files. Inspection date is not screenshot date. Several sources are visibly historical. Treat these as functional or domain-information references, not examples of the latest best visual design. No source screenshots rehosted. No live task execution or viewport comparison. 

## QGIS / Atlas
Reference use: FUNCTIONAL_REFERENCE_ONLY
- [Desktop training image: polygon, river and point layers](https://github.com/qgis/QGIS-Documentation/blob/master/docs/training_manual/basic_map/img/basic_map.png) — Git blob `d279b6c83a65c7efb1c77ff52076d13207b061bd`

**Observed pattern:** Map geometry is the main artifact. The layer list uses swatches, geometry semantics and visibility controls; scale and coordinate context sit outside the drawing. Keep selected region, legend and layer visibility consistent.

**Reject or limit:** Historical desktop GIS interface is dense; do not use toolbar density or obsolete chrome as an aesthetic reference. Geographic accuracy and map-data permissions are separate.

## FreeCAD / Blueprint
Reference use: FUNCTIONAL_REFERENCE_ONLY
- [Annotated FreeCAD 0.19 object/property/selection state](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/images/FreeCAD_interface.png) — Git blob `486b978a76e396fcf8609344f61eaaf95383bf21`
- [FreeCAD 0.18 cam groover model](https://github.com/FreeCAD/FreeCAD-documentation/blob/main/wiki/images/Cam-groover-screenshot.png) — Git blob `56a7225b3008abbe9336419cc0699e493fffdfcc`

**Observed pattern:** Connect object selection to physical parameter values and units; distinguish model view and editable properties. Give geometry sufficient screen area and provide an orientation cue for 3D models.

**Reject or limit:** Explicitly old 0.18/0.19 releases. Reject legacy toolbars and property-grid chrome as modern visual targets; machining calculators do not require a 3D editor.

## Actual Budget / Ledger
Reference use: LAYOUT_AND_DATA_REFERENCE
- [Budget overview, three months and categorized values](https://github.com/actualbudget/docs/blob/master/static/img/a-tour-of-actual/tour-budget-overview.png) — Git blob `0d8f2103ea2e225f6b0f8ff6a4fbe5743c64d0d8`
- [Cash-flow report with 2024 demo period](https://github.com/actualbudget/docs/blob/master/static/img/a-tour-of-actual/tour-reports-cashflow.png) — Git blob `f1c33ae2ec327768f2bc8d52a5314ae1c3a34192`

**Observed pattern:** Keep comparable months aligned in a grid and expose totals, subtotals and signs. Cash-flow bars share a zero baseline with explicit time range and reconciled summary figures.

**Reject or limit:** Historical demo dates do not establish current product version. Desktop multi-month grid is not a mobile template; do not copy its account chrome or rely on color alone.

## Anki / Classroom
Reference use: FUNCTIONAL_REFERENCE_ONLY
- [Desktop learning statistics, including empty Today state](https://github.com/ankitects/anki-manual/blob/main/src/media/Statistics.png) — Git blob `a5eeefe41ebb97fac31941fbaf702ab589077511`
- [Deck hierarchy and new/learn/due counts](https://github.com/ankitects/anki-manual/blob/main/src/media/decks_screen.png) — Git blob `e62c7a517b056b2613fc05c7c6fc4d5f5f73297c`

**Observed pattern:** Separate practice from progress analytics; show meaningful new/learning/due counts and honest empty states; use explicit time windows and upcoming workload.

**Reject or limit:** Do not turn a quick worksheet generator into a statistics dashboard. Older desktop screenshots and small chart labels are not mobile or contemporary aesthetic evidence.

## Lichess daily puzzle widget / Arcade
Reference use: LIMITED_GAME_ENTRY_REFERENCE
- [Android widget preview asset, not full gameplay](https://github.com/lichess-org/mobile/blob/main/android/app/src/main/res/drawable-nodpi/widget_daily_puzzle_preview_image.png) — Git blob `4a1302b8dfbad55c54a048dfcb2b7e8dd5335b92`

**Observed pattern:** A compact game entry can give the board most of the screen, retain consistent piece contrast and highlight a position with a clear state cue.

**Reject or limit:** Static widget preview only; no proof of legal move handling, gesture behavior, full game or date freshness. Do not reuse chess artwork or imply this is the full Lichess mobile UI.

## PianoBooster / Melody
Reference use: FUNCTIONAL_REFERENCE_ONLY
- [Annotated desktop practice view: score, playhead and accuracy feedback](https://github.com/pianobooster/PianoBooster/blob/develop/doc/images/LinuxScreenShotAnnotated.png) — Git blob `74101713c126a909f2f3d063df36973f185d9455`
- [Historical Windows practice screenshot](https://github.com/pianobooster/PianoBooster/blob/develop/doc/images/WindowsScreenShot.jpeg) — Git blob `db6b8db411e568ee9b82bccf4d824cd5e257b276`

**Observed pattern:** Synchronize notation, playhead and actual input feedback; distinguish correct/incorrect events and provide practice speed and part selection when the task requires it.

**Reject or limit:** Clearly historical desktop visual language; reject it as contemporary art direction. Do not claim microphone/MIDI behavior from screenshots or copy score/media assets. Use redundant non-color correctness feedback.

Registry totals: 22 unique candidates; 11 partial product reviews; 19 published image records; 0 fully gate-qualified live reference products. No gold promotion. 
