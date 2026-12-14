---
name: visual-review
description: Critique rendered interfaces with actionable visual findings. An rstack visual specialist. Use only when the user explicitly runs /rstack:visual-review or names this skill.
metadata:
  version: "2.0.0-rc.2"
---
# visual-review

## Workflow

Open the supplied render first, or capture the authorized target with available browser tools. Inspect a first-glance thumbnail and then the actual-size area supporting each finding. Cite the viewport and state, describe what is visible, and distinguish the likely cause from the observation. Prioritize up to three corrections by consequence for this brief. A static image supports judgments about appearance; interaction claims require exercising the state. Return findings and acceptance checks. Apply changes only when requested.

If only source is available, label the review as source-only. Report what the code establishes and list untested behavior as a check. For example, a button without custom focus CSS may still show a browser outline. Tab to it before reporting missing focus.

Use [design review](references/design-review.md) for detailed checks and [diagnostics](references/visual-diagnostics.md) when a symptom has competing explanations. Compare revisions with [screenshot refinement](references/screenshot-refinement.md) and check [anti-patterns](references/ANTI-PATTERNS.md). See [project design system](references/project-design-system.md) when extending existing work.
