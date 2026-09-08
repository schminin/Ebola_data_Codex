# 2026-09-08 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope, timing, and reported-count arithmetic

- **Forecast date:** 2026-09-08, the supplied UTC run date.
- **Meaning:** a nowcast of permanent non-ascertainment at the count anchor—not a projection of infections, deaths, transmission, spillover, or ordinary late-report backfill.
- **Included countries:** DRC and Uganda, as specified in the task. DRC has ongoing reported transmission at its anchor. Uganda is included as the task-specified cross-border affected country; the repository records its reported episode as ended on 28 July, so its estimate applies to the final reported episode rather than asserting ongoing Ugandan transmission.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` describes medical-evacuation/imported episodes without reported national onward transmission, so they are not affected countries for this output.

The latest DRC authoritative national series is `data/processed/DRC_numerical_data_daily.csv`, with provenance and date confirmation in `data/processed/DRC_numerical_data_daily_metadata.json`: **6,604 confirmed cases and 3,175 confirmed deaths as of 2026-09-05**. Hand calculation: `3,175 / 6,604 = 0.48077`, an observed confirmed-case fatality ratio (CFR) of **48.1%**.

Uganda's latest national dashboard snapshot is `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, corroborated by `data/processed/uganda/numerical_data_uganda_cases.csv` and its metadata: **20 confirmed cases and two deaths as of 2026-07-28**. Hand calculation: `2 / 20 = 0.100`, an observed CFR of **10.0%**. This older country-specific anchor is retained rather than falsely treating Uganda as observed through the DRC's September anchor.

## Evidence reviewed and use

I read the current numerical series and metadata; `data/{context,spread,npi,pharma}-summaries/*summary.json`; `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`; `data/processed/README_bdbv2026_mobility_data.md`; the mobility manifest and the cross-border passenger README/vector; and the mounted 2026-09-01 companion reasoning and forecast only as a prior for comparison, not as a source to copy.

The NPI and pharmaceutical summaries describe response activity and do not provide a defensible denominator for permanent ascertainment, so no activity count was converted into reporting completeness. The mobility review says the products are partial and should not be treated as exhaustive surveillance. The seven-point Uganda-entry extract is a residual-uncertainty signal only: `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357` mean daily passengers in `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`. Its README says it is a static, incomplete set of Uganda-entry observations, with only one to four contributing sitreps per point.

**Applied benchmark (uncertain; repository-cited):** `data/web_research/flexible_summary.json` records historical BDBV CFR of **25–51%**, with a 25–50% CDC-cited range. It is used only as a case/death coherence check; it is not converted mechanically into an ascertainment multiplier.

For each country and metric I elicited five reporting-rate quantiles, `r = reported / true`, in the order `[p05, p25, p50, p75, p95]`. This is structured triangulation of signals with incompatible denominators, not a statistical capture–recapture estimate. The CSV derives `underreporting_rate = 1-r` and `underreporting_factor = 1/r` exactly, reversing interval bounds where required by the monotone transforms.

## Signals and distributions

### DRC cases

1. Direct scale evidence is strongest: `data/web_research/other_findings_summary.json` records a WHO Director-General warning (reported 25 July) that actual cases could be more than double government figures, and a WHO estimate (reported 22 July) of **two to four times** official figures. This places a substantial case deficit at the centre of the distribution, while not establishing an exact current factor.
2. Contact and detection gaps push reporting downward: `data/web_research/effectiveness_summary.json` records roughly **97,000** contacts expected, about **10,000** identified and **8,500** actively followed; it also reports that 60–70% of new cases arose in communities. The same file records 75% national and 59% Ituri follow-up in August against a cited 95% target, and that nine in ten admissions at a Bunia centre were not on prior contact lists. `data/context-summaries/context_summary.json` documents continuing incomplete and sometimes missing health-zone reporting, including Bas-Uele follow-up of only 70.4% on 5 September.
3. Access and care-seeking mechanisms widen the lower tail: the context summary records insecurity limiting surveillance access, refusals of isolation, escapes from care, and ongoing screening refusal. Its 5 September record includes **19** isolation refusals in Ituri and **30** bodies that could not be swabbed because of resistance. Recent `acceptance_summary.json` and `effectiveness_summary.json` records add community opposition to a Tshopo contact investigation and an interrupted funeral-response operation after an attack.
4. Count harmonisation is uncertainty, not automatically permanent undercount: `data/context-summaries/context_summary.json` records continuing national–provincial reconciliation, incomplete recent epidemiological weeks, and internal inconsistencies. This prevents treating all upward revisions as missed permanent cases.
5. CFR direction/check: 48.1% lies within the broad 25–51% historical range, so CFR alone does not demand a larger case factor; the direct scale and surveillance signals are weighted more heavily.

