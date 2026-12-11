# Motion taste — interaction and choreography

Motion is part of art direction, not a layer of decoration. Choose the intended feeling and interaction first; select the implementation only afterward. Use one coherent motion language per product.

## Selection guide
- **Everyday controls:** CSS, Motion Primitives, Animate UI, beUI, Rare UI, Number Flow. Use for feedback, menus, tabs and state changes.
- **State-driven interfaces:** [Motion (formerly Framer Motion)](https://motion.dev/docs/react), especially [layout animation](https://motion.dev/examples/react-layout-animation) and [shared layout](https://motion.dev/examples/react-shared-layout-animation). Preserve continuity between states.
- **Signature marketing components:** [Aceternity UI](https://ui.aceternity.com/components), Magic UI, React Bits, 21st.dev and Cult UI. Use when a specific component expresses the product idea, not because it looks impressive in isolation.
- **Choreography and editorial:** Framer Marketplace, Framer University, Codrops and GSAP. Use scroll-linked effects only when they communicate something.
- **Interactive graphics:** Rive, Spline, LottieFiles and Jitter. Consider static illustrations first. Separate reference assets from production assets and verify rights.
- **Study judgment:** Animations.dev, Emil Kowalski and Mobbin (authorized integration only). Observe cause and effect, timing, responsiveness and visual continuity.

## Aceternity UI — recommended starting points
| Pattern | Appropriate use | Avoid |
|---|---|---|
| Animated Tabs | SaaS product demonstrations or functional view switching | Animation that delays switching |
| Animated Beam / tracing paths | Infrastructure integration or topology diagrams with real relationships | Meaningless decorative connections or fake live activity |
| Timeline / Tracing Beam | Roadmap, deployment or product evolution with accurate content | Scroll choreography that blocks reading |
| Background Boxes / grids | A single brand-specific technical accent | Generic glowing grid behind every hero |
| Hero Highlight | Emphasize one genuinely important phrase | Highlighting entire headlines by default |

Browse the [component catalogue](https://ui.aceternity.com/components), [AI component recommendations](https://ui.aceternity.com/ai-recommendations) and [background examples](https://ui.aceternity.com/background). Treat these as starting points, not a prescription. Redesign color, typography, density and timing to fit the selected direction.

## Motion profiles
| | SaaS | Open source | Infrastructure |
|---|---|---|---|
| Character | Fluid and confident | Immediate and utilitarian | Precise and measured |
| Control transitions | 150–250 ms | 100–180 ms | 120–220 ms |
| Larger transitions | 220–350 ms | 150–250 ms | 200–320 ms |
| Signature | Shared layout or product demo | Fast task and state feedback | Topology or deployment explanation |

These are starting values, not laws. Prefer short exits, interruptible transitions and consistent easing. Springs should settle naturally; avoid exaggerated bounce on routine controls. Never delay critical feedback. Avoid entrance animation on every section, scroll hijacking, decorative cursor replacement, infinite floating cards, unearned status pulses and unrelated effect stacks. Offer reduced-motion behavior; maintain contrast, keyboard focus and a usable static state. Test on mobile and lower-powered devices if possible.

## Review receipt
For each significant effect record: reference inspected / purpose / trigger / initial and final states / timing / reduced-motion alternative. If a source cannot be inspected, say so. Do not claim a prototype uses an installed library unless its runtime actually supports it. Do not embed unlicensed code or assets.

Open `motion-lab.html` for original browser-based examples that demonstrate these principles using native CSS and JavaScript, not third-party code. These specimens are intentionally small, not complete page templates.
