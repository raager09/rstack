# Rendered visual inspection

The repository distribution includes an optional Python 3.10+ CLI. Run `./rstack --help` in the checkout, or `python3 rstack --help` after extracting a ZIP. Core skills and the local catalog work offline. For browser commands, install Python Playwright 1.48+ and its Chromium browser into an isolated environment. Run `rstack doctor` using that environment's Python to check an actual sandboxed browser launch and capture.

## Capture a reference or project

```sh
./rstack inspect http://localhost:3000 --out /tmp/current-ui
./rstack inspect https://d2dawn.dev/ --public --asset-origin https://fonts.googleapis.com --asset-origin https://fonts.gstatic.com --out /tmp/dawn-study
./rstack inspect http://localhost:3000 --widths 1440 390 --interactions --hover 'main button' --out /tmp/active-ui
./rstack extract /tmp/current-ui/inspection.json
./rstack compare /tmp/current-ui/inspection.json /tmp/revised-ui/inspection.json --html /tmp/review.html
```

Local mode is for trusted development servers. Public mode requires curl 7.84+ and sandboxed Chromium. It relays anonymous HTTPS GET requests to the selected origin and explicitly allowed asset hosts through a bounded transport. Redirects are followed only to the selected origin and allowed asset hosts. Credentials and WebSockets are unsupported. The document may look different when required assets are unavailable. Keep output directories private. Screenshots, paths, CSS values and selectors may contain project-specific information.

The version 1 JSON record associates each measured sample with a viewport, input capability, motion setting, interaction state and screenshot. Each sample also lists overflow, text clipping and broken image candidates; the settled state adds a full-page screenshot for pages up to 16000 CSS px tall. Use `--motion reduce` for a separate reduced-motion run. Entrance timing is relative to DOM readiness. Interactions use repeated navigations and nominal waits. Browser scheduling and dynamic content can vary between runs. Graphics instrumentation covers main-thread canvas context acquisition and WebGL shader compilation counts. It does not collect shader source.

## Critique and verify

1. Open matching desktop and mobile images. Identify at most three visible issues relevant to the brief. Cite the state, image and measured selector where available.
2. Explain the inferred design consequence and the smallest change worth testing. Preserve approved identity and functionality.
3. Capture the revision with the same options. Compare overflow, geometry, type and the actual images. Record whether each issue improved and any new visible regression. An element moving to another DOM position can change its locator.

## Other entry points

Use `./rstack init` to preview project state creation, `./rstack research "editorial typography" --complementary` to retrieve catalog candidates, `./rstack gallery` to print the offline studio URL, and `./rstack bench --help` for paired evaluations.

For optional read-only MCP access install `mcp>=1.12,<2` in a separate environment. Configure the host's stdio command as that Python executable with the absolute path to `scripts/platform_mcp.py`. Local catalog retrieval is available by default. Supply `--inspection PATH` for measured tokens and `--project PATH` for project direction. Each path is chosen at startup. Browser capture and provider spending remain explicit operations.
