# Original rendered visual studies

Each PNG is a locally rendered screenshot of the corresponding HTML/CSS specimen in [visual studio](../visual-studio.html). Fictional content; intentional flaws on the left, illustrative corrections on the right. Use the relevant example only. Static images do not demonstrate motion or accessibility compliance.

- [Card soup](card-soup.png)
- [Sterile minimalism](sterile.png)
- [Gradient / glow overload](gradient-abuse.png)
- [Badge overload](badge-overload.png)
- [Inconsistent geometry](geometry.png)
- [Dashboard overload](dashboard.png)
- [Repetitive sections](repetition.png)
- [Motion overload](motion.png)
- [Generic / incoherent type](typography.png)
- [Fake product mockup](fake-ui.png)
- [Surface inconsistency](inconsistency.png)
- [Competing focal points](busy.png)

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
