# SideGig Scout — controlled evidence-loop feasibility pilot

**Result: below the >10% bar.** Ordinary assistance scored 43/48 checks (89.6%), the current skill alone 45/48 (93.8%), and the runner-assisted arm 46/48 (95.8%). Runner vs ordinary: +6.25 percentage points, +6.98% relative. Runner vs skill alone: +1 check. All three identified both genuinely eligible focal offers and none recommended a false fit as verified. No product-release conclusion or confidence interval is justified.

This compared the same model on six synthetic, fixed-evidence cases, one batch per arm. It was not a live retrieval experiment, a standalone Copilot comparison, a held-out confirmation, or blinded human grading. Context and workflow differed by arm. Extractor and answer generations were separate; the verifier agent could not access the file in two attempts. The main assistant therefore manually reviewed all 24 claims and graded the outputs, aware of arm identity. The result is an agent-assisted offline replay, not an autonomous search runner.

## What moved the score

The runner always stated the exact protected-reserve-adjusted ceiling. The prose answers sometimes correctly computed total usage without explicitly stating that ceiling; that cost a point under the fixed rubric. Ordinary answers omitted useful follow-up on the two fits. The runner reproduced the main decisions but lost scope and actionability on the Fern Station example: the extractor used a brand-level offer label for a cart, the manual check withheld the ownership claim from that label, and the renderer suggested checking ownership rather than leading with exact format/site. Both prose arms explained the cart versus chaat distinction and the listing's limitations. A correct table is not a discovery gain.

## Reproduce in a cloud shell or locally

Python standard library only; no keys, package installs or web requests. Run from the extracted directory:

```sh
python -m unittest -v
python runner.py eval/cases.json eval/extracted.json
python runner.py eval/cases.json eval/extracted.json --reviews eval/reviews.json | python render.py
python score.py < eval/scoring.json
```

`runner.py` checks quote existence in opened pages, binds a review to the exact claim packet, returns unknown on missing or conflicting accepted observations, and computes fit gates. The reviewer is responsible for attributing scope, interpreting terms and qualifying workload/coverage. Intake values are model-extracted; the checker guards their types/ranges, not their semantic agreement with the prompt. The pilot assumes owned-outlet intent and is not a general or live engine. `eval/` holds actual outputs, provenance packets, review marks and results; `sidegig-scout/` is the unchanged skill used in the skill-only arm.

## Decision

Do not proceed to the larger live product comparison on this result. If revisited, target retrieval first: use a fixed searchable corpus with noisy distractors and competing local offers, with the same tool budget per arm. Test whether reserving calls for exact eligible sites and scoped evidence finds more useful leads, while keeping genuinely eligible offer recall and false fits as guardrails. Do not tune on the confirmation suite. An eventual product claim still needs ordinary Copilot web search as the actual live baseline and a paired 95% lower bound above 10% relative lift.
