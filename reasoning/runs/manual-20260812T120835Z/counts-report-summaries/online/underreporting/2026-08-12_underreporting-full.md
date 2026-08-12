# Present-state underreporting nowcast — 12 August 2026

## Scope and anchors

This is a country-specific, present-state nowcast of **permanent** non-ascertainment at the latest reliable count date, not a forecast of future cases, deaths, backfill, transmission, regime, or spillover. `forecast_date` is 2026-08-12; the frozen issue time is 2026-08-12T15:46:48Z.

Included countries are **DRC** and **Uganda**, the supplied frame's countries with active/ongoing reported transmission. The DRC anchor is **2026-08-10**, with **4,449 confirmed cases and 2,061 confirmed deaths**. Uganda's latest dashboard anchor is **2026-07-28**, with **20 confirmed cases and 2 confirmed deaths** (18 recoveries, no active contacts). The anchors differ because this is the latest reliable national count in each repository series, not an attempt to manufacture a common reporting date. A case medevacuated to a third country is excluded: it is not evidence of domestic transmission there.

Count sources are the newest repository files: `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json` (INSP-derived DRC values, latest date 10 August), and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `uganda/numerical_data_uganda_cases.csv`, and `uganda/numerical_data_uganda_metadata.json` (Uganda dashboard as-of 28 July). No web count was used.

## Method and benchmark

For each country and metric I elicited five quantiles for the permanent reporting rate, `r = reported / true`: 5th, 25th, 50th, 75th, and 95th percentile. I jointly weighted the signals below rather than multiplying them: alert, contact, access, laboratory and community-death signals are correlated, and no independent lists exist for a defensible capture--recapture calculation. `underreporting_rate = 1-r` and `underreporting_factor = 1/r` were then calculated from the same unrounded `r` quantiles; their quantile tails are therefore reversed before display.

The sole external calibration is WHO's high-level statement that the two prior Bundibugyo outbreaks had case-fatality ratios of about **30%--50%** ([WHO Disease Outbreak News, 29 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON605)). This is a broad benchmark, not an assumed true CFR for this outbreak. WHO also documents at that time that delayed testing, security incidents, community resistance, and contact-follow-up difficulties create risks of undetected transmission; this supports the direction of the repository signals without providing current counts.

## Evidence and elicitation

### DRC

The observed national confirmed CFR at the anchor is `2,061 / 4,449 = 0.4632` (46.3%). The selected central rates imply `0.4632 × (0.560 / 0.640) = 0.4053` (40.5%) as the corrected-CFR check, within the 30%--50% benchmark. This supports poorer case than death ascertainment, but does not identify it alone.

**Cases — material permanent under-ascertainment.**

* Contact tracing only identified 32.4% of confirmed infections overall in the repository's WHO summary; on 9 August Africa CDC still identified weak alert escalation and incomplete contact listing. This points downwards for case capture.
* Coverage is uneven: the summary reports national follow-up of 83.4% on 7 August but 50.1% in Haut-Uele and 77.1% in North Kivu. Haut-Uele also had intermittent reports and weak community reach. These leave a substantial lower tail.
* Insecurity/access disruptions, community denial and distrust, care refusal and absconding, incomplete laboratory/reporting data in some expanding provinces, and count harmonisation/reclassification all lower ascertainment. The last mechanism also broadens uncertainty rather than being treated as future backfill.
* Counterweight: a large national response and extensive reported caseload make extremely low countrywide capture less plausible.

Combined quantiles are `r_case = [0.330, 0.440, 0.560, 0.680, 0.790]`. Implied current true cases are about `4,449 / 0.560 = 7,945` at the median (context only, not a count forecast).

**Deaths — under-ascertainment, but less than cases.**

* Deaths are more conspicuous, supporting a higher central reporting rate than cases.
* The repository documents that 55.4% of confirmed deaths through 2 August occurred outside designated facilities and 67.3% of confirmed deaths on 5 August were in the community. Retrospective community-death finding, refusal of post-mortem confirmation, and delayed/unsafe burial capacity all point to missed deaths that may never become confirmed.
* The same inaccessible areas, alert/listing failures, patient absconding, and data harmonisation affect deaths. These justify a broad lower tail despite their clinical conspicuousness.

Combined quantiles are `r_death = [0.410, 0.530, 0.640, 0.750, 0.840]`. Implied current true deaths are about `2,061 / 0.640 = 3,220` at the median (context only).

### Uganda

The observed CFR is `2 / 20 = 0.100` (10.0%). It lies below the broad historical benchmark, but a benchmark based on prior outbreaks cannot distinguish outcomes from ascertainment in a 20-case, two-death cohort. Imposing it would manufacture unobserved deaths contrary to the direct surveillance indicators, so it is used only as a source of uncertainty.

**Cases — limited but non-zero under-ascertainment.** The Uganda snapshot reports 831 contacts ever listed, 821 completed 21-day follow-up, no active contacts, 604 verified alerts and 2,482 persons tested; the NPI summary also describes enhanced surveillance of non-trauma deaths, especially in border districts. These all support high reporting. The 10 contacts not recorded as completing follow-up, a small denominator, and sustained informal/cross-border movement (including the last reported case, a cross-border truck driver) leave a non-zero blind spot. I use `r_case = [0.720, 0.830, 0.900, 0.950, 0.980]`, implying `20 / 0.900 = 22.2` true cases at the median (context only).

**Deaths — very limited under-ascertainment.** Enhanced death surveillance, completed contact follow-up and no active contacts support higher completeness than case reporting; the two-death denominator and the historical-CFR mismatch retain uncertainty and rule out assuming perfect capture. I use `r_death = [0.750, 0.860, 0.940, 0.970, 0.990]`, implying `2 / 0.940 = 2.1` true deaths at the median (context only).

## Validation

The CSV has the required header and **12 rows**: six per country. All displayed reporting rates are in `(0,1]`, all underreporting rates are in `[0,1)`, and all factors are at least one. For every country--metric group, the rate, underreporting rate and factor derive from the same five unrounded reporting-rate quantiles, so `u = 1-r` and `f = 1/r` hold within the requested rounding; every row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`. The material DRC case/death difference follows the community-death and access evidence; Uganda's high but non-perfect completeness follows its reported follow-up and alert coverage while retaining cross-border and small-sample uncertainty.

The main uncertainty is permanent missed detection, especially DRC infections outside known contacts and deaths occurring or buried in hard-to-reach communities. It is distinct from delayed entry or reconciliation of detected events and is not a four-week forecast.
