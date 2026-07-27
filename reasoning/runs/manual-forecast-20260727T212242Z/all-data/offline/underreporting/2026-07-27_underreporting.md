# 2026-07-27 underreporting nowcast

## Scope and anchors

This is an estimate of permanent under-ascertainment at the reporting anchors, not a forecast, a four-week projection, or an allowance for ordinary late backfill. `forecast_date` is 2026-07-27 (the run date). I found no earlier `reasoning/<date>_underreporting.md` in this offline workspace, so no prior was available to carry forward.

Included countries are DRC and Uganda. DRC is active: `data/spread-summaries/spread_summary.json` (INSP/AfroWHO/Africa CDC) records confirmed cases through 2026-07-25, active transmission in five provinces and 48 health zones. Uganda is included because its episode is still ongoing (silent but not yet ended): the same file records a last confirmed case on 2026-06-21, discharge of the last patient on 2026-07-16 and the still-running 42-day countdown; `data/processed/uganda/numerical_data_uganda_numerical_values.csv` records 5 local as well as 15 imported cases. This is therefore not a medevac-only country.

France is excluded: the spread summary records one imported physician case with no secondary transmission and completed follow-up. Germany is excluded: it records only one medically evacuated response worker in isolation. Neither has ongoing domestic reported transmission. These exclusions follow `data/spread-summaries/spread_summary.json`.

The sources have different latest authoritative count dates, so the anchor is country-specific rather than falsely treating the older Uganda dashboard count as a 25 July count:

