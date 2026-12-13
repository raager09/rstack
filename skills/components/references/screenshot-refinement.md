# Screenshot-driven refinement

## Evidence contract
Use browser tools already available; do not install software or start a server without authorization. For a supplied screenshot, assess only visible properties. For a live app, inspect actual states and target widths. For static prototypes, use local render tools if available. An optional Python Playwright inspector is provided in the full repository (`./rstack inspect`); it is not required for using the skill. See [design review](design-review.md).

## Finish a graphic interaction

Compare the same state with detail enabled, the expensive layer suppressed and the enhancement unavailable. Keep detail that makes a relationship easier to trace or the subject easier to recognize. If the result is legible only in a still, test a reversal and a jump to the end. Check one intermediate width, keyboard focus after the change and a return from another section. Stop when the selection, illustration and explanation agree, the fallback preserves the task and another effect would repeat an existing cue. Report any untested device or transition.

## Repeatable visual pass
1. Baseline: record URL/route or file, viewport CSS width/height, device scale, content/state, theme, browser, font readiness, screenshot time. For animations choose a stable state or deliberately record the interaction separately. Keep test data consistent; do not store private screenshots in the public repository.
2. Capture the first viewport and full page when meaningful. Inspect the image itself, at actual size and thumbnail. Use the thumbnail for hierarchy only; inspect type and controls at 100%. On the full-page thumbnail, compare section outlines below the first viewport and note where the visual signature stops.
3. Check 1440, 1024, 768 and 390 CSS px when relevant; use actual target devices instead when specified. On a responsive component check its container widths. Check long copy, missing images, scroll behavior, focus and meaningful states. Never assert tests you did not run.
4. Identify 1–3 issues. For each: evidence (region and state), symptom, probable cause, proposed correction, what must remain unchanged, acceptance criterion. Use [visual reasoning](visual-reasoning.md) and [diagnostics](visual-diagnostics.md).
5. Apply requested corrections only. Capture the same state again; compare hierarchy, line wraps, spacing, alignment and visual continuity. Inspect other affected breakpoints. Pixel equality is appropriate only for explicitly matched reference designs under controlled conditions; pixel difference alone does not measure quality.
6. Stop when acceptance criteria are met or report the remaining tradeoff. Audit-only requests do not edit code. Avoid unbounded iteration; a refinement usually needs one or two focused passes, unless user explicitly wants more. A new design usually needs more: continue while a pass still finds a consequential issue.

## What automated inspection can and cannot establish
Document scroll width can identify horizontal overflow. Element bounds can flag candidates; transforms, intentional clipping and offscreen controls create false positives. Scroll/client dimensions on text containers can flag clipped content, not establish that glyphs are clipped. Broken image state is observable but may be due to blocked resources. Hosted web fonts are blocked too: check `renderedFonts` and `blocked_requests` in `inspection.json` before judging type. Contrast must be checked in actual context; gradients, transparency and images defeat naive calculations. An automated scan cannot establish accessibility conformance, visual taste, or functional correctness. Capture output locally and review before sharing.

## Report
State what was inspected and what could not be tested. Separate objective checks from subjective critique. Include before/after screenshot paths only if they exist; avoid scores or claims about results without evidence.

When the rstack repository CLI is available, use its inspect command to collect a fresh private baseline and compare matching viewport/state records after refinement. Read rendered font evidence separately from CSS family declarations. Keep measured observations and inferred design consequences distinct.
