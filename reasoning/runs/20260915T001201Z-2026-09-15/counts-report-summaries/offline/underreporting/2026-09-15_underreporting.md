# 2026-09-15 underreporting nowcast

## Scope and evidence

This is a present-state nowcast of permanent under-ascertainment in cumulative **reported confirmed** cases and deaths.  It is not a forecast of future incidence, transmission, geographic spread, or reporting backfill.  `forecast_date` is the run-context date, **2026-09-15**.  I used only the frozen repository data and did all arithmetic below by hand.

I read the current processed national numerical files and their metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  I also read the current consolidated qualitative summaries: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the latter was not used for any clinical or operational information.  I used only high-level surveillance, access, reporting, and mortality-ascertainment findings.  The prior companion, `reasoning/2026-09-08_underreporting.md`, and `prior_forecasts/underreporting/2026-09-08.csv` were consulted only as prior calibration checks, not copied as evidence or output.

The prompt designates **DRC and Uganda** as the affected-country scope, so both are included.  DRC has ongoing reported transmission through its anchor.  Uganda's latest available national endpoint is older and has zero active listed contacts; it is retained because the task explicitly includes the cross-border country, and its nowcast applies to that recorded national episode at its latest reliable anchor.  France (one imported case with no secondary transmission) and Germany (a medically evacuated imported responder) are excluded because the qualitative summary does not describe locally ongoing reported transmission there.

## Anchors and observed quantities

**DRC anchor: 2026-09-12.** The final DRC row reports 7,200 cumulative confirmed cases and 3,475 cumulative confirmed deaths.  The metadata identifies the same 12 September national-report fallback.  The reported confirmed CFR is `3,475 / 7,200 = 0.482638...`, or **48.3%**.

**Uganda anchor: 2026-07-28.** The final Uganda national snapshot reports 20 cumulative confirmed cases, 2 deaths, 18 recoveries, 831 listed contacts, 821 contacts completing follow-up, zero active contacts, and 3,525 persons tested.  Thus its recorded CFR is `2 / 20 = 0.100`, or **10.0%**, and listed-contact follow-up completion is `821 / 831 = 0.987966...`, or **98.8%**.  The same snapshot divides the 20 cases into 15 imported and 5 local cases.

I searched the in-repository qualitative summaries for an expected Bundibugyo CFR benchmark and found no explicit expected-CFR value.  **Applied external benchmark: none.**  The observed CFRs therefore provide direction only: the high DRC apparent CFR is compatible with missed less-severe infections and late detection, but it is not mechanically converted into a case-reporting rate.

## Method and hand calculations

For each country and metric I elicited a single distribution for `r = reported / true`.  The selected quantiles are a synthesis of concordant and conflicting signals, rather than an average of contact follow-up, alerts, or testing indicators: those measures cover only persons or events already entering surveillance and are not direct estimates of `r`.  The current signals determine both the central level and the interval width.

For reporting-rate quantiles `(r05, r25, r50, r75, r95)`, output transforms use the reversed tail:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

### DRC — cases

* **High apparent CFR and delayed discovery — lower case ascertainment.** The observed CFR is 48.3% (`3,475 / 7,200`).  `spread_summary.json` reports that some newly reported health zones had likely had transmission for weeks before their first confirmation.  In the absence of an in-repo expected-CFR benchmark, this widens and lowers the case-completeness distribution without supplying a numerical correction.
* **Known-contact coverage — strong lower-tail signal.** `context_summary.json` reports about eight contacts listed per confirmed case against an expected 40–60, and an Africa CDC estimate of only **12–18%** actual contact-tracing coverage.  On 12 September, national follow-up remained suboptimal in Haut-Uele (70.7%), Tshopo (82.0%), and Bas-Uele (83.4%).  These are upstream gaps; they cannot be read as case completeness, but support a low case-reporting tail.
* **Access and data-quality gaps — lower central rate and wide interval.** The summaries document incomplete point-of-entry reporting, low entry of alerts into the national tracker in Ituri, security/access constraints, community resistance, incomplete referral after detection (only 53.2% of validated suspected cases isolated and transferred during 31 August–6 September), and intermittent/harmonised provincial reporting.  Data harmonisation and late updates are treated as uncertainty about separating permanent omissions from eventual correction, not added as permanent missing cases.

Combined DRC case reporting-rate quantiles are **0.075, 0.135, 0.230, 0.350, 0.500**.  Implied corrected totals, for context only, are median `7,200 / 0.230 = 31,304.3`; 90% endpoints `7,200 / 0.500 = 14,400` and `7,200 / 0.075 = 96,000`.  These are not forecasts of counts.

