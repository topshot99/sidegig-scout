# Evaluation protocol — café & restaurant franchises

Measures whether the skill recommends the **right café/restaurant franchises** for a real person and avoids **traps** (brands that would cost them money).

| Path | What it is |
|---|---|
| `dev/cases.json`, `dev/answer_key.json` | 10 cities used to find mistakes and design changes |
| `heldout/cases.json`, `heldout/answer_key.json` | 8 cities used only to test a change |
| `score.py` | Fits recommended, fits surfaced, traps, precision, unjudged picks |
| `results/2026-12-22-cafe-loop/` | Every run, every skill version tested, and `REPORT.md` |

## Loop
1. **Answer key** — an expert-researcher agent checks official franchise pages, brand-quoted listings, store locators and news per case: verified fits (with URLs), plausible, traps, must-mention warnings.
2. **Run** — plain web search and the skill answer the same cases with the same model. Runners cannot read keys. Each run writes `extract.json` (`recommended` = Good fit tier, `mentioned_unverified` = Possible tier).
3. **Score** — `python evals/score.py --set heldout <run_dir>`.
4. **Judge** — any recommended brand not in the key goes, unlabelled, to a blind judge agent (fit / plausible / trap); add verdicts to the key and re-score every run.
5. **Change one thing** aimed at the most common mistake type (missed fit, trap recommended, too cautious, wrong cost, wrong city, wrong format, young/unverifiable brand). Design on `dev`, test on `heldout`.
6. **Repeat** — run a version at least twice before calling it better.

## Rules
- Never put held-out answers into the skill before testing. After a held-out round is used to update the brand notes, build new held-out cities.
- Primary metric: traps recommended (lower is better). Then verified fits recommended, then precision.
- Refresh keys and brand notes every few months. A brand's emailed fee sheet is the strongest evidence; record the figure, date and "brand email" — never commit personal data or enquiries.
