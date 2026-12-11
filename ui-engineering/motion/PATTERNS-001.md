# Motion primitives: batch 001
Six implementation-ready patterns, not six audited assets. Use the existing reduced-motion contract, no paid runtime dependency. Demonstrate real state, not decoration.

| Pattern | Target | Implementation | Reduced motion |
|---|---|---|---|
| Parameter meter | sliders, tuners | transition width 180ms ease, live exact value | instant |
| Result change | calculators | change text immediately, optional opacity 120ms | instant |
| Action state | apply/revert | transform scale 1.02–1.12 plus meaningful label, 180ms | label only |
| Modal | settings | native dialog and focus return; optional opacity 150ms | immediate |
| Reversible action | lists | remove item and expose undo, optional 150ms fade | immediate |
| Canvas zoom | diagrams | transform only, user-initiated, preserve focus | direct zoom |

The component lab implements meter, apply/revert, modal, and undo. Test actual state and motion at normal/reduced settings. No artificial loading delay. 
