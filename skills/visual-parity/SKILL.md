---
name: visual-parity
description: Compare implementation against an approved visual reference. An rstack visual specialist. Use only when the user explicitly runs /rstack:visual-parity or names this skill.
metadata:
  version: "2.0.0-rc.2"
---
# visual-parity

## Workflow

Confirm target reference, viewport, content and intentional differences. Compare like-for-like captures where possible; note missing fonts/assets or unavailable states. Prioritize discrepancies in geometry, typography, color, spacing and component states. Fix only authorized visual differences; do not clone third-party assets or alter functionality. Verify revised captures under equivalent conditions. Report unresolved differences and limitations; never claim pixel-perfect parity without measured evidence.

Follow approved project direction and keep changes within the requested scope. See [project design system](references/project-design-system.md) when extending existing work. For visual changes, inspect the affected render when available. Label any code-only conclusions.

Use [screenshot refinement](references/screenshot-refinement.md) to align captures and [design system extraction](references/design-system-extraction.md) when a measured difference needs explanation.
