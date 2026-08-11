# 2026-08-03 underreporting nowcast

## Scope, date, and evidence

This is a present-state estimate of **permanent under-ascertainment**: reported confirmed events divided by all events that ultimately occurred.  It is not a four-week forecast, and it does not estimate ordinary late-reporting/backfill.  `forecast_date` is the supplied run date, **2026-08-03**.  I re-read the latest repository evidence and used `reasoning/2026-07-28_underreporting.md` and `prior_forecasts/underreporting/2026-07-28.csv` only as prior checks, not as values to copy.

The requested included-country set is **DRC and Uganda**.  DRC has active reported transmission: the current spread summary reports 74 new confirmed cases through 31 July in five provinces (`data/spread-summaries/spread_summary.json`).  The same source says Uganda's Ministry of Health declared the outbreak over on 28 July, after the final confirmed case on 21 June; it is nevertheless retained here because the task explicitly defines the currently affected cross-border countries as DRC and Uganda, and it had five local cases as well as 15 imported cases (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).  France is excluded: one imported case linked to the DRC outbreak, no detected secondary transmission, and monitored contacts completed follow-up.  Germany is excluded: a medically evacuated response worker in specialized treatment (`data/spread-summaries/spread_summary.json`).  Neither is a country with a reported domestic transmission episode to nowcast.

Anchors use the newest authoritative numerical count available for each country:

