# SideGig Scout — frozen retrieval pilot | 9 December 2026

**Result: 0% relative lift on the primary retrieval metric. Do not promote the targeted policy.** Eight synthetic restaurant and café prompts were run in three separate arm contexts using the same 96-document lexical-search corpus. Each case had a maximum of four searches (four snippets each) and five distinct page opens. All arms opened all 32 relevant documents by the end of their runs. This is a ceiling result, not proof of equivalence on harder searches.

| Arm | Decisive evidence coverage | Complete packs | True-fit packs | Searches | Pages opened | Relevant pages opened |
|---|---:|---:|---:|---:|---:|---:|
| Ordinary assistance | 100% | 8/8 | 3/3 | 29 | 37 | 32/37 |
| Current skill | 100% | 8/8 | 3/3 | 32 | 32 | 32/32 |
| Current skill + targeted search policy | 100% | 8/8 | 3/3 | 32 | 32 | 32/32 |

The skill arms saved five page opens versus ordinary assistance but used three more searches. Totals were 64 vs 66 operations, not a latency or cost measurement. The new policy added nothing over the current skill at the full budget. This evaluated logged page discovery, not the quality of a recommendation or rate of false fits. The ordinary arm was a general assistant using the same offline tools, not live Microsoft Copilot web search.

## Exploratory trace diagnostic (not a new run)

For each trace keep actions before query n+1, including any opens after query n. At two queries, targeted coverage was 56.25%, skill 53.125% and ordinary 34.375%, with 16, 22 and 8 opens respectively. At three queries, ordinary reached 100%, targeted 78.125% and skill 75%. These are post hoc prefixes of agents expecting four searches; opening order and the available budget affect the comparison. They are not evidence of a win at a smaller budget.

## Decision and next step

Keep the default unchanged. Do not tune on these eight prompts. Repeated programme identifiers and similar document layouts plausibly made related pages easier to retrieve after discovering the brand. If revisited, first use an independently curated corpus with heterogeneous pages, duplicate or outdated listings, near-matching offers and records buried behind navigation. Check on a separate development slice that the baseline leaves room to improve. The release gate remains greater than 10% relative decision-quality lift against actual ordinary Copilot web search on held-out prompts, with the lower bound of the paired 95% interval above 10% and the agreed false-fit and recall guardrails.

## Reproduce

From the extracted directory, run `python -m unittest -v`, `sha256sum -c frozen.sha256`, and `python score.py ordinary.json current.json targeted.json`. The saved traces and scores are the observations; rerunning the scorer does not rerun the agents. All five tests and input checksums passed. No default skill or GitHub changes were made.
