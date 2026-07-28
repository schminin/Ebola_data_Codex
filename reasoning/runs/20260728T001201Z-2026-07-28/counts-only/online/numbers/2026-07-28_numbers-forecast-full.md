# 2026-07-28 reported-count forecast — Full / counts-only

## Scope

- **Issue date:** 2026-07-28 (frozen-source issue time 2026-07-28T00:25:52Z).
- **Target:** reported *confirmed* cases and reported confirmed deaths, not infections, onset dates, final size, spillover probability, under-ascertainment, or a curve-shape forecast.
- **Countries:** DRC and Uganda. Uganda is retained under the task definition: its linked local chain is contained but not recorded as closed in the mounted inputs. Medically evacuated cases would not independently qualify a country.
- **Output:** `forecasts/numbers/2026-07-28_full.csv`; reproducible code: `tmp/build_numbers_forecast.py` (Python standard library only, fixed random seed).

The reporting-week endings are Sundays: 2026-08-02, 09, 16 and 23. `+1` is eight days after the DRC Saturday anchor and 12 days after the Uganda Tuesday anchor; thereafter the dates are seven days apart. In the CSV, `new` is the increment from the preceding reporting horizon (and from the anchor for `+1`). Each cumulative percentile is exactly the country/metric anchor plus the running sum of that same-percentile `new` path; it is therefore never below its anchor.

## Evidence read

All current-outbreak numbers below come exclusively from mounted repository files.

| Country | Latest reliable mounted numerical source | Anchor date | Confirmed cases | Confirmed deaths |
|---|---|---:|---:|---:|
| DRC | `data/processed/DRC_numerical_data_daily.csv` | 2026-07-25 | 3,200 | 1,405 |
| Uganda | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, cross-checked against `data/processed/uganda/numerical_data_uganda_cases.csv` | 2026-07-21 | 20 | 2 |

For DRC, `data/processed/DRC_numerical_data_daily_metadata.json` identifies the underlying INRB/INSP processed source series and their source URLs: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). The metadata reports both latest values on 2026-07-25. The Uganda metadata records the authoritative mounted dashboard snapshot as of 2026-07-21; it does not retain a source URL, so no replacement count was obtained online.

`data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, and `data/web_research/` are absent in this workspace and hence unavailable. The prior `reasoning/2026-07-27_numbers-forecast-full.md` was read as a prior only; its forecast figures were not copied. The lack of new qualitative evidence is represented by the broad uncertainty rather than interpreted as an improvement in transmission control.

Two external sources were checked on 2026-07-28 for methodology/parameters only. No count from either entered the model. WHO's [8 June 2026 Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606) says newly reported confirmed cases and deaths can be backlog samples rather than newly acquired infections and gives 30% and 50% CFRs for the two preceding BDBV outbreaks. The [2019 DRC real-time EVD projections study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6695208/) used multiple approaches including stochastic simulation and a negative-binomial autoregression; it supports retaining substantial process/observation dispersion rather than reporting a narrow deterministic extrapolation. These sources informed only the reporting-artifact treatment and dispersion/CFR plausibility checks.

## Recent dynamics and anchors

### DRC

- Anchor reported CFR: `1,405 / 3,200 = 43.9%`.
- Seven-day reported changes: 11–18 July, `2,344 − 1,926 = 418` cases and `930 − 702 = 228` deaths; 18–25 July, `3,200 − 2,344 = 856` cases and `1,405 − 930 = 475` deaths.
- The latter week includes the 22 July revision of **+369 cases and +236 deaths**. Excluding that single report from the seven-day arithmetic leaves +487 cases and +239 deaths. In light of the WHO warning about backlog confirmation, I do not treat that one-day movement as a transmission-generation jump.
- The last reported-week death/case ratio is `475 / 856 = 55.5%`. Together with the anchor CFR it supports a reported cohort-CFR centre of 50%, rather than a precise fixed CFR.

The case central weekly-new path is **[600, 700, 850, 1,050]**, producing reported cumulative medians **[3,801, 4,502, 5,354, 6,407]** (minor one-case differences from rounded simulation medians are retained consistently). It is a modest continuation from the backlog-adjusted short-run pace, not a fitted biological growth rate. No turning point is imposed: the mounted series alone does not support one.

Deaths are explicitly one reporting interval behind cases. Their median weekly-new path is **[428, 301, 351, 426]**: the first is `856 × 50%` for the preceding observed reported-case cohort, then approximately `[600, 700, 850] × 50%`. The common simulated CFR is `0.50 + 0.05 tanh(Z)` (about 45.4% to 54.6% between the 5th and 95th latent-draw quantiles), deliberately spanning the observed 43.9% anchor and recent 55.5% reported ratio. At week four, same-percentile cumulative reported CFRs are `2,049 / 4,352 = 47.1%` (low path), `2,911 / 6,407 = 45.4%` (median), and `5,160 / 12,464 = 41.4%` (high path), within the data-supported/historical plausibility range.

### Uganda

The confirmed-case series is flat at 20 from 21 June through 21 July (30 days). The 21 July numerical snapshot lists zero active contacts under follow-up, zero current admissions, and 18 recoveries. The observed anchor CFR, `2 / 20 = 10%`, is too sparse to estimate a precise future rate.

The Uganda forecast is an intentionally conservative reported-count mixture: 72% no further reports, 22% a limited linked-report path `[1, 1, 2, 3]`, and 6% a recurrence/resurgence path `[3, 5, 8, 12]`. This produces a zero median in each interval while retaining non-zero 90% upper bounds. Death paths are `[0,0,0,0]`, `[0,0,0,1]`, and `[1,2,3,5]`; the resurgence-path new-report ratios are 33%, 40%, 38%, and 42%, consistent with the external BDBV historical range and much less overconfident than applying the 2/20 anchor ratio as a point estimate.

## Probabilistic construction

For DRC, the script generates 100,001 fixed-seed `Z ~ Normal(0,1)` draws. At horizon *h*, cases are

`round(m_h × exp(s_h × Z))`, with `m = [600, 700, 850, 1050]` and `s = [0.46, 0.56, 0.66, 0.76]`.

The shared draw carries reporting/growth uncertainty across weeks, so the uncertainty compounds rather than pretending four independent reports. For deaths it applies the same draw to the lagged reported-case scale and to the smoothly varying CFR specified above. The reported 5th/25th/50th/75th/95th empirical quantiles become `lo90`, `lo50`, `median`, `hi50`, and `hi90`; because every horizon is monotone in the common draw, their corresponding cumulative paths can be summed exactly.

Uganda uses a fixed 100,000-draw scenario grid with the stated 72/22/6 weights. It is not a claim that any specific resurgence will occur; it represents residual reported-case uncertainty after a 30-day flat series in the setting of a continuing regional event.

## Validation

Running `python tmp/build_numbers_forecast.py` writes and validates the CSV. The assertions check:

- exact requested header and 32 data rows (16 per country);
- Sunday horizons and days from each source-date anchor;
- non-negative, ascending `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90` values;
- non-decreasing 90% interval width with horizon for both new and cumulative rows;
- cumulative percentile identity: anchor plus the running same-percentile `new` values, with every cumulative value at least its anchor.

The final CSV satisfies those checks. It forecasts reported counts only; it does not forecast changing curve shape, spillover, or under-ascertainment.
