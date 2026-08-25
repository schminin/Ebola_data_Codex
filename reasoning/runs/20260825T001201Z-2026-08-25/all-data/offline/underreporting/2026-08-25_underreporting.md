# 2026-08-25 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope and anchors

- **Forecast date:** 2026-08-25 (the supplied UTC run date).
- **Purpose:** present-state nowcast of *permanent* non-ascertainment as of the count anchors. It is not a forecast of future infections/deaths and excludes ordinary reporting delay or later backfill.
- **Included countries:** DRC and Uganda, as explicitly specified by this task as the currently affected countries. DRC had ongoing reported transmission. Uganda's reported episode was declared over on 2026-07-28, but is retained to quantify permanent under-ascertainment in its documented cross-border episode, rather than to predict a re-introduction.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` records France as one imported, recovered case with no secondary transmission, and Germany as a medically evacuated imported case with no local transmission. Neither is a national transmission episode.
- **DRC anchor:** **2026-08-20: 5,375 confirmed cases and 2,557 confirmed deaths.** These are the latest matching national INSP series values in `data/processed/DRC_numerical_data_daily.csv`; their source-series metadata in `data/processed/DRC_numerical_data_daily_metadata.json` also identifies 20 August as the latest date/value for both series. The later 21 August row lacks deaths and the 22 August fallback (2,642 cases; 2,065 deaths) is below the preceding cumulative values, so is not a credible cumulative-count anchor.
- **Uganda anchor:** **2026-07-28: 20 confirmed cases and 2 confirmed deaths.** `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot; `data/processed/uganda/numerical_data_uganda_cases.csv` has no subsequent confirmed case.

Hand arithmetic from those source counts:

- DRC observed confirmed-count CFR = `2,557 / 5,375 = 0.47572`, or **47.6%**.
- Uganda observed confirmed-count CFR = `2 / 20 = 0.10000`, or **10.0%**.

## Evidence used

I read the latest numerical series and metadata above; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`; `data/raw/bdbv2026_mobility_data/manifest.json`; and `data/processed/README_bdbv2026_mobility_data.md`, including the cross-border mobility description and its seven-PoE processed passenger vector. I also read `reasoning/2026-08-18_underreporting.md` and `prior_forecasts/underreporting/2026-08-18.csv` only as prior calibration, not as numerical inputs or a template for this result.

The NPI and pharma summaries describe response context but do not provide a defensible national permanent-ascertainment rate, so no activity count from them is mechanically converted to missed events. The mobility material shows partial, static Uganda-bound coverage (seven PoEs only, with 4,357 mean daily passengers when its seven values are summed: `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357`); it is not an exhaustive crossing denominator and is used only to retain uncertainty around cross-border detection.

## Estimation method

For each country and metric I elicited one five-point distribution for **reporting rate** `r = reported / true`: 5th, 25th, 50th, 75th, and 95th percentiles. This is structured evidence triangulation, not a statistical pooling of incompatible surveillance denominators. The output transforms the same points exactly as `underreporting rate = 1 - r` and `underreporting factor = 1 / r`; the order reverses for the latter two quantities.

### DRC — cases

Signals and direction:

1. The direct case-scale benchmark in `data/web_research/other_findings_summary.json` ("gap between reported and estimated true burden") reports WHO statements that actual cases could be more than double the official figure and, separately, that the true scale was **two to four times** official figures. This is the central case-scale signal, but is medium confidence and unresolved between reports.
2. Contact observation is materially incomplete. `data/web_research/effectiveness_summary.json` reports 60–70% (and another account 80%) of new cases detected outside known contacts, and about 10 contacts listed per patient versus over 40 in Uganda. `data/context-summaries/context_summary.json` reports Africa CDC's 10 August estimate of only **12–18%** actual contact-tracing coverage because about eight contacts per confirmed case were listed against an expected 40–60. The later reported 82.2–85.3% follow-up is follow-up of the *listed* denominator, not evidence that the unlisted denominator is captured.
3. Access and detection gaps lower permanent case ascertainment: the effectiveness summary records waits over four days, departures before diagnosis and hundreds of samples awaiting analysis; its access entry documents insecurity, displacement and remote-area limits. The context summary records erratic/absent Tshopo alert reporting through 15 August and incomplete reports later, along with a 22 August national contact follow-up rate of 83.4% with multiple provincial omissions.
4. `data/web_research/acceptance_summary.json` documents treatment-centre avoidance, late care-seeking, mistrust, reduced symptom reporting and impeded contact tracing. These mechanisms preferentially leave milder and never-presenting infections out of confirmed counts.
5. Applied uncertain benchmark: `data/web_research/flexible_summary.json` ("BDBV CFR benchmark range and evidence gaps") gives a historical **25–51%** CFR range, corroborated there by CDC MMWR. The observed 47.6% lies inside this wide range, so it is not used as a mechanical multiplier; it supports substantial missed cases only in conjunction with the direct burden and surveillance signals.

Combined reporting-rate percentiles are **0.140, 0.200, 0.280, 0.380, 0.500**. The median corresponds to a factor of `1 / 0.280 = 3.571...`, within the repository-cited two-to-four direct burden range; the lower-reporting tail allows for geographically unequal access, unlisted contacts and missing surveillance data. Implied median corrected cases for context only: `5,375 / 0.280 = 19,196` (rounded).

