# Evidence-led transfer patterns (candidate)
Use these as problem-solving patterns, not a copied design system. Each requires a specific downstream task, a distinct brand direction, actual screen evidence and a regression assertion.
| ID | Source evidence (batch 002) | Transferable decision | Acceptance experiment | Anti-pattern |
|---|---|---|---|---|
| ARTIFACT-01 | Penpot workspace light/dark | Edited object dominates; inspector tracks current selection | At desktop width, selected object and relevant inspector remain in view; narrow viewport test has direct path to controls and back | Universal three-column shell |
| MOBILE-01 | Excalidraw mobile editor/export | Separate edit mode and output mode with retained artifact/state | At 390px edit one parameter, open output, verify preview/settings, return to same state | Hide important actions without accessible labels |
| RESULT-01 | Windows Calculator standard | One obvious result and one primary action, secondary operations differentiated | Result/primary action visible in agreed first viewport; invalid inputs never display stale success; disabled actions explain condition | Oversized generic hero, decorative metric cards |
| COMPARE-01 | Squoosh input and compare | Show aligned original/result from the same real data and explicit delta | Verify both views share source and coordinate/time mapping; changing settings updates result; keyboard and narrow viewport comparison work | Fake sample output, mismatched before/after, copied branding |
| IMPORT-01 | Squoosh onboarding | One clear import action plus locally available sample | Run useful sample task with no upload; valid/invalid local import and reset test | Oversized drop zone consumes mobile viewport |
| DETAIL-01 | Bruno generated docs | Navigation, selected item, metadata and real examples share a single hierarchy | Search/select item and show current details without stale state; mobile user can reach and leave detail | Reusing API docs chrome for unrelated tools |

All six are hypotheses grounded in published images, not new counted runnable components. The original project screenshots may be historical. Never imply current product superiority from an image alone.
