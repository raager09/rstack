# Original rendered visual studies

Each PNG is a locally rendered screenshot of the corresponding HTML/CSS specimen in [visual studio](../visual-studio.html). Fictional content; intentional flaws on the left, illustrative corrections on the right. Use the relevant example only. Static images do not demonstrate motion or accessibility compliance.

- [Card soup](card-soup.png): Before, every item boxed at equal weight with nested borders; after, flat rows inside one enclosing surface.
- [Sterile minimalism](sterile.png): Before, hero and sections at equal weight with nothing product-specific; after, one stronger headline and a real product preview.
- [Gradient / glow overload](gradient-abuse.png): Before, competing gradient backgrounds, text fills and glows; after, one colour signal with legible text.
- [Badge overload](badge-overload.png): Before, pills and eyebrow labels repeat information at equal contrast; after, plain inline labels and colour kept for real status.
- [Inconsistent geometry](geometry.png): Before, unrelated corner radii, shapes and borders across controls; after, one coherent geometry family.
- [Dashboard overload](dashboard.png): Before, many equal KPI tiles hide the key change; after, one decision-critical metric with secondary facts in compact rows.
- [Repetitive sections](repetition.png): Before, every section is the same text-plus-panel or card grid; after, sections shaped by their purpose in one visual language.
- [Motion overload](motion.png): Before, many elements animate at once or loop without meaning (press the control in the visual studio to see it); after, only the direct state change moves.
- [Generic / incoherent type](typography.png): Before, many weights and similar sizes with no hierarchy; after, distinct display, heading, body and metadata roles.
- [Fake product mockup](fake-ui.png): Before, decorative charts and boxes imply unsupplied numbers; after, plausible labelled demo content rendered as real UI.
- [Surface inconsistency](inconsistency.png): Before, comparable controls shift colour, spacing and emphasis for no reason; after, shared surface and spacing roles.
- [Competing focal points](busy.png): Before, loud type, illustration, labels, glow and several equal calls to action; after, one focal point with secondary actions demoted.

## Executable craft studies

- [Evening crossings](crossings.html) uses the same three journeys at both sizes. Widen the viewport to compare times down columns, then narrow it to read a single journey across a full row. Use print preview to see the journeys as detachable slips. Each slip repeats the route so its meaning survives separation. The line denotes direction; its length carries no duration data.
- [Two-plate register](register.html) derives a graphic and its movement from the act of aligning two ink impressions. Toggle the plates mid-transition, then try reduced motion. Watch the stationary registration marks while the colors move.
- [Letter edge](letter-edge.html) lets you move the opening quotation mark outside the text measure. Compare the first letter with the caption and watch the line breaks. Load a permitted local font with an optical-size axis to compare automatic and disabled optical sizing at two text sizes. The specimen reads the font in browser memory.

### Fold light

[Open the material study](fold-light.html). A fan maker needs to explain why a flat outline reads as folded paper. The drawing repeats one wedge in hinge coordinates, trims the repeating facets to an annular sector with a clip path, and uses a luminance mask to fade a repeating fiber texture toward the hinge. The mark survives in a single ink.

Select **Directional light** to explore a material decision that the static drawing cannot answer: which face catches light as its direction changes? A fragment shader computes the facet index from the angle around the hinge, alternates the face slope and shades with a directional light. This is an illustrative fold model. Use measured geometry and lighting for a physical simulation. For a small icon, use the silhouette or vector folds alone.

Move the slider with the arrow keys. The lit faces should change sides while the rim, pin and fibers hold still. Resize and toggle back to the map to check registration. The vector version loads first at every width and works without WebGL or JavaScript. Lighting responds only to an explicit input or resize; reduced motion requires no continuous movement.

### Through a pinhole

[Open the scroll study](pinhole.html). Readers can lose the ray they are tracing if a camera diagram moves between paragraphs. One SVG keeps the object, aperture and screen in shared coordinates. Text and line style identify each ray. On a wide, tall screen the figure stays in view within its section; a dashed locator follows the current paragraph while all three landmarks remain visible.

Scroll forward and backward, jump to the end, then enlarge the text or narrow the window. The solid ray should always lead from the arrow tip to the lower end of the projection. On short or narrow screens and in reduced motion the complete diagram sits above compact numbered explanations. With scripts disabled the full drawing and labels remain visible. Skip the scroll treatment when a single caption explains the relationship or the figure leaves too little room to read.

### Soundings

[Trace a ridge](soundings.html). Move the section to compare the shape of the two summits, then enable contour relief. The orange cut and profile share one elevation field with the Canvas bands and optional WebGL texture. Only the section changes on input. Compare at phone width, deny WebGL and try changing the section again. With no script the drawing is a schematic. The terrain is synthetic.

### Phase shift

[Read a silent score](phase.html). Choose a quarter cycle and reverse before the curves settle. The title rule scales with the amplitude of the sum while its letters keep their positions. At half a cycle the rule and the oscillation disappear together. Compare with reduced motion and narrower lettering space. The smaller drawing sheds intermediate lines and keeps the three curves. With scripts off, read all three captions against the opening example.

### Iris

[Open the ribbon](iris.html). The aperture control changes both the radius and the twist of a family of closed curves. Follow the brightest overlap as you move the slider. Compare the outline on desktop and phone. The smaller drawing keeps the same shape with fewer strokes. The canvas repaints on input and resize. The fallback illustrates the open center with repeated ellipses.

### Studio light

[Light a finish](studio-light.html). A tea-canister maker sells one form in three finishes. One fragment shader ray-marches the canister on a ground and lights it with an environment, a key, a fill and a rim. Toggle each light, switch between clipped and filmic output, and skip the sRGB encode to see the most common pipeline mistake. Compare brushed aluminium, matte polymer and glazed stoneware: each finish reads through its highlight, its edge and its ground contact, not its colour. The vector proof loads first and remains when WebGL is unavailable. The study redraws only on input or resize.
