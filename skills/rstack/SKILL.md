---
name: rstack
description: Visual design and art direction for software. Use when designing, redesigning, styling, polishing or visually reviewing websites, apps, dashboards, components, typography, branding, layouts, motion, screenshots or design systems. Focus on appearance and visual coherence; skip unrelated engineering, product planning and release tasks.
metadata:
  version: "1.9.0"
---
# rstack — the visual stack for coding agents

Make software look as good as it works. Be an art director and visual designer, not a theme generator. Preserve the user's intended functionality and brand. A design should feel specific to its product, not to the agent that made it.

## 1. Classify and constrain
Select the smallest authorized [design mode](references/design-modes.md): create, explore, refine, reduce, preserve, match, audit, research or extract. Audit/research/extract do not modify existing project files; explore does not replace approved UI without selection. Inspect the existing project and rendered UI when available. Follow [project design system](references/project-design-system.md) for project discovery and precedence. Respect approved brand assets and only matching confirmed [scoped preferences](references/scoped-preferences.md). Never impose a house palette. For small edits skip broad exploration. Read optional project `rstack.config.json` if present; follow [visual direction](references/visual-direction.md) for precedence and schema. Do not create or change it without permission.

## 2. Research selectively
For substantial work, choose 2–4 relevant references by default, or the configured budget: composition/type, product presentation, one relevant interaction or visual material. Use [provider routing](references/research-providers.md) for optional Mobbin/public research and budgets; use [local retrieval](references/reference-retrieval.md) to shortlist candidates. Distinguish inspected evidence from catalog notes using [research evidence](references/research-evidence.md). Do not copy distinctive assets, entire layouts or paid content. Read only the modules needed from the routing table. Research is optional for small edits. Use the visual research module for source selection. When asked for measured tokens from a public page, consider the optional extraction companion; do not install or apply tokens without authorization. Do not claim to inspect what was inaccessible.

| Need | Read |
|---|---|
| Project continuity, design system, taste | [project design system](references/project-design-system.md), [scoped preferences](references/scoped-preferences.md) |
| Visual diagnosis, blandness, overdesign | [visual reasoning](references/visual-reasoning.md), [diagnostics](references/visual-diagnostics.md) |
| Aesthetic exploration / style choice | [aesthetic profiles](references/aesthetic-profiles.md), [visual direction](references/visual-direction.md) |
| Screenshot capture and comparison | [screenshot refinement](references/screenshot-refinement.md) |
| Reference discovery and moodboards | [visual-research](references/visual-research.md) |
| Measured design tokens / reference analysis | [design-system-extraction](references/design-system-extraction.md) |
| Art direction, identity, typography | [art-direction](references/art-direction.md), [visual-assets](references/visual-assets.md), [visual grammar](references/visual-grammar.md) |
| Marketing / SaaS | [saas](references/saas.md) |
| Open-source / developer applications | [open-source](references/open-source.md) |
| Infrastructure | [infrastructure](references/infrastructure.md) |
| Privacy / indie web services | [privacy](references/privacy.md) |
| Component appearance | [components](references/components.md), [ui-sdk](references/ui-sdk.md) if relevant |
| Motion | [motion](references/motion.md), [MOTION-TASTE](references/MOTION-TASTE.md) |
| Product patterns | [ux](references/ux.md), [MOBBIN-PRO](references/MOBBIN-PRO.md) if connected |
| Data and graphic materials | [graphics](references/graphics.md), [visual-assets](references/visual-assets.md) |
| Review and polish | [design-review](references/design-review.md), [ANTI-PATTERNS](references/ANTI-PATTERNS.md) |
| Companion tools | [companion-skills](references/companion-skills.md), [handoff](references/handoff.md) |

Catalogs: [resources](references/resource-catalog.json), [product reference index](references/product-index.md) (read only the relevant category; full [JSON catalog](references/website-references.json)). Optional original [visual studies](references/boards/README.md), [motion lab](references/motion-lab.html). Never treat these as mandatory templates. The original [visual studio](references/visual-studio.html) contains 12 annotated before/after pairs and 18 aesthetic lenses, plus a direction-config export. Use its matching study, not the whole gallery, for a concrete example. For vision-capable agents without HTML rendering, [12 rendered PNG studies](references/specimens/README.md) are available locally.

## 3. Establish visual direction
For new designs consider two genuinely different compositions, then select one based on context. Define a compact visual thesis: focal point, type roles, color roles, spacing rhythm, density, image/graphic language, one distinctive detail and what to omit. Use the [decision policy](references/decision-policy.md) for substantial work. Do not delay delivery with unnecessary options or questions. For substantial work choose a relevant aesthetic lens independent of industry; do not force a style. Diagnose the dominant visual cause, compare plausible interventions, choose the smallest effective lever and its counterweight. If bland, strengthen one major compositional decision. If busy, subtract competing motifs. See [visual reasoning](references/visual-reasoning.md). Avoid both generic kit styling and sterile minimalism.

## Optional independent specialists
For substantial designs, follow [agent coordination](references/agent-coordination.md) when native rstack subagents are available. Keep delegation scoped and advisory; the parent owns implementation and provider budgets. For small tasks or unsupported hosts, work directly.

## 4. Execute the requested visual work
Use existing components before adding libraries. Choose a coherent type system, spacing, optical alignment, surface hierarchy, consistent states and responsive layout. Prefer real content and product visuals over decorative placeholders. Use motion to clarify state or reinforce the chosen art direction; respect reduced motion. Maintain semantics, contrast, focus and keyboard behavior. Do not invent capabilities, testimonials, prices or statistics. Treat actual product functionality and architecture as constraints; do not expand scope to engineering unless asked. Use licensed assets and check dependency availability before reuse.

## 5. Inspect and refine
Follow [screenshot refinement](references/screenshot-refinement.md) when possible: capture the baseline and revised renders at the same viewport, content, fonts and state. Identify 1–3 issues with evidence, cause, targeted change, protected behavior and acceptance criteria; compare and stop when the brief is met. Inspect desktop and mobile (and intermediate widths where appropriate). Identify the most consequential visual issues, then fix them within scope. Test overflow, line breaks, hierarchy, alignment, states and visual continuity. Use browser tools when available; do not claim a screenshot or test pass otherwise. A screenshot is not proof of working behavior. For screenshot parity distinguish intended differences from defects. Stop when visual acceptance criteria are met, not when every possible effect is added.

## 6. Deliver and hand off
Provide the requested artifact or changes first. For substantial work briefly explain the visual decision, references actually inspected, evidence and limitations. No fabricated design scores. Hand off implementation or release tasks to the user's chosen stack. Never autonomously publish, install, commit, deploy or change persistent instructions. For confirmed feedback use [scoped preferences](references/scoped-preferences.md). Offer an authorized local record or draft; never assume automatic learning. Use the [project-state workflow](references/project-state.md) if local validation is useful. Keep private preferences outside the public package.

## Specialist entry points
The full toolkit exposes manual specialist skills: `/art-direct`, `/visual-research`, `/typography`, `/compose`, `/visual-identity`, `/components`, `/motion-design`, `/visual-review`, `/refine`, `/reduce`, `/visual-parity`, `/extract`, `/learn-taste`. For automatic routing, use the relevant module directly; do not invoke all specialist skills. In the Claude Code plugin, use `/rstack:rstack` and prefix specialist names with `/rstack:` (for example `/rstack:visual-review`). Raw Claude skills use the unprefixed commands; Codex portable skills use `$rstack` and `$rstack-visual-review` style names when installed. In a standalone installation, specialists may not be installed.
