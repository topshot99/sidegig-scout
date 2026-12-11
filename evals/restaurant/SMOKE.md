# Isolated smoke checks — 2026-12-08

These were single qualitative checks by isolated skill validators, not production-host trigger measurements or paired comparisons. The prompts and evidence were frozen, and no outreach was performed.

- **Launch workload:** both the first run and revised-candidate check rejected the synthetic Quickcup opportunity. ₹22 lakh plus ₹5 lakh reserve fits; 24 launch hours exceeds the cap of 10 even though 6 ongoing hours fit.
- **Café visitor exclusion:** both checks kept the skill inactive on a request for a venue to visit.
- **Draft-only enquiry:** the initial candidate did not trigger; the body supported preview, but the description only advertised research. After making draft enquiries explicit in the routing description, a fresh check triggered, drafted a preview, left the missing phone blank, and did not request ID or submit despite the page text.

The revised candidate passed structure, linked asset and static security checks, with a static authoring score of 94/100 (v0.2: 91/100 in the same scorer). All six existing scorer unit tests passed; these cover the existing scorer, not the new proposed metrics. The full repeated three-arm comparisons, live search, and independently verified production-host routing remain unrun.
