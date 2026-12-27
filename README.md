# rstack

**The visual stack for coding agents.**

Make software look as good as it works.

rstack is an Agent Skill for art direction, typography, composition, UI appearance, motion aesthetics and visual critique. It complements engineering stacks instead of orchestrating shipping, architecture or product management. No required runtime dependencies, accounts or API keys. Optional references and integrations require their own access.

## Install (v2.0 release candidate)

For the full plugin, run this command in Claude Code 2.1.275 or later:

```text
/plugin install rstack --marketplace raager09/rstack
```

To try the plugin for one session without installing it, run this from the extracted repository root:

```sh
claude --plugin-dir .
```

Use `/rstack:rstack`. For persistent local marketplace install, cross-agent installation, raw skills, and upgrade guidance see [INSTALL.md](INSTALL.md). The plugin includes 14 skills and five read-only advisory agents. No automatic MCP registration or dependency installation. Codex uses portable skills rather than native Claude agents. The standalone skill remains available.

## Visual benchmark and release readiness (v1.9)

[rstack / bench](evals/README.md) is an optional paired, static HTML visual evaluation runner: 12 fictional task briefs, identical prompt hashes, fresh trial folders, manual generation and import, four-width screenshot capture, blind A/B review and JSON/HTML reports. Start with `python -m evals.bench list`. Fixture results are explicitly **not** model benchmark results. No real benchmark scores are shipped. [Public documentation](docs/index.html) can be hosted as a static site. [Release packaging](RELEASE.md) creates deterministic archives with SHA-256 checksums; it never publishes automatically.

## Optional specialist agents

- Creative director: distinct visual concepts and art direction.
- Visual researcher: public/local source analysis and evidence synthesis.
- Typographer: type system and hierarchy critique.
- Design engineer: implementation guidance without editing files.
- Visual critic: independent screenshot-based critique.

The main agent retains all write authority and provider budgets. Use [agent coordination](skills/rstack/references/agent-coordination.md) for scope and delegation. See [host smoke scenarios](docs/host-testing.md).

## Specialist commands
Plugin commands are namespaced (e.g. `/rstack:art-direct`). The table below lists raw skill names for legacy installations. The full toolkit contains 14 independent skill directories. Install the full set by copying the 14 directories under `skills/` into `~/.claude/skills/`, after checking for existing names. The single-skill ZIP still installs only `/rstack`. Each specialist includes its own local references and is invoked by name, such as `/rstack:visual-review`, so specialists do not compete for automatic triggers. `/rstack` remains the automatic visual router. If a command name conflicts with an existing skill, install selectively or rename its folder and metadata together.

| Command | Purpose |
|---|---|
| `/art-direct` | Establish an original visual concept and creative direction. |
| `/visual-research` | Find and compare relevant visual references. |
| `/typography` | Choose typefaces, scales and readable typographic hierarchy. |
| `/compose` | Improve layout, spacing and visual composition. |
| `/visual-identity` | Define a coherent visual identity for software. |
| `/components` | Refine component appearance, states and consistency. |
| `/motion-design` | Design or refine purposeful interface motion. |
| `/visual-review` | Critique rendered interfaces with actionable visual findings. |
| `/refine` | Apply targeted visual improvements while preserving identity. |
| `/reduce` | Remove competing visual elements and unnecessary decoration. |
| `/visual-parity` | Compare implementation against an approved visual reference. |
| `/extract` | Extract or estimate design tokens from an authorized reference. |
| `/learn-taste` | Capture confirmed visual preferences without publishing private data. |

## Use
- `Design a distinctive homepage for this product; use rstack.`
- `Use rstack to refine this UI without changing functionality.`
- `Use rstack to compare these screenshots and fix the largest visual issues.`
- `Make this design less busy, but preserve its identity.`

Before a substantial new design, original identity or major redesign, rstack runs design discovery. It reads the project's files, asks three to five visual questions they leave open, and works from the resulting brief. Answer in your own words, say "you decide", say "just build it" to skip, or say "go deep" for more rounds. Small edits and fully specified tasks skip it.

rstack selects relevant reference modules, develops a visual thesis, executes the visual task, and reviews the rendered result where possible. It does not force a particular aesthetic or automatically install dependencies.

## Project continuity (v1.6)

