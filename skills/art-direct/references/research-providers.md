# Optional research providers (v1.7)

rstack is a visual design skill, not a design-content subscription or proxy. No provider is mandatory. This workflow routes to tools exposed by the host; the offline scripts do not call APIs, authenticate, install anything or search the internet.

## Select a provider by question
| Question | First choice | Complement |
|---|---|---|
| Existing screen or component redesign | Actual supplied/current UI; official Mobbin redesign workflow if authorized | Local diagnostic specimen |
| Shipped product screen, specific flow | Mobbin search if available and authorized | Public product demo, catalog |
| Marketing hero, pricing, footer | Public website or gallery; Mobbin section search if relevant | Typography/art direction source |
| Visual identity, typography, materials | Public creative sources and foundries | Original local studies |
| Measured tokens | Authorized public page, computed styles or extract companion | Screenshot estimates clearly separated |

Inspect the current UI first for refinement. A minor visual change rarely needs external research. For whole-product work research one representative screen/flow at a time. Select complementary evidence, not a large pile of lookalikes.

## Configuration
Optional `research` in `rstack.config.json` (existing configs remain valid). Defaults: mobbin=auto, public_web=true, local_catalog=true, reference_budget=4, mobbin_call_budget=2, include_saved_collections=false, store_remote_images=false. Defaults guide the agent; the host controls actual availability and permissions.
- `auto`: use Mobbin when relevant, exposed by the host, and already authorized for credit-consuming research; if authorization is unclear ask before spending credits or use independent non-paid sources. `ask`: request consent before use. `off`: never call Mobbin. A configured provider is not evidence of a connection or entitlement.
- `reference_budget`: target number of useful references across sources (1–12). `mobbin_call_budget`: ceiling on paid search/read calls for the task (0–5); count collection reads too. Never bypass metering. Higher budgets require user approval if cost or scope changes.
- `preferred_sources`: soft preference only; do not override relevance or access. Match case-insensitively, treating spaces/hyphens as equivalent. `public_web` and `local_catalog` are independent switches. If all permitted sources fail, use user-provided materials and state limitations.
- `include_saved_collections`: only if explicitly enabled or asked, and only supported read tools. Do not create, save, comment, delete or alter collections without explicit permission. A collection is not a transferable corpus.
- `store_remote_images`: must remain false in this release. No downloading, caching, mirroring or indexing provider images, credentials, ephemeral URLs or results. The board export is for original/user-authorized non-restricted research notes, not a Mobbin archive.

## Provider state and fallback
Check exposed capabilities without probing paid search. Read the official provider guidance if present. Do not claim connected, plan, collection access or live evidence without support. If permission denied, subscription unavailable, authentication expired or credits exhausted, stop Mobbin calls and describe the actual reason. Do not retry a refusal. For a transient error follow provider guidance and stay within budget. If the request explicitly requires Mobbin and it fails, report that failure; offer independent public research separately rather than presenting it as Mobbin results. For general design tasks with optional research, continue with permitted public/local sources and label them as such. No scraping as a substitute for MCP. Empty results are not an outage.

## Mobbin setup
See [Mobbin workflow](MOBBIN-PRO.md). Provider handles sign-in; rstack does not collect API keys or OAuth tokens. Integrations can change; read current documentation rather than assuming fixed tool arguments.

## Evidence
Read [research evidence](research-evidence.md) before synthesizing. Catalog tags are curated search hints, not live observations. Do not turn restricted content into benchmarks, training examples, embeddings or permanent libraries. The user controls what may be persisted.
