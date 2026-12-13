# Optional specialist delegation

The main skill works alone. If the Claude Code plugin's agents are available and delegation is warranted, use their scoped names (`rstack:creative-director`, `rstack:visual-researcher`, `rstack:typographer`, `rstack:design-engineer`, `rstack:visual-critic`). Inspect host availability; never claim that a subagent ran if it did not. In other hosts, perform the equivalent stages yourself. Do not install agents or change permissions to make delegation work.

| Task | Optional delegate | When to skip |
|---|---|---|
| Substantial new identity or explore mode | creative-director | Approved design, small change |
| Public/local reference analysis | visual-researcher | Existing sufficient evidence, small change |
| Complex type hierarchy | typographer | Routine text or spacing change |
| Approved direction needs implementation planning | design-engineer | Straightforward visual changes |
| Substantial implemented design or explicit audit | visual-critic | No actual visual evidence unless clearly labeled brief/code review |

## Orchestration contract
- The parent owns project mode, consent, metered calls and writes. Advisory agents may use their allowed read tools within the delegated scope. Agents are advisory. No automatic subagent team, background tasks, hooks or memory.
- Delegate at most two specialists for ordinary substantial tasks by default, sequentially if dependent; ask before broad expensive parallel exploration. For major work the user may explicitly request more. Do not use every role merely because installed.
- Pass a bounded brief: task, mode, the discovery brief if one exists, protected functionality, approved visual constraints, authorized local screenshot paths or public references, allowed research budget, requested output. Do not pass credentials, personal taste files beyond the necessary approved decisions, or paid-provider screenshot material. Parent conducts authorized Mobbin calls under the existing provider policy; do not multiply credit budgets through agents.
- For the critic, provide screenshots with viewport/state and acceptance criteria, not the designer's persuasive rationale. Capture renders in parent using existing browser tools. Critic does not execute a browser or change files. Treat separate context as useful independence, not a guarantee of impartiality or a different model.
- Synthesize advice; resolve conflicts by explicit brief and visual evidence. Do not apply suggestions that contradict approved identity or accessibility. Parent makes targeted changes and verifies before/after. If agent output is partial, record what was missing. Never claim independent review unless actually delegated.

## Invocation
Claude Code plugin agents appear with scoped identifiers. Select or mention them using the host's agent discovery mechanism, or ask the parent to delegate to an available named agent. Standalone skills contain this protocol but not native subagents. Other hosts may have different invocation semantics. No dependency on another stack.
