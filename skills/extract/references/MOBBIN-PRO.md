# Mobbin — optional live reference provider

Official docs: https://docs.mobbin.com/mcp/introduction and https://docs.mobbin.com/mcp/features. The official MCP is available on Pro, Team and Enterprise; it uses OAuth and metered AI credits. The user signs in through the host. rstack is independent of Mobbin and neither redistributes nor proxies its content.

## Install separately (optional)
Claude Code, inside a session:
```
/plugin marketplace add mobbin/skills
/plugin install mobbin@mobbin
```
Codex terminal:
```
codex plugin marketplace add mobbin/skills
codex plugin add mobbin@mobbin
```
Upstream: https://github.com/mobbin/skills. Other clients: follow https://mobbin.com/mcp. Do not install or authenticate automatically. Check current plan/credits at https://mobbin.com/pricing. Official skills govern provider-specific use.

## Route by capability, not guessed schema
| Task | Documented capability |
|---|---|
| A specific app interface | `search_screens` |
| One multi-step user journey | `search_flows` |
| A particular marketing section | `search_sections` |
| Explicitly requested saved references | `list_collections`, `get_collection_contents` when exposed |
| Redesign of a supplied screen or section | Official redesign guidance; let it find its own references |

Tool availability varies by host; discover and follow the actual tool schema. Search narrowly by screen, platform, user task and visual problem. If asked to search then redesign, carry links from the research step; avoid duplicate calls. For general redesign, use the official redesign workflow directly when available. No broad clone requests or broad full-product search. Do not call write tools such as collection creation, save or comment without explicit consent. Use only user-selected collections when asked; never crawl all saved content.

## Live-only use
Follow https://mobbin.com/terms and https://mobbin.com/acceptable-use. Use results in the authorized current task. The public rstack package and its local search index contain no Mobbin screenshots, search results, collection data or premium material. Do not scrape, archive, rehost, bulk download, train, index or benchmark on Mobbin content. Do not put tool responses, images or expiring image URLs in research-board files or public examples. Keep approved personal design decisions in DESIGN.md as original, independent decisions, not copied provider content. Cite actual references inline where allowed. Never send private project material to a provider without appropriate permission. The offline board renderer is deliberately not a Mobbin export tool.

See [provider routing](research-providers.md) for budgets, fallback and capability checks. An unavailable provider must never be silently impersonated by public search.
