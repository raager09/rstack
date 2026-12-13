# WebGL and 3D motion

Use a WebGL scene when depth, light or a material is the idea, as the [visual assets](visual-assets.md) table describes. The practices below come from measuring 15 public Three.js and WebGL showcase sites on December 12, 2026, in headless Chromium with software rendering. Each was loaded on desktop at 2× pixel density, with reduced motion, on a 3× phone and with WebGL disabled. The counts describe what those sites did, not a standard. Transfer sizes, stylesheet rules and library detections are lower bounds, and software rendering says little about frame timing on a real GPU. Where most of them fell short, follow the rule here, not the crowd.

## Give the scene one job
- Let the canvas carry one object or one world, and keep the headline, navigation and calls to action in HTML above it. Keep the HTML independent of the scene too. With WebGL disabled, one site had no HTML text at all, and four others lost between half and nearly all of their HTML text because the page only finished rendering once WebGL started.
- For a premium feel, stage one object on a calm ground with soft studio light and contact shadows, and keep the chrome thin. A lit shelf of covers with an HTML index beneath it reads as product, not demo. A playable world suits a portfolio, not a product page.
- Decide the still frame first. It is the poster, the reduced-motion state and the fallback, so compose it with the live type before animating anything.

## Light and shade a 3D subject
Most renders that look plastic fail in the pipeline, not the model. Work through these steps in order and compare the poster after each one.
- **Colour pipeline.** Mark colour textures as sRGB and data textures (normal, roughness, metalness, occlusion) as linear. Convert swatch colours to linear before using them as material colours; an sRGB value typed straight into a shader washes out. Keep sRGB output and choose a tone mapping. three.js defaults to `NoToneMapping`, which clips highlights to flat white. `NeutralToneMapping` keeps product colours closest to their swatch; `AgXToneMapping` and `ACESFilmicToneMapping` roll highlights off with more filmic contrast.
- **Environment before lamps.** Metal and glass show what they reflect, so without an environment map they render black or dull grey. Load a small HDRI, or build a studio room with `RoomEnvironment` through `PMREMGenerator`. Then add lamps for shape:
  - a soft key light above and to one side;
  - a weaker fill on the other side, or the environment alone;
  - a rim light behind the subject to separate its silhouette from the ground.

  Keep one colour-temperature story, such as a warm key with a cool fill.
- **Ground contact.** An object without a contact shadow floats. Add a soft contact shadow, either a blurred depth render from below or a baked shadow texture. Add occlusion where parts meet. For an object that does not deform, bake ambient occlusion into its texture; screen-space AO costs a full-screen pass every frame.
- **Lens.** Shoot a product with a narrow field of view, roughly 20–35° vertical, so its edges stay parallel. Keep wide angles for spaces the viewer moves through.
- **Material parameters.** Keep metalness at 0 or 1; values in between read as dirty plastic. Vary roughness with a map, not one value. In `MeshPhysicalMaterial`, use:
  - `anisotropy` for brushed metal;
  - `transmission` with `thickness` and `ior` for glass and acrylic;
  - `clearcoat` for glaze and lacquer;
  - `sheen` for fabric and leaves.

  [Visual assets](visual-assets.md) lists what each material should look like.
- **Organic subjects.** Food, plants, skin and wood need:
  - metalness 0 and varied roughness;
  - light passing through thin parts, via transmission or subsurface scattering;
  - sheen, and colour that varies across the surface.

  If the live shader still reads as plastic, use photography, photogrammetry or an offline render as a still. Otherwise switch to a stylised treatment that does not pretend to be a photograph.
- **Post-processing as a budget.** Each pass is a full-screen draw. Grain and a light vignette are nearly free. Use bloom only on emissive parts and true highlights, and depth of field only when focus carries meaning. On phones, drop passes before lowering resolution.
- **Review.** Compare the poster at thumbnail size with a photograph of the real material. Remove the environment map once: if the object collapses into a flat silhouette, the lamps are not shaping it. In the full rstack skill, open `references/specimens/studio-light.html` to toggle each of these decisions on three finishes.

## Cover the load honestly
- Show the HTML layer at once. A designed intro, such as a counter, a brand mark or a tiled reveal, can occupy the time the scene needs, but keep it short and skippable.
- Never leave a blank stage. Of four sampled captures taken eight seconds after load under software rendering, one was still a black stage and two were still on their intro. Paint the poster first and fade the live scene in over it.
- Budget the first view. Observed transfers within eight seconds ran from at least 0.15 MB to 27 MB, and model files from 0.05 MB to 18 MB. Compress geometry (Draco or meshopt) and textures (KTX2), and load scenes below the fold only when they approach the viewport.

## Spend pixels and frames on purpose
- Cap the drawing buffer at `Math.min(devicePixelRatio, 2)`, or 1.5 for heavy shaders. On a 3× phone, 12 of the 13 sites that drew a canvas rendered at 2× or less, and one capped at 1.5× on both 2× and 3× screens.
- Render when something changes, not on a constant loop. Pause the loop when the canvas is offscreen (`IntersectionObserver`) or the tab is hidden (`visibilitychange`).
- On a phone, test the crop and lower the particle count or resolution before dropping the scene. On a phone, 12 of 15 created a WebGL context on load, two that used WebGL on desktop did not, and one created no context on load on either device.

## Respect motion settings and failure
- Under `prefers-reduced-motion`, stop camera drift, autoplay and looping effects, and show the still frame. Keep direct manipulation, such as dragging an object to inspect it. Only 4 of the 15 had a reduced-motion rule in a stylesheet that could be read. Do not copy that.
- Check that context creation succeeded and listen for `webglcontextlost`. On failure, keep the poster and the HTML content.
- Keep native scrolling and keyboard navigation. A smooth-scroll library was detectable on at least 3 sites. A scroll-linked camera should map to scroll progress so it reverses cleanly and stops when scrolling stops.

## Tooling
- Three.js ran on 11 of the 15, at revisions from r143 to r187. Pin the version you build against. `anisotropy` needs r153 or later, `AgXToneMapping` r160 and `NeutralToneMapping` r162. For a single shader effect, a raw WebGL program or a small library costs less than a full scene graph.
- Inspect the scene the way you inspect a page: the poster at thumbnail and full size, then the live scene at 1440, 768 and 390, with reduced motion and with WebGL disabled. See [screenshot refinement](screenshot-refinement.md).
