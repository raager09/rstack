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
