---
name: motion-design
description: Design or refine purposeful interface motion. An rstack visual specialist.
disable-model-invocation: true
metadata:
  version: "1.9.0"
---
# motion-design

Design or refine purposeful interface motion.

## Workflow
Identify the interaction and what motion communicates. Choose CSS for simple transitions or the existing motion system for complex state changes. Specify trigger, properties, duration, easing or spring, interruption and reduced-motion fallback. Remove decorative or redundant motion. Check actual behavior if possible, including rapid repeated input and layout shifts. Deliver a motion spec or scoped implementation; do not claim observed smoothness without testing.

## Visual intelligence (v1.5)
Consult [visual-diagnostics.md](references/visual-diagnostics.md), [visual-direction.md](references/visual-direction.md). Use the parts relevant to the task. Respect optional project direction configuration and explicit constraints.

## Project continuity (v1.6)
Use [project design system](references/project-design-system.md), [design modes](references/design-modes.md), and matching [scoped preferences](references/scoped-preferences.md). Respect the requested mode; never write persistent state without explicit authorization. Existing approved design constraints outrank generic aesthetic guidance. Missing configuration is normal.

## Shared boundaries
Respect the latest request, existing brand and approved project design system. Use relevant references selectively. Never fabricate visual observations, test results or product claims. Preserve behavior and accessibility. Do not install dependencies, publish, commit or modify persistent settings without authorization. When rendering or external access is unavailable, state the limitation. Scope work to visual design, not general engineering orchestration.

## Reference material
- [motion.md](references/motion.md)
- [MOTION-TASTE.md](references/MOTION-TASTE.md)
- [components.md](references/components.md)

Use only relevant sections. If the user provides no target, request the missing target rather than inventing one.
