# Companion skills — selection and installation

Verified public collection index: https://github.com/emilkowalski/skills (consulted December 8, 2026). The entries below are original routing summaries, not copies of the upstream instructions. Install the original skills separately. Their names may differ when installed as namespaced plugins.

## Route by responsibility

rstack owns how the work looks, reads and moves, and whether the render meets the brief. Check which companions the host actually exposes. Installed names vary with plugin namespaces, for example `design:design-critique` or `ecc:motion-patterns`. Then hand work off by responsibility. When a skill requires explicit invocation, suggest the command instead of claiming to call it.

| Responsibility | rstack keeps | Hand to, if installed | Pass or take back |
|---|---|---|---|
| Product strategy, positioning, scope, requirements | Only naming a visual blocker | gstack office hours and plan reviews; Matt Pocock's grilling and to-spec; pstack | Use their spec or PRD as discovery input |
| Implementation planning, architecture, tests, release | Visual acceptance criteria | pstack; gstack engineering review and ship; superpowers planning and TDD | Return criteria and renders to check against |
| Implementation simplicity | The effect and its minimum fidelity | Ponytail or a similar simplicity reviewer | It may challenge the code path, not remove the signature. See the cheapest-technique table in [visual assets](visual-assets.md). |
| Independent critique | The brief and the final judgement | Impeccable; a design-critique skill; frontend-design for an alternative concept | Send the brief and screenshots, not the rationale. Weigh each suggestion against the task before applying it. |
| Interface rules and accessibility | How contrast and focus look | Vercel Web Interface Guidelines; accessibility-review or a11y skills; axe | Apply findings that keep the approved identity |
| Modern platform implementation: CSS, HTML and browser APIs, support and fallbacks | The effect, its fallback appearance and any intentional exception | Modern Web Guidance (`npx modern-web-guidance search "<task>"`, then `retrieve <id>`) | Treat its MUST rules as findings to weigh: an approved direction keeps an intentional exception, such as display type beyond its clamp ratio, with the reason recorded |
| Motion implementation detail | The choreography's role, budget and reduced-motion state | Emil Kowalski's skills; React motion skills; Motion docs | Trigger, states, interruption and timing |
| Charts and data marks | Whether data is the image carrier, and where it sits | A data-visualization skill | Chart form, marks and palette validation |
| 3D models and renders | Staging, lighting, material truth, the poster frame | 3D generation such as Meshy, or a Blender pipeline | Models or stills, judged with the lighting steps in [WebGL and 3D motion](webgl-motion.md) |
| Video and motion graphics | Storyboard, key frames and type | Remotion; Manim | Rendered clips, reviewed frame by frame |
| Design files | The visual interpretation | Figma MCP | Output treated as a reference to adapt |
| Shipped-pattern research | Which decision a reference resolves | Mobbin, under the [provider policy](research-providers.md) | Labelled evidence |
| Copy | Line length, hierarchy and fit | A UX-copy skill, or the user | Final strings to set |
| Browser QA | Visual inspection | Playwright; a QA skill | Screenshots at the agreed viewports |

When a companion is missing, continue with rstack's own method and say which evidence you used. If two companions offer the same write, such as two learn-taste workflows, give that write one owner.

## All 21 listed Emil skills

| Skill | Appropriate task | Source |
|---|---|---|
| `emil-design-eng` | General interaction and interface craft | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/emil-design-eng) |
| `animate` | Design an individual transition | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/animate) |
| `animate-expo` | React Native/Expo motion | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/animate-expo) |
| `review-animations` | Inspect existing motion | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/review-animations) |
| `improve-animations` | Prioritize animation repairs | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/improve-animations) |
| `find-animation-opportunities` | Find meaningful opportunities, not ornamental movement | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/find-animation-opportunities) |
| `remove-animations` | Eliminate distracting or delaying movement | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/remove-animations) |
| `choreograph` | Coordinate related transitions | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/choreograph) |
| `animation-performance` | Investigate dropped frames | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/animation-performance) |
| `animation-vocabulary` | Describe motion precisely | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/animation-vocabulary) |
| `apple-design` | Native-feeling design principles | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/apple-design) |
| `gestures` | Drag, swipe and direct manipulation | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/gestures) |
| `pick-ui-library` | Choose a focused component dependency | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/pick-ui-library) |
| `prototype` | Compare interaction variants | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/prototype) |
| `mobile-native` | Mobile browser interaction quality | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/mobile-native) |
| `break-ui` | Stress-test edge-case content | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/break-ui) |
| `fix-layout-shift` | Diagnose unstable layout | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/fix-layout-shift) |
| `interrupt-ui` | Test rapid or interrupted interactions | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/interrupt-ui) |
| `learn-taste` | Capture confirmed corrections in project design notes | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/learn-taste) |
| `ask-emil` | Select the appropriate Emil workflow | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/ask-emil) |
| `ask-sonner` | Toast-specific guidance | [Upstream](https://github.com/emilkowalski/skills/tree/main/skills/ask-sonner) |

## Precedence and coordination
Keep the requested task, approved identity and accessibility constraints in force across handoffs. Apply confirmed preferences only in their recorded context. Use an installed companion when its particular method would resolve an open question.

For Mobbin, the parent owns the research budget. Reuse an authorized result within the task and follow [provider policy](research-providers.md) when access is missing.

## Optional external additions
- Impeccable: https://impeccable.style/ and https://github.com/pbakaus/impeccable — independent critique, layout, accessibility, and anti-pattern detection. Coding-agent installation: `npx impeccable install`. Do not let its aesthetic defaults override the brief.
- Anthropic frontend-design: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design — alternative art direction when the first concept is generic.
- Taste Skill: https://github.com/Leonxlnx/taste-skill — optional exploration; do not apply preset palettes or layouts against an approved brand. Follow upstream setup for its scripts.
- Vercel Web Interface Guidelines: https://github.com/vercel-labs/web-interface-guidelines — rule-by-rule review of UI code for accessibility, focus, forms, motion, type, performance and copy. Coding-agent installation: `npx skills@latest add vercel-labs/web-interface-guidelines`. The local [interface guidelines pass](interface-guidelines.md) summarizes it for rendered pages.
- Playwright: https://playwright.dev/ — browser QA for implementations.
- axe-core: https://github.com/dequelabs/axe-core — automated accessibility checks; not a replacement for manual review.
- Mobbin: https://mobbin.com/mcp — specific screen/flow research if connected and permitted.
- Motion: https://motion.dev — interaction implementation when needed, not mandatory.

Reference links do not grant tools, install packages or fetch screenshots. Keep external skills separate to retain versioning and avoid duplicating their instructions.

## rstack additions and invocation boundaries
- Pstack (Lauren Tan / poteto): official upstream https://github.com/cursor/plugins/tree/main/pstack. Read [handoff](handoff.md) for implementation and evidence-driven QA. Official Claude Code adapter, no third-party port needed. Keep it out of design-only tasks. No automatic PRs, deployment, or unattended work.
- UI SDK: https://github.com/vercel-labs/ui — optional `ui-sdk` upstream skill; use [runtime guide](ui-sdk.md) for Artifacts. Keyframery: https://keyframery.com/ for focused motion examples.
- Emil official public index https://aiforui.dev/skills confirms 21 public skills. The optional paid course mentions additional material; do not represent that as bundled or attempt to obtain it. Some skills may require explicit user invocation; suggest commands rather than pretending to call them. Do not copy upstream prompts into this master skill. 
- Claude custom skills can cooperate but should not assume one can directly call another. The locally written workflows remain usable without external skills. Reference receipts should state what was actually loaded.
