# 2026-08-18 underreporting nowcast

## Scope, date, and anchors

This is a present-state estimate of **permanent non-ascertainment**: cases or deaths that will never enter the reported confirmed totals.  It is not a forecast of incident counts, transmission, spillover, or a model of late backfill.  `forecast_date` is 2026-08-18.

Countries included are **DRC** and **Uganda**, the country scope stipulated for this run.  The DRC has ongoing active transmission.  Uganda's source record says its outbreak was declared over on 28 July, but it is retained because the task explicitly identifies DRC and Uganda as the current country scope; the estimate therefore concerns permanent undercount in its recorded outbreak, not a claim of ongoing Ugandan transmission.  France and Germany are excluded: `data/spread-summaries/spread_summary.json` describes France as one imported case with no secondary transmission and Germany as a single medically evacuated imported responder case, rather than ongoing national transmission.

The DRC anchor is **2026-08-11: 4,566 cumulative confirmed cases and 2,128 cumulative confirmed deaths**.  These are the latest coherent INSP-derived national values in `data/processed/DRC_numerical_data_daily.csv`, also identified as the latest values in `data/processed/DRC_numerical_data_daily_metadata.json`.  The later fallback rows must not be used: they give internally impossible pairings such as one confirmed case with thousands of deaths, and the metadata labels the 15 August entry as a fallback.  Hand calculation of the reported confirmed CFR is `2,128 / 4,566 = 0.46605`, or **46.6%**.

The Uganda anchor is **2026-07-28: 20 cumulative confirmed cases and 2 cumulative deaths**, the end of the Ministry of Health dashboard extract in `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  The same extract records 15 imported and 5 local cases, 18 recoveries, zero active contacts, 831 contacts listed all-time and 821 completed follow-up.  Hand calculations: `2 / 20 = 0.100`, or **10.0% reported CFR**; `821 / 831 = 0.98797`, or **98.8%** completion among listed contacts.  The latter is not treated as total tracing coverage, only as evidence on the listed contact cohort.

## Sources read and safe use

All evidence below is from the frozen repository.  I read the latest numerical series and metadata above, `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the prior companion `reasoning/2026-08-12_underreporting.md`.  The prior was used only to identify what required re-evaluation; no quantile values were copied.  `prior_forecasts/underreporting/2026-08-12.csv` was read only for comparison and was not copied.

The qualitative summaries are used only for high-level population surveillance, access, and reporting evidence.  From the pharma summary I retain only the high-level observation that DRC care and referral capacity was repeatedly saturated or constrained; no clinical or biological procedures are used.  No numerical expected/true Bundibugyo CFR benchmark was found in the repository.  Consequently, the observed CFR is a directional ascertainment signal, not a mechanical conversion to a reporting rate and no external benchmark has been applied.

## Elicitation method

For each country and metric I elicited five quantiles for a single reporting-rate distribution, `r = reported / true`: 5th, 25th, 50th, 75th and 95th percentiles.  This is a transparent judgmental combination of the signals below, not a claim that any operational percentage equals a missing-case percentage.  The central value weights broad, repeated surveillance failures; the tails widen for structural blind spots, missing provincial reporting, and the small Uganda denominator.

The other two quantities are exact monotone transforms of the same distribution, with tails reversed:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

### DRC cases

Signals, direction, and contribution:

* **Apparent CFR:** the 46.6% reported CFR is elevated.  `context_summary.json` documents late detection, reporting delays, geographic expansion, delayed results, and high apparent CFR concerns.  In the absence of a repository expected-CFR benchmark, this supports a lower case-reporting rate directionally but is not numerically converted.
* **Contact-network gap:** for data through 10 August, `context_summary.json` reports that the 82.7% headline follow-up covered only contacts already listed, with about eight listed contacts per confirmed case versus 40–60 expected; Africa CDC estimated actual contact-tracing coverage at **12–18%**.  Later national follow-up percentages remained fragile, with substantially lower provincial values and missing health-zone reports.  This is the strongest quantitative signal for a substantial missed-case component, but it is not substituted directly for `r` because contacts are not cases.
* **Surveillance, testing, and harmonisation:** `context_summary.json` and `spread_summary.json` record weak alert escalation, incomplete contact listing, delayed laboratory-result reporting, refusal of testing, retrospective harmonisation, and erratic or absent Tshopo and Bas-Uele reporting.  These lower permanent confirmed-case ascertainment and widen the lower tail.
* **Access and care seeking:** the same summaries record insecurity, constrained mobility, treatment/referral saturation, community denial, and persons leaving care.  These lower detection of less severe infections.  Continued national reporting and response activity prevent assuming that most infections are invisible.