The skill recognizes nine modes: create, explore, refine, reduce, preserve, match, audit, research and extract. Use `/rstack preserve Add a settings page` or `/rstack audit Review this screenshot without editing`. It selects a mode from ordinary language too. See [design modes](skills/rstack/references/design-modes.md).

Persistent design context is optional:

| File | Purpose |
|---|---|
| `DESIGN.md` | Approved project visual identity, tokens, component conventions and acceptance criteria; start from the [draft template](skills/rstack/references/DESIGN.template.md). |
| `rstack.config.json` | Existing v1 visual direction configuration, plus optional research provider controls; no migration needed. |
| `.rstack/taste.json` | Confirmed project-scoped preferences and explicit supersessions. |
| `~/.rstack/taste.json` | Optional personal preferences, consulted only with authorization. |

See [project design systems](skills/rstack/references/project-design-system.md) and [scoped preferences](skills/rstack/references/scoped-preferences.md) for precedence, scope and consent. One-off feedback is not saved automatically; private records are never added to the public package. `DESIGN.md` remains a human-reviewed specification, not a generated mandate.

### Optional local state helper (Python standard library only)

Run from the repository checkout and point `--root` to the project:

```sh
python skills/rstack/scripts/project_state.py --root /path/to/project check
python skills/rstack/scripts/project_state.py --root /path/to/project resolve --surface marketing --category infrastructure
python skills/rstack/scripts/project_state.py --root /path/to/project init
```

`init` is a preview. Add `--apply` only to intentionally create a fresh draft and empty config/taste files; existing targets are refused. The resolver returns candidates and conflicts, not CSS or a visual verdict. It does not parse DESIGN.md. `--personal-file` is an explicit opt-in. See the [state helper workflow](skills/rstack/references/project-state.md). Run `python -m unittest discover -s tests -v` to test the helper.

## Visual intelligence (v1.5)

- [Visual reasoning](skills/rstack/references/visual-reasoning.md): an evidence-to-decision workflow with diagnostic levers and counterweights. It is a reasoning protocol, not a trained vision model.
- [18 aesthetic profiles](skills/rstack/references/aesthetic-profiles.md): industry-independent creative directions, with geometry, typography, palette, motion, study targets and failure modes.
- [Visual direction controls](skills/rstack/references/visual-direction.md): optional project `rstack.config.json` with eight independent cues. Use the [schema](skills/rstack/references/rstack.config.schema.json) and [example](skills/rstack/references/rstack.config.example.json). Explicit project constraints win.
- [12 diagnostic patterns](skills/rstack/references/visual-diagnostics.md): evidence, correction, what to preserve and acceptance checks.
- [Offline visual studio](skills/rstack/references/visual-studio.html): open in a browser, compare original HTML/CSS specimens, select profiles and export a configuration. No network or runtime dependencies; demonstrations are not production components. [Rendered PNG specimens and executable craft studies](skills/rstack/references/specimens/README.md) support agents that can inspect images but cannot render HTML, and show specific techniques in a browser.
- [Screenshot refinement](skills/rstack/references/screenshot-refinement.md): evidence contract for scoped before/after visual work.

### Optional local browser inspection

If Python Playwright and Chromium are installed, start your own local development server and run:

```sh
./rstack inspect http://localhost:3000 --out ./visual-inspection
```

The command creates a fresh output directory with viewport and full-page screenshots and one `inspection.json` record. The record holds measured styles and rendered fonts, plus horizontal overflow, possible text clipping and broken image candidates. Local mode accepts loopback HTTP(S) URLs only, blocks external assets, and uses a fresh browser context; add `--motion reduce` for a reduced-motion run. For an existing Chromium executable use `--chromium PATH`. It does not establish taste, accessibility conformance, or functional correctness. It is opt-in, not invoked automatically. See the [inspection guide](docs/inspection.md) for public references, interaction states, extraction and comparison. Never publish private screenshots unintentionally.

## Visual research and optional Mobbin (v1.7)

Use the [offline reference explorer](skills/rstack/references/reference-explorer.html) or the ranked local catalog utility:

```sh
python skills/rstack/scripts/research.py "privacy account" --kind product --limit 5
python skills/rstack/scripts/research.py "music player desktop" --profile immersive-media
```

