# Install rstack v2.0.0-rc.1

Choose one installation method per host. Do not keep the previous raw rstack router enabled alongside the Claude plugin; review and back up the old folders first. No install below configures Mobbin, alters permissions, or installs a dependency automatically. Python 3.10+ is needed only for local helper scripts.

## Claude Code — recommended plugin

Extract `rstack-repository-v2.0.0-rc.1.zip` to a stable directory (the repository root has `.claude-plugin/plugin.json`, `skills/` and `agents/`). From that directory:

```sh
claude plugin validate .
claude --plugin-dir .
```

In the session, try `/rstack:rstack` or `/rstack:visual-review`. This loads the plugin for that session only. For persistent marketplace installation, from Claude Code register the absolute directory with `/plugin marketplace add /absolute/path/to/rstack`, then `/plugin install rstack@rstack-marketplace`. Use `/plugin` to confirm availability and troubleshoot. On Windows use the real absolute path and quote paths containing spaces. Restart or reload plugins if requested by the host. The marketplace is local until you publish the repository.

After a repository is published, replace `OWNER` with the real owner:

```text
/plugin marketplace add OWNER/rstack
/plugin install rstack@rstack-marketplace
```

No hosted listing or repository is implied. To test the plugin without installing use the `--plugin-dir` command above. Native command namespace prevents collisions with `/components`, `/refine`, and other existing skills.

## Codex — portable skills

From the extracted repository, preview and explicitly apply a local installation:

```sh
python scripts/install_skills.py --agent codex
python scripts/install_skills.py --agent codex --apply
```

Defaults to `~/.agents/skills`, installs the `rstack` router and 13 `rstack-` prefixed specialists. The Codex adapter includes `agents/openai.yaml` policy to prevent implicit specialist invocation. Invoke `$rstack` or `$rstack-visual-review` using Codex's skill picker. This is a portable skill installation, not a Codex marketplace plugin or native Claude agent port. The routing instructions work without subagents.

Use `--main-only` for just the router; `--scope project --project /path/to/project` installs into that project's `.agents/skills`. No existing skill directory is overwritten. If upgrading, review conflicts and move only known old rstack folders to a backup location yourself; re-run preview before applying. The script does not rewrite host settings or touch unrelated skills.

## Claude Code — raw skills alternative

If you cannot use plugins, `python scripts/install_skills.py --agent claude --main-only --apply` installs the raw main skill to `~/.claude/skills`. Omit `--main-only` for all 14 raw skills. Raw names are not namespaced; any existing names are reported as conflicts. Raw installs lack native subagents. The legacy all-skills ZIP remains available for manual extraction to a temporary directory and selective copy. The standalone ZIP contains just `rstack/` for compatible upload hosts.

## Other agents

Use the portable `skills/rstack` directory (copy it under the host's documented skills directory, with references intact). Native subagents, slash commands, and implicit invocation are host-specific. Do not assume compatibility with an untested host. See [Agent Skills specification](https://agentskills.io/specification).

## Optional Mobbin

The provider remains opt-in and separate. Follow [Mobbin setup](skills/rstack/references/MOBBIN-PRO.md), with your own authorized account. The plugin does not configure or call a remote MCP on installation. Review existing configuration before adding anything.

## Verify

Run `python scripts/validate.py`, `python scripts/validate_release.py`, and `python -m unittest discover -s tests -v`. Run the host's own validation, verify command discovery and try the smoke prompts in [agent scenarios](docs/host-testing.md). Local structural tests do not establish runtime compatibility or visual quality.
