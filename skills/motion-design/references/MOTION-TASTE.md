# Motion taste — interaction and choreography

Motion is part of art direction, not a layer of decoration. Choose the intended feeling and interaction first; select the implementation only afterward. Use one coherent motion language per product.

## Selection guide
- **Everyday controls:** CSS, Motion Primitives, Animate UI, beUI, Rare UI, Number Flow. Use for feedback, menus, tabs and state changes.
- **State-driven interfaces:** [Motion (formerly Framer Motion)](https://motion.dev/docs/react), especially [layout animation](https://motion.dev/examples/react-layout-animation) and [shared layout](https://motion.dev/examples/react-shared-layout-animation). Preserve continuity between states.
- **Signature marketing components:** [Aceternity UI](https://ui.aceternity.com/components), Magic UI, React Bits, 21st.dev and Cult UI. Use when a specific component expresses the product idea, not because it looks impressive in isolation.
- **Choreography and editorial:** Framer Marketplace, Framer University, Codrops and GSAP. Use scroll-linked effects only when they communicate something.
- **Interactive graphics:** Rive, Spline, LottieFiles and Jitter. Consider static illustrations first. Separate reference assets from production assets and verify rights.
- **Study judgment:** Animations.dev, Emil Kowalski and Mobbin (authorized integration only). Observe cause and effect, timing, responsiveness and visual continuity.

## Catalogue components
A catalogue effect, such as Aceternity's beams, grids or highlights, is an implementation starting point, not a design idea. Use one only when it expresses this product's own relationship, for example a beam along a real integration path. Then redesign its colour, typography, density and timing. Two catalogue effects on one page start to read as a kit. Browse the [component catalogue](https://ui.aceternity.com/components) only after the motion's purpose is decided.

## Motion profiles
| | Fluid (often SaaS) | Immediate (often open source) | Precise (often infrastructure) |
|---|---|---|---|
| Character | Fluid and confident | Immediate and utilitarian | Precise and measured |
| Control transitions | 150–250 ms | 100–180 ms | 120–220 ms |
| Larger transitions | 220–350 ms | 150–250 ms | 200–320 ms |
| Signature | Shared layout or product demo | Fast task and state feedback | Topology or deployment explanation |

Choose the column by the character the brief asks for, not by industry. These are starting values, not laws. Prefer short exits, interruptible transitions and consistent easing. Springs should settle naturally; avoid exaggerated bounce on routine controls. Never delay critical feedback. Avoid entrance animation on every section, scroll hijacking, decorative cursor replacement, infinite floating cards, unearned status pulses and unrelated effect stacks. Offer reduced-motion behavior; maintain contrast, keyboard focus and a usable static state. Test on mobile and lower-powered devices if possible.

## Review receipt
For each significant effect record: reference inspected / purpose / trigger / initial and final states / timing / reduced-motion alternative. If a source cannot be inspected, say so. Do not claim a prototype uses an installed library unless its runtime actually supports it. Do not embed unlicensed code or assets.

Open `motion-lab.html` for original browser-based examples that demonstrate these principles using native CSS and JavaScript, not third-party code. These specimens are intentionally small, not complete page templates.
