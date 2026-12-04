# Best UI benchmarks — concrete reference selection (2026-12-04)

"Best" is a project-specific design judgment, not an objective global ranking. Select outstanding visual craft and relevant real interactions; GitHub stars, traffic, awards, recency and screenshots alone cannot establish product quality. The list below is a discovery starting point, not a permanent template. Prefer actual current product screens or official design walkthroughs. Only say a reference was inspected if actually viewed; links are not evidence of visual inspection.

## Source priority and what to learn
| Source | URL | Use |
|---|---|---|
| Linear UI refresh (2026-03-12) | https://linear.app/changelog/2026-03-12-ui-refresh | calm high-density workspaces, contrast, navigation, action placement |
| Linear design process | https://linear.app/now/behind-the-latest-design-refresh | coherent tokens and hierarchy; restrained product polish |
| Figma UI3 | https://www.figma.com/blog/behind-our-redesign-ui3/ | canvas-first editing, toolbars, inspector hierarchy |
| Figma pattern library | https://www.figma.com/blog/figma-pattern-library/ | component consistency and real product patterns |
| Spline editor/docs | https://docs.spline.design/basics/what-is-spline | 3D viewport, material and object controls, immediate feedback |
| Desmos calculator | https://www.desmos.com/calculator | expression-to-result linkage, precise graph, minimal distractions |
| Desmos 3D guide (updated 2026-08-24) | https://help.desmos.com/hc/en-us/articles/19796006153997-Getting-Started-Desmos-3D | interactive 3D axes, touch/rotation, controls |
| Apple HIG | https://developer.apple.com/design/human-interface-guidelines/ | control affordance, mobile interaction, typography and layout |
| Mobbin web screens / flows | https://mobbin.com/explore/web | shipped products by task and component; free-access material only |
| Refero | https://refero.design/ | web-product screen patterns; check current access |
| Awwwards | https://www.awwwards.com/websites/ | recent juried visual work; mostly marketing, not proof of workspace usability |
| CSS Design Awards | https://www.cssdesignawards.com/ | recent award selections for typography/composition/motion; site published Dec 3, 2026 selection at time of research |
| GitHub design references | https://github.com/VoltAgent/awesome-design-md | inspect brand-specific design specs, extract principles rather than clone |
| GitHub implementation guidance | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill ; https://github.com/anthropics/skills/tree/main/skills/frontend-design ; https://github.com/pbakaus/impeccable ; https://github.com/Leonxlnx/taste-skill | study typography, spacing, palette, task-specific design and anti-generic guidance; no mandatory installation |
| UI primitives | https://ui.shadcn.com/ ; https://react-spectrum.adobe.com/react-aria/ ; https://motion.dev/ | accessible building blocks and purposeful motion, not finished visual identities |

Official Linear, Figma, Desmos, Spline, Mobbin, CSS Design Awards and awesome-design-md sources were located in the 2026-12-04 public research. Other names are discovery candidates, not a claim that their newest UI has been visually audited.

