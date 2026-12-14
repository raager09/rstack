---
name: motion-design
description: Design or refine purposeful interface motion. An rstack visual specialist. Use only when the user explicitly runs /rstack:motion-design or names this skill.
metadata:
  version: "2.0.0-rc.1"
---
# motion-design

## Workflow

Identify the interaction and what motion communicates. Choose CSS for simple transitions or the existing motion system for complex state changes. Specify trigger, properties, duration, easing or spring, interruption and reduced-motion fallback. For expressive motion, identify the visual role it serves and check that the primary content stays legible. For a suspected pointer or scroll effect, compare with a stationary capture at the same elapsed time. Check actual behavior if possible, including rapid repeated input and layout shifts. Deliver a motion spec or scoped implementation; do not claim observed smoothness without testing.

Follow approved project direction and keep changes within the requested scope. See [project design system](references/project-design-system.md) when extending existing work. For visual changes, inspect the affected render when available. Label any code-only conclusions.

Use [motion](references/motion.md) for implementation choices and [motion studies](references/MOTION-TASTE.md) for timing examples.