Combined case reporting-rate quantiles: **[0.110, 0.170, 0.260, 0.370, 0.490]**. Median factor arithmetic: `1 / 0.260 = 3.84615`, reported as **3.85**. Implied median corrected total for context only: `6,604 / 0.260 = 25,400` cases.

### DRC deaths

1. Death capture is impaired but deaths are more visible than non-fatal infection. The context summary records **57** hospital deaths plus **45** previously unnotified community deaths found in early Mongbwalu record/community review. It further records community-death shares commonly around two-thirds in daily reports and, at the current anchor, 30 bodies in Ituri that could not be swabbed because of resistance. These support a substantial permanent death deficit.
2. Unsafe-burial resistance, attacks, security restrictions, and the non-functional control points described in `data/context-summaries/context_summary.json` directly reduce opportunities to identify, sample, and record community deaths. The recent AP-derived effectiveness record documents interruption of a funeral-response operation, but does not quantify its wider effect; it therefore broadens uncertainty rather than setting a multiplier.
3. The same contact, access, reporting-completeness and reconciliation issues apply to death ascertainment. They do not imply the same reporting rate as cases, because deaths generate stronger community and facility signals; the central death rate is therefore above the central case rate.
4. Paired CFR coherence check: median implied deaths are `3,175 / 0.330 = 9,621.21`; median implied cases are `6,604 / 0.260 = 25,400`. Hence implied CFR is `9,621.21 / 25,400 = 0.37879` = **37.9%**, within the repository-cited historical 25–51% range. This is a check, not a fitted target.

Combined death reporting-rate quantiles: **[0.150, 0.220, 0.330, 0.460, 0.580]**. Median factor: `1 / 0.330 = 3.03030`, reported as **3.03**. Implied median corrected total for context only: **9,621** deaths (rounded).

### Uganda cases

1. The final national snapshot reports 20 cases, two deaths, 18 recoveries, **831** contacts listed, **821** completing 21-day follow-up, and zero active contacts (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).
2. `data/spread-summaries/spread_summary.json` records no new confirmed case after 22 June and the 28 July national end declaration. `data/web_research/acceptance_summary.json` records the official statement that all confirmed cases were epidemiologically linked, transmission chains were reconstructed, and identified contacts were placed in institutional quarantine. `data/web_research/effectiveness_summary.json` separately attributes the outcome to early detection, contact follow-up, strengthened surveillance, and community cooperation. These are strong completeness signals, not proof of perfect ascertainment.
3. The lower tail remains because the count is small, unofficial/porous crossings are documented, and the available cross-border movement extraction is incomplete. The observed 10.0% CFR is based on two deaths and is not a case multiplier.

Combined case reporting-rate quantiles: **[0.620, 0.760, 0.870, 0.940, 0.980]**. Median factor: `1 / 0.870 = 1.14943`, reported as **1.15**. Implied median corrected total for context only: `20 / 0.870 = 22.99`, about **23** cases.

### Uganda deaths

Deaths share the linkage, follow-up and interruption evidence, hence high central completeness. However, with only two reported deaths, discreteness dominates the uncertainty and deaths outside detected cross-border chains cannot be excluded by the incomplete points-of-entry data. No available source justifies perfect reporting or a mechanical CFR-based factor.

Combined death reporting-rate quantiles: **[0.500, 0.700, 0.860, 0.950, 0.990]**. Median factor: `1 / 0.860 = 1.16279`, reported as **1.16**. Implied median corrected total for context only: `2 / 0.860 = 2.33` deaths.

## Self-check

`forecasts/underreporting/2026-09-08.csv` has the exact requested header, no horizon columns, and **12 rows**: six per country. Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least one. Each country-metric uses exact quantile transforms before rounding: for example, DRC cases `r=0.260` maps to `1-r=0.740` and `1/r=3.85`; reporting p95 0.490 maps to underreporting/factor p05 0.510/2.04. All rows satisfy `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.

The DRC differences by metric follow the evidence that severe outcomes are more visible but community deaths remain demonstrably missed; the Uganda differences chiefly reflect its tiny death denominator. The principal residual uncertainty is separation of permanent non-ascertainment from late confirmation and reconciliation, especially in DRC; this output intentionally estimates only the former at the stated anchors.
