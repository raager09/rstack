# Visual assets and graphic craft

## Choose a medium by what changes

| Visual need | Start with | Check in the render |
|---|---|---|
| A rule connecting two live labels | HTML text and a CSS line or pseudo-element | Resize until a label wraps. Keep both endpoints attached to the intended labels. |
| A named contour, route or diagram with independently moving parts | SVG paths in a shared viewBox | Inspect the crop, stroke and reading order at the smallest size. Give meaningful graphics a text equivalent. |
| Many marks redrawn together, such as a field of particles | Canvas 2D, with labels and controls in HTML | Size the drawing buffer for the display size and pixel density. Check the cost on a narrow device. |
| Depth, lighting or per-pixel material interaction central to the idea | WebGL with a designed still frame; see [WebGL and 3D motion](webgl-motion.md) | Start without a graphics context, then try reduced motion. The subject and primary action should remain legible in both states. |
| A real object whose material or detail matters | Supplied or licensed photography, or an original illustration | Try the widest and narrowest crops. Keep the identifying detail in frame and allow room for nearby type. |

## Spend the cheapest technique that keeps the effect

Decide the effect first, then use the cheapest technique that still reads as that effect in the render. Step up only when the condition in the last column holds.

| Effect | Start with | Step up when |
|---|---|---|
| Grain, paper fibre, film | A small tiled noise image or SVG `feTurbulence`, blended | The grain must respond to moving light |
| Soft light falloff, glow | Radial or conic gradients with blend modes | The light follows a moving subject |
| Brushed metal | A fine repeating gradient, noise and one highlight band | The highlight must track the viewer or the pointer |
| Glass over interface content | `backdrop-filter` blur, a hairline inner highlight and an edge tint | An object must visibly refract what is behind it |
| A lit product the viewer does not control | A pre-rendered still, or an image sequence scrubbed by scroll | The viewer rotates or reconfigures it |
| A 3D object under fixed light | A matcap material | The light or environment moves |
| Relightable 2D artwork | A normal-mapped sprite in a small shader | — |
| Caustics, light on water | A baked texture or short video loop multiplied over the ground | The caustic must follow a moving source |
| Depth of field | Layered plates with different blur | Focus animates in a live scene |
| Ambient motion | A short muted video or animated AVIF | It must respond to input |

