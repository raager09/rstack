---
name: rstack
description: Art direction, visual implementation and rendered UI critique. Use for requests about how a screen looks, reads, moves or adapts, including preserving an existing visual identity. A UI file, screenshot attachment or component name alone does not trigger a design pass on a logic, copy-only, test or deployment task.
metadata:
  version: "2.0.0-rc.1"
---
# rstack — the visual stack for coding agents

Start with the content the audience needs to notice, read or act on. Preserve the product’s intended functionality and approved identity.

## 1. Classify and constrain
Use the visual portion of a mixed request and leave unrelated work to its existing workflow. For a local visual edit, inspect the affected component, follow its surrounding type and spacing, and verify the changed state. For a review, inspect the supplied render and return findings. For a new visual identity, explore distinct compositions before committing to a direction. Before a substantial new design, original identity or major redesign, run [design discovery](references/design-discovery.md): ask the few consequential visual questions the project files leave open and turn the answers into a brief. Skip it when the user asks, when the direction is already specified or delegated, and for small edits. Use the [design modes](references/design-modes.md) when the scope is ambiguous. Audit, research and extraction leave existing project files untouched.

Follow the approved [project design system](references/project-design-system.md) and any explicit direction in `rstack.config.json`. Apply only matching, confirmed [preferences](references/scoped-preferences.md). Ask before writing project state.

## 2. Research selectively
For substantial work, identify the decision a reference would help resolve. A long-form reading surface might need a type specimen at paragraph size. A monitoring interface might need a dense table with long values. Select up to the project's budget, usually 2–4 complementary references. Use [local retrieval](references/reference-retrieval.md) or the configured [provider](references/research-providers.md). Label [evidence](references/research-evidence.md) and record which principle transfers to the brief. Keep distinctive assets and paid material with their source.

| Need | Read |
|---|---|
| Discovery questions, creative brief | [design discovery](references/design-discovery.md), [examples](references/design-discovery-examples.md) |
| Project continuity, design system, taste | [project design system](references/project-design-system.md), [scoped preferences](references/scoped-preferences.md) |
| Visual diagnosis, blandness, overdesign | [visual reasoning](references/visual-reasoning.md), [diagnostics](references/visual-diagnostics.md) |
| Aesthetic exploration / style choice | [aesthetic profiles](references/aesthetic-profiles.md), [visual direction](references/visual-direction.md) |
| Screenshot capture and comparison | [screenshot refinement](references/screenshot-refinement.md) |
| Reference discovery and moodboards | [visual-research](references/visual-research.md) |
| Measured design tokens / reference analysis | [design-system-extraction](references/design-system-extraction.md) |
| Art direction, identity, typography | [decision policy](references/decision-policy.md), [art-direction](references/art-direction.md), [visual-assets](references/visual-assets.md), [visual grammar](references/visual-grammar.md) |
| Marketing / SaaS | [saas](references/saas.md) |
| Open-source / developer applications | [open-source](references/open-source.md) |
| Infrastructure | [infrastructure](references/infrastructure.md) |
| Privacy / indie web services | [privacy](references/privacy.md) |
| Component appearance | [components](references/components.md), [ui-sdk](references/ui-sdk.md) if relevant |
| Motion | [motion](references/motion.md), [MOTION-TASTE](references/MOTION-TASTE.md), [WebGL and 3D motion](references/webgl-motion.md) |
| Product patterns | [ux](references/ux.md), [MOBBIN-PRO](references/MOBBIN-PRO.md) if connected |
| Data and graphic materials | [graphics](references/graphics.md), [visual-assets](references/visual-assets.md) |
| Review and polish | [design-review](references/design-review.md), [ANTI-PATTERNS](references/ANTI-PATTERNS.md), [interface guidelines](references/interface-guidelines.md) |
| Companion tools | [companion-skills](references/companion-skills.md), [handoff](references/handoff.md) |

