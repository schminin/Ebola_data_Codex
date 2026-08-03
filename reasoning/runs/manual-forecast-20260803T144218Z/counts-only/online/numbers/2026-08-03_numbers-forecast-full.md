# 2026-08-03 reported-count forecast — Full / counts-only

## Scope and output

- **Issue date:** 2026-08-03; frozen-source issue time 2026-08-03T14:42:20Z.
- **Target:** reported **confirmed** cumulative cases and deaths, and their weekly reported increments. This is not a forecast of infections, onset dates, final epidemic size, changes in the epidemic curve, spillover, or under-ascertainment.
- **Countries:** DRC and Uganda. Both are included because the task defines their epidemiologically linked chains as active/ongoing; medically evacuated cases alone would not qualify a country.
- **Output:** `forecasts/numbers/2026-08-03_full.csv` (32 data rows, 16 per country).
- **Reproducible implementation:** `tmp/build_numbers_forecast.py`, Python standard library only. Run `python tmp/build_numbers_forecast.py` from the repository root to regenerate and validate the output.

`forecast_date` is Monday 2026-08-03. The next four Sunday reporting week-endings are 2026-08-09, 16, 23 and 30 (the script asserts `weekday() == Sunday`). `+0` is each country’s source-date anchor. `new` is the increment since the preceding horizon (or since the anchor for `+1`); each cumulative percentile is exactly its anchor plus the running sum of that same-percentile new path.

## Evidence and source discipline

All outbreak counts used in the model come only from mounted repository inputs; no online outbreak count was used.

| Country | Mounted numerical source | Anchor date | Confirmed cases | Confirmed deaths |
|---|---|---:|---:|---:|
| DRC | `data/processed/DRC_numerical_data_daily.csv` | 2026-08-01 | 3,748 | 1,657 |
| Uganda | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, cross-checked with `data/processed/uganda/numerical_data_uganda_cases.csv` | 2026-07-28 | 20 | 2 |

For DRC, `data/processed/DRC_numerical_data_daily_metadata.json` records the processed INRB/INSP source-series URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and identifies its 1 August fallback as [INSP SitRep 079](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) (accessed from the mounted metadata, 2026-08-03). The Uganda metadata names a 28 July dashboard snapshot but retains no source URL; it was not replaced or supplemented online. The prior `reasoning/2026-07-28_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-07-28_full.csv` were inspected only as prior work and were not copied.

External sources were consulted on 2026-08-03 for methodology/parameter plausibility only, never for current-outbreak figures. WHO notes that new confirmed BVD reports can be results from backlog samples, so they need not represent newly acquired infections, and gives historical BVD CFRs of 30% (Uganda 2007) and 50% (DRC 2012): [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606). The same source gives a 2–21 day BVD incubation range. The historical Uganda BDBV clinical paper found a 40% death proportion among acute-sample-confirmed cases and an average incubation period of 6.3 days: [MacNeil et al., *Emerging Infectious Diseases*, 2010](https://wwwnc.cdc.gov/eid/article/16/12/pdfs/10-0627.pdf). These sources support a one-week reporting/CFR lag and non-trivial uncertainty; neither supplies an input count.

## Dynamics, anchors, and central path

### DRC

- Anchor reported CFR is `1,657 / 3,748 = 44.2%`.
- Weekly confirmed-report changes were: 5–12 July, `339` cases and `198` deaths; 12–19 July, `460` and `248`; 19–26 July, `839` and `470`. The 19–26 July case/death movement contains the 22 July jump of `+369` cases and `+236` deaths, so it is not treated as a pure transmission-generation signal.
- The latest incomplete seven-day equivalent, 26 July–1 August, is `486 × 7 / 6 = 567` cases and `220 × 7 / 6 = 257` deaths. This is an observation subject to right-truncation (only six days) and report timing.

The case median weekly-new path is **[650, 800, 1,000, 1,250]**. It continues the post-backlog reported momentum from the latest 567-equivalent observation but does not turn the single 22 July confirmation dump into a biological growth-rate estimate. No decline/turning point is imposed because the mounted numerical data do not support one.

Deaths are lagged one reporting interval behind cases. The median death path is **[300, 351, 432, 540]**: the first blends the latest 257-equivalent death reporting with the preceding 470-death week, then the next three use 54% of the preceding case medians (`650×0.54≈351`, `800×0.54=432`, `1,000×0.54=540`). The resulting median four-week cumulative CFR is `(1,657+1,623)/(3,748+3,700) = 44.0%`, close to the observed anchor. At week four the corresponding 5th, 25th, 50th, 75th, and 95th cumulative-path CFRs are 45.2%, 44.7%, 44.0%, 43.1%, and 41.3%, respectively: they retain a data-supported reported-count CFR band while allowing the high-case path to have modestly lower observed CFR.

### Uganda

The confirmed-case series has been flat at 20 from 21 June to 28 July (37 days). The 28 July snapshot records zero active contacts under follow-up, zero current admissions, and 18 recoveries. Its observed anchor CFR is `2 / 20 = 10%`, too sparse to serve as a precise outcome model. Under the task’s scope, the chain remains in the forecast, but the flat series substantially concentrates probability on no further reports.

The discrete reported-count mixture is: 72% no further reports; 22% a limited linked-report path of cases `[1,1,2,3]` and deaths `[0,0,0,1]`; and 6% a recurrence/resurgence path of cases `[3,5,8,12]` and deaths `[1,2,3,5]`. Thus medians are zero new reports, but 90% upper limits remain non-zero. The two non-zero four-week paths have new-report CFRs of 29% (`2/7`) and 39% (`11/28`), within the historical BDBV plausibility range above and deliberately not anchored to Uganda’s unstable `2/20` ratio.

## Probabilistic construction

For DRC, each weekly count at probability *p* is

`round(m_h × exp(s_h × Phi^-1(p)))`.

For cases, `m=[650,800,1000,1250]` and `s=[0.45,0.55,0.65,0.75]`; for deaths, `m=[300,351,432,540]` and `s=[0.40,0.50,0.60,0.70]`. The one shared latent normal rank across all horizons gives positively correlated weekly reporting uncertainty, so interval width grows with horizon and cumulative percentile identities are exact. The output records these parametric 5th/25th/50th/75th/95th quantiles as `lo90/lo50/median/hi50/hi90`.

For Uganda, the script explicitly enumerates an equally weighted 100,000-member distribution with the 72,000/22,000/6,000 scenario weights above and applies nearest-rank percentiles. The 5th, 25th, 50th, 75th and 95th percentile paths therefore select no report, no report, no report, limited linked report and resurgence, respectively.

## Self-checks

The script writes and validates the final CSV, asserting:

- exact required header and 32 rows (16 per country);
- the four Sunday horizons and exact source-anchor day distances;
- non-negative integers and ordered intervals `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`;
- non-decreasing 50% and 90% interval widths with horizon for new and cumulative outcomes;
- every cumulative percentile is the anchor plus the summed same-percentile new values, and is at least the anchor.

The forecast concerns reported counts only, not future curve-shape change, spillover, or under-ascertainment.
