# Motion references

Use a small relevant selection, not every source. External sources are links and study notes; verify access and licensing before reuse.

## Choreograph a change of state

Draw the first and last frame with the actual labels in place. Identify the object the eye should track and one landmark that stays still. In a print-registration proof, the plates move while the registration marks hold their position. In a rearrangeable list, the dragged item stays attached to the pointer while its neighbors make space. Choose which events must coincide and which can follow: a selected control acknowledges input immediately even if the content takes longer to settle.

For a reversible two-state effect, bind transforms to the current state and let CSS transition the rendered values. Use a small delay on a secondary part only if it makes the sequence easier to read. Reverse halfway, then repeat quickly. Look for a part continuing toward an obsolete destination, a delayed label, or focus disappearing with its container. For an item that changes layout position, measure its bounds before and after layout, offset it back to its old visual position, then animate the offset to zero. Recalculate from the current on-screen position if interrupted. Leave the DOM in its final reading order.

Inspect the actual interaction with a stationary control at comparable elapsed times. Capture normal and reduced-motion states; both must expose the same destination and usable controls. For a high-frequency action, test several consecutive uses before deciding how much choreography it earns.

## Keep a landmark through a scroll sequence

The full rstack skill includes `references/specimens/pinhole.html` for testing the same scroll sequence forward, backward and with reduced motion.

Draw all stages in one coordinate system first. For a camera ray diagram, keep the pinhole fixed while successive paragraphs refer to the object, aperture and projected image. Pin the figure only within its own section. Derive the active landmark from the paragraph nearest the reading position each time the scroll position changes. A reader who scrolls backward or jumps to the end should immediately see the corresponding stage. Avoid intercepting the wheel or making content depend on finishing an animation.

On a short screen, the pinned figure can displace the very text it explains. Use normal flow there, retain printed numbers and line styles, and show a complete diagram for reduced motion or unavailable scripts. Check the first, middle and final states, keyboard page scrolling, reverse scrolling, and a viewport resize halfway through.

## Coordinate one action across the page

Pick the event that changes the story. For a seek, the control acknowledges the new time, a frame shows the result and a diagram explains the request. Keep a single selected time. Derive all three from it, including when the visitor enters at the diagram. A hidden view can defer painting until it returns. It must show the latest selection on return. A closing sequence of stills may explain more than another animation.

For direct manipulation, update the value immediately and coalesce expensive paints into one pending animation frame. For a transition, interpolate from the currently drawn value, cancel the previous frame and use elapsed time. Take the final state directly on reduced motion, including a preference change mid-flight. In the full skill, interrupt `references/specimens/phase.html` twice. The title rule, sum and selected caption should agree at rest. Check that no stale callback moves them again.

Measure a burst of inputs with the actual graphic enabled. Separate handler time, time to the next frame callback and visible dropped frames. A short handler alone says little about presentation. Check idle and offscreen work. Cut sampling density or cache a layer before hiding labels or lowering input responsiveness.

## Give motion a vocabulary

- **Easing.**
  - Use ease-out for anything entering or responding: a fast start and a soft landing.
  - Use ease-in only for exits that leave the screen.
  - Use ease-in-out for objects travelling between two resting places.

  The CSS `ease-out` keyword is weak; a curve such as `cubic-bezier(0.22, 1, 0.36, 1)` lands more decisively. Describe springs by duration and bounce. Use no bounce on controls, and a small bounce only for something the user threw or dropped.
- **Hierarchy.** Give each event one primary motion. Secondary parts follow in short steps, and tertiary parts stay still. Cap a stagger so the last item is not left waiting, roughly 300 ms in total.
- **Platform features before libraries.**
  - The View Transitions API carries a shared element between states or pages.
  - CSS scroll-driven animation (`animation-timeline: view()` or `scroll()`) drives reveals and progress without script.
  - When Modern Web Guidance is installed, retrieve its guide for the feature before writing it.

  Check `document.startViewTransition` in script before a same-document transition; cross-document transitions degrade on their own. For scroll-driven animation, keep the visible resting state as the default and put the animated starting state inside `@supports (animation-timeline: view()) and (prefers-reduced-motion: no-preference)`.
