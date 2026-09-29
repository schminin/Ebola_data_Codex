# DRC permanent-underreporting nowcast — 29 September 2026

## Scope and frozen inputs

This is a present-state nowcast of the fraction of **events through the anchor** that will **never** be reported as confirmed. It is not a four-week forecast, and it deliberately excludes notification delay, later confirmation, and data-backlog reconciliation: those are eventual reports, not permanent underreporting. `forecast_date` is 2026-09-29 and the information cutoff is `2026-09-29T08:48:40Z`. The model covers **DRC only**.

The anchor is **2026-09-26**, the latest eligible DRC row with either cumulative confirmed series before the cutoff. `data/processed/DRC_numerical_data_daily.csv` supplies all current-outbreak numerical inputs:

- confirmed cases: **8,067**;
- confirmed deaths: **3,901**;
- recovered cases: 2,070; and
- suspected cases in isolation: 773.

The associated `data/processed/DRC_numerical_data_daily_metadata.json` identifies the processed source as INSP SitRep 135 dated 26 September. The confirmed CFR arithmetic is `3,901 / 8,067 = 0.483575` (48.36%). Over the seven calendar-day interval from 19 to 26 September, the series rose from 7,672 to 8,067 cases and from 3,699 to 3,901 deaths: 395 cases and 202 deaths, an increment ratio of `202 / 395 = 0.511392`. The isolation stock is `773 / 8,067 = 0.095822` (9.58%) of cumulative confirmed cases.

The code reads the CSV, finds that anchor, and writes the result: [`reasoning/code/underreporting_nowcast_2026-09-29.py`](code/underreporting_nowcast_2026-09-29.py). It uses no web case or death counts.

## Evidence and signal interpretation

The historical Bundibugyo CFR comparator is 30% (Uganda 2007) and 50% (DRC 2012), reported by WHO; I use its midpoint, 40%, only to calibrate **relative** case versus death capture, not as a clinical parameter or a direct estimate of this outbreak's true CFR ([WHO Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), accessed 2026-09-29). The usual population-data warning applies: reported CFR alone cannot identify absolute underreporting if case and death reporting differ, and epidemic CFR estimates can be biased by incomplete outcomes and ascertainment ([Atkins et al., 2015](https://www.bmj.com/content/350/bmj.h1115), accessed 2026-09-29).

The high observed CFR is directionally consistent with lower eventual confirmation of nonfatal/milder cases than deaths. The numerical relative-capture target is:

`r_cases / r_deaths = 0.400000 / 0.483575 = 0.827173`.

The newest reported increment is not used as a second independent correction: its cases are not an onset cohort with completed outcomes, and counts may have notification timing differences. Likewise, no report-pending amount is added to either denominator. This keeps the estimate about eventual confirmation, rather than mistaking outcome maturation or late reporting for permanent noncapture.

The 773-person isolation stock indicates a meaningful live detection/confirmation workload, but it is not added to true cases because it can include noncases and duplicates. The frozen series has **no** anchor-date numerical denominator for community deaths/unsafe burials, identified contacts and successful follow-up, people lost to follow-up, suspected cases never confirmed, care-seeking, abscondment, or confirmation backlogs. Those absent measures cannot quantify a correction.

High-level qualitative context is nevertheless directionally relevant. WHO reports that insecurity, displacement, limited healthcare access, and constrained response access impede surveillance, investigation, and contact tracing ([WHO DON617, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), accessed 2026-09-29). At the outbreak's start, WHO also described community deaths, access restrictions, and contacts potentially lost or never identified ([WHO DON602, 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602), accessed 2026-09-29). These sources give no safe, anchor-matched numerical ascertainment denominator, so they widen the uncertainty rather than being converted to invented missed-event counts. WHO separately notes that strengthened surveillance and reconciliation contributed to some reported growth; those delayed/reconciled records are explicitly excluded from permanent underreporting ([WHO DON617, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), accessed 2026-09-29).

## Distribution and named judgment calls

For each metric independently, let `r` be eventual reporting rate, `reported confirmed / all true events through anchor`. The model is:

`logit(r) ~ Normal(logit(m), sigma^2)`.

This is an elicited uncertainty distribution, not a claim that the time series identifies reporting completeness. The named runtime parameters are in the script:

- `HISTORICAL_CFR_LOW=0.30`, `HISTORICAL_CFR_HIGH=0.50`, and `HISTORICAL_CFR_MIDPOINT=0.40`: historical relative-capture comparator only.
- `DEATH_REPORTING_MEDIAN=0.640`: absolute central death capture. Deaths are generally more visible to surveillance than nonfatal cases, but the documented access and community-death concerns and the absent death-ascertainment denominator rule out a tight or near-complete estimate.
- `CASE_MEDIAN = DEATH_REPORTING_MEDIAN × HISTORICAL_CFR_MIDPOINT / observed_CFR = 0.640 × 0.400000 / 0.483575 = 0.529390`: case central capture. This makes the median corrected CFR exactly 40.0%: `0.483575 × 0.529390 / 0.640000 = 0.400000`.
- `CASE_LOGIT_SD=1.000`: unresolved severity-selective detection, access, contact-follow-up, suspected-not-confirmed, and community-ascertainment uncertainty. It yields an intentionally broad case reporting 5th--95th range of 0.178--0.854.
- `DEATH_LOGIT_SD=1.050`: analogous uncertainty for deaths; it permits substantial missed community deaths despite higher central visibility, giving a reporting 5th--95th range of 0.240--0.909.

Thus the evidence supports **higher central eventual reporting for deaths (0.640) than cases (0.529)**, while neither the series nor permitted context provides a direct capture-recapture or community-death study to determine either rate. The slightly larger death logit SD means its absolute uncertainty is not asserted to be lower; its upper central capture shifts its low tail above the case low tail.

For context, rather than as forecasts, applying only the permanent-gap median factors to the displayed anchor notifications gives mechanical corrected-count equivalents of `8,067 / 0.529390 = 15,238.3` cases and `3,901 / 0.640 = 6,095.3` deaths. They are **not** delay-adjusted event-time totals: the reported numerator is a notification-based cumulative series and any reports still pending belong to the separate late-reporting task.

## Quantiles, output, and checks

For percentiles 5, 10, ..., 95, the script evaluates the logit-normal quantile directly. It then transforms the same unrounded values: `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`. Since both transforms reverse rank, the lower bound of either transformed quantity uses the matching upper reporting-rate bound. Rates are rounded to three decimals and factors to two.

Output: [`forecasts/underreporting/2026-09-29_full.csv`](../forecasts/underreporting/2026-09-29_full.csv). The validation contract is [`reasoning/code/validate_underreporting_2026-09-29.py`](code/validate_underreporting_2026-09-29.py), run after generation. It confirms the exact required header, six rows, required metric/quantity coverage, range constraints, quantile ordering, and transform coherence within display rounding.

## Comparison with mounted prior

The mounted 22 September DRC-only prior used the 19 September anchor (7,672 cases and 3,699 deaths) with medians 0.540 for case reporting and 0.650 for death reporting. By the new anchor, the repository has **395** more reported cases and **202** more reported deaths; the observed reported CFR moved from `3,699 / 7,672 = 48.21%` to 48.36%, while isolation fell from 886 to 773. Permanent missed events are not observable in this one-week interval, so this is not a calibration outcome. I independently re-elicited the parameters: the updated CFR-relative ratio is 0.827173, yielding case median 0.529390 from the independently specified death median 0.640; uncertainty widths remain broad because no new direct ascertainment evidence is available.
