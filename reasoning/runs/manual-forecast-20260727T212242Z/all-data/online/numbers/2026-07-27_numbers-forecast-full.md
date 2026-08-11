# Reported confirmed BDBV counts: four-week forecast

**Issue date:** 2026-07-27 (frozen source issue time 2026-07-27T21:22:44Z)  
**Target:** reported *confirmed* national cases and deaths, not infections, all cases, transmission intensity, or under-ascertainment.  
**Output:** `forecasts/numbers/2026-07-27_full.csv`  
**Reproducible script:** `tmp/build_numbers_forecast.py` (Python standard library; deterministic seed 20260727; 200,000-draw Monte Carlo audit).

## Scope and anchors

The affected countries are **DRC** and **Uganda**. The repository's spread summary says DRC had active transmission in five provinces and 48 health zones on 25 July. Uganda's last confirmed case was dated 21 June, the final patient was discharged 16 July, and the country was in its 42-day end-of-outbreak countdown: silent but not closed. I therefore include Uganda, but not medevac-only France or Germany.

| Country | Reliable anchor date | Confirmed-case anchor | Confirmed-death anchor | Evidence |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`; the processed-data metadata identifies the underlying INSP cumulative series and its latest values. The primary report is INSP SitRep 72, 25 July ([report page](https://insp.cd/sitrep-n072-mvb_25-07-2026/); [PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf)). |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with date/coverage in `data/processed/uganda/numerical_data_uganda_metadata.json`. The repository identifies a public upstream data project for the dashboard, but this frozen snapshot does not retain a separate dashboard URL. |

All current-outbreak numbers above and all model inputs came from the frozen repository, not from web lookup. The DRC processed-data metadata records the underlying INSP series provenance for confirmed cases and confirmed deaths.

The reporting endpoints are Sundays, verified by the outbreak's weekly report convention: 2, 9, 16 and 23 August. `new` is the increment from the preceding endpoint; it is consequently 8 days from the DRC's Saturday anchor and 12 days from Uganda's Tuesday anchor at +1, then seven days thereafter. `days_from_anchor` records that explicitly. Each cumulative band is exactly its anchor plus the running sum of the same-band `new` values.

## DRC: numerical read and central projection

The recent confirmed cumulative observations were 1,624/521 on 5 July, 1,963/719 on 12 July, 2,344/930 on 18 July, and 3,200/1,405 on 25 July (cases/deaths). Thus the last seven observed days added **856 cases** and **475 deaths**. Comparable near-weekly case increments were 339 (5--12 July), 460 (12--19 July), and 856 (18--25 July; it overlaps the preceding window by one day to align to the anchor). The last interval includes several large daily reporting jumps, particularly 369 cases on 22 July, so I did not extrapolate the most extreme observed weekly ratio mechanically.

The central case path starts with `round(856 × 8/7) = 978` reported cases to the first Sunday and applies a deliberately conservative 1.30 weekly multiplier thereafter: **978, 1,271, 1,652, 2,148**. This 1.30 is below both recent observed near-weekly-growth ratios (460/339 = 1.36; 856/460 = 1.86) but does not force a turning point that is unsupported by the expanding geographic footprint.

The reported cumulative CFR was `1,405/3,200 = 0.439`. The 5--25 July reported increment CFR was `(1,405−521)/(3,200−1,624) = 0.561`; it is affected by outcome/reporting lag and late death reporting. I use the data-estimated, lag-aware midpoint `0.75×0.561 + 0.25×0.439 = 0.530`. Deaths are one reporting interval behind cases: **519, 519, 674, 876** new deaths (`978×0.530` for the first period and then the prior projected case increment times 0.530, with integer rounding). The resulting median cumulative CFR on 23 August is `3,993/9,249 = 43.2%`, within the starting reported CFR / recent outcome-CFR range rather than treating contemporaneous deaths as a settled individual-level CFR.

For uncertainty, weekly case counts are `central × exp(sigma × Z)` with a single normally distributed trajectory/severity-and-reporting factor `Z` and `sigma = (0.30, 0.40, 0.50, 0.60)`. Death sigmas are `(0.32, 0.40, 0.50, 0.60)`. The script evaluates 5th/25th/50th/75th/95th scenario quantiles and audits the normal quantiles using 200,000 seeded Monte Carlo draws. A common draw is intentional: it preserves exact cumulative arithmetic at every quoted percentile and represents persistent reporting/access conditions rather than falsely independent weekly errors. This is related to, but simpler than, the stochastic offspring/negative-binomial branching-process approach described by [CDC Emerging Infectious Diseases (2015)](https://wwwnc.cdc.gov/eid/article/21/8/15-0170_article), accessed 2026-07-27; no literature-derived transmission parameter was inserted into the numerical projection.

The upper tail is deliberately wide because repository summaries document provisional/revised data, delayed laboratory/data reporting, contact follow-up below target, insecurity and burial-team disruption, weak IPC/triage, and response-worker payment strikes (see `data/context-summaries/context_summary.json`, current through INSP's 25 July report). Countervailing measures—treatment capacity, diagnostics, surveillance and IPC—are documented in `data/{npi,pharma}-summaries/`; they support avoiding a still steeper central multiplier, not a near-term decline. Historical BDBV reported CFRs of 30% (Uganda 2007) and 50% (DRC 2012) are a qualitative external check from [WHO DON613, 17 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), accessed 2026-07-27, not an input replacing the current data.

## Uganda: thin-data, reintroduction forecast

Uganda has 20 confirmed cases, two deaths, 18 recoveries, zero active contacts and zero admissions at the 21 July snapshot. Its observed national chain supplies no recent incident-case rate from which to fit an ordinary growth curve. The median is therefore zero new reported cases/deaths at all horizons. This is *not* a declaration that the outbreak is over: repository summaries identify continuing DRC-to-Uganda movement and WHO's high reintroduction risk, while also recording completed contact follow-up and containment measures (`data/{context,spread,npi}-summaries/`).

I used an explicit zero-inflated, reported-import/reintroduction scenario rather than allowing the upper interval to collapse: new-case 75th/95th paths are **(1,1,1,2)** and **(2,3,5,8)**; new-death paths are **(0,0,1,1)** and **(1,2,2,4)**. These count a small detected importation/limited cluster, not a prediction of an unobserved epidemic. The 95th incremental death/case ratio is 9/18 = 50%, a conservative high-severity scenario still aligned with the reported historical BDBV range above; medians remain zero because the data are too thin to defensibly estimate a positive domestic-growth rate.

## Checks performed

`tmp/build_numbers_forecast.py` asserts the exact header, 32 total rows / 16 per country, non-negative integers, `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and, for each percentile band, `cumulative = anchor + summed new`. It also makes all cumulative paths non-decreasing and widens DRC uncertainty with horizon; Uganda retains a zero lower tail while its upper tail expands with time. I checked scenario-level cumulative CFRs: DRC's central and 90% endpoints remain approximately 43%, while Uganda's non-zero high scenario is bounded by a 50% incremental CFR. The CSV is a forecast of **reported confirmed counts only**; it does not forecast the true infection burden, curve-shape change, spillover to additional countries, or under-ascertainment.
