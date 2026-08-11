# Current underreporting nowcast — 11 August 2026

## Scope, issue time, and sources

This is a **present-state permanent-ascertainment nowcast**, not a count forecast and not an allowance for reports that may arrive late. `forecast_date` is 2026-08-11; the frozen issue time was 2026-08-11T06:55:07Z.

I read the newest available numerical inputs:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies INSP as the underlying source and records the latest complete confirmed-case and -death values on **2026-08-08**: 4,209 cases and 1,916 deaths. This is the DRC anchor.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The dashboard snapshot is as of **2026-07-28**: 20 cases, 2 deaths, 18 recoveries, 15 imported cases and 5 local cases. This is Uganda's anchor.
- No prior `reasoning/<date>_underreporting-full.md` was mounted. I reviewed the read-only `prior_forecasts/underreporting/2026-08-03_full.csv` only as a calibration comparison; none of its values were copied.

Affected countries included are **DRC** and **Uganda**, as specified for this run. Uganda is not excluded as import-/medevac-only: its own frozen dashboard records 5 local cases. No other country has an in-repository active-transmission series; no separate row is created for a single imported/recovered medevac-only event.

External information is used only as a methodological/clinical-severity benchmark, never as a current-outbreak count. The species-matched 2007–08 Uganda Bundibugyo investigation found 39 deaths among 116 confirmed/probable cases (34%) ([Wamala et al., *Emerging Infectious Diseases*, 2010](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article)); an analysis restricted to acute-specimen-confirmed patients found 17/43 deaths (40%) ([MacNeil et al., *Emerging Infectious Diseases*, 2010](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article)). I therefore use 34%–40%, central 37%, as an **applied BDBV CFR benchmark**, not as a claim that the current outbreak's true CFR is known. The CFR-ratio approach follows the warning that population CFR requires allowance for delay and differential case/death ascertainment ([Ghani et al., *BMJ*, 2015](https://www.bmj.com/content/350/bmj.h1115)). The broader surveillance literature is used qualitatively only: it documents missed cases, laboratory/data backlogs and contact-tracing barriers, not a numeric prior transferred to this outbreak ([CDC MMWR](https://www.cdc.gov/mmwr/volumes/65/su/su6503a6.htm)).

## Estimand and calculation

For each country and metric, `r = reported / true` is the permanent reporting rate. The CSV reports quantiles from one marginal distribution for `r`; `u = 1-r` and `f = 1/r` are calculated by transforming the *opposite* reporting-rate quantile. Thus every interval is a coherent transform rather than three independently elicited intervals.

I represented each reporting-rate distribution as logit-normal:

`logit(r) ~ Normal(logit(m), sigma^2)`.

The selected `(m, sigma)` values are: DRC cases `(0.620, 0.673973)`; DRC deaths `(0.760, 0.749442)`; Uganda cases `(0.870, 0.909196)`; Uganda deaths `(0.930, 0.998404)`. `m` is the median. The 5th, 25th, 75th, and 95th percentiles are evaluated at Normal quantiles -1.644854, -0.674490, +0.674490, and +1.644854. The comparatively large sigmas express imperfect identification, particularly where no independent matched lists permit capture–recapture.

For CFR arithmetic, with true CFR `p`, reported cases `Cobs`, reported deaths `Dobs`, and reporting rates `rC`, `rD`:

`Dobs / Cobs = p * (rD / rC)`, hence `rC / rD = p / (Dobs/Cobs)`.

## Signal synthesis by country and metric

### DRC — anchor 2026-08-08

**Observed values and CFR signal.** `Dobs/Cobs = 1,916/4,209 = 0.4552` (45.5%). Against the 37% benchmark, `rC/rD = 0.370/0.4552 = 0.813`. A higher reported CFR is therefore evidence in the direction of missed cases relative to deaths, not evidence that deaths are complete. I centre death reporting at 0.760 given that fatal events are more visible to surveillance than nonfatal illness but have no direct death-registry/community-death validation, then apply the CFR ratio: `0.760 * 0.813 = 0.618`, rounded to the 0.620 case-reporting median. This yields a median corrected CFR of `(1,916/0.760)/(4,209/0.620) = 37.1%`, deliberately close to rather than equal to the benchmark.

