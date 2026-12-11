# UI SDK and Keyframery — runtime-aware components

Official docs: https://ui-sdk.dev/docs ; Claude Artifacts: https://ui-sdk.dev/docs/guides/claude-artifacts ; upstream skill: https://github.com/vercel-labs/ui/tree/main/packages/core/skills/ui-sdk ; Keyframery: https://keyframery.com/ and https://keyframery.com/docs/components. Reviewed December 8, 2026. UI SDK is beta: recheck API/runtime support before using. These notes are a conditional adaptation of the official integration, not the official skill.

## Choose based on deliverable
- Static landing page: native HTML/CSS, minimal JS. No extra library solely for appearance.
- Existing React app: retain tested shadcn/Base UI/Radix or other current primitives. Add UI SDK only if a specific benefit outweighs migration cost and compatibility is verified. For a new custom app, compare it against these established options; use one primary foundation.
- Standalone interactive HTML artifact: UI SDK web is a useful candidate for complex controls (dialog, select, date picker, keyboard focus) when network and runtime allow. Do not use React package imports in a plain HTML artifact. Follow official integration below rather than guessing tags or event names.
- Keyframery: reference specific motion recipes for stateful UI only. Use a matching documented implementation for your actual foundation/version. It is not required merely because UI SDK is chosen. Do not layer multiple animation systems over the same control.

## Artifact workflow if UI SDK chosen
1. Check host support for external modules and file publishing. Consult the official guide. Resolve exact version with https://data.jsdelivr.com/v1/packages/npm/@ui-sdk/web/resolved?specifier=latest ; use that version for all subsequent resource URLs. Do not hardcode a stale example version.
2. Read component documentation at `https://cdn.jsdelivr.net/npm/@ui-sdk/web@VERSION/docs/components.md`; if absent consult `docs/llms.txt` in the same version. Read detailed docs for just the components you need.
3. If permitted, load pinned `browser/web.js` as a module and publish the matching `browser/web.css` locally with the artifact (or embed its contents for a single HTML file if permitted). The official guide notes outside stylesheets are blocked in Artifacts; do not assume a CDN CSS link works. Style using documented UI tokens and slots adapted to the approved brand. Verify actual load, focus, Escape, keyboard, state transitions and console errors.
4. If browsing, network or component execution is unavailable, use native HTML controls or supported existing primitives. Do not invent APIs or claim SDK behavior without testing. Keep prototypes functional.

For coding agents only, optional upstream skill install: `npx skills@latest add vercel-labs/ui --skill ui-sdk`. Review it before executing. For a build-based implementation follow current framework docs and lock compatible versions. Do not auto-install from this reference file.
