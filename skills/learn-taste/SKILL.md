---
name: learn-taste
description: Capture confirmed visual preferences without publishing private data. An rstack visual specialist.
disable-model-invocation: true
metadata:
  version: "1.9.0"
---
# learn-taste

Capture confirmed visual preferences without publishing private data.

## Workflow
Summarize explicit feedback and distinguish temporary change from confirmed durable taste. Propose a structured record using [scoped preferences](references/scoped-preferences.md), with decision key, exact scope, exceptions and confirmation. Prefer project-local records; broaden to personal/category scope only with explicit consent. Use same-scope supersession only when the user confirms replacement. Resolve matching candidates and surface conflicts; no automatic last-write-wins. Write only the authorized target after rereading it, validate afterward, and report actual changes. When local state cannot be edited, return a proposed record without claiming persistence. Never publish private records or edit the distributed skill.

## Visual intelligence (v1.5)
Consult [visual-direction.md](references/visual-direction.md). Use the parts relevant to the task. Respect optional project direction configuration and explicit constraints.

## Project continuity (v1.6)
Use [project design system](references/project-design-system.md), [design modes](references/design-modes.md), and matching [scoped preferences](references/scoped-preferences.md). Respect the requested mode; never write persistent state without explicit authorization. Existing approved design constraints outrank generic aesthetic guidance. Missing configuration is normal.

## Shared boundaries
Respect the latest request, existing brand and approved project design system. Use relevant references selectively. Never fabricate visual observations, test results or product claims. Preserve behavior and accessibility. Do not install dependencies, publish, commit or modify persistent settings without authorization. When rendering or external access is unavailable, state the limitation. Scope work to visual design, not general engineering orchestration.

## Reference material
- [taste-template.md](references/taste-template.md)
- [feedback-template.md](references/feedback-template.md)

Use only relevant sections. If the user provides no target, request the missing target rather than inventing one.
