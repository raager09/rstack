---
name: refine
description: Apply targeted visual improvements while preserving identity. An rstack visual specialist.
disable-model-invocation: true
metadata:
  version: "1.9.0"
---
# refine

Apply targeted visual improvements while preserving identity.

## Workflow
Inspect baseline and identify the highest-impact visual weakness. Preserve approved identity, content, functionality and architecture. Make a small coherent set of changes; avoid full redesign. Capture comparable before/after views if tools permit. Check for regressions at relevant widths and report what was actually verified. Stop when the requested weakness is resolved.

## Visual intelligence (v1.5)
Consult [visual-reasoning.md](references/visual-reasoning.md), [visual-diagnostics.md](references/visual-diagnostics.md), [screenshot-refinement.md](references/screenshot-refinement.md). Use the parts relevant to the task. Respect optional project direction configuration and explicit constraints.

## Project continuity (v1.6)
Use [project design system](references/project-design-system.md), [design modes](references/design-modes.md), and matching [scoped preferences](references/scoped-preferences.md). Respect the requested mode; never write persistent state without explicit authorization. Existing approved design constraints outrank generic aesthetic guidance. Missing configuration is normal.

## Shared boundaries
Respect the latest request, existing brand and approved project design system. Use relevant references selectively. Never fabricate visual observations, test results or product claims. Preserve behavior and accessibility. Do not install dependencies, publish, commit or modify persistent settings without authorization. When rendering or external access is unavailable, state the limitation. Scope work to visual design, not general engineering orchestration.

## Reference material
- [design-review.md](references/design-review.md)
- [decision-policy.md](references/decision-policy.md)
- [visual-grammar.md](references/visual-grammar.md)

Use only relevant sections. If the user provides no target, request the missing target rather than inventing one.

## Optional independent specialist
Use [agent coordination](references/agent-coordination.md) when native plugin agents are available and the task warrants delegation. Otherwise perform the workflow directly. The parent owns all authorized changes.
