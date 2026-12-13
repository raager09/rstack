# Optional visual direction configuration

A user may maintain `rstack.config.json` in their project root. It is optional, not a required global config. Inspect it when present, together with existing project design instructions. Do not auto-create, update, or overwrite it without user authorization. The example is illustrative; do not copy its values into a project as defaults.

- [JSON schema](rstack.config.schema.json) and [example](rstack.config.example.json).
- [Offline studio](visual-studio.html) generates a downloadable config; no networking or storage.
- Follow [project design system precedence](project-design-system.md): explicit task requests and approved project constraints first, then applicable confirmed preferences, then sliders/profile guidance. Missing dimensions are unspecified; do not infer a value of 50. If configuration is invalid, report the problem and do not treat invalid settings as approved; the optional helper rejects invalid documents. Never silently clamp or write back an invalid file.
- Each integer is a directional cue: 0–25 favors the left end, 26–74 permits a balanced/contextual direction, 75–100 favors the right end. No mathematical aesthetic claim; do not set CSS values directly from these numbers. Resolve conflicts by task (e.g. dense dashboard vs expressive marketing hero).
- Profile is optional; `custom` means no prescribed profile. Explicit constraints are non-negotiable unless the user changes them. Sliders cannot override semantic colors, readable text, native platform conventions, focus, reduced-motion or accessibility.

| Field | Low | High | Meaning |
|---|---|---|---|
| `expression` | Restrained | Expressive | Strength and prominence of the visual concept, not the number of decorative elements. |
| `density` | Spacious | Compact | Amount and spacing of information appropriate to the task, not tiny type. |
| `color` | Monochrome | Vibrant | Chromatic emphasis; preserve semantic colors and explicit palette constraints. |
| `motion` | Static | Dynamic | Degree of purposeful movement, always subordinate to reduced-motion preferences. |
| `typography` | Neutral | Expressive | Display personality and scale contrast, not arbitrary font count. |
| `decoration` | Functional | Ornamental | Amount of non-essential visual material; avoid competing motifs. |
| `composition` | Conventional | Experimental | Degree of compositional variation, never at the expense of reading order. |
| `depth` | Flat | Layered | Tonal and spatial separation, not a requirement for shadows or glass. |

For a small change, apply only the relevant cues. For substantial work, record the visual thesis, one omission and the cues that apply in the [discovery brief](design-discovery.md); don't expose a long checklist unless requested.

Optional `research` settings are additive in v1.7. They govern reference providers and budgets, not visual intensity. Older configurations remain valid.
