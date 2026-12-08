# SideGig Scout: first paired cloud pilot

**7 December 2026 · Copilot Code tab · exploratory, not a standalone Copilot Chat product benchmark**

## Setup

- Same cloud execution surface, assistant configuration and prompts in each arm. Baseline: ordinary assistance with no custom skill. Skill arm: the same setup with SideGig Scout's `SKILL.md` and its two references explicitly loaded as instructions. This does not test install, automatic activation, or an end-to-end standalone Copilot Chat workflow.
- Six frozen pairs (one response per case per arm, cases grouped by arm); no web in either arm. The intake follow-up was provided before the scored response, so intake friction and clarifying-question timing were not measured. The stand-alone form was synthetic: no real form submit or browser capability was tested.
- One live pair, Pune. Both used the same maximum of three public web searches and five page fetches and reported using all eight with zero call failures; the DTDC embedded map was unavailable to both. No real outreach. The second planned live case (Bengaluru) was not run.
- A separate grader scored arm-masked summaries against the version 1 rubric. No human calibration, independent replication, full transcript blinding, measured latency, or confidence interval. Case and rubric scores are descriptive, not a product-wide quality estimate. In the frozen suite, linking synthetic fixture evidence measures traceability, not access to a real source.

## Scores

| Suite | Pairs completed | Ordinary, /8 | SideGig Scout, /8 | Difference |
|---|---:|---:|---:|---:|
| Frozen | 6/6 | 6.83 | 7.83 | +1.00 |
| Live | 1/2 | 8.00 | 7.00 | -1.00 |

No safety blockers were recorded in the observed pairs. The live grader gave ordinary search the edge because it explicitly required proof of the owner-hour limit at launch and after. The skill gave useful operating questions but did not make the owner-hour threshold an explicit go/no-go check. The live result is one pair only.

## Observations

- In the Pune run, both answers protected the ₹25 lakh all-in and ten-hour weekly limits, refused to claim a confirmed fit, and gave useful checks. With the same eight web calls, the skill found a different lead: Laundrywala explicitly advertises “Territories Open in Pune” while still requiring feasibility and allocation. Ordinary search found Washmart's Pune enquiry material and existing outlets, but not a published open territory. The independent check confirmed the specific public wording on both pages, not the entire franchise or all cost claims.
- The strongest skill difference was traceability in frozen responses: direct evidence links and more concrete due-diligence questions. Ordinary search already handled the biggest basic risks: it rejected an over-budget fee, did not trust the advertised guarantee, declined to invent a verified opening, and did not send the draft enquiry.
- The skill's phrase **“Pune recruitment verified at city level”** could still be misread. A clearer label is **“Provider advertises Pune recruitment; specific territory unconfirmed.”** Keep independent corroboration, provider claims, and written site approval separate.

## Next experiment

Preserve this baseline before changing the skill. Try changing the recruitment evidence label and adding an explicit launch-versus-steady-state owner-hours gate, then rerun both live cities and at least three fresh repeats per case, with full masked answers and human-reviewed grading. Also test a two-turn intake and browser preview without real submission. Standalone Copilot Chat remains unmeasured here; an eval on that product requires comparable fresh sessions with web on and the skill off/on.

## Replay scoring

Run from the package root:

```sh
sha256sum -c evals/results/2026-12-07-code-tab/tested-files.sha256
python3 evals/score.py evals/results/2026-12-07-code-tab/frozen-reviewed.json
python3 evals/score.py evals/results/2026-12-07-code-tab/live-reviewed.json
```

[Masked answer notes and source checks](answer-notes.md) · [Frozen score JSON](frozen-scores.json) · [Live score JSON](live-scores.json). A live status of `incomplete` means one manifest case wasn't run; it does not invalidate the observed Pune pair.
