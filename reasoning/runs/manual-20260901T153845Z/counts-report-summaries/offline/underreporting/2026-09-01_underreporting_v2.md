# 2026-09-01 underreporting nowcast

## Scope and anchors

This is a present-state nowcast of permanent non-ascertainment in cumulative reported **confirmed** totals, not a forecast of incidence, transmission, spillover, regime, or late-reporting backfill. `forecast_date` is the run-context date: **2026-09-01**.

The required affected-country scope is **DRC and Uganda**, and both are included. DRC has ongoing reported transmission: the latest DRC series has new confirmed cases on 30 August and `data/spread-summaries/spread_summary.json` continues to identify the national outbreak as active. Uganda is retained because the task explicitly sets the cross-border scope to DRC and Uganda, although the same summary says the Ugandan Ministry of Health declared its small outbreak over on 28 July; its rows therefore describe permanent undercount in the recorded Ugandan outbreak, not ongoing Ugandan transmission. France (one imported case, no secondary transmission) and Germany (a medically evacuated imported responder with no local transmission) are excluded.

**DRC anchor: 2026-08-30 — 6,100 cumulative confirmed cases and 2,950 cumulative confirmed deaths.** These are the newest paired national values in `data/processed/DRC_numerical_data_daily.csv`, corroborated by `data/processed/DRC_numerical_data_daily_metadata.json` (latest date and values for both primary series). Hand calculation: `2,950 / 6,100 = 0.4836066`, or an apparent confirmed CFR of **48.4%**.

**Uganda anchor: 2026-07-28 — 20 cumulative confirmed cases and 2 deaths.** These matching values are in `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; the 20-case endpoint is corroborated by `data/processed/uganda/numerical_data_uganda_cases.csv` and its metadata. The same national snapshot records 831 contacts listed, 821 completing follow-up, zero active contacts, 18 recoveries, and 3,525 persons tested. Hand calculations: `2 / 20 = 0.100` (10.0% reported CFR) and `821 / 831 = 0.98797` (98.8% completion among listed contacts).

## Evidence and method

I read the newest available processed DRC and Uganda numerical files and metadata; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; and the mounted same-date companion reasoning file. The companion file was treated only as a prior calibration check and not copied as current evidence. The qualitative files contain material outside this surveillance task; only their high-level epidemiological and surveillance findings below were used.

No repository file supplies an expected true Bundibugyo CFR band. **Applied external benchmark: none.** The observed CFRs are consequently directional signals only: the high DRC apparent CFR is compatible with missed less-severe infections, but is not converted mechanically into a reporting rate.

For each country and metric I elicited a single distribution for reporting rate `r = reported / true`, using the listed signals qualitatively. Its five stated quantiles are the 5th, 25th, 50th, 75th, and 95th percentiles. The other CSV quantities are monotone transforms with tail reversal:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`

## Signals, arithmetic, and combined distributions

### DRC cases

* **High apparent CFR and delayed/retrospective detection — lower case reporting.** The 48.4% apparent CFR, calculated above, is high. `context_summary.json` records a May alert-to-confirmation delay after a cluster tracing back to 1 April, while `spread_summary.json` records laboratory-backlog clearance, retrospective allocation, and subsequent data cleaning/harmonisation. With no in-repo expected-CFR benchmark, these establish direction and uncertainty, not a numerical CFR correction.
* **Contact-network gaps — strong evidence for an unseen case component.** `context_summary.json` reports that the nominal 82.7% follow-up rate applied only to listed contacts: about eight were listed per confirmed case versus an expected 40–60, with Africa CDC estimating actual tracing coverage at 12–18%. By 30 August the national listed-contact follow-up figure was 86.3%, but Haut-Uele and Bas-Uele remained low (68.5% and 63.3%) and the source attributes the deficits to insufficient dedicated teams. These figures are not used as `r`; they support a wide lower tail because contact listing itself is incomplete.
* **Access and count quality — lower central rate and broader uncertainty.** The context and NPI summaries document inaccessible/insecure areas, response and reporting gaps, community resistance, people leaving care, and constraints on notification and follow-up. The spread summary also documents reconciliations and reallocations, so ordinary report revision is kept distinct from permanent missed infection.