* **DRC anchor, 2026-07-25:** INSP's processed national series (`data/processed/DRC_numerical_data_daily.csv`) reports 3,200 confirmed cases and 1,405 confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies those as the latest values and dates from the INSP source.
* **Uganda anchor, 2026-07-21:** the Uganda MoH dashboard snapshot (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`) reports 20 confirmed cases and 2 deaths; `data/processed/uganda/numerical_data_uganda_metadata.json` identifies 21 July as the dashboard as-of date. Its cases series (`data/processed/uganda/numerical_data_uganda_cases.csv`) also ends on 21 July at 20.

## Evidence read and interpretation

I read the latest available numerical series/metadata, `data/{context,spread,npi,pharma}-summaries/*_summary.json`, and `data/web_research/{acceptance,effectiveness,flexible,other_findings}_summary.json`. The numerical sources above take precedence over summary/aggregated counts.

### DRC, cases

**Observed CFR check.** The reported national CFR is `1,405 / 3,200 = 0.4390625`, or **43.9%**. `data/web_research/flexible_summary.json` quotes WHO's historical reported BDBV CFRs as 50% in DRC (2012) and 30% in Uganda (2007), explicitly warning that these are historical benchmarks rather than 2026 estimates. Thus the DRC apparent CFR is *not elevated* relative to the DRC historical benchmark, so it is not evidence by itself of disproportionate loss of mild cases. I use it chiefly to keep the case/death medians mutually plausible, not as a precise severity estimator.

**Signals increasing missed-case risk.** `data/web_research/other_findings_summary.json` records a reported WHO assessment that the true DRC outbreak scale could be two to four times official figures; translated to case reporting this is `1/4 = 0.25` to `1/2 = 0.50`. The same file says this is a reported assessment, not a replacement count. In `data/context-summaries/context_summary.json`, only 32.4% of confirmed infections had been detected through contact follow-up; 25 July follow-up was 75.6% in Ituri, 83.7% North Kivu, 64.8% Haut-Uélé and 90.9% Tshopo, below the 95% target. The context summary also documents weak alert reporting, delayed results, weak data integration, incomplete laboratory logistics/diagnostic capacity, insecurity and displacement, and provisional/reclassified/harmonized data. `data/web_research/acceptance_summary.json` documents avoidance of testing/late care from fear and mistrust, while `data/context-summaries/context_summary.json` records refusals and flights from isolation. These point downward for case capture. `data/npi-summaries/npi_summary.json` documents offsetting expansion to 16 laboratories/testing units by 19 July and active case finding, so I do not put the upper tail near zero reporting. The dated, pooled ECDC 3.0--10.2-times estimate in `flexible_summary.json` is retained as a warning about uncertainty but not used as a direct current country-specific calibration.

**Combined case reporting distribution (5th, 25th, 50th, 75th, 95th percentiles):** `(0.200, 0.270, 0.330, 0.420, 0.600)`. The median `0.330` is a factor `1 / 0.330 = 3.0303`, inside the repository-cited WHO two-to-four scale; the 90% range intentionally extends to factors `1/0.600 = 1.6667` and `1/0.200 = 5.0000` for the conflicting and incomplete signals. Implied median corrected cases for context only: `3,200 / 0.330 = 9,697`.

### DRC, deaths

**Observed CFR and death-specific evidence.** Applying the uncertain historical 50% DRC benchmark mechanically gives a relative death-to-case reporting ratio of `(0.4390625 / 0.50) = 0.878125`. With the case median 0.330, this suggests `0.330 x 0.878125 = 0.289781`, rounded to the death reporting median **0.290**. This is only a coherence check, not a claim that 2026 CFR must be 50%: the benchmark is historical and itself reported, not a true-CFR study.

Death signals support lower, rather than higher, death capture than cases: `data/context-summaries/context_summary.json` says 59.4% of deaths during 24 June--19 July and 65.4% during 13--19 July occurred before access to designated treatment centres. The same file, plus `data/web_research/acceptance_summary.json`, documents resistance to post-mortem swabbing/safe burial, unsafe traditional burials, attacks/escorts for burial teams, and insecurity that impeded burials and mortality surveillance. These make unrecorded community deaths credible. Offsetting evidence is in `data/npi-summaries/npi_summary.json`: DRC ran mortality surveillance, retrospective community-death reviews and safe/dignified burial teams. There is no repository numerical community-death share that can be converted into a death reporting rate, so I do not invent one.

**Combined death reporting distribution:** `(0.180, 0.250, 0.290, 0.370, 0.530)`. It centres on the CFR-coherence calculation and is wider/lower than cases because of out-of-facility deaths, unsafe burials and access barriers. Implied median corrected deaths: `1,405 / 0.290 = 4,845`; implied median CFR `4,845 / 9,697 = 0.500`, which is a coherence consequence of the explicitly labelled historical benchmark, not an independent prediction.

### Uganda, cases

The reported CFR is `2 / 20 = 0.100`, or **10.0%**. It is below the repository-cited historical Uganda reported BDBV CFR (30%), not elevated; at 20 cases and 2 deaths it is too sparse, and historical reported CFR too non-comparable, to infer a large hidden mild-case burden. The count is supported by `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and its metadata.

The surveillance signals point to comparatively high capture: `data/npi-summaries/npi_summary.json` records digital tracing, all listed contacts completing 21-day follow-up, mandatory high-risk follow-up/quarantine, isolation facilities, intensified screening at official and unofficial crossings, and risk communication. The same file records enhanced swabbing/reporting of non-trauma deaths. `data/web_research/effectiveness_summary.json` says pre-existing treatment facilities, trained teams and pre-positioned supplies enabled rapid response, albeit low confidence. Against perfect ascertainment, the five reported local cases, porous-border exposure, and a still-unended event leave scope for missed infection; the dashboard's 21 July snapshot is six days behind the run date. I use `(0.550, 0.720, 0.840, 0.910, 0.970)` for case reporting. The median implies `20 / 0.840 = 23.8`, about 24, true cases. The 0.970 upper quantile deliberately remains below perfect capture.

### Uganda, deaths

There is no numerical community-death or unsafe-burial signal for Uganda in the repository. Its enhanced non-trauma death swabbing/reporting, complete contact follow-up and rapid containment support high death capture; however, the denominator of two reported deaths is too small to treat either the 10% apparent CFR or the historical 30% benchmark as a precise ascertainment test. I therefore assign only a modestly lower and wider death reporting distribution than cases, `(0.400, 0.600, 0.750, 0.870, 0.960)`, to allow missed deaths outside detected chains without asserting them. Median implied corrected deaths are `2 / 0.750 = 2.67`, about 3. The implied median CFR is `2.67 / 23.8 = 11.2%`; the large discrepancy from the historical 30% is retained as uncertainty about severity, treatment and small numbers, not forced into a false death-ascertainment correction.

## Quantile transforms and CSV checks

For each country/metric I selected the reporting-rate quantiles above, then transformed the *same distribution*, not three separate judgments:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`;
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`.

For example, DRC cases use reporting `(q05,q25,q50,q75,q95) = (.200,.270,.330,.420,.600)`, hence underreporting `(.400,.580,.670,.730,.800)` and factor `(1/.600,1/.420,1/.330,1/.270,1/.200) = (1.67,2.38,3.03,3.70,5.00)` after stated rounding. The same hand transforms were applied to all three other country/metric distributions in `forecasts/underreporting/2026-07-27.csv`.

Self-check completed: every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least 1. All bounds are ascending (`lo90 <= lo50 <= median <= hi50 <= hi90`); the transformed rows are coherent to displayed rounding; there are six rows per country (12 total); and the header exactly matches the requested schema. Differences are deliberate: DRC deaths have the greatest hidden-burden allowance because of out-of-centre deaths, burial resistance and insecurity; Uganda has substantially higher capture because of completed contact follow-up, screening, isolation and death surveillance, but not perfect capture.
