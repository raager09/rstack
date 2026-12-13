# Local reference retrieval

`research-index.json` is a derived search index of the original 109 resource and 105 product entries. Its tags are editorial hypotheses (category defaults plus selected named hints), not current screenshots or validated aesthetic classifications. The source catalogs are untouched. Resources and products may share a name; they represent distinct study roles. This is not semantic/image-embedding search or a live search engine.

Use `scripts/research.py` from the rstack skill directory, or open [reference explorer](reference-explorer.html) in a browser. Both operate on public catalog notes only and do not call the network. The CLI ranks exact name, keyword/tag, category and profile matches, reports why a match was selected and filters by kind/category/tag. Query the visual problem, e.g. `music player desktop`, not merely `modern`. Use `--category` for a strict domain, `--tag` for an explicit style/surface filter, and `--profile` for a soft aesthetic preference. If no terms match, return no results; broaden deliberately. Use `--complementary` to prefer different categories among equally ranked candidates. If one visual question remains unanswered, search for that question directly. The explorer offers simpler search/filter browsing, not identical rank logic.

```sh
python scripts/research.py "privacy account" --kind product --limit 5
python scripts/research.py "music player desktop" --profile immersive-media
python scripts/research.py "pricing typography" --kind resource
python scripts/research.py "" --category infrastructure --tag industrial-technical
```

When working inside a project, the agent must honor [provider policy](research-providers.md) and the user-selected budget before running retrieval. The CLI is deliberately a standalone catalog utility, not an automatic policy enforcement layer. If Python is unavailable, read the relevant category module or search the local JSON. If the user asks for Mobbin specifically, use the official provider instead of treating the local catalog as live Mobbin search.
