---
name: learn-taste
description: Capture confirmed visual preferences without publishing private data. An rstack visual specialist. Use only when the user explicitly runs /rstack:learn-taste or names this skill.
metadata:
  version: "2.0.0-rc.1"
---
# learn-taste

## Workflow

Summarize explicit feedback and distinguish temporary change from confirmed durable taste. Propose a structured record using [scoped preferences](references/scoped-preferences.md), with decision key, exact scope, exceptions and confirmation. Prefer project-local records; broaden to personal/category scope only with explicit consent. Use same-scope supersession only when the user confirms replacement. Resolve matching candidates and surface conflicts; no automatic last-write-wins. Write only the authorized target after rereading it, validate afterward, and report actual changes. When local state cannot be edited, return a proposed record without claiming persistence. Never publish private records or edit the distributed skill.

Keep personal records local and separate from the distributed skill.

Use [project state](references/project-state.md) for validation and [feedback template](references/feedback-template.md) when drafting a record.
