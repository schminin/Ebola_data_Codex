# 2026-09-08 underreporting nowcast

## Scope, date, and anchors

This is a present-state nowcast of the permanent shortfall in cumulative reported **confirmed** totals, not an incidence forecast, a four-week forecast, a transmission/regime forecast, or an estimate of routine late-report backfill. `forecast_date` is the run-context date: **2026-09-08**.

The task-designated affected-country scope is **DRC and Uganda**, so both are included. DRC has ongoing reported transmission through the DRC anchor. Uganda is retained as the designated cross-border country even though the qualitative summary records no newer national count after 28 July and describes the recorded outbreak as declared over; its rows therefore describe the permanent undercount in that recorded national episode at its latest reliable anchor. France (an imported responder case with no secondary transmission) and Germany (a medically evacuated imported responder without local transmission) are excluded: they do not meet the reported-transmission scope.

**DRC anchor: 2026-09-05 — 6,604 cumulative confirmed cases and 3,175 cumulative confirmed deaths.** These paired national values are the last row of `data/processed/DRC_numerical_data_daily.csv` and are corroborated in `data/processed/DRC_numerical_data_daily_metadata.json`. Hand calculation of the apparent confirmed CFR is `3,175 / 6,604 = 0.480769...`, or **48.1%**.

**Uganda anchor: 2026-07-28 — 20 cumulative confirmed cases and 2 deaths.** The matching national snapshot is the final row of `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; the 20-case endpoint is also in `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`. Its recorded CFR is `2 / 20 = 0.100`, or **10.0%**. The same snapshot has 821 completed follow-ups among 831 listed contacts: `821 / 831 = 0.987966...`, or **98.8%**, and records 3,525 persons tested.

## Evidence used and method

I read the newest processed numerical files and metadata for both countries; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; and the available prior companion reasoning file, `reasoning/2026-09-01_underreporting_v2.md`. The latter was used only as a calibration check, not copied as evidence or output. From mixed-content summaries, I used only high-level surveillance, reporting, access, and mortality-ascertainment findings.

No repository file supplies a true Bundibugyo CFR benchmark. **Applied external benchmark: none.** Thus the observed CFRs are directional evidence only: the high DRC apparent CFR is compatible with missed less-severe infections, but it is not converted mechanically into a reporting rate.

For each country and metric I elicited one reporting-rate distribution, `r = reported / true`. I set its 5th/25th/50th/75th/95th percentiles from the joint direction and strength of the signals below, rather than averaging operational indicators that measure different stages of surveillance. In particular, contact follow-up among listed contacts and alert verification are not treated as case completeness; incomplete contact listing and alerts occurring outside the system make them upper-stage measures. The transformed quantities use tail reversal:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

## Signals, arithmetic, and elicited distributions

### DRC cases

* **Apparent CFR and early detection delay — lower case ascertainment.** The current reported CFR is 48.1% (`3,175 / 6,604`). `context_summary.json` documents delayed outbreak detection, with the suspected cluster predating notification and confirmation. With no in-repository expected-CFR benchmark, this supports lower ascertainment and uncertainty, not a numerical CFR correction.
* **Contact-listing and follow-up gaps — a strong lower-tail signal.** `context_summary.json` reports that about eight contacts were listed per confirmed case versus an expected 40–60 and cites Africa CDC's **12–18%** estimate of actual contact-tracing coverage; this is not itself `r`, but is evidence that the high follow-up percentage is conditioned on an incomplete list. On 5 September, national follow-up was **85.7%**, but was only **83.5%** in North Kivu, **70.4%** in Bas-Uele, **70.1%** in Haut-Uele, and **69.6%** in Tshopo, with insufficient dedicated teams cited in Bas-Uele.
* **Access, resistance, and count quality — lower central rate and wider interval.** The context and NPI summaries document intermittent reporting, incomplete point-of-entry coverage, insecurity and resistance that limit investigation and transfer, and disruption of burial and response activities. The spread summary records reconciliation/harmonisation changes; these are not counted as permanent missing cases, but make the separation from permanent under-ascertainment uncertain. At the current end of the reporting period, the context summary records 1,955 of 2,144 alerts verified on 4 September (`1,955 / 2,144 = 91.2%`), a positive downstream signal that keeps the upper tail well below certainty rather than making the central estimate equal to the much lower contact-coverage signal.

Combined DRC case reporting-rate quantiles (5th, 25th, 50th, 75th, 95th): **0.090, 0.160, 0.250, 0.370, 0.530**. Implied corrected totals for context only are: median `6,604 / 0.250 = 26,416`; 90% endpoints `6,604 / 0.530 = 12,460.4` and `6,604 / 0.090 = 73,377.8`. These are not count forecasts.

### DRC deaths

* **Community mortality — direct evidence of a death-ascertainment risk.** `spread_summary.json` reports 59 deaths on 6 July, **84.7%** of them community deaths; the implied community-death count is `0.847 × 59 = 49.973`, approximately 50. `context_summary.json` records 30 community deaths among 44 deaths on 3 August: `30 / 44 = 68.2%`; the source flags an internal 28-versus-30 discrepancy and labels the 30-of-44 figure 66.7%, so this is used as approximate magnitude only. The same summary cites WHO's finding that community deaths were about 60% of confirmed deaths during the preceding six weeks.
* **Unsafe/inaccessible deaths and shared surveillance gaps — lower death reporting.** The context summary documents bodies removed before assessment, community resistance, attacks or insecurity affecting burial teams, and at least one potential community death left unconfirmed after a response access failure. Contact, alert, reporting-completeness, and access gaps also apply to mortality surveillance.
* **Offsetting signal — deaths are more visible than non-severe infections once alerted.** The large recorded community-death share shows active death finding and supports a higher central reporting rate for deaths than for cases. It does not justify a narrow interval because a death missed before an alert or in an inaccessible/resistant location need never enter the confirmed series.

Combined DRC death reporting-rate quantiles: **0.140, 0.240, 0.380, 0.540, 0.700**. Implied corrected deaths for context only: median `3,175 / 0.380 = 8,355.3`; 90% endpoints `3,175 / 0.700 = 4,535.7` and `3,175 / 0.140 = 22,678.6`.

### Uganda cases

* **Strong recorded surveillance — high reporting.** The final Uganda snapshot records 831 listed contacts, 821 completed follow-up (`821 / 831 = 98.8%`), zero active contacts, 18 recoveries, and 3,525 tested persons. The spread summary records no newer Ugandan count after the recorded outbreak ended. Together these support much higher case ascertainment than DRC.
* **Residual blind spot and small denominator — no perfect reporting.** Completion applies only to listed contacts, and the 20-case total means an unobserved small cluster would materially change the reporting rate. Cross-border movement remains a surveillance concern in the DRC-focused summaries. Therefore the distribution retains a non-zero undercount and a substantial lower tail.

Combined Uganda case reporting-rate quantiles: **0.720, 0.830, 0.910, 0.960, 0.990**. Implied corrected cases for context only: median `20 / 0.910 = 22.0`; 90% endpoints `20 / 0.990 = 20.2` and `20 / 0.720 = 27.8`.

### Uganda deaths

* The same high follow-up among listed contacts, complete recorded outcome accounting (18 recoveries and 2 deaths out of 20), and the absence of newer reported counts support a slightly higher central death reporting rate than Uganda's case rate.
* The denominator is only two deaths. A single permanently missed death changes the completeness materially, and listed-contact follow-up is not proof of mortality completeness; this produces a lower reporting tail that is wider than for cases despite the higher median.

Combined Uganda death reporting-rate quantiles: **0.660, 0.810, 0.930, 0.980, 0.995**. Implied corrected deaths for context only: median `2 / 0.930 = 2.15`; 90% endpoints `2 / 0.995 = 2.01` and `2 / 0.660 = 3.03`.

## Output arithmetic and self-check

The CSV is `forecasts/underreporting/2026-09-08.csv`. It has the required header, no horizon columns, and 12 rows: six per country.

Selected hand checks of the monotone transforms:

* DRC cases: median underreporting is `1 - 0.250 = 0.750` and median factor is `1 / 0.250 = 4.00`; factor 90% interval is `1 / 0.530 = 1.89` to `1 / 0.090 = 11.11` after rounding.
* DRC deaths: median underreporting is `1 - 0.380 = 0.620` and median factor is `1 / 0.380 = 2.63`; factor 90% interval is `1 / 0.700 = 1.43` to `1 / 0.140 = 7.14`.
* Uganda cases: median underreporting is `1 - 0.910 = 0.090` and median factor is `1 / 0.910 = 1.10`; factor 90% interval is `1 / 0.990 = 1.01` to `1 / 0.720 = 1.39`.
* Uganda deaths: median underreporting is `1 - 0.930 = 0.070` and median factor is `1 / 0.930 = 1.08`; factor 90% interval is `1 / 0.995 = 1.01` to `1 / 0.660 = 1.52`.

Self-check passed by inspection:

* Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; every factor is at least 1.
* For every country/metric, underreporting-rate and factor bounds are reversed-tail transforms of the reporting-rate bounds, within display rounding.
* Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
* There are six rows per country, the header exactly matches the requested schema, and the country/metric differences follow the in-repository evidence cited above.
