# Interface guidelines pass

Source: Vercel Web Interface Guidelines, https://github.com/vercel-labs/web-interface-guidelines (MIT, reviewed December 12, 2026; upstream last changed October 5, 2026). This is an rstack summary for checking a rendered page, not the upstream text. For a full rule-by-rule code review, the user can install the upstream command: `npx skills@latest add vercel-labs/web-interface-guidelines`. Review it before running; do not install it from this file.

Run this pass after the visual direction is settled and before reporting. Check the render and the markup together. Report a failure with the element, the state and the fix.

## Structure and semantics
- Actions are buttons, navigation is links. A clickable `div` or `span` fails.
- Icon-only controls have an accessible name; decorative icons are hidden from assistive technology.
- Headings descend in order, the page has a skip link, and anchored headings set `scroll-margin-top` so a sticky header does not cover them.
- Status changes such as a sent form or a validation message are announced through a polite live region.

## Focus and input
- Every interactive element shows a visible `:focus-visible` style. Removing the outline without a replacement fails.
- Sticky headers, footers and overlays never cover the focused element.
- Inputs have a label, a `name`, the right `type`, `inputmode` and `autocomplete`. Paste is never blocked. Email and code fields turn spellcheck off, and non-sign-in fields set `autocomplete="off"` so password managers stay out. A checkbox or radio and its label share one hit target.
- Errors appear next to their field, and submit moves focus to the first error. The submit button stays enabled until the request starts.
- Gestures such as drag, swipe and pinch have a tap and keyboard alternative unless the gesture is the point.

## Motion
- Honor `prefers-reduced-motion`. Muted decorative loops stop under it, and motion that autoplays longer than five seconds beside other content has a pause control.
- Animate `transform` and `opacity`. List transitioned properties; `transition: all` fails.
- Animations can be interrupted by new input. Set `transform-origin` deliberately; for SVG, transform a wrapping group with `transform-box: fill-box`.

## Type and copy
- Use real punctuation: an ellipsis character, curly quotes, and non-breaking spaces between a number and its unit or inside a key combination.
- Number columns and changing counters use `font-variant-numeric: tabular-nums`. Headings use `text-wrap: balance` or `pretty` to avoid a stranded last word.
- Button labels name the action. An error message says how to fix the problem.

## Content resilience
- Containers survive long, short and empty content: truncation or wrapping is deliberate, flex children that truncate set `min-width: 0`, and an empty list shows an empty state.
- Images declare `width` and `height`. Below-the-fold images load lazily; the main above-the-fold image gets `fetchpriority="high"`.
- Prefer muted, inline, looping video to an animated GIF, and give it a still fallback.

## Mobile, theme and locale
- Zoom stays enabled: `user-scalable=no` and `maximum-scale=1` fail.
- Full-bleed layouts respect `env(safe-area-inset-*)`. Sheets and drawers set `overscroll-behavior: contain`. Controls set `touch-action: manipulation`, and the tap highlight colour is set on purpose. To stop the page rubber-banding, set `overscroll-behavior: none` on `html` only inside `@media (pointer: fine)`, so touch devices keep pull-to-refresh.
- Every page sets a `theme-color` that matches its background. Dark themes also set `color-scheme: dark` and style native selects explicitly.
- Dates, times and numbers formatted by code use `Intl`, not hand-built formats. Detect language from `navigator.languages` or `Accept-Language`, not location. Brand names and code tokens carry `translate="no"`.

## Performance and state
- Preload critical fonts with `font-display: swap`, and preconnect to asset origins.
- Avoid layout reads during render and batch DOM reads before writes. Virtualize or use `content-visibility` for very long lists.
- Filters, tabs and expanded panels that a reader may share are reflected in the URL. Destructive actions offer a confirmation or an undo.