Combined DRC case reporting-rate quantiles: **0.110, 0.185, 0.280, 0.410, 0.570**. Implied true cases for context only: median `6,100 / 0.280 = 21,785.7`; 90% endpoints `6,100 / 0.570 = 10,701.8` and `6,100 / 0.110 = 55,454.5`. These are not count forecasts.

### DRC deaths

* **Community-death and burial barriers — direct downward pressure on death ascertainment.** `spread_summary.json` records that 59 of 70 newly confirmed deaths on 6 July were community deaths, and that 30 of 44 deaths on 3 August were community deaths confirmed after death. `context_summary.json` and `npi_summary.json` record removal of bodies before assessment, refusal of safe-and-dignified burial or related response, insecurity blocking burial operations, and an intercepted body released before assessment. These mechanisms can leave deaths permanently unconfirmed.
* **Shared surveillance/access gaps — lower death reporting.** Delayed result return, incomplete contact/alert reporting, difficult access, and reconciliation gaps can also prevent a community death from being found and classified.
* **Offsetting signal — deaths more visible than less-severe infections.** Community-death alert and burial-response activity shows active efforts to detect deaths where teams can reach them. This supports a higher central death `r` than case `r`, while the documented refusals and access failures require a broad lower tail.

Combined DRC death reporting-rate quantiles: **0.170, 0.280, 0.420, 0.580, 0.740**. Implied true deaths for context only: median `2,950 / 0.420 = 7,023.8`; 90% endpoints `2,950 / 0.740 = 3,986.5` and `2,950 / 0.170 = 17,352.9`.

### Uganda cases

* **Strong recorded surveillance — high reporting.** The Uganda extract documents 831 listed contacts, 821 completed follow-up (98.8%), zero active contacts, 18 recoveries, and 3,525 people tested. The spread summary records no new Ugandan confirmed case after 21 June and the 28 July declaration that the outbreak was over. These support high ascertainment in the recorded 20-case outbreak.
* **Residual blind spot — no perfect reporting.** Completion is among **listed** contacts only; five of the 20 cases were local, and the summaries retain porous cross-border movement from active DRC areas as a surveillance challenge. With only 20 reported cases, a small missed cluster materially affects the rate.

Combined Uganda case reporting-rate quantiles: **0.740, 0.840, 0.920, 0.965, 0.990**. Implied true cases for context only: median `20 / 0.920 = 21.7`; 90% endpoints `20 / 0.990 = 20.2` and `20 / 0.740 = 27.0`.

### Uganda deaths

* The ended, small outbreak, high completed follow-up among listed contacts, and ongoing cross-border surveillance support a slightly higher central death-reporting rate than case reporting.
* The denominator is only two reported deaths. One permanently missed death would be consequential, and listed-contact completion is not proof of mortality completeness; that justifies a wider lower-reporting tail despite the high median.

Combined Uganda death reporting-rate quantiles: **0.680, 0.820, 0.930, 0.980, 0.995**. Implied true deaths for context only: median `2 / 0.930 = 2.15`; 90% endpoints `2 / 0.995 = 2.01` and `2 / 0.680 = 2.94`.

## Output arithmetic and self-check

The CSV is `forecasts/underreporting/2026-09-01.csv`. It has the exact required header, contains no horizon columns, and has 12 rows (six per country).

Hand-transform checks:

* DRC cases: median `1 - 0.280 = 0.720`; `1 / 0.280 = 3.5714`, shown as 3.57. Factor 90% interval: `1 / 0.570 = 1.7544` to `1 / 0.110 = 9.0909`, shown as 1.75–9.09.
* DRC deaths: median `1 - 0.420 = 0.580`; `1 / 0.420 = 2.3810`, shown as 2.38. Factor 90% interval: `1 / 0.740 = 1.3514` to `1 / 0.170 = 5.8824`, shown as 1.35–5.88.
* Uganda deaths: median `1 - 0.930 = 0.070`; `1 / 0.930 = 1.0753`, shown as 1.08. Factor 90% interval: `1 / 0.995 = 1.0050` to `1 / 0.680 = 1.4706`, shown as 1.01–1.47.

Self-check passed by inspection:

* Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; every factor is at least 1.
* For every country/metric, underreporting-rate and factor bounds are the reversed-tail transforms of reporting-rate bounds, within display rounding.
* Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
* There are six rows per country; country and metric differences follow the evidence above; all numerical inputs and applied benchmarks trace to repository files.