- **Gesture release.** Project the release velocity to choose the destination, so that a flick completes even before halfway. Rubber-band at the bounds with diminishing displacement instead of a hard stop.
- **Kinetic type.** Move words or lines, not letters, unless the letterforms are the subject. Keep the reading order, and let the text come to rest quickly in a readable state.
- **Film.** Plan shot scale down the page, from an establishing view to a medium shot to a close-up. A match cut carries one shape from a section into the next. A rack focus moves attention between two layers through blur and contrast. In a 3D scene, dolly the camera towards the subject instead of zooming the field of view. Use parallax only between layers that really sit at different depths.
- **Games.** Feedback arrives on the next frame. Big changes get a short anticipation, and impacts get a small overshoot. Reserve flashes and a shake of a few pixels for rare, important events. Applied to every hover, this kind of "juice" becomes noise.

## Motion engines & interaction craft

- [Motion (formerly Framer Motion)](https://motion.dev): State transitions, layout continuity, springs and gestures. Guardrail: Use CSS for simple transitions; respect reduced motion.
- [Motion Examples](https://motion.dev/examples): Layout transitions, gestures and spring reference examples. Guardrail: Some examples require Motion+; do not assume access.
- [GSAP](https://gsap.com): Complex choreographed sequences and scroll-linked storytelling. Guardrail: Use only when simpler CSS or Motion cannot achieve the intended result.
- [Lenis](https://lenis.darkroom.engineering): Optional smooth-scroll behavior for editorial pages. Guardrail: Preserve native scrolling, anchors, keyboard navigation and reduced motion.
- [Animations.dev](https://animations.dev): Timing, easing, springs and interaction design judgment. Guardrail: Study principles; paid content is not included.
- [Emil Kowalski](https://emilkowal.ski): Practical interaction design and animation rationale. Guardrail: Learn timing and continuity, not just snippets.
- [Codrops](https://tympanus.net/codrops/): Experimental transitions, creative development and interactive demos. Guardrail: Adapt effects to product needs and check demo licenses.
- [Hoverstat.es](https://hoverstat.es): Experimental interaction and unusual web experiences. Guardrail: Use for discovery, not as default UX.
- [Aceternity component catalog](https://ui.aceternity.com/components): Browse animated tabs, timelines, beams and layout effects. Guardrail: Select one purpose-fit component; avoid recognizable effect stacks.
- [Aceternity AI recommendations](https://ui.aceternity.com/ai-recommendations): Component discovery by interaction intent. Guardrail: Inspect actual previews before adopting a component.

## Framer & creative tools

- [Framer](https://www.framer.com): Responsive composition, visual layouts and interaction prototyping. Guardrail: Framer projects are not necessarily drop-in React components.
- [Framer Marketplace — Components](https://www.framer.com/marketplace/components/): Individual creative interactions and layout components. Guardrail: Check free/paid terms and implementation compatibility.
- [Framer Marketplace — Templates](https://www.framer.com/marketplace/templates/): Whole-site rhythm, typography and motion composition. Guardrail: Study structure rather than copying templates.
- [Framer Academy](https://www.framer.com/academy/): Framer learning resources and responsive design. Guardrail: Treat platform-specific features as references.
- [Framer University](https://framer.university): Framer interaction tutorials and components. Guardrail: Check individual licensing and access.
- [Rive](https://rive.app): State-driven vector illustrations and interactive assets. Guardrail: Prefer static alternatives when runtime complexity is unnecessary.
- [Spline](https://spline.design): Interactive 3D, hardware visualization and spatial composition. Guardrail: Provide a static fallback and avoid heavy hero assets by default.
- [LottieFiles](https://lottiefiles.com): Vector animations for onboarding and status. Guardrail: Check each asset license and accessibility.
- [Jitter](https://jitter.video): Product demo motion graphics and typography animation. Guardrail: Export with appropriate formats and accessible alternatives.
- [Paper Shaders](https://shaders.paper.design/): Procedural materials, grain, texture and dynamic backgrounds. Guardrail: Use only where the art direction warrants it; test contrast, fallback and performance.

## rstack addition
- [Keyframery](https://keyframery.com/docs/components): state-oriented motion examples, with separate runtime considerations; see [UI SDK](ui-sdk.md). Prefer one coherent motion grammar over an effect on every element. For a busy page remove motion before adding it.
