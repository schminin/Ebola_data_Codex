# Reporting-delay / backfill nowcast — 28 July 2026

## Scope and frame

`forecast_date` is **2026-07-28**, the run date.  The most recent reporting-week cohort ends Saturday **2026-07-25**.  Horizon +1 through +4 therefore end **2026-08-01**, **2026-08-08**, **2026-08-15**, and **2026-08-22**.  The country-specific anchors are **2026-07-25** for DRC and **2026-07-21** for Uganda: these are the last observations in their respective national processed datasets.  Thus Uganda's latest reporting week is right-truncated by four days at its anchor.

DRC and Uganda are retained: the task specifies these as the currently affected countries with ongoing reported transmission.  The Uganda data distinguish 5 local from 15 imported cases, but the country has an active national surveillance and monitoring series, so it is not a medevac-only country.  No other country is included: no other national current-outbreak series is mounted.  This is a cohort-completeness estimate even when an anchor has zero notifications; it is not a prediction of incidence.

I reviewed the previous-day `reasoning/2026-07-27_future-underreporting.md` only as a prior.  It contains the same frozen end-of-series data, and no newer numerical observation was mounted; the estimates below are re-derived from the sources listed here rather than copied from it.  `data/context-summaries`, `data/spread-summaries`, and `data/web_research` are absent, so they supply no evidence in this offline run.

## Evidence and arithmetic

* `data/processed/DRC_numerical_data_daily.csv` is an INSP-derived national cumulative notification series.  Its last six observations are 2,344 cases/930 deaths (18 July), 2,423/967 (19 July), 2,536/1,033 (21 July), 2,905/1,269 (22 July), 3,075/1,354 (24 July), and 3,200/1,405 (25 July).  Hence 22 July adds **369 cases = 2,905 - 2,536** and **236 deaths = 1,269 - 1,033**.  The full 18--25 July notification-date change is **856 cases = 3,200 - 2,344** and **475 deaths = 1,405 - 930**; the dump is **369/856 = 0.431** of those case notifications and **236/475 = 0.497** of death notifications.  These are reporting-date increments, not occurrence-week incidence, so the ratios show material backlog volatility but are not used as literal cohort missing fractions.  The next listed increases are 68/40 on 23 July, 102/45 on 24 July, and 125/51 on 25 July, confirming that the dump is not simply a single smooth daily reporting rate.
* `data/processed/DRC_numerical_data_daily_metadata.json` identifies 25 July as the latest date and 3,200 confirmed cases and 1,405 deaths as the latest values.  Its fallback records document that some late-series dates required recovered INSP values.  `data/processed/outdated_INSP_reports.csv` lists one superseded 19 May report but no recent paired numeric revision; it is therefore not a quantitative revision-rate estimate.
* `data/npi-summaries/npi_summary.json` reports DRC active case finding, retrospective reviews of cases and community deaths, and mortality surveillance; this supports a multiweek, especially death-attribution, tail.  The same file says reporting expanded to Ituri, North Kivu and Tshopo by 25 July and that mobile/point-of-care PCR and GeneXpert capacity had reached 16 diagnostic laboratories/testing units by 19 July.  Expansion can surface older notifications (increasing apparent backfill), whereas decentralised diagnostics supports a front-loaded one-to-two-week recovery.  The structured source is based on INSP, WHO AFRO and Africa CDC report histories, with INSP the authoritative national source for the numerical series.
* `data/processed/uganda/numerical_data_uganda_cases.csv` shows 20 cumulative confirmed cases on 21 June and zero new confirmations on every recorded date through 21 July.  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives the 21 July snapshot: 20 confirmed cases, 2 deaths, 0 active contacts, 821 contacts completing follow-up out of 831 ever listed, and 2,482 tested.  `data/processed/uganda/numerical_data_uganda_metadata.json` labels 21 July as the dashboard as-of date (and reports it updated seven days ago).  `data/npi-summaries/npi_summary.json` adds digital contact tracing with all contacts later completing 21-day follow-up, mandatory high-risk-contact quarantine, and enhanced nationwide swabbing/reporting of non-trauma deaths.  Together these support fast case recovery if a currently missed report exists, with a longer death-attribution tail; the stale, zero-notification endpoint keeps uncertainty wide.

