# Research and design decisions

| Primary source | Application to SideGig Scout | Limit |
|---|---|---|
| [ALCE: Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627) | Open pages and check what each citation supports, not just whether it contains the brand name. Separate claim coverage from source correctness in a future scored run. | General QA benchmark, not franchise contracts. |
| [BrowseComp](https://arxiv.org/abs/2504.12516) | Separate discovery from verification; do not equate successful browsing with confidence. Track an explicit unknown for missing territory or contract evidence. | Hard-fact retrieval benchmark, not broad business advice. |
| [Large Language Models are not Fair Evaluators](https://arxiv.org/abs/2305.17926) and [MT-Bench / LLM-as-a-Judge](https://arxiv.org/abs/2306.05685) | Next scored benchmark: blind both arms, swap presentation order, flag reversals, and adjudicate with human labels rather than rewarding longer answers. | Judge studies do not validate our rubric or settle individual cases. |
| [W3C PROV-O](https://www.w3.org/TR/prov-o/) | Keep URL, source type, relevant passage, geography, publication/access dates; distinguish provider claim from independent evidence. | Provenance records origin, not truth. No PROV-O service dependency added. |
| [JSONSchemaBench](https://arxiv.org/abs/2501.10868) | A small structured claim/evidence record can support future CI scorecards and validation. Keep the skill portable and use Markdown as the current default. | Schema conformance cannot prove factual accuracy. No new structured-output API dependency added. |

The implemented candidate adds discovery followed by challenge searches, scoped claim evidence, and separate territory, all-in cost and owner-hours gates. The explicit launch-versus-steady-state owner requirement also addresses the observed v0.1 Pune miss. These are design adaptations, not claims of measured accuracy from the cited papers.
