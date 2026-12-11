# rstack / bench

A paired visual benchmark for static HTML designs. All 12 briefs are fictional. Core skill installation does not require this tool.

## Manual comparison

1. Run `python -m evals.bench list` to inspect briefs.
2. Run `python -m evals.bench prepare ../my-run --task infrastructure --trials 3 --model MODEL_ID` to create fresh pairs and identical prompt files. Record exact model/version, tools, budgets, sampling and run order separately. Use clean sessions with the same settings; disable unrelated skills and personal/project preferences in both. Enable only rstack in the experimental arm. Do not use paid Mobbin content in benchmarks. This runner does not enforce host isolation.
3. Generate static HTML in each host, using the identical `prompt.txt` from each pair. Save separately, then import with `python -m evals.bench import ../my-run infrastructure-01 baseline baseline.html` and the same command using `rstack` and the experimental HTML. No existing outputs are overwritten. Use only trusted original HTML.
4. Install Python Playwright and Chromium explicitly if desired (`python -m pip install playwright` then `python -m playwright install chromium`). Run `python -m evals.bench render ../my-run`. Use `--chromium PATH` for system Chromium. JavaScript and network are disabled; captures retain the 900px measurement viewport. Use `--retry-failed` before preparing the review packet to retry interrupted arms. These are visual-only static screens, not functional UI or a complete accessibility audit.
5. Run `python -m evals.bench blind ../my-run`. Give only `review/` to an independent reviewer (not the private key or the run directory). Rate each criterion 1–5 using the prompt and four viewport images; null for incomplete. Keep reviewer identity and conditions separately. Use an explicit seed only to reproduce fixture assignments. Multiple reviewers need separate copies/runs; no automatic reviewer aggregation.
6. Copy the completed ratings into `review/ratings.json`, then run `python -m evals.bench report ../my-run`. Reports are write-once. JSON shows measurements and complete paired score deltas; HTML shows desktop/mobile screenshots. Missing/failed cases remain visible, not scored. For a new report, use a fresh copy and remove only the old report files deliberately.

## Rubric

Score against the task, not a favorite aesthetic. 1 = substantial weaknesses; 3 = adequate and coherent; 5 = unusually strong and appropriate. Give specific evidence in separate review notes. Weights: art direction 15, typography 15, composition 15, originality 15, hierarchy 10, color/contrast 10, consistency 5, interaction appearance 5, responsive design 5, readability 5. Interaction appearance is not functional interaction testing. Automated metrics (overflow, broken images, capture truncation) are reported separately. No scores are invented or inferred from these metrics. Report failures and completed-pair denominators alongside any mean. Do not present a small sample as a general result.

## Offline fixture demo

`python -m evals.bench fixture ../fixture-run` creates two hand-authored pairs. Run render, blind and report as above. Fixture arm names are pipeline labels only, not evidence of generation by either agent. Fixtures are deliberately simple and do not fulfill every brief detail. No real model runs, automated model judge, live CLI adapters or benchmark claims are included. Keep private screenshots and ratings out of public releases by default.
