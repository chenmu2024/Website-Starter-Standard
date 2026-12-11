# Task motion patterns — batch 002
| ID | Task | Trigger / committed state | Optional feedback | Cancel / reduced |
|---|---|---|---|---|
| RESULT-02 | Calculator | input / final numeric text | opacity + 3px transform, 160ms | replace previous animation; immediate text |
| CHART-01 | Chart | choose series point / exact value and selection | opacity, 160ms | immediate highlight and text |
| GAME-02 | Puzzle | true solved state / disable moves | small scale, 240ms | cancel on reset; text only |
| VIEW-01 | Canvas | user zoom / anchored transform | intentionally none | direct state in both modes |
| FILE-01 | Local import | actual read resolves / safe preview | reveal, 160ms | ignore stale reads; clear cancels; instant |
| UNDO-02 | Remove | mutate list and retain inverse / focus undo | reveal, 160ms | cancel on reset/undo; instant |
No use of animation to fake processing progress, obscure errors, delay actions or misstate data. A static screenshot cannot certify animation quality. Use actual browser runtime, reduced motion, interruption and keyboard tests; visually inspect real recordings before gold approval.
