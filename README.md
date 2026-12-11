# SideGig Scout

Find a franchise or side business that fits your city, total budget, and actual time commitment. SideGig Scout separates confirmed territory openings from leads, compares owner workload and all-in costs, and helps you check advertised returns and prepare enquiries without automatically sending them.

## Try it

Install/import the `sidegig-scout/` directory using your host's supported Agent Skills workflow. If the host accepts only ZIP uploads, zip the directory with `sidegig-scout/SKILL.md` at that relative path. Preserve `references/`. Exact install and browser support varies by host and account; this repository does not establish end-to-end compatibility with any particular Copilot or Claude build. In a host without skill support, you can review the workflow manually, but that is not a skill benchmark run.

Example: “I have ₹20 lakh all-in and five hours a week in Pune. I’m open to franchises or other side businesses. Compare models before brands.”

Web access is needed for current brand and territory research. Without a browser the skill can provide an official form link and draft answers, but cannot fill or submit it. The skill does not give financial, legal, or tax advice or execute investments.

## Benchmarks

**First cloud pilot:** [Code-tab paired evaluation, 7 December 2026](evals/results/2026-12-07-code-tab/REPORT.md). This compares ordinary search and answers with SideGig Scout instructions in isolated runs, not the standalone Copilot Chat or Claude products. See [eval protocol](evals/README.md) for the paired comparison and [case manifest](evals/cases.json) for frozen examples and a live starter case. The evaluator scores reviewed run records; it does not call either product or make up scores. Repository CI tests the scorer and checks local references; it is not a model benchmark.

Release plan: run frozen regressions on skill changes and publish a versioned report weekly and before releases after host access is configured. Preserve historical reports and disclose incomplete runs. Do not publish real enquiries, credentials, proprietary transcripts, or personal data.

Released under Apache-2.0; see [LICENSE](LICENSE).

## v0.2 candidate

See the [ten-search live pilot](evals/results/2026-12-07-ten-live/REPORT.md) and [research notes](evals/results/2026-12-07-ten-live/RESEARCH.md). The tested candidate is in `experimental/sidegig-scout/`; the default remains the v0.1 baseline. Install only one copy of the skill at a time.

## Café and restaurant experiments

The latest [experimental restaurant skill](evals/results/2026-12-08-restaurant-live/revision/sidegig-scout/SKILL.md) checks local availability, all-in capital, and launch versus ongoing owner hours. It ties costs and staffing to the exact format and ownership model. The default skill above is unchanged.

- [Restaurant live pilot](evals/results/2026-12-08-restaurant-live/REPORT.md) and [regression cases](evals/restaurant/README.md): three matched live searches; neither arm verified a full fit, and the results were mixed. The revision has targeted regression coverage, not a full live rerun.
- [Evidence-checking pilot](evals/results/2026-12-08-evidence-loop/README.md): 43/48 for ordinary assistance, 45/48 for the skill alone, 46/48 with the evidence-checking workflow across six synthetic cases. That last result is +6.98% relative to ordinary assistance under manual, unblinded grading.
- [Frozen retrieval pilot](evals/results/2026-12-09-retrieval/REPORT.md): ordinary assistance, the skill, and a targeted search policy all retrieved the decisive evidence in 8/8 synthetic cases. No retrieval lift was demonstrated.
- [Named-chain calibration](evals/results/2026-12-09-delhi-jaipur/REPORT.md): both arms missed an official store locator. Checking official locators earlier is the next experiment, not a shipped change.

None of these pilots establishes the release target: more than 10% relative decision-quality lift against regular Copilot web search on held-out cases.
