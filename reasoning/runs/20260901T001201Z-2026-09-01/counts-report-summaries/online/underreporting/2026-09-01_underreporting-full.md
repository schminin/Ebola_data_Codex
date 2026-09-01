# Present-state underreporting nowcast — 1 September 2026

## Scope, dates, and source hierarchy

This is a country-specific nowcast of **permanent non-ascertainment** at each country anchor: the share of cases or deaths that will never enter the confirmed totals.  It is not a forecast of future transmission, not a four-week count forecast, and excludes late-reporting and reconciliation backfill of events that are already in the surveillance system.  `forecast_date` is 2026-09-01 and the frozen issue time is 2026-09-01T00:41:05Z.

The runtime scope specifies **DRC and Uganda** as the currently affected countries, so both are included.  The country-specific anchors are retained rather than inventing a common-date total.  The repository's spread summary records Uganda's 28 July declaration that its outbreak was over; inclusion here follows the task scope and estimates the permanent undercount at its last supplied national snapshot, without asserting post-anchor Ugandan transmission.  Germany and France are excluded: the repository describes their events as medically evacuated/returning responders infected in DRC, not domestic transmission (`data/context-summaries/context_summary.json`).

* **DRC anchor: 28 August 2026 — 5,945 confirmed cases and 2,862 confirmed deaths.**  These are the latest mutually coherent paired national cumulative observations in `data/processed/DRC_numerical_data_daily.csv`, and `data/processed/DRC_numerical_data_daily_metadata.json` independently identifies both series' latest date and values.  Rows after 28 August are partial INSP fallback fields (for example, 39 cases/44 deaths on 30 August), not plausible national cumulative totals, and are excluded.
* **Uganda anchor: 28 July 2026 — 20 confirmed cases and 2 deaths.**  `data/processed/uganda/numerical_data_uganda_metadata.json` labels this the dashboard as-of date; the paired totals and surveillance indicators are in `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.  The case series in `data/processed/uganda/numerical_data_uganda_cases.csv` independently ends at 20.

All current-outbreak counts and surveillance signals below come from those processed files and the supplied INSP/WHO/Africa CDC summaries in `data/{context,spread,npi,pharma}-summaries/`; no web count was used.  The one external calibration is WHO's historical reported Bundibugyo-virus-disease CFR range of 30–50% in the 2007 and 2012 outbreaks ([WHO Disease Outbreak News, 28 August 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616)).  It is a diagnostic benchmark only, not an assumed true CFR and not a replacement for the repository data.

## Estimand and combination rule

For every country and metric, `r = reported / true` is the permanent reporting rate.  I elicited a single five-quantile distribution for `r` after triangulating correlated surveillance signals.  I did **not** multiply tracing, alerts, access, community-death, and reconciliation deficits: these are overlapping manifestations of one surveillance system, and the repository supplies no independent capture lists for a capture–recapture calculation.

For reporting-rate quantiles `[p05, p25, p50, p75, p95]`, the CSV values are transforms of the unrounded same distribution: `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`.  Quantile direction reverses for both transforms.  Corrected totals below are context-only (`reported / median r`), not forecast outputs.

## Evidence, arithmetic, and elicitation

### DRC

The confirmed-count CFR is `2,862 / 5,945 = 0.4814` (48.1%).  The central reporting-rate choices imply a diagnostic corrected CFR of `0.4814 × (0.480 / 0.580) = 0.3984` (39.8%), inside WHO's broad 30–50% historical range.  This supports lower capture for non-fatal cases than deaths; the benchmark is not used alone to estimate either rate.

#### Cases

* The strongest downward signal is incomplete effective contact tracing.  The 10 August Africa CDC summary, captured in `data/context-summaries/context_summary.json`, says the 82.7% follow-up headline applies only to listed contacts; roughly eight contacts were listed per confirmed case versus an expected 40–60, implying estimated actual tracing coverage of **12–18%**.  The reported national follow-up remained 84.2%, 82.6%, 83.2%, and 85.3% on 12–15 August; Haut-Uele was 69.7% then 61.8%, with four health zones missing on 15 August.  This does not mean that 82–88% of cases are unseen—alerts and care also detect cases—but it supports a substantial case undercount and a broad lower-rate tail.
* Alert investigation and access gaps point in the same direction.  The context summary documents incomplete alert reporting/investigation, intermittently unreported provinces or health zones, low points-of-entry reporting, absconded patients in Haut-Uele and Tshopo, and insecurity affecting surveillance teams.  It also records an intercepted body released before assessment at an Isiro control point.  These overlapping signals lower case ascertainment but are not applied as independent penalties.
* The uncertainty interval is widened, rather than recast as permanent loss, by the documented continuing DHIS2 cleaning, provincial/national harmonisation, and retrospective reclassification.  Those mechanisms can produce late additions or revisions; they are intentionally not counted as permanent underreporting.

Joint case reporting-rate elicitation: `r_case = [0.250, 0.360, 0.480, 0.610, 0.740]`.  Median corrected total: `5,945 / 0.480 = 12,385` cases (rounded).

#### Deaths

* Deaths are more visible than nonfatal infections, supporting a higher central rate than for cases.  Still, `data/context-summaries/context_summary.json` records 57 hospital deaths plus **45 previously unnotified community deaths** identified in an early retrospective review; it also records persistent community-death alerts and unsafe-burial/access refusals.
* The DRC summaries specifically link attacks on burial teams and paralysis of operations at Nyankunde to delayed confirmation and under-estimation.  Later reports retain direct evidence of missed opportunities: family removal of bodies in Haut-Uele, two household refusals of decontamination in August, and the unassessed body released at Isiro.  The spread summary also records that 30 of 44 confirmed deaths on 3 August were community deaths, indicating a large share outside routine facility observation.
* Continuing safe-burial activity and the greater salience of deaths prevent assigning the case-level reporting rate to deaths.  Data reconciliation still widens the tails, but is not treated as an extra permanent-death loss.

Joint death reporting-rate elicitation: `r_death = [0.330, 0.450, 0.580, 0.700, 0.810]`.  Median corrected total: `2,862 / 0.580 = 4,934` deaths (rounded).

### Uganda

The observed confirmed-count CFR is `2 / 20 = 0.100` (10.0%).  The WHO historical 30–50% BVD benchmark is deliberately **not** imposed on this small, closed 20-case snapshot: doing so would manufacture missed cases or deaths that the Ugandan surveillance evidence does not establish.

#### Cases

* The supplied 28 July dashboard snapshot reports `821 / 831 = 0.9880` (98.8%) listed contacts completing 21-day follow-up, zero active contacts, 594 verified alerts, and 3,525 persons tested (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).  The context summary reports all 831 contacts had completed follow-up from 13 July.  These are strong upward signals for case reporting.
* Residual permanent non-ascertainment remains plausible because `10 / 831 = 0.0120` (1.2%) listed contacts do not appear as completed in the 28 July snapshot, the observed cohort is small, early presentation could delay recognition, and cross-border movement means an exposure need not have entered a listed-contact set.  These set a non-zero lower tail rather than separate multiplicative penalties.

Joint case reporting-rate elicitation: `r_case = [0.680, 0.790, 0.880, 0.940, 0.980]`.  Median corrected total: `20 / 0.880 = 22.7` cases.

#### Deaths

Deaths are likelier than nonfatal illness to trigger an alert, so the same closed-contact and alert evidence supports modestly better central death ascertainment.  The denominator of two deaths, the 1.2% incomplete-contact record, and cross-border/access uncertainty nevertheless retain a material low-rate tail and do not support perfect ascertainment.

Joint death reporting-rate elicitation: `r_death = [0.720, 0.840, 0.920, 0.965, 0.985]`.  Median corrected total: `2 / 0.920 = 2.17` deaths.

## Validation and principal uncertainty

The CSV has the required header and **12 rows** (six each for DRC and Uganda).  Every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least one.  For every country–metric group, the displayed rates and factors derive from the same unrounded `r` quantiles, so `u = 1-r` and `f = 1/r` hold for the median and interval bounds within the requested three-decimal-rate and two-decimal-factor rounding; all rows obey `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.

The DRC case/death distinction is justified by the greater visibility of deaths, counterbalanced by documented community deaths, burial disruption, access barriers, and security incidents.  The DRC–Uganda distinction follows persistent incomplete DRC listing/follow-up, alert and geographic-reporting gaps, versus Uganda's near-complete closed contact snapshot; Uganda's small death denominator is why its uncertainty is not zero.  Main uncertainty is structural ascertainment, not ordinary late reporting: known-event backfill and count harmonisation are excluded from this permanent-undercount nowcast.
