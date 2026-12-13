# Design modes — choose the smallest authorized workflow

The mode is per request, not an enduring preference. The user may say `/rstack refine ...` or use natural language. Infer the mode from their intent; do not require a magic command. If multiple modes are requested, preserve their order and explicit boundaries. When an ambiguous request could imply a redesign, prefer a targeted refinement rather than replacing the identity. Never infer permission to persist settings from a mode. Use the relevant visual reasoning and screenshot refinement modules for execution.

| Mode | Trigger | Allowed deliverable | Stop condition |
|---|---|---|---|
| create | New visual design, no approved target | Original visual direction and requested implementation/prototype | Brief met, visual evidence or limitations recorded |
| explore | Options, concepts, variants | Two or three genuinely distinct directions with comparable content; no replacement of approved UI without selection | Tradeoffs visible; selection or recommendation |
| refine | Improve an existing UI | Targeted changes to the stated weakness | Weakness corrected, identity and behavior intact |
| reduce | Too busy, excessive decoration | Subtract competing elements, not useful content | Clearer hierarchy, retained signature and functionality |
| preserve | Add a screen, change text, maintain existing style | Small change using actual existing tokens and patterns | Visual continuity; no unrelated redesign |
| match | Approved screenshot or design file | Implement target appearance with responsive adaptation | Comparable renders and documented differences |
| audit | Review, critique, identify defects | Findings only, with evidence and prioritized fixes | User has actionable findings; no edits |
| research | Find inspiration or visual precedents | Annotated references and principles, access status | Relevant shortlist, no copied design or implementation |
| extract | Measure design system from authorized source | Measured or clearly estimated tokens and provenance | Tokens delivered; no automatic application |

An explicit implementation request overrides a default read-only mode only for the requested implementation. `explore` may create isolated previews if requested, never silently replace production. `match` does not permit copying third-party assets. `audit`, `research` and `extract` are read-only with respect to existing project files; create requested reports or token exports separately. In the full rstack skill, create and explore begin with design discovery unless the user skips it or the direction is already specified. Small edits skip broad research. On substantial tasks state the selected mode and protected scope in a sentence if useful, then deliver the work.

Specialists: art-direct/visual-identity may create or explore; visual-research is research; typography/compose/components/motion-design normally refine or preserve; visual-review is audit; refine/reduce/visual-parity/extract map to their corresponding modes (visual-parity is audit unless implementation is requested). learn-taste is a separate preference-recording workflow, never an automatic write.
