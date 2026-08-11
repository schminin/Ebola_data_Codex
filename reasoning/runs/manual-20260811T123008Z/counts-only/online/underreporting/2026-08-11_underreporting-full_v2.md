# Current underreporting nowcast — 11 August 2026 (v2)

## Scope, input cut, and estimand

This is a **present-state permanent-ascertainment nowcast**, not a forecast of future cases/deaths and not an allowance for late reports that may be backfilled.  `forecast_date` is 2026-08-11 and the frozen issue time is 2026-08-11T12:54:48Z.  The output estimates, for each metric separately, the fraction of all infections/deaths that will ultimately remain in the reported confirmed total.

I read the newest numerical repository inputs:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata.  The latest matching cumulative confirmed totals are **4,381 cases and 2,011 deaths on 2026-08-09**.  The metadata identifies the underlying INSP processed series and records both latest values on that date.  That is the DRC `anchor_date`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and metadata.  The dashboard snapshot is as of **2026-07-28**, with 20 cumulative confirmed cases and 2 deaths.  That is the Uganda `anchor_date`.
- The mounted `reasoning/2026-08-11_underreporting-full.md` and `prior_forecasts/underreporting/2026-08-11_full.csv` are read-only prior work.  I used them only to identify the prior framing and did not copy their numerical output.  The current DRC anchor advances from 2026-08-08 to 2026-08-09, so the DRC CFR calculation is recomputed below.  This v2 suffix avoids overwriting the mounted reasoning file.

Included affected countries are **DRC** and **Uganda**, as specified. Uganda is included because its own snapshot records 5 local cases (as well as 15 imported cases); it is not an import-/medevac-only country. No other country has an in-repository active-transmission series. A single imported, recovered medevac-only event would be excluded rather than represented as transmission.

`r = reported / true` is the permanent reporting rate. `u = 1-r` is the underreporting rate and `f = 1/r` the underreporting factor. The implied corrected totals below are only an interpretation of this point-in-time estimand; they are not forecast counts.

## External benchmark and method limits

External sources are used only for a high-level historical BDBV severity benchmark and for the warning about CFR-ratio interpretation, never for current-outbreak counts.