## Match references to actual product surface
| Site family | Candidate product references (check actual current UI) | Transfer to design |
|---|---|---|
| CAD / mesh / machining | Figma, Spline, https://www.onshape.com/, Desmos 3D | large functional viewport, precision inspector, tool hierarchy, readable dimensions; for calculators use input/result instead of complex editor |
| Music / tuner | https://www.apple.com/logic-pro/, https://www.ableton.com/en/live/, https://www.fabfilter.com/ | signal meter, deliberate instrument typography, responsive pitch/level animation, clearly marked input state |
| Game map / farm planner | Figma, https://www.mapbox.com/, https://mapgenie.io/ | map-first layout, layer control, item search and meaningful placement feedback; original or licensed game assets only |
| Image / texture / PBR | Spline, Figma, https://www.adobe.com/products/substance3d-painter.html | large material preview, adjustable panels, parameter sliders, immediate before/after and export |
| Calculator / converter | Desmos, Apple HIG, Linear | primary input and output visible immediately; readable numeric hierarchy, copy/reset, inline validation |
| Analytics / comparisons | Linear, https://stripe.com/, https://vercel.com/ | visual hierarchy, filters, compact charts, result context, readable tables |
| Sports / tactics | Figma, https://www.fotmob.com/, https://www.sofascore.com/ | formation board and field visualization, player hierarchy, easy edits |
| Cards / collections | https://www.figma.com/, https://www.notion.so/, https://www.moxfield.com/ | efficient browsing, filters, selected item detail, compact inventory |
| Education | Desmos, https://www.geogebra.org/ | manipulable diagrams, incremental guidance and results |
| Editorial | https://www.apple.com/, recent award winners | typography, reading rhythm, visual hierarchy without unnecessary effects |
| Casual game | https://www.nytimes.com/games/, current award-winning interactive experiences | immediate play, legible state, responsive movement and feedback |
| Developer tools | https://code.visualstudio.com/, Linear, Vercel | editor/output organization, command actions, concise status and keyboard affordances |

## How to find better references every build
Start from the **screen/task**, not the industry keyword alone. Examples: "3D editor viewport inspector toolbar interface", "professional audio pitch meter tuner interaction", "interactive calculator live result mobile UI", "map editor layers object placement", "material editor PBR preview controls", "sports formation builder drag and drop". Search current official product pages/changelogs, relevant Mobbin screens, latest design award galleries and GitHub design reference projects. Explore actual controls or official walkthroughs where possible. Do not substitute a marketing homepage for an editor. If a source is locked/paywalled, use public documentation/screens or another accessible source; do not purchase access. Keep a concise note in DESIGN.md: reference URL, what makes the UI excellent, what will be implemented. No fixed source count, score, approval form or extra release gate.

## Concrete visual qualities to transfer (design judgment, not an audit checklist)
- Composition: a clearly dominant real task surface, purposeful alignment, balanced density and whitespace, not a heap of equal cards.
- Typography: strong title/result/body hierarchy, readable labels and numeric precision, consistent font treatment; no tiny gray functional text.
- Palette and surfaces: deliberate brand accent, coherent light/dark surfaces, semantic state colors, crisp contrast, restrained decoration.
- Product identity: a recognizable original visual element (live tuner, CAD grid and viewport, game map, tactical field, material preview), rather than interchangeable SaaS landing blocks.
- Components: clean geometry, intentional padding, clear affordance, states and consistent controls; dense tools may need compact controls rather than large cards.
- Motion: relevant real-state feedback, smooth and interruptible animation, no fake data or distracting scroll decoration; reduced motion supported.
- Mobile: design the task around touch, available viewport, reachable controls and readable results instead of shrinking desktop.
- Finish: examine the rendered first screen and actual interaction, remove generic visual noise and fix obvious roughness. Professional visuals and working user tasks must reinforce each other.

Do not impose a common palette or copy a brand's exact UI. Select the most compelling direction autonomously, implement it, inspect/refine it. Follow the lightweight default; advanced QA remains opt-in.

## V2.2 implementation resources
See [popular visual styles](POPULAR-UI-STYLES.md), [component sources](../components/COMPONENT-SOURCES.md), [design engineering](../design-system/DESIGN-ENGINEERING.md) and [signature visuals](../design-patterns/SIGNATURE-VISUALS.md). Research React Bits, Magic UI, Emil Kowalski and relevant current design patterns where suitable. Use verified component licenses and no unnecessary dependencies. Popularity is a discovery signal, not a quality guarantee.

## V3.0 design-to-code craft
Study https://github.com/Leonxlnx/imagegen-skills and Anthropic frontend design for optional reference-to-code techniques. Use the unified [skill](../SKILL.md), [working examples](../showcase/README.md) and [visual-to-code guide](../visual-to-code/WORKFLOW.md) to convert current reference lessons into real UI. No mandatory external skill installation or image generation.
