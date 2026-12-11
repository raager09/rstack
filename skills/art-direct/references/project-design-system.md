# Project design systems and persistent visual context

A project can keep a human-readable `DESIGN.md` at its root. Use the [blank template](DESIGN.template.md) as a starting point, not a default aesthetic. Keep the existing design system if one already exists. Do not generate a competing document when the project has established design tokens or documentation elsewhere; link to them in a proposed design record.

## Read before visual decisions
1. Identify the project and surface being changed (marketing, app, documentation, etc.). Use the actual project root or the explicitly selected workspace; in a monorepo use the relevant package's approved design document if one exists. Do not silently inherit unrelated sibling designs. If multiple roots disagree, use explicit scope or report the ambiguity.
2. Read existing approved `DESIGN.md`, relevant project instructions and actual tokens/components. Mark observed implementation separately from approved intent; a current bug is not necessarily a brand rule.
3. Read optional `rstack.config.json` and the project's `.rstack/taste.json`; read `~/.rstack/taste.json` only if the user has authorized personal taste lookup. Apply only confirmed, matching entries as described in [scoped preferences](scoped-preferences.md). Read only the necessary files; never traverse unrelated projects. The optional state helper can check or resolve JSON, but it does not interpret Markdown or decide aesthetics.
4. Select the [design mode](design-modes.md), establish the visual thesis and read the relevant existing modules. Missing files are normal; use current brief and established implementation, not invented preferences.

## Precedence (all rstack modules)
Within applicable host safety, accessibility and higher-level constraints: latest explicit task request > approved project requirements/brand and non-negotiable config constraints > matching confirmed preferences (project file before optional personal file; more specific within each) > configured directional cues/profile > observed project patterns and general rstack guidance. A lower-priority preference cannot silently override a higher one. If two approved requirements materially conflict, surface the conflict and preserve existing work or make a reversible proposal until resolved. Sliders never override accessibility or real behavior. One-off requests override for the current task only; they do not amend the persistent design system. Do not treat unapproved template placeholders as requirements.

## Write lifecycle
- New project: propose a concise visual direction and optionally a DESIGN.md draft. Create persistent files only with explicit permission to save them.
- Existing project: preserve approved decisions; present a small diff when asked to update them. Do not replace existing files wholesale or duplicate tokens from code unless a snapshot is explicitly requested.
- Keep an evidence/provenance note for measured values and visual references. Mark proposed or unverified decisions accordingly. Distinguish semantic roles from literal values, and production tokens from moodboard suggestions.
- Confirmed feedback: use the scoped preference record; do not rewrite the public skill or user-wide preferences by default. Keep project decisions separate from personal taste.
- A project document may be versioned intentionally, but preference records can contain private information. Do not commit, publish or share either file automatically. Recommend ignoring `.rstack/taste.json` if private; never edit `.gitignore` without authorization. No secrets, user identifiers, premium screenshots, or private links in examples.
- For an authorized edit, reread the target first, show the intended scope and preserve unrelated content. Refuse ambiguous conflicts, stale diffs or invalid files instead of silently repairing them. Recheck after writing and report the actual paths changed.

See [visual direction](visual-direction.md), [scoped preferences](scoped-preferences.md), and [project state workflow](project-state.md). This is optional file-based context, not continuous background memory.
