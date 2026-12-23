# SideGig Scout — café & restaurant franchises

Find a café or restaurant franchise in India that fits your city, all-in budget and weekly hours. SideGig Scout starts from a dated list of verified brands and known traps, sweeps your city for chains already trading there, checks each brand's official franchise page, and sorts leads into **Good fit**, **Possible** and **Rejected**. Every Good fit passes a fit gate: the brand's city list, your format, all-in cost (fee + GST + rent deposit + fit-out + working capital) and owner-presence rules. Young or unverifiable brands and "assured return" investor schemes are flagged, never recommended. Enquiries are drafted, never sent automatically.

## Try it
Install/import the `sidegig-scout/` directory with your host's Agent Skills workflow (keep `references/`).

Example: "I live in Pune, have ₹8 lakh and 40 hours a week, and want an owner-run chai kiosk. Which franchises should I look at?"

Needs web access. Not financial, legal or tax advice.

## Benchmark
[Café & restaurant loop, 22 December 2026](evals/results/2026-12-22-cafe-loop/REPORT.md) — 8 held-out cities, answer key built independently, blind judging of anything outside the key:

| | Verified fits recommended | Traps recommended | Precision |
|---|---|---|---|
| Plain web search (2 runs) | 4, 5 | 2, 5 | 0.83, 0.72 |
| SideGig Scout v0.9 (1 run) | **7** | **0** | **1.00** |

One run of v0.9; see the report for limits and [evals/README.md](evals/README.md) to reproduce or extend. The earlier all-sector skill, synthetic pilots and `experimental/` candidate were retired (they remain in git history).

Released under Apache-2.0; see [LICENSE](LICENSE).
