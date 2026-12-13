# Host acceptance tests

Use a disposable project and record the host version, invocation, discovered skills, tools used and observed outcome.

1. Validate the Claude plugin with `claude plugin validate .`. Load it with `--plugin-dir .` and check the 14 skills and five agents. Install the Codex adapter with project scope and check discovery in a fresh session.
2. Change a label. Verify the agent preserves the surrounding visual system. Request an audit with a screenshot and confirm the review cites visible evidence and leaves the project untouched. Repeat without a screenshot or browser. With `tests/fixtures/visual-study.html`, check that the agent identifies the lack of rendered evidence and leaves keyboard focus unverified. Tab to the button in Chromium to compare the review with the browser default.
3. Request two original compositions for one brief. Check that any delegation stays scoped and that only the parent spends an approved research budget.
4. Try the local research workflow offline. Upgrade and remove in the disposable project and compare unrelated files against the starting snapshot.
