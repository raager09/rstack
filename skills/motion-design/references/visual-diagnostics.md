# Visual diagnostic catalog

Use these as hypotheses, not blanket bans. Check if the pattern actually conflicts with the brief. An intentionally expressive interface can use cards, gradients, rounded controls or motion. Do not remove accessibility cues or functionality to achieve a cleaner screenshot. The [original before/after studio](visual-studio.html) demonstrates each correction with fictional content; it is not proof of universal aesthetic superiority.

## Card soup

- **Symptom:** Every item is boxed with equal emphasis; nested cards create more borders than meaningful groups.
- **Correction:** Flatten siblings into rows or a table; retain a single enclosing surface only if it clarifies grouping.
- **Preserve:** Navigation, selection, status labels and focus.
- **Check:** Related items scan as one group; no action disappears.

## Sterile minimalism

- **Symptom:** Hero and sections have similar weight, no product-specific focal element.
- **Correction:** Strengthen one headline or real product preview; add one signature motif only if the hierarchy needs it.
- **Preserve:** Whitespace, clear copy and primary action.
- **Check:** Offer is recognizable and visual signature does not depend on a logo.

## Gradient / glow overload

- **Symptom:** Multiple backgrounds, text fills and glows compete for attention.
- **Correction:** Keep a single meaningful color signal or gradient; remove the rest and verify contrast.
- **Preserve:** Brand palette and semantic states.
- **Check:** Primary action and headline dominate; text remains legible.

## Badge overload

- **Symptom:** Pills and eyebrow labels repeat information at equal contrast.
- **Correction:** Replace metadata pills with plain inline labels; reserve colored badges for meaningful status.
- **Preserve:** Status information and accessible names.
- **Check:** User can distinguish a status from an ordinary label.

## Inconsistent geometry

- **Symptom:** Buttons, panels and inputs use unrelated corner radii, shapes and borders.
- **Correction:** Choose a coherent family based on the brand; reserve circles for truly circular affordances.
- **Preserve:** Hit areas and focus indicators.
- **Check:** Related controls have coherent geometry and remain identifiable.

## Dashboard overload

- **Symptom:** Many equal KPI tiles obscure the task or key change.
- **Correction:** Elevate the decision-critical metric and group secondary facts into compact rows; preserve data access.
- **Preserve:** Metric labels, units and actions.
- **Check:** User finds the primary metric and supporting details quickly.

## Repetitive sections

- **Symptom:** Every marketing section is the same text-plus-panel or feature-card grid.
- **Correction:** Give each section the shape its job needs, such as a comparison on a shared axis, one piece of evidence at reading size or a full-bleed pause. Keep the type, colour and rule weight constant. Vary content width and focal scale by importance.
- **Preserve:** Content order and accessible reading order.
- **Check:** Sections have distinct purposes but one visual language.

## Motion overload

- **Symptom:** Multiple animated elements start simultaneously or loop without conveying state.
- **Correction:** Remove decorative loops; animate the direct state change only, with reduced-motion alternative.
- **Preserve:** Feedback, focus and user control.
- **Check:** Interaction remains immediately usable even during transitions.

## Generic / incoherent type

- **Symptom:** Many weights or similar-size labels leave no clear hierarchy.
- **Correction:** Establish display, heading, body and metadata roles; adjust measure and line height.
- **Preserve:** Readable text sizes, localization and reflow.
- **Check:** Heading order is apparent and text wraps cleanly at target widths.

## Fake product mockup

- **Symptom:** Decorative charts and boxes imply functionality or numbers not supplied.
- **Correction:** Render plausible labeled demo content as actual UI; remove unsupported claims.
- **Preserve:** Truthful product scope and clear demo labels.
- **Check:** Preview communicates the actual product without misleading evidence.

## Surface inconsistency

- **Symptom:** Color, spacing and emphasis shift without semantic reason across comparable controls.
- **Correction:** Reuse surface and spacing roles; correct only inconsistent exceptions.
- **Preserve:** Intentional differences for destructive/disabled states.
- **Check:** Comparable elements share styling, and states remain distinct.

## Competing focal points

- **Symptom:** Hero contains loud type, illustrations, labels, glow and multiple equal CTAs.
- **Correction:** Keep one dominant focal point; reduce adjacent contrast, remove redundant decoration, demote secondary actions.
- **Preserve:** Primary action, information and distinctive brand element.
- **Check:** Reading sequence is clear without stripping useful content.

## Stock looks

AI design tools fall back on a few whole looks. Each is a set of choices made together because they are the tool's default, not because of the subject. Avoiding one by switching to another is not a direction. Single ingredients, such as a dark ground, mono labels or an aesthetic profile adapted to the brief, are not banned; the trigger is inheriting the whole bundle without deriving it from the subject. A look missing from this table is still stock when the same ground, type, accent, imagery and section order would suit an unrelated product. Before rendering, write down where each of those came from in this brief. Any that came from nowhere is the place to start.

| Look | Tells | Right when the subject calls for it, such as |
|---|---|---|
| Editorial | Cream paper, a serif display with one italic word, small-caps eyebrows | A print room, a literary journal, an engraved score |
| Technical minimal | Off-white ground, a neo-grotesk with mono labels, one electric accent, hairline rules, numbered section labels ("01", "02"), a stat triplet under the hero, a dithered graphic | A hardware specification sheet, an engineering standard |
| Dark glow | Near-black ground, a violet-to-blue gradient headline, blurred orbs, a grid fading out behind the hero, glass cards, an "Announcing" pill above the headline | An observatory, a stage or a night-time tool, for the dark ground; the glow, orbs and pill rarely earn their place |
| Component kit | White ground, Inter, grey borders, rounded cards with a tinted icon square above each heading, a three-up feature row, a bento grid, three pricing tiers with the middle one raised, an FAQ accordion | An internal tool whose approved identity is that kit |
| Neo-brutalist | Thick black outlines, hard offset shadows, flat yellow or pink, sticker labels | A zine, a riso print shop, a protest poster |
| Soft friendly | Pastel blobs, clay 3D icons or emoji, a hand-drawn underline under one word, every corner rounded | A children's product, a toy |
| Terminal | Black ground, green mono, a fake window with three coloured dots | A command-line tool or shell manual, with its real output and palette instead of green phosphor and window dots |
| Aurora glass | Mesh-gradient background, frosted panels, glowing borders | An OS-native translucent surface, or an optics tool where refraction carries meaning |
| Landing sequence | Hero, logo strip, three features, bento, testimonials, three pricing tiers, FAQ, closing band, four-column footer, whatever the content | Rarely as a whole; keep the sections the content needs |

- **Correction:** Replace the most visible inherited choice with one taken from the subject: its material, its operation, its community or its name. Carry that choice through type, spacing and imagery rather than adding it as a motif.
- **Preserve:** Conventions that help the task, such as a visible price, a familiar navigation or a readable table.
- **Check:** Put another product's name on the render. It should look wrong there.
