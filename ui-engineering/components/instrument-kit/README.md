# Instrument kit / candidate batch 002
Six portable interaction patterns extracted and generalized from the audio pilot; original code, no external libraries. Copy instrument.css and instrument.mjs into the downstream project only after reviewing its semantics and required states. No site-wide reset, shell, fonts or palette imposed. CSS custom properties are scoped to .ik. JS helpers require explicit binding and return dispose methods where needed. Example uses Studio and Paper themes, not approved full-page directions. 
- Parameter range: native keyboard support, 44px hit area, visual fill, caller-controlled formatter.
- Numeric readout: overflow-safe, tabular figures, explicit units.
- Calibrated native meter: bounded finite readings; caller handles zero/silence and mathematical conversion.
- Exclusive choices: real buttons, aria-pressed, selected and custom states; no false tab semantics.
- Local file import: native file input in custom label, size guard and textContent rendering. Text only in demo; downstream decoding/validation is domain-specific.
- Position and action group: native range, timer start/stop/reset demonstration, wrapping controls. No shared audio engine.

Run the demo through a local static HTTP server, not file:// because it imports a module. Example: from repository root, python -m http.server 8000 then open /ui-engineering/components/instrument-kit/. No external calls by the demo. The public starter repo must not receive sensitive user files or external reference screenshots. 
Automated tests exercise real interactions, two themes, desktop and mobile, Chromium/Firefox, reduced motion, valid and oversized file, keyboard range change, native timer and reset. Browser/visual/independent acceptance remain distinct. These six are new runnable candidate primitives, not six independently approved gold assets. They overlap conceptually with some of batch 001; do not inflate a unique component count by double counting.