Catalogs: [resources](references/resource-catalog.json), [product reference index](references/product-index.md) (read only the relevant category; full [JSON catalog](references/website-references.json)). Optional original [visual studies](references/boards/README.md), [motion lab](references/motion-lab.html). Never treat these as mandatory templates. The original [visual studio](references/visual-studio.html) contains 12 annotated before/after pairs and 18 aesthetic lenses, plus a direction-config export. Use its matching study, not the whole gallery, for a concrete example. Use the [local specimens](references/specimens/README.md) for executable studies or PNG comparisons when rendering is unavailable.

## 3. Establish visual direction
If swapping in another product’s name leaves the hierarchy, imagery and content sequence equally plausible, identify which decision could express this product more clearly. Before rendering, check the ground, type, accent, imagery and section order against the [stock looks](references/visual-diagnostics.md#stock-looks) AI tools fall back on; replacing one with another, such as cream and serif with grey grotesk and mono labels, does not pass this test. Familiar patterns that serve the task can stay. For substantial new designs, render two arrangements with the actual headline, longest label or most important image, and compare the screenshots. Finish both well enough to win: they should differ in surface or staging, not only column order, and only along decisions the brief leaves open, for example a light and a dark ground, or a scene-led and a type-led opening. Decide what the reader sees first and what follows on a narrow screen. Select the arrangement that serves the brief and carry that decision through type, spacing and imagery. Use an [aesthetic profile](references/aesthetic-profiles.md) when the visual language is open. A refinement starts from the existing composition and its strongest element.

## Optional independent specialists
For substantial designs, follow [agent coordination](references/agent-coordination.md) when native rstack subagents are available. Keep delegation scoped and advisory; the parent owns implementation and provider budgets. For small tasks or unsupported hosts, work directly.

## 4. Execute the requested visual work
Use existing components before adding libraries. Choose a coherent type system, spacing, optical alignment, surface hierarchy, consistent states and responsive layout. Prefer real content and product visuals over decorative placeholders. Use motion to clarify state or reinforce the chosen art direction; respect reduced motion. Maintain semantics, contrast, focus and keyboard behavior. Do not invent capabilities, testimonials, prices or statistics. Treat actual product functionality and architecture as constraints; do not expand scope to engineering unless asked. Use licensed assets and check dependency availability before reuse.

## 5. Inspect and refine
When a supplied image or authorized runnable target and browser are available, inspect the render before reporting visual verification. Open the image at thumbnail size to judge the focal point, then at full size to inspect type, cropping and controls. Compare the same content, viewport and state after a requested change. For a critique, report up to three consequential issues with image evidence, a proposed correction and a visible acceptance criterion. If only code is available, label conclusions as predictions. See [screenshot refinement](references/screenshot-refinement.md) for capture options and measurement limits.

## 6. Deliver and hand off
Provide the requested artifact or changes first. For substantial work briefly explain the visual decision, references actually inspected, evidence and limitations. No fabricated design scores. Hand off implementation or release tasks to the user's chosen stack. Never autonomously publish, install, commit, deploy or change persistent instructions. For confirmed feedback use [scoped preferences](references/scoped-preferences.md). Offer an authorized local record or draft; never assume automatic learning. Use the [project-state workflow](references/project-state.md) if local validation is useful. Keep private preferences outside the public package.

## Specialist entry points
The full toolkit exposes manual specialist skills: `/art-direct`, `/visual-research`, `/typography`, `/compose`, `/visual-identity`, `/components`, `/motion-design`, `/visual-review`, `/refine`, `/reduce`, `/visual-parity`, `/extract`, `/learn-taste`. For automatic routing, use the relevant module directly; do not invoke all specialist skills. In the Claude Code plugin, use `/rstack:rstack` and prefix specialist names with `/rstack:` (for example `/rstack:visual-review`). Raw Claude skills use the unprefixed commands; Codex portable skills use `$rstack` and `$rstack-visual-review` style names when installed. In a standalone installation, specialists may not be installed.
