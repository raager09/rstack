# Visual assets and graphic craft

## Choose a medium by what changes

| Visual need | Start with | Check in the render |
|---|---|---|
| A rule connecting two live labels | HTML text and a CSS line or pseudo-element | Resize until a label wraps. Keep both endpoints attached to the intended labels. |
| A named contour, route or diagram with independently moving parts | SVG paths in a shared viewBox | Inspect the crop, stroke and reading order at the smallest size. Give meaningful graphics a text equivalent. |
| Many marks redrawn together, such as a field of particles | Canvas 2D, with labels and controls in HTML | Size the drawing buffer for the display size and pixel density. Check the cost on a narrow device. |
| Depth, lighting or per-pixel material interaction central to the idea | WebGL with a designed still frame | Start without a graphics context, then try reduced motion. The subject and primary action should remain legible in both states. |
| A real object whose material or detail matters | Supplied or licensed photography, or an original illustration | Try the widest and narrowest crops. Keep the identifying detail in frame and allow room for nearby type. |

Canvas pixels alone provide no semantic description of their contents. Keep an equivalent text explanation or data view for information the reader needs. [Canvas accessibility and sizing](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/canvas)

## Construct a surface

Decide what produces the texture. A woven sample has two thread directions; an ink proof has overlapping impressions. Sketch the large light and dark shapes before adding fine detail. For a weave, vary the contrast of the cross threads while holding their spacing constant. Inspect the pattern at actual display size, then at thumbnail size. If interference bands appear or letters vibrate against the pattern, try a coarser repeat, quieter contrast or a clear field behind the text. Keep the version that helps the material read.

Use actual product imagery where the design promises evidence. Verify rights to fonts, images and illustrations before reuse. Keep premium provider assets with the provider. For further study, consult the relevant graphic or motion references and [Paper Shaders](https://shaders.paper.design/) for procedural materials.


## Stage the crop before the effect

Name the identifying detail and mark the area the text needs at its longest likely line length. On the OP-1 Field page sampled, the wide view crops into the instrument while the narrow view shows the full length. Try a detail crop when the surface tells the story, and a different source or scale when the outline matters more. Inspect intermediate widths: a knob, face, or callout cut exactly at the edge can look accidental. With HTML images, use `object-position` to steer a single crop and `picture` when the art direction needs a different image. [Teenage Engineering OP-1 Field](https://teenage.engineering/products/op-1)

Place foreground lettering, the object, and atmospheric material on independent layers. Remove each layer in turn. The reader should still identify the object without its glow and read the title when the image's brightest part crosses behind it. Move the image or reserve a clear area before increasing the shadow on every letter.

## Light a surface on demand

For a fixed illustration, start with a vector light and shadow proof. Choose a shader when the interaction changes a material property that matters to the subject. In a folded sheet, use the angle around the hinge to identify a facet, alternate its slope, then take the dot product of its normal and the light direction. Clamp the result and add ambient light to keep both faces legible. Keep grain fixed in material coordinates so moving the light reveals the surface without making it crawl.

For a 2D field of many small marks, draw a seeded tile into an offscreen canvas once. Composite it when size, density or input changes. For a GPU surface, bound the drawing buffer independently of CSS size and draw on those same changes; an idle still needs no frame loop. Use live HTML for controls and descriptions. Test with the graphics context denied or lost and a keyboard instead of a pointer. On a phone, start with the authored still and enable the material interaction only if it earns the space. [WebGL rendering practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices)

## Two ways to give varied material a common voice

On [Dawn](https://d2dawn.dev/), the central emblem and wordmark hold their position in the desktop and phone views sampled. Fine peripheral texture has room to vary without carrying the name. For an original event identity, try placing the identifying information on a stable plane and let a separate layer express atmosphere. Turn that layer off and check whether the event still reads.

On [Low-tech Magazine](https://solar.lowtechmagazine.com/), the sampled homepage pairs live article titles with images that share a visibly patterned print treatment. The feature image and smaller thumbnails have different subjects and scales. For an archive with mixed source photography, proof one treatment on the brightest, darkest and busiest image before applying it across the collection. Keep an untreated option where the reader needs fine detail or accurate color.
