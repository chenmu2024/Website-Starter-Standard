# Art direction — production protocol V3
## Source-led research, not visual imitation
Checked official articles on 2026-12-11:
- Linear, 2026-03-12: https://linear.app/now/behind-the-latest-design-refresh — reduce competing interface layers; differentiate location and view controls; prioritize work.
- Figma Config 2025: https://www.figma.com/blog/how-we-shaped-the-visual-identity-for-config-2025/ — concept-first, flexible original primitives and controlled expression across surfaces; animated marks must support the concept.
- Figma web system 2024: https://www.figma.com/blog/updating-our-web-system-for-a-new-era/ — validate type in actual content, use semantic roles and consolidate unnecessary component variants.
- Vercel: https://vercel.com/blog/introducing-geist-pixel and https://vercel.com/geist/typography — functional and expressive typography share predictable metrics; expressive display face should not replace readable tool text.
These are official written design-case reviews, not live product captures or a ranking of current products. No copied fonts, logos, screenshots, code or palette; no rights to reuse assumed.
## Required decisions for new projects and major redesigns
Before producing the three same-task prototypes required by DESIGN-LOCK.md, fill in ART-DIRECTION.example.json in the downstream project, based on actual task research:
1. Identity thesis: one sentence grounded in product, target audience and output; identify one unique recognizable visual device, not a trend adjective.
2. Typography: role-specific display, body, number and label decisions with real long strings, large results and negative/zero/error states. System fonts acceptable; local licensed fonts optional, never mandatory network requests. Tabular numeric figures only where useful; no decorative face for data.
3. Color: named semantic roles for page/surface/text/muted/action/border/focus and success/error where needed; verify text against actual background, selected and disabled states, WCAG 2.2 AA. Separate identity from status; never use color alone for correctness.
4. Original graphics: derive from tool data or domain concept (e.g. calibrated geometry, game state, waveform). Record author/provenance, license and purpose. No decorative fake charts, borrowed marks, or generic stock illustrations.
5. Composition: specify first useful action, task artifact/result, secondary settings and mobile order. No universal shell. Preserve meaningful hierarchy across widths and ads. Review real long content, error, empty, result states.
6. Motion: identify trigger, purpose, duration and cancellation behavior. State feedback, not perpetual decoration. Respect prefers-reduced-motion and keyboard use; no blocking initial animation.
7. Distinction: compare against two unrelated portfolio sites, state which structural/graphic choices differ and why. Shared components are fine; identical shell, icon and visual rhythm without product rationale are not.
## Acceptance
Inspect real screenshots of all three directions and choose one only through existing independent or owner review and design-lock workflow. Art direction brief is a design source file and must be included in lock with the other applicable tokens/assets when accepted. Do not self-award aesthetic score or mark this document as approval. Test contrast, actual task, responsive order, motion and resource budget separately. Evidence gates remain intact. No recurring external API/font dependency; original local SVG/CSS preferred.