* **DRC, 2026-08-01:** INSP's fallback record is 3,748 confirmed cases and 1,657 confirmed deaths (`data/processed/DRC_numerical_data_daily.csv`, last row; `data/processed/DRC_numerical_data_daily_metadata.json`, `insp_fallback`).  It is preferred to lower-authority news/official-tally discrepancies because it is a date-specific national INSP series.
* **Uganda, 2026-07-28:** the MoH dashboard snapshot is 20 confirmed cases and 2 deaths, with the cases series also ending at 20 on that date (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_cases.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json`).

I also inspected the current context, spread, NPI and pharmaceutical summaries; the acceptance, effectiveness, flexible and other-findings summaries; and the offline mobility review and raw mobility mirror.  The mobility review reports seven mapped Uganda-facing points of entry with a total mean 4,357 passengers/day, but also cautions that these are static, incomplete estimates with an unknown averaging window (`data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`).  This supports residual cross-border ascertainment risk but cannot validly be converted to a reporting-rate multiplier.

## Method and quantile arithmetic

For each country and metric I elicited one judgemental distribution for reporting rate, `R = reported / true`.  Its listed order is `(q05, q25, q50, q75, q95)`.  The direct WHO-reported DRC scale assessment supplies the main numerical anchor; other quantitative signals establish direction and the width of the distribution, not one-to-one multipliers.  This avoids treating contact coverage or the proportion of deaths outside a treatment centre as the unobserved-event denominator.

For every distribution, the other two rows are exact reverse-quantile transforms before rounding:

* `underreporting_rate(q) = 1 - R(1-q)`;
* `underreporting_factor(q) = 1 / R(1-q)`.

Rates are rounded to three decimals and factors to two in the CSV.  Thus, for example, `R(q05)=0.180` becomes a factor `q95=1/0.180=5.555...=5.56`.

## DRC

### Cases

The observed national CFR is `1,657 / 3,748 = 0.442102... = 44.2%`.  The only severity benchmark applied is explicitly labelled uncertain and historical: WHO's recorded BDBV CFR was 50% in DRC in 2012, not an estimate of 2026 CFR (`data/web_research/flexible_summary.json`).  Because `44.2%` is not above that benchmark, it does not itself require a large hidden-mild-case correction.  It is a coherence check only.

The principal direct signal is the reported WHO assessment that the true DRC outbreak scale could be two to four times official figures (`data/web_research/other_findings_summary.json`): `R = 1/4` to `1/2 = 0.250–0.500`.  Several current signals support a centre below 0.5 and a lower tail below 0.25: only 32.4% of confirmed infections were detected through contact follow-up, many arose outside known lists, and the stated reasons include insecurity, displacement/mobility, delayed detection, resistance and incomplete investigations (`data/context-summaries/context_summary.json`).  On 1 August, 13,988 of 17,472 contacts were seen: `13,988 / 17,472 = 0.8007... = 80.1%`, versus a 95% operational target; provincial values were 83.4%, 75.1%, 66.7%, 66.2%, and 100%, with three Ituri zones having no usable data.  Local diagnostic gaps remained: only 1 of 13 planned Haut-Uélé laboratories was operating and Tshopo specimens/forms impaired testing; North Kivu's earlier backlog had cleared by 5 July (`data/context-summaries/context_summary.json`).

Care avoidance from fear of isolation, delayed presentation, and resistance to safe burials (`data/web_research/acceptance_summary.json`), armed-group constraints on surveillance/referral (`data/context-summaries/context_summary.json`), and current data reconciliation problems (laboratory/surveillance inconsistencies and geographic harmonisation) lower permanent case capture.  Offsetting signals are active case and community-death reviews, mortality/community surveillance, 19 operating diagnostic laboratories/testing units, and ongoing outreach (`data/npi-summaries/npi_summary.json`).  I retain the older ECDC 13-June pooled model estimate of 3.0–10.2 times reported cases only as a broad historical sensitivity, not a current country-specific calibration (`data/web_research/flexible_summary.json`).

**Combined case reporting distribution:** `R = (0.180, 0.250, 0.330, 0.420, 0.560)`.  Median implied total cases, context only, are `3,748 / 0.330 = 11,357.58`, about **11,358**.  The median factor, `1 / 0.330 = 3.0303`, is within the current two-to-four-times evidence; the wider tails admit combined access and surveillance failure or substantially successful detection without claiming perfect capture.

Hand transforms:

* underreporting rate = `(1-.560, 1-.420, 1-.330, 1-.250, 1-.180) = (0.440, 0.580, 0.670, 0.750, 0.820)`;
* factor = `(1/.560, 1/.420, 1/.330, 1/.250, 1/.180) = (1.79, 2.38, 3.03, 4.00, 5.56)`.

### Deaths

For a labelled historical-CFR coherence calculation only, the DRC observed-to-benchmark ratio is `(1,657/3,748) / 0.50 = 0.884204...`.  Multiplying the case median by this relative ratio gives `0.330 × 0.884204 = 0.291787`, which supports (but does not determine) a death-reporting median near 0.290.  The result should not be interpreted as a claim that 2026 true CFR is exactly 50%.

Death capture has a lower centre and wider lower tail than case capture.  **62.8%** of deaths in 20–26 July occurred before access to designated treatment centres, indicating late detection/referral (`data/context-summaries/context_summary.json`).  Resistance to post-mortem swabbing and safe burial persists in named Ituri areas on 1 August, directly delaying confirmation; insecurity disrupts burial teams and mortality surveillance (`data/context-summaries/context_summary.json`; `data/web_research/acceptance_summary.json`).  Mortality surveillance, retrospective community-death reviews, and safe/dignified burial activity prevent treating all outside-centre deaths as unreported (`data/npi-summaries/npi_summary.json`).  No repository source supplies a valid denominator to turn 62.8% into a death-reporting fraction.

**Combined death reporting distribution:** `R = (0.150, 0.220, 0.290, 0.370, 0.520)`.  Median implied total deaths are `1,657 / 0.290 = 5,713.79`, about **5,714**.  At the two medians, implied CFR is `5,713.79 / 11,357.58 = 0.5031`, a coherence consequence of the explicitly historical 50% benchmark, not a severity forecast.

Hand transforms:

* underreporting rate = `(1-.520, 1-.370, 1-.290, 1-.220, 1-.150) = (0.480, 0.630, 0.710, 0.780, 0.850)`;
* factor = `(1/.520, 1/.370, 1/.290, 1/.220, 1/.150) = (1.92, 2.70, 3.45, 4.55, 6.67)`.

## Uganda

### Cases

The observed CFR is `2 / 20 = 0.100 = 10.0%`.  WHO's repository-cited historical Uganda BDBV CFR is 30% (2007), explicitly not a 2026 estimate (`data/web_research/flexible_summary.json`).  With only two deaths and a different response/severity setting, the `10% / 30% = 0.333...` comparison is too sparse and non-comparable to convert into a hidden-case or hidden-death multiplier.

The high-capture centre comes from digital contact tracing, investigation of cross-border exposure clusters, and all contacts later completing 21 days of follow-up (`data/npi-summaries/npi_summary.json`); the numerical dashboard records 831 listed contacts and 821 completed follow-up (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).  Uganda had rapid response assets and discharged its last patient before the reported end declaration (`data/web_research/effectiveness_summary.json`; `data/spread-summaries/spread_summary.json`).  Reporting is still below one because five cases were locally acquired/linked, travel occurs through porous or unofficial crossings despite screening, and the static mobility data indicate material cross-border movement but no complete denominator (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/npi-summaries/npi_summary.json`; `data/processed/README_bdbv2026_mobility_data.md`).

