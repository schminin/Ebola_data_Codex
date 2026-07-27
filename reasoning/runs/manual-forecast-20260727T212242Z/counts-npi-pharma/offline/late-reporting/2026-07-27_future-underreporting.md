# Reporting-delay / backfill nowcast — 27 July 2026

## Scope and dates

Forecast date is **2026-07-27** (the supplied run date). The most recent reporting-week cohort is the Saturday-ending week **2026-07-25**; horizons +1 through +4 therefore end 2026-08-01, 2026-08-08, 2026-08-15 and 2026-08-22. DRC has an anchor date of 2026-07-25 and Uganda 2026-07-21, their respective newest nationally reported observations. Both DRC and Uganda are retained because the task defines them as affected countries with ongoing reported transmission. Other countries are excluded: the repository summaries describe medevac/imported cases, not an active national transmission series.

This is a conditional cohort-completeness estimate: a fraction is meaningful even where Uganda has zero current notifications. It is not an incidence forecast and uses no source outside this repository. There is no usable onset-date series, report-date/onset-date lag table, or longitudinal vintage/revision triangle in the mounted data; consequently, the evidence below supports the magnitude and likely shape only, and the uncertainty intervals are deliberately broad.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` is the authoritative INSP-derived daily national cumulative series. The last records are 2,423 cases/967 deaths on 2026-07-19, 2,536/1,033 on 2026-07-21, 2,905/1,269 on 2026-07-22, 3,075/1,354 on 2026-07-24 and 3,200/1,405 on 2026-07-25. Thus the 22 July reporting-date increment is **369 cases and 236 deaths** (= 2,905−2,536 and 1,269−1,033), a large dump; the immediately preceding 21 July increment is 63/34 and the following increments are 68/40, 102/45 and 125/51. The 19–25 July reporting-date change relative to 18 July is **856 cases and 475 deaths** (= 3,200−2,344; 1,405−930). These are notification increments, not occurrence-week counts.
* `data/processed/DRC_numerical_data_daily_metadata.json` identifies 25 July as the latest date for both confirmed cases (3,200) and deaths (1,405), identifies the INSP series, and documents several fallback/gap observations. `data/processed/outdated_INSP_reports.csv` documents one superseded 19 May report, but contains no recent numeric revision magnitude; it is therefore not used to quantify a revision rate.
* `data/npi-summaries/npi_summary.json` states that DRC operates active case finding, retrospective review of cases and community deaths, and mortality surveillance; it also records decentralized mobile/point-of-care PCR/GeneXpert testing and **16** diagnostic laboratories/testing units by 19 July. Retrospective work supports a 3–4 week tail, while diagnostic decentralisation supports most recoverable delay resolving in weeks 1–2. The same file says reporting had expanded to Ituri, North Kivu and Tshopo by 25 July, another reason not to interpret the 22 July dump as new same-day occurrence.
* `data/processed/uganda/numerical_data_uganda_cases.csv` gives 20 cumulative confirmed cases on 21 June and then zero new confirmations through its 21 July endpoint. `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives the 21 July national snapshot: 20 confirmed cases, 2 deaths, 0 active contacts, 821 contacts completing follow-up, 831 contacts listed, and 2,482 people tested. `data/processed/uganda/numerical_data_uganda_metadata.json` identifies 21 July as the dashboard as-of date (and says it was updated six days ago), making the current Saturday week right-truncated by four days at its country-specific anchor.
* `data/npi-summaries/npi_summary.json` records digital contact tracing, all contacts later completing 21-day follow-up, quarantine for high-risk contacts, and enhanced national swabbing/reporting of non-trauma deaths. These support relatively fast case catch-up in Uganda but a somewhat larger, more uncertain death-attribution delay. No `data/context-summaries`, `data/spread-summaries`, or `data/web_research` directory is mounted; no qualifying prior `reasoning/*_future-underreporting.md` exists.

## Arithmetic and chosen delay PMFs

The DRC dump is 369/856 = **43.1%** of that reporting week's case notifications and 236/475 = **49.7%** of deaths. It is evidence of a material reporting-date backlog but cannot be assigned to a single occurrence week, so I do not use either ratio as a literal missing fraction. The widening surveillance footprint, retrospective death review, and lack of a reporting-delay triangle led to median current-week missing fractions of 0.450 (cases) and 0.571 (deaths); deaths receive the slower, larger tail. Uganda’s 21 June–21 July zero run, zero active contacts, completed tracing, and four-day right truncation lead to lower conditional medians of 0.150 and 0.240, respectively, while retaining wide intervals because its current-week denominator is zero and the dashboard is stale.

Median recoverable-delay PMFs, expressed as fractions of the true current-week cohort, are:

| country / metric | missing now | +1 | +2 | +3 | +4 | residual after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.450 | 0.207 | 0.113 | 0.059 | 0.032 | 0.039 |
| DRC deaths | 0.571 | 0.228 | 0.143 | 0.086 | 0.051 | 0.063 |
| Uganda cases | 0.150 | 0.078 | 0.037 | 0.017 | 0.009 | 0.009 |
| Uganda deaths | 0.240 | 0.110 | 0.060 | 0.034 | 0.019 | 0.017 |

For example, DRC cases: 0.207 + 0.113 + 0.059 + 0.032 + 0.039 = **0.450**; the remaining fractions are 0.450−0.207=0.243, then 0.130, 0.071 and 0.039. All other CSV median rows are calculated the same way (minor 0.001 differences are rounding only). The interval endpoints were constructed as coherent alternative delay profiles: their component sums equal their corresponding missing-now endpoint to three decimals, and every still-missing path is non-increasing.

## Count scale for context only

The DRC 19–25 July notification change, 856 cases and 475 deaths, is contaminated by earlier cohorts and is not a true-cohort denominator. If used only to show scale, dividing it by the median same-week reported shares (0.550 and 0.429) gives approximately 1,556 case and 1,107 death cohort-equivalents. The median late fractions then correspond to about **322, 176, 92, 50** case-equivalents and **252, 158, 95, 56** death-equivalents over +1 to +4, with about 61 and 70 remaining after +4. Uganda has zero recent notifications, so an analogous count conversion is undefined/not informative; its CSV values remain conditional fractions rather than zero-count predictions.

## Interpretation and uncertainty

`late_report_fraction` is the incremental recoverable backfill arriving in each future week. `still_unreported_fraction` is cumulative at that point; its +4 value is only the residual after four weeks, the bridge to the separately estimated permanent undercount, not an estimate that those cases are never captured. The principal uncertainty is structural: the repository has notification-date cumulative series rather than a dated occurrence-by-reporting triangle, and DRC's large dump may combine true current transmission, older case confirmation, and surveillance expansion. The estimates therefore deliberately avoid treating surveillance expansion or retrospective reviews as direct evidence of incidence.
