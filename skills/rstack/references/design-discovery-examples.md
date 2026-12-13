# Design discovery: worked examples

These are condensed from evaluation runs on fictional projects. They show the shape of a good round, not questions to reuse. Generate questions from your own project's files.

## Routing at a glance
| Request | Discovery |
|---|---|
| "Change the checkout button to #1F7A4D and darken the hover" | Bypass: local edit |
| "Implement this approved Figma frame exactly" | Bypass: match mode |
| "Build a pricing page in the same style as the site" | Bypass: preserve mode. Ask only for missing facts, such as plan prices. |
| "Design a landing page for our bike co-op. Don't ask, you decide." | Skip: write the brief with every line [assumed] or [delegated] |
| A scheduled CI job generating an identity proposal | No questions. List the assumptions to confirm in the delivery. |
| "Our marketing site feels dated. Redesign it." (DESIGN.md fixes colour and type only) | Automatic: ask about image carrier, register, equity and anchors, never colour or type |
| "New brand site for a perfume atelier. Go deep with me." | Comprehensive: round 1, then contrasting directions, then the brief |

## Photography print shop: Claude Code, automatic
**Ledger:**
- 48 finished photographs, of which 37 are 3:2, 6 are panoramas and 5 are portraits.
- Cold, low-saturation grading.
- No video.
- A wordmark the owner is not attached to.
- Editions of 25 in three sizes.

**Round:** one `AskUserQuestion` call with four questions, each with the recommended option first and a "You decide" option:
- **First look:** prints to own (recommended), come into the field, or a body of work. Each option has a small text-layout preview.
- **Ground:** warm paper white (recommended, because each photo reads as a matted print), night dark, or mixed by page.
- **Type voice:** quiet museum label (recommended), field notes, or poster display.
- **Behind-the-scenes photos:** best 3–5 kept small (recommended), landscapes only, or leave room for a reshoot.

A fifth question about anchors went in prose. No video question was asked, because the ledger shows no video.

**Answers:**
- A custom "museum print room" answer.
- Paper white and museum label chosen.
- "You decide" on behind-the-scenes photos.
- A free-text list of things to avoid: the dark portfolio template, carousels, parallax and room mockups.

**Brief:**
- **Thesis:** photographs hung as matted, labelled prints, never as screen wallpaper.
- **Signature [assumed, easy to swap]:** to-scale size outlines against a hanging-height line on each print page.
- **One tension, named and settled:** museum label versus expedition notice stays one serif system, with workshop structure carried by ruled tables.

**Why ask:** the same project run in skip mode chose a cold blue-grey ground, a grotesk wordmark and a slideshow. That reads well in isolation and is the opposite of what this client wanted.

## Control-room console: chat host, automatic
**Ledger:** an approved DESIGN.md fixes:
- the wall and laptop targets;
- a dark ground;
- red, amber and yellow reserved for alarm priorities;
- shape and text on every alarm.

The round restates these in one paragraph and asks none of them again.

**Questions:**
1. Schematic, geographic map or a grid of station tiles.
2. How the six panels split the work.
3. How much colour appears when nothing is wrong.
4. What survives from the current console.
5. Anchors, optional.

The round closes with "Reply like `1a, 2c, 3 skip`…".

**Answer worth noting:** "Grey at rest, colour only when abnormal". That collides with the reserved alarm colours, so the brief resolves it once: abnormal states that have not alarmed are shown through contrast, weight and text, not hue.

**Gap the judge found:** the brief settled direction but left alarm shapes and type sizes at viewing distance unspecified. Discovery does not replace craft numbers.

## Practice app: chat host, comprehensive
**Round 1:** five questions:
1. Does the icon seed the system?
2. Perception in five seconds.
3. What owns the Practice screen when it sits on a music stand one metre away?
4. What carries Home?
5. Anchors.

**Answers:** dark, a precision instrument structured by engraved notation, a strobe tuner and an urtext edition as anchors, and no gamification.

**Round 2:** the answers left one consequential fork open, needle or strobe. The round presented two named directions:
- **Standing still:** a strobe band freezes gold when in tune.
- **The engraved gauge:** a needle over a ruled scale on a page with margins.

Each direction was described across all three screens, with its trade-off for beginners. A recommended hybrid was offered, plus one question about whether a light variant exists.

**Brief:**
- The tolerance that counts as "in tune" was left as a product setting, not decided visually.
- Reduced motion keeps the information: a frozen offset with the signed cents.

## Patterns these runs share
- Open by saying what the files already settle, so the user sees why only these questions remain.
- Make every option a different staging of this project's content, with its consequence stated.
- Recommend one option and say why in a clause.
- After answers, name the one tension and settle it; do not re-ask.
- Close the brief with the first two renders to compare.