**Combined case reporting distribution:** `R = (0.600, 0.760, 0.870, 0.940, 0.985)`.  Median implied total cases are `20 / 0.870 = 22.99`, about **23**.  The high endpoint deliberately remains below perfect ascertainment.

Hand transforms:

* underreporting rate = `(1-.985, 1-.940, 1-.870, 1-.760, 1-.600) = (0.015, 0.060, 0.130, 0.240, 0.400)`;
* factor = `(1/.985, 1/.940, 1/.870, 1/.760, 1/.600) = (1.02, 1.06, 1.15, 1.32, 1.67)`.

### Deaths

Unlike DRC, the repository provides no Uganda-specific signal of unsafe burials, community deaths, or a mortality-sampling failure.  It instead records enhanced nationwide swabbing and reporting of non-trauma deaths, particularly in high-risk border districts and Kampala (`data/npi-summaries/npi_summary.json`), supporting a slightly higher median death capture than case capture.  The two recorded deaths make the low tail necessarily broad: an off-chain unrecognized death cannot be ruled out, and the historical 30% CFR comparison is not a calibrated estimator.

**Combined death reporting distribution:** `R = (0.550, 0.750, 0.880, 0.950, 0.990)`.  Median implied total deaths are `2 / 0.880 = 2.27`, about **2.3**.  With median cases this implies `2.27 / 22.99 = 0.0989`, or 9.9%, left as small-number and non-comparable-severity uncertainty rather than attributed to unreported deaths.

Hand transforms:

* underreporting rate = `(1-.990, 1-.950, 1-.880, 1-.750, 1-.550) = (0.010, 0.050, 0.120, 0.250, 0.450)`;
* factor = `(1/.990, 1/.950, 1/.880, 1/.750, 1/.550) = (1.01, 1.05, 1.14, 1.33, 1.82)`.

## Main uncertainties and self-check

The dominant uncertainty is that no source directly measures permanent missed infections/deaths.  DRC's WHO-reported two-to-four-times scale and historical reported CFR are informative but not direct 1-August validation studies; the latter is expressly historical.  Contact coverage, out-of-centre death share, laboratory capacity, and mobility constrain direction and uncertainty but are not applied as mechanistic multipliers.  Uganda's very small counts mean its intervals remain broad despite its stronger documented response.

`forecasts/underreporting/2026-08-03.csv` has the exact requested header and 12 rows: six per country, three quantities times two metrics.  Every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least 1.  For all groups, `lo90 <= lo50 <= median <= hi50 <= hi90`; reverse-quantile transforms give `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate` for median and bounds within the specified rounding.  Case/death differences are data-justified: DRC death capture is worse because of outside-centre deaths and burial/post-mortem barriers, whereas Uganda has enhanced non-trauma-death surveillance but a wide small-denominator tail.