### DRC — deaths

Signals and direction:

1. `data/web_research/effectiveness_summary.json` reports **63%** of confirmed deaths outside treatment centres over the two weeks to 30 July, **67%** in the preceding week, and an Ituri snapshot of `35 / 47 = 74.5%` in the community. Community death is not synonymous with non-registration, but it makes missed death notification materially more plausible.
2. The same summary records burial-team/supply shortfalls. `data/context-summaries/context_summary.json` records an unswabbed body removed by the community in Haut-Uélé on 14–15 August, a body removed for funeral ceremonies on 20 August, and **10** safe-and-dignified burial operations blocked by insecurity and a supply stockout in Mangala on 10 August. These are death-specific permanent-ascertainment risks.
3. The contact, laboratory, remote-access, Tshopo-reporting and care-seeking gaps above also apply to deaths. However, deaths are generally more visible than non-fatal infections, so the distribution has a higher reporting-rate median than cases.
4. The paired median gives an implied corrected CFR of `(2,557 / 0.360) / (5,375 / 0.280) = 0.3700`, or **37.0%**, which remains inside the repository-cited, uncertain 25–51% historical range. This is a coherence check, not a fitted CFR model.

Combined reporting-rate percentiles are **0.180, 0.250, 0.360, 0.480, 0.600**. Implied median corrected deaths for context only: `2,557 / 0.360 = 7,103` (rounded).

### Uganda — cases

Signals and direction:

1. The latest snapshot has 20 confirmed cases, 15 imported and five local, 831 contacts listed, 821 contacts completing follow-up, no active contact, 3,525 persons tested, 18 recoveries and two deaths. Those quantities are in `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.
2. `data/spread-summaries/spread_summary.json` records the final confirmed case on 21 June and the 28 July end-of-outbreak declaration. `data/web_research/effectiveness_summary.json` records the Ministry's assessment that all identified cases were epidemiologically linked, transmission chains reconstructed and identified contacts placed in institutional quarantine. These are strong counter-signals to a large permanent undercount.
3. A residual tail remains because the episode was cross-border-associated and the border mobility extract is partial/static rather than an exhaustive unofficial-crossing denominator; the same effectiveness summary flags concern over porous unofficial crossings. The reported 10.0% CFR has only two deaths and is not a direct completeness multiplier.

Combined reporting-rate percentiles are **0.620, 0.760, 0.870, 0.940, 0.980**. Implied median corrected cases for context only: `20 / 0.870 = 23` (rounded).

### Uganda — deaths

Deaths share the strong linkage, follow-up and containment counter-signals, and so their median reporting rate remains high. But only **two** reported deaths make the permanent-death completeness estimate intrinsically discrete and uncertain, and the partial cross-border observation cannot exclude all deaths outside detected chains. I therefore retain a slightly wider lower-reporting tail than for cases without treating the 10.0% observed CFR as an estimator.

Combined reporting-rate percentiles are **0.500, 0.700, 0.860, 0.950, 0.990**. Implied median corrected deaths for context only: `2 / 0.860 = 2.3`.

## Output construction and self-check

`forecasts/underreporting/2026-08-25.csv` contains 12 rows: six per country (three quantities for each of cases and deaths), with no horizon column. Rates are rounded to three decimals and factors to two decimals.

The five reporting-rate points and their transforms were hand-checked:

- DRC cases: `r = [0.140, 0.200, 0.280, 0.380, 0.500]`; `1-r = [0.860, 0.800, 0.720, 0.620, 0.500]`; `1/r = [7.14, 5.00, 3.57, 2.63, 2.00]` (each shown in output quantile order).
- DRC deaths: `r = [0.180, 0.250, 0.360, 0.480, 0.600]`; `1-r = [0.820, 0.750, 0.640, 0.520, 0.400]`; `1/r = [5.56, 4.00, 2.78, 2.08, 1.67]`.
- Uganda cases: `r = [0.620, 0.760, 0.870, 0.940, 0.980]`; `1-r = [0.380, 0.240, 0.130, 0.060, 0.020]`; `1/r = [1.61, 1.32, 1.15, 1.06, 1.02]`.
- Uganda deaths: `r = [0.500, 0.700, 0.860, 0.950, 0.990]`; `1-r = [0.500, 0.300, 0.140, 0.050, 0.010]`; `1/r = [2.00, 1.43, 1.16, 1.05, 1.01]`.

Thus every output reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least one. For every country-metric, the transformed rows agree at the median and both interval bounds within published rounding; each row has `lo90 <= lo50 <= median <= hi50 <= hi90`. The different country/metric distributions follow the evidence above: DRC's unlisted contacts, community deaths, access, burial, and reporting gaps; Uganda's closed, strongly linked episode but small death count and residual cross-border observation uncertainty.

## Main uncertainty

The dominant uncertainty is that the direct DRC two-to-four statement is a high-level reported estimate, not a matched line-list capture–recapture study, while several contact and death metrics use incompatible denominators. Some observed acceleration can be delayed confirmation/backfill, explicitly excluded from this permanent-undercount nowcast. The historical CFR range is repository-cited and broad; it is used only as an uncertainty-aware coherence constraint, not as evidence that a fixed fraction of cases or deaths was missed.