All 215 catalog entries are preserved; a separate index adds editorial tags and explainable search. No internet or paid account is required. The [provider policy](skills/rstack/references/research-providers.md) specifies optional live Mobbin and public research, per-task budgets, permissions and fallback. [Mobbin setup](skills/rstack/references/MOBBIN-PRO.md) uses the official plugin with the user's own account; no provider installation or API calls happen automatically through rstack's scripts. Mobbin is live-only: no caching, exporting, indexing or benchmarking its results. Saved collections are opt-in, read-only unless explicitly authorized.

The [research evidence workflow](skills/rstack/references/research-evidence.md) separates actual observations from catalog notes and offers a text/link annotation board for permitted original/public notes. Example: [sample board](skills/rstack/references/research-board.example.html).

```sh
python skills/rstack/scripts/research_board.py skills/rstack/references/research-board.example.json --out ./research-board.html
```

The board helper refuses existing output paths and known Mobbin links; it cannot determine all third-party rights. It never fetches remote images. The user must review permissions. The new optional `research` config is backwards compatible; use `project_state.py check` to validate. Host-specific live tool discovery remains an agent workflow, not an independent MCP client.

## Visual research and token extraction
Includes 110 annotated resources and 105 product references across 17 categories. See the [product index](skills/rstack/references/product-index.md). Use the [visual research guide](skills/rstack/references/visual-research.md) to choose between galleries, branding case studies, moodboards and real product patterns. The optional [extract-design-system workflow](skills/rstack/references/design-system-extraction.md) supports measured reference tokens without making the external CLI a required dependency.

## Scope
| rstack owns | Other workflows own |
|---|---|
| Visual appearance, hierarchy, composition, typography, surface/color systems, motion aesthetics, art direction | Product planning, system architecture, implementation strategy, full QA/security, release engineering |

Works alongside gstack, pstack, and other stacks without depending on them. Names such as astack/mstack can identify multiple repositories; integrate the actual installed tool, not a guessed interface. For visual work rstack supplies design intent and evidence to those workflows.

## References and privacy
Includes annotated public links, original illustrative boards, a local motion lab and evaluation prompts. No premium library exports, third-party component source, commercial font files, personal taste profile or private project screenshots. Links are not endorsements; availability and licensing may change. Keep confirmed preferences in the authorized local taste store, and project requirements in a reviewed DESIGN.md. See [scoped preferences](skills/rstack/references/scoped-preferences.md).

## Contributing
Submit a concrete design problem, the proposed rule or reference, its scope, and before/after evidence where possible. Prefer small, reusable principles over aesthetic mandates. Do not submit private screenshots or unlicensed assets. Run `python scripts/validate.py` and compare relevant evaluation cases with a baseline before claiming improvements.

## Credits
rstack summarizes, routes to or optionally runs the following work. Summaries are in rstack's own words; it does not copy their text.
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) (MIT): basis of the [interface guidelines pass](skills/rstack/references/interface-guidelines.md).
- [Emil Kowalski's skills](https://github.com/emilkowalski/skills) (MIT): motion and interaction craft, routed from [companion skills](skills/rstack/references/companion-skills.md).
- [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance) by the Chrome, Edge, Firefox and MDN teams (Apache-2.0): implementation with modern platform features.
- [Impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0): independent design critique.
- [UI SDK](https://github.com/vercel-labs/ui) (Apache-2.0): basis of the conditional [UI SDK adaptation](skills/rstack/references/ui-sdk.md).
- [extract-design-system](https://github.com/arvindrk/extract-design-system) (MIT): the optional companion for [design system extraction](skills/rstack/references/design-system-extraction.md).
- [Mobbin](https://mobbin.com): shipped-pattern research, used only when connected and permitted.
- [Playwright](https://github.com/microsoft/playwright) (Apache-2.0): runs the optional local inspector. It is not bundled.

The sites in the [reference catalog](skills/rstack/references/website-references.json) and the product reference files are linked as study targets, each with notes on what to learn and what not to copy. Their names, designs and trademarks belong to their owners; no affiliation or endorsement is implied. The boards, specimens and other images in this repository are original renders with fictional content.

## License
rstack's original source and content are released under the [MIT License](LICENSE). Third-party links, names and referenced assets keep their own terms; do not assume redistribution rights for them.

## Optional visual inspection platform

The repository distribution includes `./rstack` for project initialization, offline research, rendered inspection, extraction, comparison, gallery access, benchmarking and environment checks. See the [inspection guide](docs/inspection.md) for setup, screenshot critique and optional local MCP tools.
