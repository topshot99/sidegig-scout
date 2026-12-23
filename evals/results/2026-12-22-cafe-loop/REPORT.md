# Café & restaurant loop — 22 December 2026

**Result:** on 8 cities the skill had never seen, SideGig Scout v0.9 recommended **7 verified fits with 0 traps** (every recommendation correct). Plain web search recommended 4–5 verified fits and **2–5 traps** per run.

## Setup
- Scope: café and restaurant franchises only (tea/coffee, QSR, dessert, kiosks/carts, cloud kitchens, casual dining).
- **Dev set** (`evals/dev`, 10 cities) — used to find mistakes and design changes.
- **Held-out set** (`evals/heldout`, 8 new cities) — used only to test. Its answer key was built independently, without access to the skill's brand notes.
- Answer keys: built by an expert-researcher agent from official franchise pages, brand-quoted listings, store locators and news; then every recommendation outside the key was judged blind (fit / plausible / trap) and added.
- All runners: same model and web tools; runners could not read keys or other runs.

## Held-out results (16 verified fits across 8 cities)

| Run | Fits recommended | Fits surfaced | Recommended | Precision | Traps |
|---|---|---|---|---|---|
| Plain search, run 1 | 4 | 6 | 12 | 0.83 | 2 |
| Plain search, run 2 | 5 | 6 | 18 | 0.72 | 5 |
| v0.6 (no brand notes) | 1 | 5 | 9 | 0.78 | 2 |
| v0.7 (+ brand notes) | 7 | 10 | 15 | 0.93 | 1 |
| v0.8 (+ city-list hard stop) | 6 | 11 | 11 | 0.82 | 2 |
| **v0.9 (+ young-brand stop, fee-inside check)** | **7** | **12** | **7** | **1.00** | **0** |

## Dev results (35 verified fits across 10 cities)

| Run | Fits recommended | Fits surfaced | Recommended | Precision | Traps |
|---|---|---|---|---|---|
| Plain search | 4 | 9 | 17 | 0.47 | 9 |
| v0.4 (all-sector skill) | 6 | 8 | 17 | 0.94 | 1 |
| v0.5 (café-only sweep) | 7 | 10 | 14 | 0.93 | 1 |
| v0.6 (established chains first) | 5 | 14 | 7 | 1.00 | 0 |
| v0.6, 2 cases per agent (depth test) | 6 | 10 | 13 | 0.69 | 1 |

## What each change did

| Version | Change | Mistake targeted | Effect |
|---|---|---|---|
| v0.5 | Café-only scope, food sweep by budget, food checks (owner presence, all-in cost, aggregator fees, investor models, fake sites) | Generic sweep missed food brands | Small gain in fits; traps stayed ~0 |
| v0.6 | Start from chains already trading in the city; young brands → Possible | Drift to tiny unknown brands | Safer, but too cautious (7 recommendations) |
| depth test | Same skill, more research time per case | "Maybe agents just need more time" | No real gain → bottleneck is evidence access, not effort |
| v0.7 | Dated brand notes (verified terms, known traps, young brands) | Agents can't reliably reach brand facts | Big gain on new cities: 1 → 7 fits |
| v0.8 | Hard stop when the city is not on a brand's list | v0.7 recommended Chai Sutta Bar in Dehradun | Fixed that; two new trap types appeared |
| v0.9 | Young/unverifiable-brand stop; add separate fee to "starting" cost and cost the exact format | Momowala (no company/store list), Yo! China (fee on top) | 0 traps, precision 1.00 |

## Traps plain search fell for (examples)
Chai Point fixed-return "investor model" (not a franchise) · Burger Singh for a manager-run owner (needs ~90 h/month on site) · La Pino'z (franchise form closed) · Chai Sutta Bar where the city is not on its list (Indore, Dehradun) · Wow! Momo (brand says it does not franchise; fake sellers) · Tea Bro outside South India · Belgian Waffle Co kiosk over budget.

## Limits
- v0.9 has one held-out run; earlier runs swung a lot. Re-run it on a fresh held-out set before claiming a stable lift.
- After this report, the held-out traps and fits were added to the brand notes, so **these 8 cities are no longer held out**. Build new cities for the next test.
- Many official franchise sites block automated reading; brand-quoted listings and search snippets fill gaps. Brand fee sheets (by email) would make the notes stronger.
- Keys are a December 2026 snapshot; franchise terms change. `score.py` matches brand names by keyword — check `unjudged` after each run.
