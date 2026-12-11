# Task motion kit — batch 002
Six original working task studies, five optional Web Animations feedback uses and one direct anchored canvas transform. The animation helper cancels previous feedback on the same element; reduced motion and hidden tab cancel active feedback; final data is committed immediately. Scope cleanup is explicit. No external dependencies, no artificial delay. Demo is served over local HTTP because it imports an ES module. Example: python -m http.server 8000, open /ui-engineering/motion/task-motion-kit/.
- Calculation: immediate exact displayed result plus optional short fade/translation.
- Chart inspection: true data selection, highlight and textual value, no invented interpolation.
- Game: solvable 3x3 puzzle, actual legal move state and brief completion feedback.
- Canvas: direct bounded transform with fixed anchor; no animation, no altered underlying dimensions.
- File: actual bounded local read, race-token invalidation on clear or newer file, safe text preview, honest error.
- Undo: persistent reversible state, focus restored, no countdown.
Tests cover rapid updates, reduced motion, keyboard, real file read and invalid input, zoom anchor, game and undo, at two widths and two motion settings. This is a candidate implementation, not human motion-review certification. The direct canvas transform is a deliberate no-animation decision. No claim of six new unique patterns; earlier patterns overlap.