Combined reporting-rate quantiles for DRC cases are **0.180, 0.280, 0.380, 0.500, 0.620**.  The median implied true total is `4,566 / 0.380 = 12,015.8` cases; the 5th--95th reporting-rate implications are `4,566 / 0.620 = 7,364.5` to `4,566 / 0.180 = 25,366.7` cases.  These implied totals are context only and are not forecast outputs.

### DRC deaths

Signals, direction, and contribution:

* **Community deaths and burials:** `context_summary.json` and `npi_summary.json` document community deaths, opposition to safe and dignified burials, bodies removed by communities, and a body left without testing after removal on 15 August.  Insecurity and supply constraints also blocked 10 burial operations in Mangala on 10 August, while Wamba burial activity was briefly paralysed.  These directly support missed deaths and a wide lower reporting-rate tail.
* **Geographic/access gaps:** weak alert escalation, incomplete reporting, insecurity, and partial decontamination limit discovery and classification of deaths outside facilities.
* **Offsetting signal:** the summaries also show that many community deaths are detected by the response once an alert reaches it, and death is generally more conspicuous than a mild infection.  Therefore the central death reporting rate is higher than the case reporting rate, without assuming complete death registration.

Combined reporting-rate quantiles for DRC deaths are **0.250, 0.400, 0.540, 0.670, 0.790**.  The median implied true total is `2,128 / 0.540 = 3,940.7` deaths; the 5th--95th reporting-rate implications are `2,128 / 0.790 = 2,693.7` to `2,128 / 0.250 = 8,512.0` deaths.

### Uganda cases

Signals, direction, and contribution:

* **Documented monitored outbreak:** the processed dashboard values give 20 cases, 831 listed contacts, 821 completed follow-up, no active contacts, and 18 recoveries.  `context_summary.json` records the last reported case on 21 June and the 28 July end-of-outbreak declaration.  `npi_summary.json` documents continuing nationwide alert management, community surveillance, and reinforced point-of-entry screening through the period.  Together these support high case ascertainment.
* **Residual blind spot:** the outbreak contained five local cases, the dashboard is anchored on 28 July, and the context summary identifies trucking and continuing cross-border mobility as an importation pathway.  These are reasons not to set `r = 1.0`, especially at the lower tail.

Combined reporting-rate quantiles for Uganda cases are **0.750, 0.850, 0.930, 0.970, 0.990**.  The median implied true total is `20 / 0.930 = 21.5` cases; the 5th--95th reporting-rate implications are `20 / 0.990 = 20.2` to `20 / 0.750 = 26.7` cases.

### Uganda deaths

Signals, direction, and contribution:

* The documented closure, completed listed-contact follow-up, and nationwide mortality surveillance in `npi_summary.json` support slightly more complete death than case ascertainment at the centre.
* Only two deaths are reported, so even one missed event has a large proportional impact.  Continued cross-border exposure and the age of the dashboard anchor justify a lower tail and rule out perfect reporting.

Combined reporting-rate quantiles for Uganda deaths are **0.700, 0.840, 0.940, 0.980, 0.995**.  The median implied true total is `2 / 0.940 = 2.13` deaths; the 5th--95th reporting-rate implications are `2 / 0.995 = 2.01` to `2 / 0.700 = 2.86` deaths.

## CSV arithmetic and self-check

`forecasts/underreporting/2026-08-18.csv` has the requested header, no horizon columns, and 12 data rows: six rows for each country.  Rates are rounded to three decimals and factors to two decimals.

Examples of the hand transforms:

* DRC cases: median `1 - 0.380 = 0.620` and `1 / 0.380 = 2.63158`, written as 0.620 and 2.63.  The factor 90% interval is tail-reversed: `1 / 0.620 = 1.61290` to `1 / 0.180 = 5.55556`, written 1.61 to 5.56.
* Uganda deaths: median `1 - 0.940 = 0.060` and `1 / 0.940 = 1.06383`, written as 0.060 and 1.06.  The factor 90% interval is `1 / 0.995 = 1.00503` to `1 / 0.700 = 1.42857`, written 1.01 to 1.43.

Self-check passed by direct inspection and the arithmetic above:

* Every `reporting_rate` is in `(0,1]`; every `underreporting_rate` is in `[0,1)`; and every factor is at least 1.
* For every country/metric, `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1 / reporting_rate` at the median and interval bounds after reversing quantile tails, within displayed rounding.
* Every row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.
* There are six rows per country, with distinct case and death distributions justified above.  The much lower DRC ascertainment reflects structural surveillance and access gaps; Uganda has high but non-perfect ascertainment; and death detection is centrally higher than case detection in both countries.
