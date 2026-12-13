# Drawing diagrams, illustrations and icons

## Draw the relationship first

Write the sentence the diagram should let someone verify. For “this service skips two stops,” draw both routes against the same ordered stops. Give each junction one meaning. Equal spacing can show sequence, but travel time needs a time scale or printed durations. Trace the longest route through crossings without referring to color. On a phone, try putting stop names in a column beside a vertical route so the labels retain reading size.

## Build a family across sizes

Draw an illustration in silhouette. Check which opening, edge or overlap carries its identity when the image is small. For a print workshop, offset ink impressions can explain how plates align. A poster has room for the separated layers; a proofing control can carry the same idea with two simple contours and a text label. Keep the relationship recognizable as the amount of detail changes.

Test an icon beside its label at the intended size. Compare a circle, a square and a diagonal from the family. Look for an opening that fills in, a terminal that looks too heavy or a glyph whose visible center leans to one side. Adjust the path within the common box. Preserve the surrounding control's hit area. In SVG, leave space in the viewBox for strokes and verify the smallest rendered instance. [SVG viewBox](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/viewBox)

## Build a procedural drawing from a landmark

In the full rstack skill, open `references/specimens/fold-light.html` to compare the vector fold map and its directional-light proof.

Choose coordinates in the subject: a hinge and fold angle, a hub and tooth pitch, or a section line through a casing. Draw one part and repeat it around that landmark with SVG `use` and transforms. Name the silhouette once. A `clipPath` gives all overlapping parts the same hard boundary; a mask varies their coverage. For a paper fan, rotate a single wedge about its pin, clip the wedges to the paper, and mask a fine fiber pattern so it fades before the hinge. Keep labels outside the mask. Zoom the drawing, then reduce it to icon size: simplify the repeat when neighboring divisions merge. [SVG masking](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask)

In a technical illustration, anchor a leader to the part it identifies. The wide Oxide homepage render places a command panel beside hardware with a fine connector. Transfer that relationship by drawing the object and its attachment points in the same coordinate system. If long labels collide on mobile, retain a small numbered anchor and move its explanation into adjacent live text. Read the illustration with the color removed and trace each label back to one feature. [Oxide](https://oxide.computer/)

## Keep a detailed drawing registered

In the full skill, open `references/specimens/soundings.html`. Move the section, switch relief on and off, then shrink the map. The highlighted line and the profile should still cross the same two slopes.

- Choose one source of geometry. Sample a field into a row-major array once. A Canvas palette reads each value, a WebGL texture receives the same values, and an SVG profile reads one row. Map row j to the pixel center `(j + .5) / height`. Check orientation with an asymmetric feature near a corner. Flip the vertical coordinate at one boundary only.
- Separate the expensive field from the cheap cursor. Changing the section updates a line and profile. Relighting the field needs a new shading pass. Neither operation needs a new landscape. Seed procedural variation once and compare the same feature before and after resizing.
- For isolines in a fragment shader, measure distance to the nearest integer level with `abs(fract(level + .5) - .5)`. Divide by a positive lower bound on the local pixel footprint, `max(fwidth(level), epsilon)`, before smoothing the edge. Fade lines as the footprint approaches the spacing between levels. If small contours still shimmer, show fewer levels or plain color bands. Check a shallow slope at full size. If the line breaks into dots there, compare the height precision before changing the palette. Soundings uses a filterable half-float texture to preserve small differences between samples.

## Grow a procedural field

- **Pick the noise for the material.**
  - Value noise looks blocky.
  - Gradient noise (Perlin, simplex) gives smooth hills.
  - Summing octaves (fbm) adds the detail of terrain, cloud and stone.
  - Feeding one noise into another's coordinates (domain warping) gives marbling, smoke and flowing ink.
  - Curl noise moves particles along swirls without them bunching.

  Stop at the fewest octaves that read at display size. Octaves finer than a pixel only shimmer.
- **Describe hard shapes as signed distance functions.** Use them when you need crisp edges at any scale, or soft unions and outlines from one shape. A rounded box, a circle and a smooth minimum cover most product silhouettes. Antialias with `fwidth`, as for isolines. Raymarch an SDF in 3D only for a single hero object, because it costs work per pixel.
- **Seed every generator and record the seed.** Render a contact sheet of twelve or more seeds at thumbnail size. Keep the one whose composition works with the live type, and ship that seed. Generative work is curated: a rule system plus selection, not one random run.
- **Constrain the rules to the subject.** Grow a route network from the real stop list, or a texture from the product's own measurements. If no seed could produce something wrong for this product, the rules are too loose to be a signature.
- **Tone the field before colouring it.** Map values through a designed ramp. Then dither or add grain of about one quantisation step so gradients do not band on 8-bit displays.

## Shape a family of lines

In the full skill, open `references/specimens/iris.html`. Move the aperture from end to end. Follow the open center, folds and outer silhouette before looking at individual strands.

Start with the two boundaries and one middle line. For a bundle of paths, hold the endpoints to their sources and vary the interior control points across the bundle. For a folded loop, sweep an angle around the center and turn the offset of each strand into both radius and depth. Project depth into screen position. Close the loop at a whole number of turns. Add strands only after the sparse version reads.

Try translucent additive strokes on a dark surface. Crossings accumulate light, so guide the brightest crossings toward the feature that matters. If the intersections turn into a white mass, reduce opacity or redistribute the curves before adding blur. At narrow sizes, resample the strand count while keeping the silhouette. A still is enough unless the viewer has a meaningful parameter to change.

## Icons, charts & technical graphics

- [Lucide](https://lucide.dev): Consistent outline UI icons. Compare cap shape and optical weight with existing controls.
- [Phosphor](https://phosphoricons.com): Icon families with multiple weights. Guardrail: Do not mix stroke weights accidentally.
- [Tabler Icons](https://tabler.io/icons): Broad technical icon set. Guardrail: Avoid icons as decoration.
- [Simple Icons](https://simpleicons.org): Brand marks for integrations. Guardrail: Respect trademark usage.
- [Apache ECharts](https://echarts.apache.org): Operational and time-series visualization. Guardrail: Show units, axes and meaningful scales.
- [visx](https://airbnb.io/visx): Custom data visualization primitives. Guardrail: Keep charts legible and accessible.
- [Tremor](https://www.tremor.so): Dashboard and metric patterns. Guardrail: Avoid card proliferation.
- [Mermaid](https://mermaid.js.org): System topology and flow diagrams. Guardrail: Use truthful relationships and labels.
- [Excalidraw](https://excalidraw.com): Early diagram and wireframe exploration. Guardrail: Refine final illustrations for brand fit.
