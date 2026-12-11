# Optional project-state helper

The full rstack skill includes `scripts/project_state.py` (relative to the main skill directory). The examples below use the checkout path `skills/rstack/scripts/project_state.py`; in an installed skill, use `scripts/project_state.py` inside the skill directory. It uses Python 3 standard library only and makes no network requests. It is optional; agents can follow the same policy manually. Specialist-only installations may not include the helper.

Use an explicitly selected project root. The helper does not discover other workspaces or search ancestor directories. All commands are read-only except `init --apply`. It validates the current v1 config and taste record format, verifies explicit same-scope supersession, and reports matching candidates/conflicts without interpreting natural-language exceptions or DESIGN.md. It never creates or modifies a personal taste file.

```sh
python skills/rstack/scripts/project_state.py --root . check
python skills/rstack/scripts/project_state.py --root . resolve --category infrastructure --surface marketing --platform web
python skills/rstack/scripts/project_state.py --root . resolve --surface app --personal-file ~/.rstack/taste.json
python skills/rstack/scripts/project_state.py --root . init
python skills/rstack/scripts/project_state.py --root . init --apply
```

The first two calls require no existing state. `--personal-file` is an explicit opt-in; use only with authorization. The helper returns machine-readable JSON with state paths, config, selected matching preference candidates and unresolved conflicts. It does not convert cues directly to CSS. A validation error exits nonzero; fix only with permission. `init` previews three empty/draft files: DESIGN.md, rstack.config.json (no direction defaults), `.rstack/taste.json` (empty). `init --apply` requires explicit user authorization, refuses existing targets and symlinks, and never overwrites; if interrupted, inspect the reported files and complete missing files manually. It is not a general migration engine. Do not create these files merely because rstack is active.

`rstack.config.json` extends the v1.5 schema with optional research settings. A v1.5 project can upgrade without migration. The separate taste schema introduces no mandatory persistent state. For edits to existing files, use an authorized, minimal patch; this helper deliberately has no unrestricted write/update command.
