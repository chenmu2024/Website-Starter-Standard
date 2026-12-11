# Professional acceptance packs — candidate

40 mandatory review categories across 10 existing test packs. These are baseline categories, not a maximum test count or numerical tolerance imposed across unrelated products. Each project derives concrete acceptance criteria, fixtures, independent reference and error limits from its approved scope. Do not use the implementation under test as oracle. Map each professional category to actual task IDs with the matching scenario, and hash the basis artifact. Mandatory scenario categories cannot be waived; a product outside the pack scope requires a reviewed pack migration rather than a fake N/A. Specific subcases within a category apply only where the feature is promised. Record domain-specific tolerances, reference versions and independently measured output in separate specialist evidence; the present gate checks mapping and hashes, not that specialist measurements were made.

## calculator

| ID | Acceptance | Evidence criterion |
|---|---|---|
| CAL-EXACT | Independent numerical answer (normal) | Compare actual result to independent formula/reference; state absolute/relative tolerance, rounding, display precision. |
| CAL-BOUND | Valid limits and discontinuities (boundary) | Zero, signed values, extreme magnitude, domain limits and rounding ties as appropriate. |
| CAL-INVALID | Invalid and nonfinite input (invalid) | Blank, malformed, out-of-domain and overflow rejected without stale result. |
| CAL-UNITS | Units and conversions (units) | Canonical unit, conversion factors, dimension and output unit checked; dimensionless scope needs explicit review. |

## audio

| ID | Acceptance | Evidence criterion |
|---|---|---|
| AUD-IMPORT | File/input decoding (import) | Known valid fixture per advertised format; sample rate/channels, empty/corrupt file, input duration and memory bounds. |
| AUD-ACCURACY | Signal processing precision (processing) | Independent known tones, impulse or reference waveform; measured error in relevant Hz/cents/dB/time units, declared tolerance. |
| AUD-INVALID | Unsupported or denied input (invalid) | Corrupt/oversize file, permission denied, unsupported format, silence where applicable. |
| AUD-RECOVERY | Processing lifecycle (recovery) | Repeat start/stop, replace input, cancel, cleanup audio graph/buffers, stale asynchronous result rejection. |

## image

| ID | Acceptance | Evidence criterion |
|---|---|---|
| IMG-IMPORT | Image decode and orientation (import) | Known fixture for each advertised format; EXIF orientation, alpha and dimensions where applicable. |
| IMG-TRANSFORM | Pixel/geometry correctness (transform) | Independent expected pixels/geometry with declared tolerance; crop, scaling, color and transparency per promise. |
| IMG-INVALID | Broken input and limits (invalid) | Malformed/unsupported image, oversized dimensions, memory bounds; no stale output. |
| IMG-OUTPUT | Export integrity (output) | Decode actual downloaded output independently; dimensions, file type, alpha and quality according to contract. |

## game

| ID | Acceptance | Evidence criterion |
|---|---|---|
| GAME-RULES | Game rules and version correctness (rules) | Published rule/version and independent canonical cases; legal/illegal moves or calculations, win/lose conditions. |
| GAME-STATE | State invariants and persistence (state) | Multi-step state transitions, history and round trips; no impossible state or stale version data. |
| GAME-RESET | Replay and reset (reset) | New session restores specified state, no previous session leakage; undo/redo when advertised. |
| GAME-BOUND | Edge conditions (boundary) | Min/max board, ties, terminal conditions, boundary input and deterministic seed where applicable. |

## engineering

| ID | Acceptance | Evidence criterion |
|---|---|---|
| ENG-FORMULA | Independent professional calculation (normal) | Published standard/formula with edition, applicability, independent worked cases; no unqualified safety claims. |
| ENG-BOUND | Operating envelope (boundary) | Parameter limits, discontinuities, material/process constraints and declared applicability. |
| ENG-UNITS | Dimensional analysis (units) | Unit system, conversion, numerical precision, output dimensions and significant figures. |
| ENG-INVALID | Unsafe/invalid parameters (invalid) | Reject nonphysical, undefined or unsupported inputs; distinguish advisory output from certified design. |

## education

| ID | Acceptance | Evidence criterion |
|---|---|---|
| EDU-GENERATE | Generation constraints (generate) | Grade/level, counts, allowed ranges, duplicate policy and requested variation against approved learning specification. |
| EDU-ANSWER | Independent answer oracle (answer) | Check each generated answer independently; invalid problem detection, answer key correspondence. |
| EDU-INVALID | Input and content limits (invalid) | Out-of-range grade/count, impossible constraints and malformed data; clear recovery. |
| EDU-OUTPUT | Export/print usability (output) | Actual exported worksheet/answer key, pagination, clipping, legibility; physical print requires separate evidence. |

## map

| ID | Acceptance | Evidence criterion |
|---|---|---|
| MAP-SELECTION | Geographic identity and selection (selection) | Known region IDs and geographic reference version; select/deselect and ambiguous names. |
| MAP-STATE | State and serialization (state) | Stable IDs, selection counts, save/restore, share/export round trip where advertised. |
| MAP-RESET | Clear and recovery (reset) | Clear selection/history according to product contract; no stale highlights or state. |
| MAP-BOUND | Geographic edge cases (boundary) | Unknown region, enclaves/islands, antimeridian, missing geometry or large dataset as applicable. |

## editor

| ID | Acceptance | Evidence criterion |
|---|---|---|
| EDIT-CHANGE | Edit semantics (edit) | Known initial document and expected edits; selection, text/geometry and parameter constraints. |
| EDIT-UNDO | History consistency (undo) | Edit/undo/redo sequence, branching after undo; no accidental loss of unrelated changes. |
| EDIT-RECOVER | Persistence and recovery (recovery) | Reload, import failure, unsaved changes, recovery and local storage boundaries as promised. |
| EDIT-OUTPUT | Artifact fidelity (output) | Independent opening/decoding of exported document; content, dimensions and round-trip fidelity. |

## random

| ID | Acceptance | Evidence criterion |
|---|---|---|
| RND-GENERATE | Random output validity (generate) | Every sampled result belongs to eligible population; deterministic injected RNG fixtures where applicable. |
| RND-CONSTRAINT | Constraints and sampling (constraint) | No repeats, exclusions, weights and impossible requests; statistical tests only for explicitly claimed distribution, not cryptographic proof. |
| RND-RESET | Session lifecycle (reset) | Reset and repeat semantics, exhausted pool behavior, no stale weights/exclusions. |
| RND-BOUND | Population boundaries (boundary) | Empty/singleton, duplicates, min/max count and very large populations; no hangs. |

## tournament

| ID | Acceptance | Evidence criterion |
|---|---|---|
| TRN-ADVANCE | Bracket/rule invariants (advance) | Independent format-specific expected matches and advancement; winners/losers, changed result invalidates downstream as required. |
| TRN-BYE | Non-power-of-two fields and byes (bye) | Known odd and non-power-of-two fixtures; correct automatic advancement, no invented matches; non-elimination scope needs explicit review. |
| TRN-STATE | State and scheduling consistency (state) | Scores, undo/redo, persistence, standings/tiebreakers and no simultaneous participant conflict where scheduling promised. |
| TRN-INVALID | Invalid competition input (invalid) | Malformed participants, invalid score, impossible format or schedule; safe rejection and recovery. |

Generated projects enable `professional_schema: 1`; the browser quality workflow requires it when FQE is enabled. Old standalone candidate contracts without the flag are legacy compatibility only. Example rows are NOT_RUN and intentionally fail. Actual independent numerical, signal, pixel, geometry and rule oracles need product-specific execution; no certification based on this matrix alone.
