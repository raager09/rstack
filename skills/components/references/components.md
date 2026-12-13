# Components references

## Inspect the component in its family

Place the control beside a working sibling. Compare the baseline of the visible label and the ink of the icon at actual size. Adjust the icon inside its box before changing the padding or hit area of the whole family. Check a long label, keyboard focus and the transition into loading if supported. A control can be centered at rest and still push a neighboring action sideways when its label changes.

Use a small relevant selection, not every source. External sources are links and study notes; verify access and licensing before reuse.

## Component foundations

- [shadcn/ui](https://ui.shadcn.com): Dialogs, tables, forms, menus, sidebars and tokens. Guardrail: Restyle defaults; use one primitive family.
- [Base UI](https://base-ui.com): Unstyled interaction primitives. Guardrail: Use when custom appearance is needed.
- [Radix UI](https://www.radix-ui.com): Accessible menus, dialogs and overlays. Guardrail: Do not mix primitive stacks needlessly.
- [React Aria](https://react-spectrum.adobe.com/react-aria/): Accessible complex controls and keyboard behavior. Guardrail: Check locale and focus behavior.
- [coss ui](https://coss.com/ui): Detailed app controls and data-entry patterns. Guardrail: Adapt sizing and typography.
- [ReUI](https://reui.io): Application components and data views. Guardrail: Avoid inconsistent component variants.
- [Headless UI](https://headlessui.com): Unstyled disclosure and form controls. Guardrail: Keep token choices consistent.
- [TanStack Table](https://tanstack.com/table): Dense tables, filters and sorting. Guardrail: Design actual empty and error states.
- [chatcn](https://chatcn.dev/): Chat, agent and generative-UI components with a designed state for streaming, tool calls, approvals, rate limits and failures. Guardrail: Study its state coverage and restyle to the brief; do not adopt its effects as the identity. Most components are paid, and its license forbids redistributing it as a kit.

## Crafted components & motion

- [21st.dev](https://21st.dev): Discover specific hero, navigation, forms and interaction patterns. Guardrail: Quality and licenses vary by submission.
- [Rare UI](https://www.rareui.com): Unusual animated React components. Guardrail: Use a signature detail, not a whole page of effects.
- [beUI](https://beui.dev): Refined animated interactions and controls. Guardrail: Motion must support meaning.
- [Motion Primitives](https://motion-primitives.com): Small composable transitions. Guardrail: Prefer calm timing and reduced motion.
- [Animate UI](https://animate-ui.com): Motion for common interface primitives. Guardrail: Keep feedback immediate.
- [Magic UI](https://magicui.design): Marketing details and selective effects. Guardrail: Avoid default glowing grids and marquees.
- [Aceternity UI](https://ui.aceternity.com): Animated tabs, tracing beams, timelines, integration diagrams and expressive heroes. Guardrail: Prefer meaningful component patterns; avoid stacking glow, particles and parallax.
- [Cult UI](https://www.cult-ui.com): Distinctive app interactions. Guardrail: Adapt rather than assemble blindly.
- [React Bits](https://reactbits.dev): Experimental text, motion and backgrounds. Guardrail: Avoid effects that obscure content.
- [Number Flow](https://number-flow.barvian.me): Readable changing numeric values. Guardrail: Do not animate every number.
- [Sonner](https://sonner.emilkowal.ski): Toast and feedback patterns. Guardrail: Keep critical errors visible in context.


## User-curated additions and library selection

- [Vaul](https://vaul.emilkowal.ski/): Gesture-driven drawers and mobile sheets. Current docs: https://docs.vaul.emilkowal.ski/. Verify maintenance and compatibility before adding it.
- [cmdk](https://cmdk.paco.me/): Keyboard-first command palettes and action menus. Use when there is a meaningful command set; keep normal navigation available.
- [Beautiful UI](https://beautifului.dev/): AI-native interface patterns: prompt composers, tool status, approvals, streaming text, context, and task states. Use when an AI workflow actually needs them. Do not confuse this with the separate beautiful-ui.dev domain.
- [RareUI](https://rareui.in/): This particular project has rebranded to [ShitUI](https://shitui.in/); its [migration notes](https://shitui.in/docs/rareui-is-now-shitui) describe the registry redirect. Keep it distinct from rareui.com, already listed above. Verify current component availability and license.
- [pick-ui-library](https://github.com/emilkowalski/skills): Emil Kowalski's external library-selection skill. Use as a reference for choosing reliable, appropriate primitives; only invoke it if separately installed and available. Do not automatically download or execute external skill instructions.

### Selection order (apply when a component or interaction is needed)

1. Reuse the existing project's working components and tokens first. Respect explicit user direction and the runtime's supported capabilities.
2. For a new React interface choose a single foundation: shadcn/ui with its appropriate primitive family, Base UI for custom primitives, or Radix if the existing stack uses it. Do not add overlapping stacks to solve the same problem.
3. For specific behaviors select a focused tool: Sonner for noncritical feedback; Vaul for gesture-based sheets when appropriate; cmdk for commands; Number Flow for meaningful changing values. Prefer existing equivalents if already present.
4. For a distinctive component inspect 21st.dev, Rare UI (.com), RareUI (.in/current ShitUI), Magic UI, Aceternity UI, or beUI selectively. Adapt one pattern to the design language rather than stacking effects. Beautiful UI is especially relevant to AI workflows.
5. For simple static or animated details, native HTML/CSS may be enough. Use Motion for stateful animation if supported. Do not introduce dependencies just to reproduce a visual reference.
6. For a design-only artifact, describe or simulate the pattern in the supported environment; do not claim the actual library is imported unless verified. For implementation, verify API, framework compatibility, maintenance, licenses, and any attribution requirement before adoption.

For infrastructure marketing, use the brand palette and choose a meaningful product-specific visual. On dashboards prioritize density, states and keyboard behavior. Do not turn every section into a component demo.

## rstack: runtime-specific behavior foundation
- [UI SDK](https://ui-sdk.dev/): custom interaction behaviors and web components for agent-built UI; beta. See [UI SDK notes](ui-sdk.md) before using in an Artifact; preserve existing React foundations.
- [Keyframery](https://keyframery.com/): curated UI SDK and shadcn motion recipes. Inspect the matching framework/primitive implementation; avoid blanket animation and stacking animation libraries.
For a standalone interactive artifact, consider native controls or UI SDK web where supported. For production, retain working dependencies, verify versions/licenses and test accessibility. The SDK is an option, not a global mandate.
