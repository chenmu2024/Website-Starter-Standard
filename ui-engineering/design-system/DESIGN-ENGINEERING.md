# Design engineering — polished interactions and visual details
Learn from https://github.com/emilkowalski/skills (especially emil-design-eng), Motion and actual mature product screens. Integrate these techniques in the normal build pass, not a new audit ritual.

- Primary task: show real working input/output immediately; make the dominant result or canvas visually memorable. Compose around it instead of decorating a generic SaaS shell.
- Typography: intentional font choice and weights; result/readout uses tabular figures where useful; align decimal values/units; responsive line length and type scale.
- Geometry: consistent optical alignment, edge spacing, icon size, radii and one coherent elevation language. Match controls' visual weight to function; distinguish primary action from secondary actions without oversized buttons.
- Press/hover/focus: responsive press and release, visible keyboard focus, meaningful cursor and state. Never require hover. Use CSS transitions for simple states; avoid artificial delay.
- Result update: stable width/height, no layout jumping; optionally interpolate display while keeping true values and export/copy accessible; fast input updates interrupt prior animation. Live instrument readouts represent actual measurements, not fake easing.
- Sliders/knobs: show current units and value, tick marks only when meaningful, keyboard and direct numeric entry; touch-friendly hit area.
- Panels/dialogs: animate from logical origin when useful, preserve layout and focus, escape to close, restore focus, rapid open/close does not strand state. Mobile use accessible sheet or single-column task surface.
- Selection/tabs: coherent active indicator; maintain task context and focus. Use subtle motion only when it aids orientation. No animated layout that obstructs editing.
- Graphs/canvas/maps: visible selection and real interaction feedback, keyboard alternatives, useful legends, truthful values, performant drawing. Keep decorative visuals subordinate.
- Final visual pass: inspect actual page at desktop and mobile when available; refine awkward proportions, excessive empty regions, low contrast, repeated cards, awkward motion and generic appearance. No scoring, required reviewer or formal extra gate.

Use existing design tokens and root motion/SEO/accessibility requirements. Reference principles are optional implementation techniques, not an instruction to install every skill or library.
