# Visual grammar
- Hierarchy: make the primary task recognizable before decoration. Test the page at thumbnail size and full scale; use contrast, placement, type scale and whitespace intentionally.
- Typography: choose families for tone and readability, verify actual font loading (self-host font files for a local prototype: the local inspector blocks external assets), define roles and sensible line heights; inspect long labels, wrapping and numerals. Avoid universal font presets.
- Layout: align to meaningful content edges, not arbitrary grids. Vary section rhythm when the narrative demands it; keep related controls spatially consistent. Use optical rather than blindly mathematical alignment.
- Color: separate brand, surface, ink and semantic roles. Test text contrast against actual composited backgrounds. Monochrome is a choice, not an ideology.
- Materials: choose one coherent graphic language (photography, diagrams, type, illustration, real product UI or another appropriate device). Do not add all of them for novelty.
- Density: match the task. Marketing needs legible narrative; operations need efficient scanning. Avoid both wasted space and crowding.
- Motion: make movement purposeful, coherent and interruptible; static layouts must remain usable.
- Critique: identify the visible symptom, likely design cause, targeted change and evidence from the revised render. Do not confuse personal preference with accessibility defects.

## Compose with the difficult record

Work with the longest real name, the densest record and a missing value. On a wide timetable, departure and arrival times share columns so readers can compare services vertically. On a phone, put the service and duration on a short heading row and give its departure and arrival the entire next line. Keep both times, units and labels available in reading order. Choose the changeover width by shrinking the actual content until its relationships begin to fail. Check the intermediate width and enlarged text.

## Give type a stable place in a changing picture

Set the longest line against the lightest, darkest and most crowded frames. Mark the live text rectangle and the one feature that must survive a crop. If they overlap, move the focal point, quiet just that part of the image or put the text in normal flow below it. Check intermediate widths with the fallback face. A shadow around every letter rarely fixes a moving high-contrast edge.

In the full skill’s `references/specimens/phase.html`, two live words bracket a rule that contracts with the wave amplitude. The rule takes spare space in a grid. Only its ink scales, so the words hold their positions. At narrow widths the second word moves to the next line and the drawing drops secondary strokes. Try the same title without the rule. Keep it only if the change helps connect the title to the drawing.

### Compose the gap

For a scene behind a headline, draw both the occupied text area and the shape of the empty space. Try a valley for a centered line or an open side for a longer introduction. Keep the brightest edge, the main subject and the action apart at the extremes of movement. An extra line of text can matter more than a hundred pixels of image crop.

Proof the widest **short** screen too. With a centered hero, compare the bottom of the supporting text to the highest position of the moving subject after the image is cropped. If they cross, limit display size by height as well as width, reduce the upper margin or give the scene its own area. Set the phone line break deliberately. Try the same frame with the actual fallback font. Recheck the action after each change.

## Set a pair at reading size

Proof a display line beside its paragraph and smallest caption. Compare the apparent height of lowercase letters, stroke darkness and rhythm at their intended sizes. If the caption recedes, first adjust its size or weight independently. If two faces compete for the same role, try the body family in both roles once. Keep the pair when the distinction helps a reader identify the voice or level of information. Include an accented name, punctuation and numerals from the actual language and content.

For an aligned column, try `font-variant-numeric: tabular-nums` and compare a row of ones with a row of eights in the rendered face. For a title beginning with a large quotation mark, compare the edge of the first **letter** with the text edge below it. A small local margin adjustment to the mark can restore the alignment. Check the second line and translated title before turning that adjustment into a reusable rule.

For a variable face, inspect the axes and ranges supplied by the font. Declare the actual supported weight range in its `@font-face` rule and use `font-weight` for weight. Leave `font-optical-sizing: auto` when testing an `opsz` face at caption and display sizes. Compare with `none` at the same size, then check the rendered glyphs and line breaks. Use low-level axis settings for a deliberate adjustment such as a supported custom axis. Proof the fallback separately by disabling the web font in a local preview. [CSS Fonts Level 4](https://www.w3.org/TR/css-fonts-4/#font-rend-props)


For display lettering beside an image, proof the longest title at the intermediate width where it first crowds the subject. Compare a deliberate line break, a smaller display size, and a real width variation with the body size held constant. With a font that supplies a `wdth` axis, declare its supported range in the `@font-face` stretch descriptor and try `font-stretch` within that range. Inspect counters, punctuation, tone and the new line ending in the actual face. A useful width adjustment preserves the rhythm of the word; if the counters close up, recompose the line or move the image. Leave body text and control labels at their reading settings. Test fallback with the font disabled before making the composition depend on a particular width. [CSS Fonts Level 4](https://www.w3.org/TR/css-fonts-4/#font-stretch-prop)