### DRC — deaths

* **Community mortality — direct death-ascertainment risk.** `context_summary.json` reports that 75.0% of confirmed deaths occurred in the community in the week ending 6 September; it also records that only 2 of 5 intercepted bodies at two Ituri control points had documented death ascertainment on 12 September.  Earlier surveillance reports include 59 deaths on 6 July, 84.7% classified as community deaths, and WHO's assessment that community deaths were about 60% of confirmed deaths over the preceding six weeks.  The hand arithmetic for the first figure is `0.847 × 59 = 49.973`, approximately 50 community deaths.
* **Access, trust, and death-alert gaps — lower death reporting.** The summaries record a potential community death left without ascertainment after access failure, interrupted control-point operations for security, refusal/resistance, and a threat to a community health worker following a death report.  These conditions can prevent a death from becoming a confirmed death.
* **Offset — recorded deaths are more visible than non-severe infections once alerted.** The large reported community-death share shows active mortality surveillance and supports a higher death reporting rate than the case reporting rate.  It does not make the interval narrow because deaths outside the alert system may remain permanently unrecorded.

Combined DRC death reporting-rate quantiles are **0.100, 0.180, 0.320, 0.480, 0.650**.  Implied corrected deaths, for context only, are median `3,475 / 0.320 = 10,859.4`; 90% endpoints `3,475 / 0.650 = 5,346.2` and `3,475 / 0.100 = 34,750`.

### Uganda — cases

* **Positive surveillance signals — high reporting.** The final national snapshot has 821 completed follow-ups out of 831 listed contacts (`821 / 831 = 98.8%`), no active contacts, 18 recoveries plus 2 deaths accounting for the 20 reported cases, and 3,525 persons tested.  These signals support substantially better ascertainment than in DRC.
* **Residual uncertainty — no perfect reporting.** Completion is conditional on contacts already listed.  The source record is dated 28 July, the denominator is only 20 cases (including 5 local cases), and earlier context reporting documents facility-preparedness gaps.  A missed small local cluster would materially change the rate; therefore the distribution retains a meaningful lower tail and does not report perfect ascertainment.

Combined Uganda case reporting-rate quantiles are **0.650, 0.780, 0.890, 0.950, 0.990**.  Implied corrected totals, for context only, are median `20 / 0.890 = 22.47`; 90% endpoints `20 / 0.990 = 20.20` and `20 / 0.650 = 30.77`.

### Uganda — deaths

* The same high listed-contact completion and complete recorded outcome accounting support a slightly higher central death reporting rate than the case rate.
* There are only two reported deaths.  A single permanently missed death would appreciably change completeness, and listed-contact follow-up does not prove mortality ascertainment outside known chains.  This makes the lower reporting tail broader than for cases despite the higher median.

Combined Uganda death reporting-rate quantiles are **0.580, 0.740, 0.910, 0.970, 0.995**.  Implied corrected deaths, for context only, are median `2 / 0.910 = 2.20`; 90% endpoints `2 / 0.995 = 2.01` and `2 / 0.580 = 3.45`.

## Output and self-check

The CSV is `forecasts/underreporting/2026-09-15.csv`.  It has the requested header, no horizon columns, and 12 rows: six per country.

Selected transform arithmetic:

* DRC cases: `1 - 0.230 = 0.770`; `1 / 0.230 = 4.3478...` (4.35).  Its factor 90% interval is `1 / 0.500 = 2.00` to `1 / 0.075 = 13.33`.
* DRC deaths: `1 - 0.320 = 0.680`; `1 / 0.320 = 3.125` (3.13).  Its factor 90% interval is `1 / 0.650 = 1.538...` (1.54) to `1 / 0.100 = 10.00`.
* Uganda cases: `1 - 0.890 = 0.110`; `1 / 0.890 = 1.1236...` (1.12).  Its factor 90% interval is `1 / 0.990 = 1.0101...` (1.01) to `1 / 0.650 = 1.538...` (1.54).
* Uganda deaths: `1 - 0.910 = 0.090`; `1 / 0.910 = 1.0989...` (1.10).  Its factor 90% interval is `1 / 0.995 = 1.0050...` (1.01) to `1 / 0.580 = 1.7241...` (1.72).

Self-check passed:

* Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least 1.
* Within display rounding, every underreporting-rate and factor row is the reversed-tail transform of its reporting-rate row for the median, 50% bounds, and 90% bounds.
* Each row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
* There are six rows per country and the header exactly matches the requested schema.  Country and metric differences follow the cited surveillance evidence; all numerical inputs above trace to the listed frozen repository files.
