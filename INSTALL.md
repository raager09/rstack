# Install rstack v2.0.0-rc.2

Choose one installation method per host. Do not keep the previous raw rstack router enabled alongside the Claude plugin; review and back up the old folders first. No install below configures Mobbin, alters permissions, or installs a dependency automatically. Python 3.10+ is needed only for local helper scripts.

## Claude Code — recommended plugin

Install from the [project marketplace](https://github.com/raager09/rstack) in Claude Code 2.1.275 or later:

```text
/plugin install rstack --marketplace raager09/rstack
```

For a one-session trial, extract `rstack-repository-v2.0.0-rc.2.zip` and run these commands from the directory containing `.claude-plugin/plugin.json`.

```sh
claude plugin validate .
claude --plugin-dir .
```

Try `/rstack:rstack` or `/rstack:visual-review` in the session. To keep using the local copy, register its absolute directory in Claude Code with `/plugin marketplace add /absolute/path/to/rstack`, then `/plugin install rstack@rstack-marketplace`. Use `/plugin` to confirm availability and troubleshoot. On Windows use the real absolute path and quote paths containing spaces. Restart or reload plugins if requested by the host.

For versions with marketplace support that require two steps, run these commands in Claude Code:

```text
/plugin marketplace add raager09/rstack
/plugin install rstack@rstack-marketplace
```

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

To install just the portable router with the optional Skills CLI, run `npx skills add raager09/rstack --skill rstack`. The tested CLI version (`skills@1.10.1`) requires Node.js 22.20.0 or later. The Python installer above works without Node.js.

Use the portable `skills/rstack` directory (copy it under the host's documented skills directory, with references intact). Native subagents, slash commands, and implicit invocation are host-specific. Do not assume compatibility with an untested host. See [Agent Skills specification](https://agentskills.io/specification).

## Optional Mobbin

The provider remains opt-in and separate. Follow [Mobbin setup](skills/rstack/references/MOBBIN-PRO.md), with your own authorized account. The plugin does not configure or call a remote MCP on installation. Review existing configuration before adding anything.

## Verify

Run `python scripts/validate.py`, `python scripts/validate_release.py`, and `python -m unittest discover -s tests -v`. Run the host's own validation, verify command discovery and try the smoke prompts in [agent scenarios](docs/host-testing.md). Local structural tests do not establish runtime compatibility or visual quality.
