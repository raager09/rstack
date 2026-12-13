# Visual review and release gate

Review the actual render when possible; never claim visual or interaction tests that did not run. Choose checks proportionate to the task.

## Art direction
- Brief: when a [discovery brief](design-discovery.md) exists, check the render against its confirmed decisions and acceptance criteria first. Point out assumed decisions that are now visible so the user can change them cheaply.
- First glance: can a viewer identify the product and main action without reading every section?
- One visual thesis: remove elements that compete with the primary focal point. Compare the current design against a calmer variant if it feels busy, or a single stronger focal point if it feels sterile.
- Repetition: vary hierarchy and composition without inventing a new style in each section. Avoid both undifferentiated monochrome panels and unnecessary dramatic background changes.
- Kit: list the defaults the render relies on, such as pill navigation, tilted panels, dot grids, numbered circles or glass cards. Trace each one to the subject or remove it.
- Middle: view the full-page thumbnail. Each section below the opening should have a shape that fits its job, at the same level of ambition as the opening.
- Material truth: compare any rendered or illustrated object with a photograph of the real material at thumbnail size. Plastic-looking food, chrome-looking organic matter and flat clip-art fail.
- Reference: place the render beside the strongest reference at the same thumbnail size. Name the one quality the reference has that the render lacks, and fix it or record why not.
- Typography: verify optical alignment, clipping of ascenders/descenders, readable measure, size hierarchy, contrast, and line breaks at target widths.
- Authentic content: no fabricated performance numbers, testimonials, logos, prices or feature promises. Technical graphics must distinguish real data from illustration.

## Interface behavior
- Check keyboard navigation, visible focus, accessible names, contrast, reduced motion and touch targets. Test zoom/reflow.
- For apps: empty, loading, partial failure, error, success, long strings, very large counts, narrow screen, rapid clicks, escape/dismiss and focus restoration.
- Animation: evaluate the intended role of motion, including feedback, continuity or expressive identity. Test interruption, repeated input, reduced motion and layout stability. Keep frequent actions responsive.
- Inspect desktop and mobile renders (e.g. 1440, 768, 390 CSS px, not mandatory if other targets apply). Run automated accessibility checks when available and manually verify meaningful interactions.
- Before release, run the [interface guidelines pass](interface-guidelines.md) on the markup and render.

## Refinement
For an audit, report up to three consequential findings and stop. When refinement is requested, correct the authorized issues and inspect the revised render. Separate factual findings from subjective taste. Keep approved content, functionality and identity intact. Do not generate arbitrary design scores. For marketing pages, prioritize clarity of offer, trust and pricing over decorative polish.

## Verification levels
1. Screenshot-only: assess visible hierarchy, contrast, spacing and density; never infer keyboard, animation or responsiveness.
2. Interactive Artifact: exercise actual controls, invalid/empty states and viewport behavior if tools permit; label missing browser tests.
3. Code project: use existing tests plus targeted browser tests and same-viewport screenshots, check console errors, keyboard, focus restoration, reduced-motion and long content. Automated axe checks catch only some accessibility issues. Do not assert WCAG compliance from a single scan.
For accessibility consult https://www.w3.org/TR/WCAG22/ ; Playwright screenshot and accessibility docs https://playwright.dev/docs/screenshots and https://playwright.dev/docs/accessibility-testing. For larger code changes see [handoff](handoff.md). Keep review changes scoped and compare evidence before and after.


See [visual reasoning](visual-reasoning.md) and [screenshot refinement](screenshot-refinement.md) for the v1.5 evidence contract and targeted iteration.
