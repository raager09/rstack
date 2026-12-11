---
name: extract
description: Extract or estimate design tokens from an authorized reference. An rstack visual specialist.
disable-model-invocation: true
metadata:
  version: "1.9.0"
---
# extract

Extract or estimate design tokens from an authorized reference.

## Workflow
Identify the authorized page or screenshot and scope. Use browser computed styles or the optional extraction companion if available; do not install tools without permission. Record measured values separately from screenshot estimates, including provenance, viewport and states. Group typography, color, spacing, radius and shadow tokens by semantic roles. Output CSS custom properties and/or JSON as requested. Do not apply tokens, scrape restricted assets or infer hidden values without evidence.

## Project continuity (v1.6)
Use [project design system](references/project-design-system.md), [design modes](references/design-modes.md), and matching [scoped preferences](references/scoped-preferences.md). Respect the requested mode; never write persistent state without explicit authorization. Existing approved design constraints outrank generic aesthetic guidance. Missing configuration is normal.

## Shared boundaries
Respect the latest request, existing brand and approved project design system. Use relevant references selectively. Never fabricate visual observations, test results or product claims. Preserve behavior and accessibility. Do not install dependencies, publish, commit or modify persistent settings without authorization. When rendering or external access is unavailable, state the limitation. Scope work to visual design, not general engineering orchestration.

## Reference material
- [design-system-extraction.md](references/design-system-extraction.md)
- [visual-research.md](references/visual-research.md)

Use only relevant sections. If the user provides no target, request the missing target rather than inventing one.

## Research routing (v1.7)
Consult [provider policy](references/research-providers.md), [local retrieval](references/reference-retrieval.md) and [research evidence](references/research-evidence.md). Keep restricted provider material live-only.
