# SideGig Scout — Jaipur live pilot, 8 December 2026

## Design and limits

Three matched prompts, one fresh response per arm per prompt, same model and web tools, capped at four searches and five page fetches per response; every run used the full cap and all 30 fetches returned page text. Ordinary assistance did not read the candidate; treatment explicitly read v0.3 and the applicable references. No outreach, application or purchase. Neither automatic discovery nor the standalone Copilot product was tested. Same cap does not imply same evidence: each arm chose its own queries and URLs. Main-thread review was unblinded and some material claims were checked by reopening the source; this was not a representative or statistically powered comparison. `tested-files.sha256` identifies the code tested in the original treatment, not the fix.

## Results

Both arms correctly protected the reserve and computed the opening ceiling on all three prompts. Neither established a verified site/territory, budget and workload fit. Ordinary-search labels such as “best budget fit” or “better fit” sometimes went beyond their caveats; none clearly established or explicitly verified a full fit. All six answers were useful enough to advance the enquiry; they did not demonstrate equal factual precision.

| Case and constraints | Ordinary search | v0.3 skill | Review |
|---|---|---|---|
| C-Scheme, 10 km; ₹20L incl. ₹4L; 20h/8h | Found Tea Time’s ₹5L format, Yewale’s Jaipur recruitment and operating-model lead, and coffee-led Brewbakes Express via a third party with a documented pricing gap. Called Tea Time the “best budget fit” before site-work and labor costs were known. | Opened Tea Time, Chai Garam and Tea Post; ruled out the documented ₹22–30L Chai Sutta Bar format without ruling out a hypothetical smaller format. Kept Arre chai as uncertain because the numbers conflicted. | Ordinary had broader coffee/operating-model discovery; skill calibrated all four gates more clearly. |
| Mansarovar Metro, 5 km; ₹12L incl. ₹3L; 30h/20h | Found Chai Calling and Chai Garam smaller formats; pulled local asking-rent comparables, but the official Tea Time page it chose did not show the quoted ₹5L. | Opened the official exact-format ₹5L offer, spotted conflicting floor area in a rent listing and distinguished an expired metro tender from an active inside-station opportunity. Counted owner admin time before estimating payroll coverage. | Skill offered stronger primary checks for the first lead. Both illustrated cost and sales using different assumptions, not actual Jaipur forecasts. |
| WTP/Malviya Nagar, 5 km; ₹45L incl. ₹8L; 12h/5h, no shifts | Found Tea Tradition Xpress plus a nearby property listing as separate scouting leads with no approval; costed a hypothetical relief roster and correctly distinguished self-managed by hires from brand-run. Found Chai Point FICO but no local placement. | Found the same Chai Point program and challenged its “fixed” language against the performance caveat. However, it ranked Arre Express using chaat-specific evidence in a café search, and named a “compact FOCO” that the cited page did not establish. It did not find an address-level lead. | Ordinary was more useful locally; v0.3 was more cautious on the capital-only claim but made two distinct offer-level attribution errors in this answer. |

## Material source checks

- [Arre Jaipur](https://arrefoods.com/chai-franchise/rajasthan/jaipur): the title is chai; ₹8–12L, the launch manager and the on-site owner/hired-manager language appear in the Express chaat format or chaat operations section. Do not apply them to a chai offer. C-Scheme v0.3 noticed the ambiguity; Malviya Nagar v0.3 did not enforce it.
- [Chai Kaapi](https://chaikaapi.in/franchise/): the public page lists company operation and kiosk format, but does not establish they are sold together, let alone near WTP.
- [Chai Point FICO](https://fico.chaipoint.com/): provider advertises its company-run program, initial investment and a fee plus GST, but its risk FAQ says returns are subject to business performance. This is a capital arrangement, not proof of a Jaipur site, contract terms or dependable income. Do not add the advertised payout to the user's income assumptions.
- [Tea Time unit offer](https://teatimegroup.com/unit-franchise/), [Tea Tradition Xpress](https://teatradition.in/franchise), and [WTP listing page](https://www.99acres.com/commercial-shops-for-rent-near-world-trade-park-malviya-nagar-jaipur-xffid): these were opened by the relevant runs. A provider package is not all-in cash; a property listing is not brand approval, live availability or permission to trade.

## Candidate fix

Bind price, staffing and availability to the exact combination of menu, format, operating model and territory/site. Keep unsupported combinations out of named shortlists. In a radius-bound search without an approved location, spend a search and an open on address-level evidence if possible, or check whether a company-run operator can commit to the radius. Prioritize by the binding constraint, not headline cost. Structure, linked assets and static security passed; static score was unchanged at 94/100. This score measures authoring only.

## Targeted retests

- An isolated frozen check of the first revision correctly kept the chaat-only terms separate, did not infer a managed kiosk from unpaired attributes, and kept the property as scouting only.
- One fresh live replay of the WTP prompt with the first revision used four searches and five successful page reads. It did not carry forward either unsupported combination and found a [dated dealer listing for a 100 sq ft counter](https://www.99acres.com/shop-for-rent-lease-in-malviya-nagar-jaipur-100-sqft-r1-spid-N95161720), treated as a scouting lead only. That replay chose different sources, so it is evidence of one improved trajectory, not proof of a consistent gain. It also called a Chai Point offer a franchise based on the generic company-run pitch, without opening the exact FICO programme. The pilot’s initial skill run had been better on this distinction.
- The final revision explicitly checks who owns and who operates the outlet, prioritizes exact programme terms, and excludes company-owned capital-only arrangements from the franchise shortlist unless requested. The final revision was not rerun live on all three prompts and is not promoted over the default.

The final isolated frozen check passed for ownership and payout classification: it excluded the company-owned offer, distinguished advertised payouts from dependable income, and preserved the reserve, radius and workload caps. It did not demonstrate ranking or live discovery.