- The 2007–08 Uganda BDBV investigation reports 39 deaths among 116 confirmed/probable cases (34% CFR): [Wamala et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article).
- The acute-specimen-confirmed subset in the same outbreak had 17 deaths among 43 cases (40%): [MacNeil et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article).
- I use the midpoint, **37%**, only as an applied species-matched CFR benchmark with a deliberately wide uncertainty distribution; it is not an assertion that the current true CFR equals 37%. Cumulative reported CFRs are affected by outcome/reporting delays and differential ascertainment, as documented by [Ghani et al., *BMJ* (2015)](https://www.bmj.com/content/350/bmj.h1115).

The base distribution is logit-normal: `logit(r) ~ Normal(logit(m), sigma^2)`. For a median `m`, its quantiles are calculated at Normal z values -1.644854, -0.674490, 0, +0.674490, +1.644854. `u` and `f` are then computed from the *opposite* `r` quantile, preserving the monotone-transform relationship rather than eliciting three separate distributions.

## Country- and metric-specific synthesis

### DRC — anchor 2026-08-09

**CFR reconciliation.** The observed reported CFR is `2,011 / 4,381 = 0.45903` (45.9%). With benchmark `p = 0.370`, the relative ascertainment condition is `r_cases / r_deaths = p / observed_CFR = 0.370 / 0.45903 = 0.80605`. I set the death-reporting median to 0.760: fatal events are generally more visible than nonfatal illness, but there is no community-death registry/capture–recapture result in this counts-only input that would justify a higher value. Applying the ratio gives `0.760 × 0.80605 = 0.61260`; the selected case median is 0.613. Its median corrected CFR is `(2,011/0.760)/(4,381/0.613) = 37.1%`, close to the benchmark without forcing equality.

**Measured data-flow signals.** On 2026-08-05, the most recent DRC row with queues, there were 4,053 confirmed cases, 1,850 deaths, 694 in isolation, and 14,673 under investigation. The investigation queue is `14,673 / 4,053 = 3.62` times confirmed cases and supports lower case ascertainment / a broad case interval, but is not added to cases because many entries can be negative, duplicate, or later reported. The 2026-08-07 fallback total (3,636 cases, 1,551 deaths) is below the preceding 2026-08-06 case total (4,120) and followed by 4,209/1,916 on 2026-08-08 and 4,381/2,011 on 2026-08-09. This is a count-harmonization warning, not evidence of negative incidence, and widens uncertainty.

**Unmeasured channels and selected distributions.** The repository supplies no community-death share, unsafe-burial indicator, contact-tracing completion/gaps, testing turnaround/backlog, abscondment/distrust/access measure, insecure-area coverage measure, or independently matched case/death list. These omissions point to potentially missed community deaths and nonfatal cases but cannot support invented numeric add-ons. I encode them with logit-normal `(m, sigma)` choices: **cases `(0.613, 0.690)`** and **deaths `(0.760, 0.749442)`**. The selected reporting quantiles are cases 0.337, 0.499, 0.613, 0.716, 0.831 and deaths 0.480, 0.656, 0.760, 0.840, 0.916 (5th through 95th). Death reporting remains higher at the median because of the CFR reconciliation, but its low tail is material because community-death capture is unobserved.

**Implied present-state totals, for context only.** At the medians, reported totals imply `4,381/0.613 = 7,147` cases and `2,011/0.760 = 2,646` deaths. The reporting-rate 90% limits imply 5,270–12,986 true cases and 2,196–4,190 true deaths.

### Uganda — anchor 2026-07-28

**CFR signal.** The observed CFR is `2 / 20 = 0.100` (10.0%), substantially below the applied 34%–40% historical BDBV range. It cannot be inverted into reporting above 100% and is not evidence of hidden cases: the denominator is very small and severity mix, imported/local composition, and outcome timing can differ. It is therefore a constraint against a CFR-driven lower case-reporting median, not a numerical correction.

**Measured surveillance signals.** The 2026-07-28 dashboard snapshot reports 594 verified of 604 alerts (`594/604 = 98.3%`), 821 contacts completing follow-up of 831 listed (`821/831 = 98.8%`), zero active contacts, 2,482 persons tested, and complete reported outcomes (18 recoveries and 2 deaths). These support high, but not perfect, reporting. Death reporting is set modestly higher because fatal events are less likely than mild illness to remain entirely outside surveillance.

**Unmeasured channels and selected distributions.** This stale, small snapshot has no community-death/unsafe-burial measure, laboratory turnaround metric, care-seeking/distrust/abscondment/access measure, or independent matched list. The snapshot is 14 days before forecast date; I do **not** convert that late-reporting exposure into permanent underreporting. Instead it and the small local-case denominator widen the tails. I use `(m, sigma)` of **cases `(0.870, 0.909196)`** and **deaths `(0.930, 0.998404)`**, producing reporting quantiles of 0.600, 0.784, 0.870, 0.925, 0.968 for cases and 0.720, 0.871, 0.930, 0.963, 0.986 for deaths. The broad intervals preserve room for otherwise invisible community events while the medians reflect high measured alert/contact closure.

**Implied present-state totals, for context only.** At the medians, 20 reported cases imply `20/0.870 = 23.0` true cases and 2 reported deaths imply `2/0.930 = 2.15` true deaths. The 90% reporting limits imply 20.7–33.3 true cases and 2.03–2.78 true deaths.

## Output and self-check

Output CSV: `forecasts/underreporting/2026-08-11_full.csv`.

- It has exactly 12 data rows: 6 per country (two metrics × three quantities), the required header, and no horizon columns.
- All reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least 1.
- For every country/metric, `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1 / reporting_rate`, evaluated from the opposite quantile before rounding. For example, DRC cases: median `1-0.613=0.387` and `1/0.613=1.63`; its 90% factor limits use reporting 0.831 and 0.337, yielding 1.20 and 2.96.
- Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; rates are rounded to 3 decimals and factors to 2 decimals. The transformations remain coherent within output rounding.
- Differences by country and metric follow the measured queue/CFR signal in DRC and the measured alert/contact closure in Uganda, with broader tails for channels that the counts-only data cannot measure.
