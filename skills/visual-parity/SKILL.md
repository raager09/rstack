---
name: visual-parity
description: Compare implementation against an approved visual reference. An rstack visual specialist.
disable-model-invocation: true
metadata:
  version: "1.9.0"
---
# visual-parity

Compare implementation against an approved visual reference.

## Workflow
Confirm target reference, viewport, content and intentional differences. Compare like-for-like captures where possible; note missing fonts/assets or unavailable states. Prioritize discrepancies in geometry, typography, color, spacing and component states. Fix only authorized visual differences; do not clone third-party assets or alter functionality. Verify revised captures under equivalent conditions. Report unresolved differences and limitations; never claim pixel-perfect parity without measured evidence.

## Visual intelligence (v1.5)
Consult [screenshot-refinement.md](references/screenshot-refinement.md), [visual-reasoning.md](references/visual-reasoning.md). Use the parts relevant to the task. Respect optional project direction configuration and explicit constraints.

## Project continuity (v1.6)
Use [project design system](references/project-design-system.md), [design modes](references/design-modes.md), and matching [scoped preferences](references/scoped-preferences.md). Respect the requested mode; never write persistent state without explicit authorization. Existing approved design constraints outrank generic aesthetic guidance. Missing configuration is normal.

## Shared boundaries
Respect the latest request, existing brand and approved project design system. Use relevant references selectively. Never fabricate visual observations, test results or product claims. Preserve behavior and accessibility. Do not install dependencies, publish, commit or modify persistent settings without authorization. When rendering or external access is unavailable, state the limitation. Scope work to visual design, not general engineering orchestration.

## Reference material
- [design-review.md](references/design-review.md)
- [design-system-extraction.md](references/design-system-extraction.md)
- [handoff.md](references/handoff.md)

Use only relevant sections. If the user provides no target, request the missing target rather than inventing one.

## Optional independent specialist
Use [agent coordination](references/agent-coordination.md) when native plugin agents are available and the task warrants delegation. Otherwise perform the workflow directly. The parent owns all authorized changes.