**Queue, delay, and harmonization signals.** The last DRC row containing queues (2026-08-05) has 4,053 confirmed cases, 1,850 deaths, 694 people in isolation, and 14,673 under investigation; the previous day records 13,393 under investigation. These queues are 3.62 and 3.30 times their respective confirmed-case totals. They show substantial pressure on investigation/data flows and justify a lower case median and wide tails, but are **not added to cases**: many may prove negative or be recorded later, so doing so would confuse late backfill with permanent undercount. The isolated 2026-08-07 fallback figure (3,636 cases, 1,551 deaths) is below 2026-08-06, followed by 4,209/1,916 on 2026-08-08; this is a count-harmonization warning and widens uncertainty rather than being treated as negative incidence.

**Unmeasured signals.** This counts-only repository contains no community-death share, unsafe-burial indicator, contact-follow-up completion/gap, test turnaround/backlog, abscondment, distrust, accessibility, insecurity/M23-zone coverage, or deduplicated line list. Each could directionally reduce ascertainment, especially deaths for unregistered community deaths and cases for access/contact gaps, but none receives an invented numerical correction. Their absence is represented by the deliberately broad 90% ranges: cases 0.350–0.832 and deaths 0.480–0.916 reporting. Death reporting is higher than case reporting at the median because the CFR reconciliation requires `rC/rD≈0.813`, while its low tail remains substantial because community-death completeness is unobserved.

**Implied totals for context only.** At the median, 4,209 reported cases imply 6,789 true cases and 1,916 reported deaths imply 2,521 true deaths. The 90% reporting-rate transforms imply 5,060–12,026 cases and 2,092–3,992 deaths. These are not forecasted future counts.

### Uganda — anchor 2026-07-28

**Observed values and CFR signal.** `2/20 = 0.100` (10.0%), well below the 34%–40% applied BDBV benchmark. This cannot be inverted to claim reporting above 100%, and it is not evidence of hidden cases: severity mix, small numbers, and detection of imported/local cases can all produce it. I therefore use it only as a constraint against a CFR-driven downward case adjustment.

**Measured surveillance signal.** The same snapshot reports 604 total alerts with 594 verified (98.3%), 831 contacts listed with 821 completing follow-up (98.8%), zero active contacts, 2,482 persons tested, and all 20 cases resolved as 18 recoveries plus 2 deaths. These strong observed process indicators support high reporting medians (cases 0.870; deaths 0.930); deaths are modestly higher because death events are less likely than mild illness to escape ascertainment. The five local cases mean this is a genuine affected-country row rather than a medevac-only row, but the tiny local denominator prevents a narrow conclusion.

**Unmeasured signals and staleness.** The snapshot has no community-death/unsafe-burial measure, lab turnaround backlog, access/distrust/abscondment measure, or independent matched list. The dashboard is also 14 days older than the run date, but I do not convert that reporting lag into permanent undercount. Instead, small-number uncertainty and the unobserved channels give wide 90% reporting ranges: cases 0.600–0.968 and deaths 0.720–0.986. The fact that there are no active contacts is supportive but not proof of perfect coverage.

**Implied totals for context only.** At the median, 20 reported cases imply 23.0 true cases and 2 reported deaths imply 2.15 true deaths; 90% reporting-rate transforms give 20.7–33.3 cases and 2.03–2.78 deaths. These are present-state permanent-ascertainment totals, not an incidence forecast.

## Output and validation

Output: `forecasts/underreporting/2026-08-11_full.csv`.

- There are 12 data rows: 6 per country (3 quantities × 2 metrics), with the required header and no horizon fields.
- All reporting rates are strictly in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least 1.
- For every country/metric, the values use the same reporting-rate quantiles: `u_q = 1-r_(1-q)` and `f_q = 1/r_(1-q)`. Rounded examples: DRC cases, `1-0.620=0.380` and `1/0.620=1.61`; Uganda deaths, `1-0.930=0.070` and `1/0.930=1.08`.
- Each row has ordered `lo90 <= lo50 <= median <= hi50 <= hi90`. Rates are rounded to three decimals and factors to two; transformation checks are within that output rounding.

The central qualitative result is stronger case than death under-ascertainment in DRC, driven by its elevated reported CFR plus overwhelming unresolved-investigation pressure; the death tail remains broad because community-death capture cannot be measured here. Uganda's measured alert/contact completion and outcome closure support much higher coverage, while the small number of local cases and lack of independent ascertainment data prevent treating coverage as perfect.