No onset-date/report-date linkage, laboratory turnaround table, explicit incomplete-epi-week flag, or occurrence-date-by-vintage revision triangle is mounted.  In particular, a notification-date jump cannot identify the occurrence week of its reports.  I therefore use it to set the right-truncation/backlog level and use response evidence to set the delay shape, with deliberately broad intervals.

## Chosen delay profiles and mapping

Each row below is a fraction of the true 25 July-ending cohort.  Entries +1--+4 are incremental late reports; `residual` is still absent after four weeks.  They are a recoverable reporting-delay/backfill model, not permanent undercount estimates.

| country / metric | missing in week 0 | +1 | +2 | +3 | +4 | residual after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.450 | 0.207 | 0.113 | 0.059 | 0.032 | 0.039 |
| DRC deaths | 0.571 | 0.228 | 0.143 | 0.086 | 0.051 | 0.063 |
| Uganda cases | 0.150 | 0.078 | 0.037 | 0.017 | 0.009 | 0.009 |
| Uganda deaths | 0.240 | 0.110 | 0.060 | 0.034 | 0.019 | 0.017 |

For the medians, arithmetic is: DRC cases, **0.207 + 0.113 + 0.059 + 0.032 + 0.039 = 0.450**; DRC deaths, **0.228 + 0.143 + 0.086 + 0.051 + 0.063 = 0.571**; Uganda cases, **0.078 + 0.037 + 0.017 + 0.009 + 0.009 = 0.150**; and Uganda deaths, **0.110 + 0.060 + 0.034 + 0.019 + 0.017 = 0.240**.  `still_unreported_fraction` is subtraction from the first column: e.g., DRC cases are 0.450 - 0.207 = **0.243** at +1, then 0.243 - 0.113 = **0.130**, 0.130 - 0.059 = **0.071**, and 0.071 - 0.032 = **0.039**.  The other paths are calculated identically in the CSV.

For interval construction, I used coherent low-90, low-50, median, high-50 and high-90 profiles rather than independent intervals.  For example DRC-case missing-now endpoints are 0.300, 0.380, 0.450, 0.530 and 0.620; at each endpoint the four late components plus residual equal that endpoint.  This preserves both the endpoint ordering and the non-increasing cumulative still-missing paths after rounding.  The larger DRC death fraction and slower tail reflect retrospective community-death review and attribution, not a claim that deaths are a component of case reporting.

## Count scale and interpretation

The DRC 18--25 July notification change is contaminated by earlier cohorts, so it is not a cohort denominator.  Used only as an illustrative scale, case notifications of 856 divided by their median same-week reported share (1 - 0.450 = 0.550) imply about **1,556 case-equivalents**; the median late fractions correspond to about **322, 176, 92 and 50** in +1 through +4, with about 61 still missing after +4.  Similarly, 475 / (1 - 0.571 = 0.429) is about **1,107 death-equivalents**, implying about **252, 158, 95 and 56** late-attribution equivalents, with about 70 still missing.  Uganda has zero recent notifications, so a corresponding count conversion is undefined and is intentionally omitted.

The residual `still_unreported_fraction` at +4 is only the bridge to the separately estimated permanent-undercount tail: some or all can still arrive later.  Main uncertainty is structural--the repository contains cumulative notification dates, not a delay triangle--and DRC's 22 July dump can mix prior confirmations, current transmission and surveillance expansion.  The estimates should therefore be read as recoverable reporting-delay nowcasts for the latest cohort, not four-week count forecasts or estimates of cases/deaths never captured.

## Manual self-check

The CSV has 18 rows for each of DRC and Uganda (36 total), all required header fields, and fractions rounded to three decimals.  All values are strictly between 0 and 1.  For every country/metric, median missing-now equals the four median late fractions plus median residual above; each still-missing row is the prior still-missing amount minus the corresponding late fraction and is non-increasing.  The same identities were applied to each interval endpoint when constructing the rows; every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
