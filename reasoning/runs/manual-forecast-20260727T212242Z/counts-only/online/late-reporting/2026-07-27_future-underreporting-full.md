# Recoverable reporting-delay nowcast — 27 July 2026

## Scope and frame

This is a **recoverable reporting-delay/backfill** nowcast, not an incidence forecast and not an estimate of permanent undercount. It estimates the share of an occurrence-week cohort not yet in that week's report, then apportions that missing share to reports arriving in the next four reporting weeks. The residual at +4 is only the bridge to a later permanent-undercount assessment: it contains reports expected after four weeks as well as events that may never be captured.

* Forecast date / frozen issue time: 2026-07-27 / 2026-07-27T21:22:44Z (source commit e75d169b634b586a52f02bfe843394b0b6bdab06).
* The latest ISO Sunday-ending reporting cohort is **2026-07-26**. Horizons +1 to +4 end on 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23.
* DRC's anchor is 2026-07-25 (one calendar day short of that cohort); Uganda's is 2026-07-21 (five days short). The differing anchor dates are retained in the CSV rather than silently filling a data gap.
* Affected countries are DRC and Uganda, as specified for this outbreak. There is no further country series in the frozen bundle. A medevac-only, recovered imported case would not constitute ongoing transmission and is not added as a country.

## Data used and limitations

Outbreak counts were read only from the frozen repository.

| Country | In-repository source | Latest observation / evidence used |
|---|---|---|
| DRC | data/processed/DRC_numerical_data_daily.csv; provenance in data/processed/DRC_numerical_data_daily_metadata.json | 25 July: cumulative 3,200 confirmed cases and 1,405 deaths. Metadata identifies the official INSP processed-series [raw source](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [25 July INSP sitrep](https://insp.cd/sitrep-n072-mvb_25-07-2026/) (accessed in frozen record 2026-07-27). |
| Uganda | data/processed/uganda/numerical_data_uganda_cases.csv, data/processed/uganda/numerical_data_uganda_numerical_values.csv, and data/processed/uganda/numerical_data_uganda_metadata.json | Dashboard as-of 21 July (recorded as “Updated 6 days ago”): 20 cumulative confirmed cases, 2 deaths, 0 active contacts, and 0 current admissions. There were no new confirmed cases after 21 June in the supplied daily case series. |

The requested data/context-summaries, data/spread-summaries, data/npi-summaries, data/pharma-summaries, and data/web_research directories are absent from this counts-only bundle. No prior reasoning/*_future-underreporting-full.md was mounted. Most importantly, the DRC file is a single report-date cumulative series and the Uganda file is a single dashboard extract: neither supplies a case onset date nor repeated data vintages. A conventional reporting-delay triangle therefore cannot be fitted from these data. This is why the uncertainty bands are intentionally broad, particularly for Uganda.

## Reporting-dynamics signal

For DRC, differencing the cumulative series gives 777 cases and 438 deaths reported between 20 and 25 July, with the final Sunday absent. The preceding 13–19 July span rose by 412 cases and 213 deaths. On 22 July alone the series jumped by 369 cases and 236 deaths: 7.1 and 7.4 times, respectively, the median daily increments (52 cases, 32 deaths) over the 5–21 July records. That is strong evidence of operational batching/backlog catch-up or a large reporting event, but a report-date cumulative series cannot distinguish it from a contemporaneous incidence surge. I therefore use it as evidence for a substantial, mainly 1–2-week recoverable tail—not as a retrospective reassignment of the 22 July reports to a particular onset week.

Uganda has the opposite signal: no observed current-week confirmations, but only the first two days of the 20–26 July cohort are available. The zero active-contact and admission values lower the evidence for substantial current incidence; they do not demonstrate that a hypothetical current-cohort event would have been reported in the incomplete week. Hence its conditional delay fraction is higher and much less certain than DRC's; this does **not** claim that Uganda will have many cases.

Deaths are given a longer/slower tail than cases within each country because death classification and retrospective attribution can remain pending after a case report. This is a structural delay distinction, not an assumption that all deaths are unreported.

## Method and parameterization

The framework follows the reporting-delay nowcasting principle of estimating the incomplete cohort with a discrete delay distribution and allowing uncertainty in that distribution, rather than treating the latest point as complete. McGough et al.'s [Nowcasting by Bayesian Smoothing](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/) (2020; accessed 2026-07-27) supports modeling both time-varying delays and the temporal epidemic process. WHO's [2026 diagnostic-testing guidance](https://www.who.int/publications/i/item/B09834) (13 July 2026; accessed 2026-07-27) confirms that the surveillance pathway extends from specimen collection through analysis and reporting. These sources motivate the approach only; **no numerical delay parameter was imported from the web**.

Because the necessary reporting-delay triangle is absent, I used an evidence-elicited Bayesian-scenario analogue: a discrete PMF conditional on a true current-week event, centered on the source coverage and batching signals above, with 50%/90% uncertainty ranges widened for the unidentifiable delay tail. tmp/build_late_reporting_forecast.py applies those PMFs, writes the CSV, and asserts all accounting identities and interval orderings. It is a reproducible application of the scenario model, not a claim of a fully fitted NobBS model.

Median PMF mass (fractions of the true current-week cohort) is:

| Country / metric | Missing in current-week report | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.420 | 0.170 | 0.100 | 0.055 | 0.025 | 0.070 |
| DRC deaths | 0.490 | 0.180 | 0.115 | 0.070 | 0.040 | 0.085 |
| Uganda cases | 0.520 | 0.200 | 0.130 | 0.075 | 0.040 | 0.075 |
| Uganda deaths | 0.580 | 0.200 | 0.150 | 0.100 | 0.055 | 0.075 |

For every country-metric, still_unreported(+k) = unreported_this_week − sum(late +1 through +k). For example, DRC cases are 0.420 − (0.170 + 0.100 + 0.055 + 0.025) = 0.070. The four rows each sum to their headline missing fraction, and all CSV values are fractions in [0,1].

## Implied counts — context only

The following DRC calculation is deliberately illustrative, because 20–25 July reports are report-date totals rather than a known occurrence cohort. If the 777 cases and 438 deaths reported through the DRC anchor were treated as the on-time portions, the median completions would be approximately:

| Metric | Apparent on-time reports | Implied cohort | Late +1, +2, +3, +4 | +4 residual |
|---|---:|---:|---:|---:|
| cases | 777 | 1,340 | 228, 134, 74, 33 | 94 |
| deaths | 438 | 859 | 155, 99, 60, 34 | 73 |

Uganda has zero observed current-week reports through its 21 July anchor, so dividing by an on-time fraction is undefined and would create a spurious case-count forecast. Conditional on ten true Uganda cohort events, its case PMF would allocate 2.0, 1.3, 0.75, and 0.40 late reports to +1...+4 (0.75 still missing); the death equivalent is 2.0, 1.5, 1.0, and 0.55 (0.75 still missing). Those are PMF illustrations only, not predicted counts.

## Principal uncertainties

The largest limitation is the lack of onset/report-date pairs and historical data vintages; the July 22 DRC spike could be a backlog, real transmission, or both. Uganda's source staleness makes its tail especially uncertain despite the reassuring zero-contact/admission snapshot. The model also cannot separate reports arriving after +4 from never-captured events. Its +4 residual must therefore not be read as the permanent undercount; a separate ascertainment model is required for that quantity.

