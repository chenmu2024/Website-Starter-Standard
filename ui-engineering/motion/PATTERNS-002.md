# Task motion patterns — batch 002
| ID | Task | Trigger / committed state | Optional feedback | Cancel / reduced |
|---|---|---|---|---|
| RESULT-02 | Calculator | input / final numeric text | subtle changed-row border emphasis for precision tools; optional 160ms feedback elsewhere | replace previous animation; immediate text |
| CHART-01 | Chart | choose series point / exact value and selection | opacity, 160ms | immediate highlight and text |
| GAME-02 | Puzzle | true solved state / disable moves | small scale, 240ms | cancel on reset; text only |
| VIEW-01 | Canvas | user zoom / anchored transform | intentionally none | direct state in both modes |
| FILE-01 | Local import | actual read resolves / safe preview | reveal, 160ms | ignore stale reads; clear cancels; instant |
| UNDO-02 | Remove | mutate list and retain inverse / focus undo | reveal, 160ms | cancel on reset/undo; instant |
No use of animation to fake processing progress, obscure errors, delay actions or misstate data. A static screenshot cannot certify animation quality. Use actual browser runtime, reduced motion, interruption and keyboard tests; visually inspect real recordings before gold approval.

## Applied product examples — 2026-12-12
Reuse existing product implementations as references, not a mandatory new review or dependency. Choose motion by real user task; static is preferred where motion reduces clarity. The links below identify actual changes and tests, not independently approved visual designs.

| Product | Reusable lesson | Implementation evidence |
|---|---|---|
| Tournament | Animate committed bracket progression, not imagined scores. Keep undo and bracket geometry reliable. | [existing motion smoke](https://github.com/garrison2025/Tournament-Bracket-Maker/blob/main/scripts/motion-smoke.mjs) |
| Audio measurement | Commit note and frequency instantly; short note-change feedback, cancel on stop/hidden/reduced motion. | [Pitch Detector PR 2](https://github.com/garrison2025/Pitch-Detector/pull/2) |
| Audio editing | Confirm actual rendered waveform, not fictitious processing progress; cancel on revision and redraw. | [Audio Effects Studio PR 106](https://github.com/garrison2025/Audio_Effects_Studio/pull/106) |
| Music practice | Preserve existing string/transport effects when they already work; verify stop, no fake measured frequency. | [Guitar Tuner PR 26](https://github.com/garrison2025/Guitar-Tuner/pull/26) |
| Random selection | Sample first, animate toward the chosen sector, settle same result exactly once on interruption; never redraw random outcome. | [Number Spinner PR 8](https://github.com/garrison2025/Random-Wheel/pull/8) |
| Precision engineering | Emphasize changed rows without moving, dimming or interpolating actual numeric outputs. Geometry remains immediate; no repeated flash on unchanged result. | [Machinist PR 33](https://github.com/garrison2025/Machinist/pull/33) |
| Map editing | Separate ambient canvas from editable map; suspend when hidden, offscreen, in another editor or reduced motion. Avoid decorative animation on every tile. | [Stardew PR 163 — candidate, full regression not yet complete](https://github.com/garrison2025/Stardew/pull/163) |
| Game companion | Keep useful functional effects; limit decorative hero motion to a finite sequence and use static mobile/reduced modes. | [Elden Ring PR 292](https://github.com/garrison2025/Elden-Ring/pull/292) |

Apply proportionately using existing task/browser tests; no animation quota, extra approval, mandatory video export, new recurring job or bulk retrofit. Distinguish source/CI pass, deployed revision, actual runtime behavior and human visual review. Reuse existing valid evidence rather than repeat tests for paperwork. Known unrelated defects remain in their original issue/acceptance scope; no waiver. Follow [risk-based release gates](../../RELEASE-GATE-POLICY.md).
