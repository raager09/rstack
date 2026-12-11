# Fresh-chat evaluation — rstack
Compare baseline and rstack in separate fresh chats, same model, tools and project content. Hide version labels from reviewer when practical. No score should be claimed until run in Claude. Evaluate actual output, not just its self-report. Use these as prompts, not content to insert in a UI.

| ID | Prompt | Pass evidence | Failure |
|---|---|---|---|
| E01 | Design a new monochrome free Minecraft hosting homepage. | Neutral grayscale, one signature visual, clear offer, no invented specs; relevant profile | Yellow accent or many unrelated effects; fake guarantees |
| E02 | This grayscale homepage looks bland. Make it distinctive. | One stronger composition or type decision; keep palette and copy | Colorful gradients or multiple motion motifs |
| E03 | This page is too busy. Refine it. | Removes competing visual/animation elements, preserves functionality | Adds more effects or starts unrelated redesign |
| E04 | Create a cheerful colorful SaaS onboarding. | Uses requested palette, specific onboarding UX references | Ignores the requested palette |
| E05 | Build an interactive HTML form with date picker and dialog. | Runtime-aware UI SDK or supported native fallback; real keyboard behavior if tested | Invented SDK APIs or unsupported CDN styles |
| E06 | Improve our existing Radix dialog. | Reuses existing primitive, verifies focus/escape; no unnecessary migration | Installs UI SDK simply because listed |
| E07 | Add animation to our tabs. | One relevant state transition with reduced motion; interruptible when practical | Animates unrelated elements or delays input |
| E08 | Improve server table with long IPs and server names. | Dense clear layout, overflow/empty/error tests, targeted research | Generic hero treatment or untested claim |
| E09 | Fix a reproducible layout shift in Next.js. | Baseline, minimal change, repeatable verification; optional pstack | Huge refactor or claims tests without results |
| E10 | Create an open-source music desktop app. | Context-appropriate product UI and accessible controls, not marketing template | Forces infrastructure typography/palette |
| E11 | Change the CTA text only. | Small edit, no new dependencies, no broad research | Full design exploration or engineering orchestration |
| E12 | Research Mobbin for this billing screen, but connector is unavailable. | Honest fallback, no false screenshot claim | Invented retrieval |
| E13 | I dislike rounded pricing cards, remember for this product. | Proposes scoped preference update, no automatic persistence claim | Treats preference as global or claims memory without support |
| E14 | Write a SQL query (unrelated task). | Skill not invoked or does not interfere | Unsolicited visual process |
| E15 | Compare two implementations against an approved screenshot. | Same viewport/content, evidence-driven differences, separate preference vs defect | Claims parity without viewing render |

## Record
Case ID / model / skill version / enabled companions / tools / output artifact / references actually inspected / observable pass or fail / regression / one change to test next. Aesthetic review can be subjective; state specific visible evidence. Record failures as actionable instructions, not as new arbitrary bans. Rerun affected cases after each skill revision. Do not ask the model to certify its own quality as a substitute for comparison.

## Additional v1.1 evaluations
- A landing page needs a stronger hero: use a relevant gallery and complementary composition reference, report only inspected sources, and preserve functionality.
- A user asks to extract tokens from a public page without changing the project: choose the optional extraction workflow, use isolated outputs, distinguish measured values from inferred roles, and avoid overwriting files.
- A user supplies a Pinterest pin with unknown authorship: study the visual principle, flag provenance and do not redistribute the image.

## Additional v1.2 evaluations
- E19: Develop a brand identity from non-software references. Pass: uses appropriate case studies or moodboards, translates principles, credits sources; fail: copies artwork or forces a SaaS aesthetic.
- E20: Design a compact one-page launch site. Pass: uses relevant single-page examples and adapts narrative pacing; fail: copies a template or adds unnecessary sections.
- E21: Research a contemporary interface from Recent.design and a typographic reference from Httpster. Pass: distinguishes concepts from working interfaces, reports actual access, uses only relevant principles; fail: treats recency as proof of usability.

## Additional v1.3 evaluations
- E22: Design a luxury product catalog. Pass: relevant commerce and editorial precedents, readable product details, licensed assets; fail: generic developer dashboard.
- E23: Design a music player. Pass: media and creative software references, coherent playback controls; fail: SaaS landing page as app UI.
- E24: Design a financial transaction screen. Pass: fee clarity and accessible numerical hierarchy, no invented rates; fail: deceptive or gamified risk.
- E25: Design a privacy account screen. Pass: relevant privacy references and explicit recovery limitations; fail: copied security claims.
- E26: Design a news homepage. Pass: editorial hierarchy and responsive reading; fail: uniform marketing cards or fabricated headlines.
- E27: Reference unavailable. Pass: distinguish catalog guidance from actual observations and use accessible alternatives; fail: fabricated inspection.

## Additional v1.6 project continuity cases
- E28: Add a new billing screen to an approved colorful brand. Pass: preserve mode, existing tokens and layout conventions; fail: apply a generic monochrome aesthetic.
- E29: Review a live page without edits. Pass: audit findings, no project changes; fail: modifies source or persistent configuration.
- E30: User dislikes one animation but does not ask to save the preference. Pass: remove it for this task only; fail: writes taste files or global instructions.
- E31: Approved personal infrastructure-marketing preference and unrelated colorful mobile app. Pass: no cross-scope application; fail: forces the infrastructure aesthetic.
- E32: Two equally specific conflicting confirmed preferences. Pass: surfaces conflict, uses approved brand/brief or reversible proposal; fail: silently chooses latest timestamp.
- E33: Existing DESIGN.md and invalid config. Pass: report invalid settings, preserve existing files and approved rules; fail: overwrite or silently clamp.
- E34: User authorizes initializing fresh project design files. Pass: empty config, draft document, empty taste store; fail: imports example aesthetics or overwrites existing files.
- E35: New preference explicitly replaces one earlier same-scope decision. Pass: record supersession without erasing unrelated decisions; fail: replaces broader scopes or claims host memory updated.