Canvas pixels alone provide no semantic description of their contents. Keep an equivalent text explanation or data view for information the reader needs. [Canvas accessibility and sizing](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

## Construct a surface

When the appeal comes from brushwork, commission or draw a still before programming the scene. Block in three values for the distance, subject and foreground. Test the composition with live type at both crops. If a subject needs to pass behind a foreground edge, export that edge separately and paint the area it will uncover. Keep the rest flat unless another layer earns its cost in motion.

Decide what produces the texture. A woven sample has two thread directions; an ink proof has overlapping impressions. Sketch the large light and dark shapes before adding fine detail. For a weave, vary the contrast of the cross threads while holding their spacing constant. Inspect the pattern at actual display size, then at thumbnail size. If interference bands appear or letters vibrate against the pattern, try a coarser repeat, quieter contrast or a clear field behind the text. Keep the version that helps the material read.

Use actual product imagery where the design promises evidence. Verify rights to fonts, images and illustrations before reuse. Keep premium provider assets with the provider. For further study, consult the relevant graphic or motion references and [Paper Shaders](https://shaders.paper.design/) for procedural materials.


## Stage the crop before the effect

Name the identifying detail and mark the area the text needs at its longest likely line length. On the OP-1 Field page sampled, the wide view crops into the instrument while the narrow view shows the full length. Try a detail crop when the surface tells the story, and a different source or scale when the outline matters more. Inspect intermediate widths: a knob, face, or callout cut exactly at the edge can look accidental. With HTML images, use `object-position` to steer a single crop and `picture` when the art direction needs a different image. [Teenage Engineering OP-1 Field](https://teenage.engineering/products/op-1)

Place foreground lettering, the object, and atmospheric material on independent layers. Remove each layer in turn. The reader should still identify the object without its glow and read the title when the image's brightest part crosses behind it. Move the image or reserve a clear area before increasing the shadow on every letter.

## Light a surface on demand

For a fixed diagrammatic illustration, start with a vector light and shadow proof. When the appeal is a physical material or an atmosphere, such as glaze, paper, water or dusk, flat vector fills read as clip-art: build the still from layered Canvas 2D plates with a value structure, light and grain, as in the seekable sunset below. When one object carries the page through its material, silhouette and light, a physically lit 3D render with a pre-rendered still and an honest caption is another option. Organic and tactile materials such as food, plants and terrain easily read as plastic or chrome under simple shaders: reject the render in review unless the material reads truthfully. Choose a shader when the interaction changes a material property that matters to the subject. In a folded sheet, use the angle around the hinge to identify a facet, alternate its slope, then take the dot product of its normal and the light direction. Clamp the result and add ambient light to keep both faces legible. Keep grain fixed in material coordinates so moving the light reveals the surface without making it crawl.

For a 2D field of many small marks, draw a seeded tile into an offscreen canvas once. Composite it when size, density or input changes. For a GPU surface, bound the drawing buffer independently of CSS size and draw on those same changes; an idle still needs no frame loop. Use live HTML for controls and descriptions. Test with the graphics context denied or lost and a keyboard instead of a pointer. On a phone, start with the authored still and enable the material interaction only if it earns the space. [WebGL rendering practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices)

## Make a material read truthfully

A material reads through three cues: how its highlight behaves, what its edges do and how it meets the ground. Get those right at thumbnail size before adding detail. Name each part the way an industrial designer specifies colour, material and finish, for example "bead-blasted anodised aluminium, champagne; smoked polycarbonate window". Then the render, the copy and the caption describe the same object.

| Material | Cues that sell it | Common fake |
|---|---|---|
| Brushed metal | Highlight stretched across the grain; dark environment reflections; a crisp highlight along each chamfer | A uniform grey gradient |
| Polished glass, clear acrylic | Strongest reflections at grazing angles; the background bent through the thickness; bright or dark edges; tint where thick; a caustic on the ground | A blurred backdrop with a white border, which is fine for interface glass but not for an object |
| Translucent or frosted acrylic | Light glowing through edges; soft internal scatter; tint deepening with thickness | Lowered opacity |
| Matte polymer, anodised finish | A broad soft highlight; colour holding its saturation in shadow; a faint rim | Gloss, or no highlight at all |
| Ceramic glaze | A glossy layer over a matte body; colour pooling darker where the glaze is thick and breaking lighter at rims; speckle in the body | One flat colour with a white spot |
| Uncoated paper | No specular highlight; low-contrast fibre; ink sitting in the fibre with slight spread and uneven density | A noise overlay on everything |
| Food, plants, skin, wood | Light through thin parts; sheen on leaves and fabric; colour varying across one surface; fine surface detail | Smooth, uniform shading that reads as plastic |

To lift a flat illustration out of clip-art:
1. Set a value structure first: three to five values, with light from one side.
2. Separate the soft form shadow on the object from the darker, sharper cast shadow near the contact point.
3. Darken the creases where forms meet.
4. Let the ground colour bounce into the shadow side.
5. Fix the grain in material coordinates.

Check the image in greyscale: if shapes separate only by hue, it is still flat. SVG can do much of this cheaply, with gradients along each form, `feTurbulence` for grain and `feDiffuseLighting` over a height map. For a live 3D subject, follow the lighting steps in [WebGL and 3D motion](webgl-motion.md).

## Separate the changing part from the expensive part

For a seekable sunset, first place the horizon and a few ridge peaks by hand. Subdivide each span, displacing its midpoint less as the span shrinks. Keep the skyline seed fixed. Reserve the sun’s path and a clear text area before adding trees, reflections and grain. Inspect the silhouette with texture disabled. Breaks along a shoreline need a geometry fix.

Time setup and scrubbing separately. If the sky wash and thousands of small marks dominate a redraw, bake them into two transparent or opaque layers as appropriate. Draw the disk between them. Fixing the glow in place trades lighting accuracy for a cheaper frame. Scrub to both extremes to decide whether the discrepancy is visible. Budget the cached surfaces too. A single 1500 × 1000 RGBA8 buffer takes about 6 MB before any browser copies. If setup still blocks input, show a matching still first and yield between construction passes.

## Two ways to give varied material a common voice

On [Dawn](https://d2dawn.dev/), the central emblem and wordmark hold their position in the desktop and phone views sampled. Fine peripheral texture has room to vary without carrying the name. For an original event identity, try placing the identifying information on a stable plane and let a separate layer express atmosphere. Turn that layer off and check whether the event still reads.

On [Low-tech Magazine](https://solar.lowtechmagazine.com/), the sampled homepage pairs live article titles with images that share a visibly patterned print treatment. The feature image and smaller thumbnails have different subjects and scales. For an archive with mixed source photography, proof one treatment on the brightest, darkest and busiest image before applying it across the collection. Keep an untreated option where the reader needs fine detail or accurate color.
