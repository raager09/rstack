---
name: components
description: Refine component appearance, states and consistency. An rstack visual specialist. Use only when the user explicitly runs /rstack:components or names this skill.
metadata:
  version: "2.0.0-rc.2"
---
# components

## Workflow

Render the existing primitive next to a sibling in the same family. Compare the visible ink of an icon and its label at actual size: equal boxes can conceal an off-center glyph. Check the baseline, gap inside the group, separation from adjacent controls and usable hit area before adjusting padding.

Exercise the states this component supports. A loading label should fit without pushing its neighbor aside; a focus ring should remain visible against both the surface and the adjacent control. Try the longest realistic label at the narrowest supported width. Deliver a scoped change using existing tokens and primitives, with the state and width actually inspected.

Follow approved project direction and keep changes within the requested scope. See [project design system](references/project-design-system.md) when extending existing work. For visual changes, inspect the affected render when available. Label any code-only conclusions.

Use [component references](references/components.md) when choosing a foundation and [design review](references/design-review.md) when testing a state.
