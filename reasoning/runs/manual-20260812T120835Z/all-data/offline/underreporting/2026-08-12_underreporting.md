# 2026-08-12 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope and timing

- **Forecast date:** 2026-08-12 (the supplied UTC run date). This is a present-state estimate of permanent non-ascertainment, not a +1--+4-week forecast and not a model of late reporting backfill.
- **Included countries:** DRC and Uganda, as specified by the task's affected-country definition. DRC has continuing reported transmission. Uganda's latest national dashboard is frozen at 2026-07-28 and reports that its documented transmission chain was contained; it remains included because the task explicitly identifies Uganda as affected, not because this estimate assumes a new Ugandan chain after its declaration.
- **Excluded countries:** France and Germany had single medically evacuated/imported cases with no reported local transmission, so they are not country outbreaks for this output. This is described in `data/spread-summaries/spread_summary.json` (France and Germany records).
- **Anchors:** DRC 2026-08-10, **4,449 confirmed cases and 2,061 confirmed deaths**; Uganda 2026-07-28, **20 confirmed cases and 2 deaths**. DRC is taken from the latest rows and provenance metadata in `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; Uganda is taken from `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- **Prior comparison:** no mounted same-date companion reasoning file was present. I read `prior_forecasts/underreporting/2026-08-03.csv` only as a previous solution for calibration; none of its rows were copied into this output.

The DRC apparent confirmed-count CFR is calculated by hand as

`2,061 / 4,449 = 0.46325`, or **46.3%**.

Uganda's corresponding figure is `2 / 20 = 0.100`, or **10.0%**. It is based on two deaths and a mixed imported/local set, so it is not a reliable estimator of a population fatality risk or of reporting completeness.

## Evidence read and interpretation

I reviewed the current numerical files above; the current qualitative summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; and the web-research summaries in `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`. I also read `data/processed/README_bdbv2026_mobility_data.md`, the mobility manifest, and the seven-row aggregate border-passenger file `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`. The latter records 4,357 mean daily passengers at seven covered Uganda-bound points of entry, but is static and incomplete; it is only a contextual reason to retain uncertainty about cross-border detection, not a count correction.

The current context, NPI, and pharma summaries were used qualitatively: they document surveillance/access constraints and response scale-up but provide no defensible country-wide permanent-ascertainment fraction to apply mechanically. I did not use treatment, laboratory, or biological implementation details.

### DRC cases

Signals raising the case undercount:

1. `data/web_research/other_findings_summary.json`, topic **"gap between reported and estimated true burden"**, records WHO statements reported by Al Jazeera and STAT News: actual cases could be more than double the government total, with the latter reporting a **two-to-four-times official** true scale. This is the most direct burden benchmark, though it predates the anchor and is recorded at medium confidence.
2. `data/web_research/effectiveness_summary.json`, **"contact tracing coverage"**, reports 60--80% of new cases outside monitored contact lists; 75% national and 59% Ituri follow-up in a later report; and nine in ten admissions to an MSF Bunia centre not on prior contact lists. Official follow-up of already listed contacts was about 77.7% on 5 August, but listed contacts are an incomplete denominator. This strongly favours missed community cases.
3. The same file's **"testing turnaround and patient transfer delays"** and **"sample transport and laboratory access"** entries report waits above four days, people leaving before diagnosis, hundreds of samples awaiting analysis, and physical access constraints. `flexible_summary.json`, **"test positivity, testing volume and sample backlog as ascertainment indicators"**, also records 32.1% Ituri volume-weighted positivity and documented pending samples/backlog; it is a low-confidence preprint and therefore only widens the lower reporting tail.
4. `acceptance_summary.json` documents avoidance/late presentation, hidden contacts, absconding after facility attacks, and later resistance. Its 7 August routine-service finding records a 42% April--June reduction in service use in four main hotspots. `effectiveness_summary.json` documents insecurity and response-worker disruptions. These all point toward missed cases, especially in remote or mistrust-affected communities.
5. The DRC's 46.3% observed CFR is high. The applied historical benchmark is in `data/web_research/flexible_summary.json`, topic **"BDBV CFR benchmark range and evidence gaps"**: BMC Infectious Diseases and CDC MMWR cite **25--51%** for prior BDBV outbreaks. This is an uncertain historical comparator, not a fixed expected value. A high apparent CFR is directionally consistent with missed milder cases, but reporting delays and heterogeneity prevent treating it as a direct case multiplier. The same file's CFR-heterogeneity preprint says reported CFRs index surveillance and reporting heterogeneity.

Counter-signals and exclusions: new case finding and laboratory expansion can bring previously missed cases into the confirmed series; the recorded late-July reporting backlog is therefore **not** added as permanent underreporting. Direct WHO/government count discrepancies are treated as count-harmonisation uncertainty, not an independent missing-count multiplier.

### DRC deaths

Signals raising the death undercount:

1. `effectiveness_summary.json`, **"share of deaths occurring outside treatment centres"**, reports 63% of confirmed deaths outside treatment centres in the two weeks to 30 July, 67% in the week before 7 August, and an Ituri 24-hour snapshot of 35/47 = **74%** outside treatment centres. Community deaths can still be confirmed, but these shares, unsafe handling, and uneven safe-burial capacity make missed deaths materially plausible.
2. `effectiveness_summary.json`, **"safe and dignified burial capacity"**, records delayed responses and zones without operational burial teams. `acceptance_summary.json` records burial resistance and clandestine/unsafe burials. These specifically lower fatal-event visibility.
3. The same access, insecurity, contact-listing, service-avoidance, laboratory-backlog, and count-harmonisation signals noted for cases also apply to deaths, including post-mortem detection in thinly monitored areas.

The CFR signal pulls in the other direction: deaths are likely more visible than non-fatal cases on average. The selected medians imply a corrected CFR within the repository's uncertain 25--51% benchmark rather than an implausibly high ratio driven by assuming that deaths are much less completely captured than cases.

### Uganda cases and deaths

The Uganda numerical snapshot records 20 confirmed cases, 2 deaths, 18 recoveries, 15 imported cases, 5 local cases, 831 contacts ever listed, 821 completing follow-up, zero active contacts, 2,482 persons tested, and 5,465 travellers screened (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`). `effectiveness_summary.json`, **"containment of the Ugandan transmission chain"**, records the official 28 July declaration, all cases epidemiologically linked, and surveillance/preparedness being strengthened at border districts. `acceptance_summary.json`, **"trust in Uganda's health ministry after the end-of-outbreak declaration"**, adds that all identified contacts were placed in institutional quarantine, while retaining a weak residual-distrust signal. These are strong counter-signals to a large permanent undercount.

The distribution still leaves nonzero case under-ascertainment because the border data are static, partial to seven crossings, and porous/unofficial crossing concerns remain. The case distribution has a modestly lower median reporting rate than deaths because non-fatal or mild infections are easier to miss. Death reporting has a wider low-reporting tail because only two deaths are observed, not because any source reports a community-death problem in Uganda. The 10.0% observed CFR is far below the historical BDBV benchmark, but no large death correction is inferred from it: the tiny, mixed imported/local denominator and the absence of a matching population-completeness signal make such an extrapolation unsound.

## Combination and arithmetic

I elicited one reporting-rate distribution for each country and metric after triangulating the signals above. The five entries are its 5th, 25th, 50th, 75th, and 95th percentiles. This is an evidence synthesis, not independent multiplication of correlated gaps (contact, access, and care-seeking overlap).

| Country / metric | Reporting-rate distribution: p5, p25, p50, p75, p95 | Main reconciliation |
|---|---:|---|
| DRC cases | 0.180, 0.250, 0.330, 0.420, 0.500 | Median factor 3.03 centres the repo-recorded WHO 2--4 case-scale statement; remote/unlisted cases and backlog widen the low-rate tail. |
| DRC deaths | 0.200, 0.300, 0.400, 0.520, 0.650 | Community deaths/unsafe burials support substantial missed deaths, while CFR consistency supports generally better death than case capture. |
| Uganda cases | 0.650, 0.760, 0.870, 0.940, 0.985 | Near-complete linked-chain/contact evidence, with residual border and small-outbreak uncertainty. |
| Uganda deaths | 0.550, 0.750, 0.880, 0.950, 0.990 | Similar central ascertainment, with a wider low-rate tail because only two deaths were observed. |

For each reporting-rate quantile `r`, I calculate `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`, reversing the percentile order for the two decreasing transforms. Examples, calculated by hand:

- DRC cases median: `1 - 0.330 = 0.670`; `1 / 0.330 = 3.0303`, reported as **3.03**. At the 90% bounds, `1 - 0.500 = 0.500`, `1 - 0.180 = 0.820`, `1 / 0.500 = 2.00`, and `1 / 0.180 = 5.555...`, reported as **5.56**.
- DRC deaths median: `1 - 0.400 = 0.600`; `1 / 0.400 = 2.50`.
- Uganda cases median: `1 - 0.870 = 0.130`; `1 / 0.870 = 1.149...`, reported as **1.15**.
- Uganda deaths median: `1 - 0.880 = 0.120`; `1 / 0.880 = 1.136...`, reported as **1.14**.

Implied corrected totals are context only, not forecast output counts:

- DRC cases: `4,449 / 0.330 = 13,481.8`, about **13,482** at the median; 90% reporting-rate range implies **8,898--24,717**.
- DRC deaths: `2,061 / 0.400 = 5,152.5`, about **5,153** at the median; 90% range **3,171--10,305**. The paired median implied CFR is `5,152.5 / 13,481.8 = 0.3822`, or **38.2%**, within the uncertain in-repo 25--51% historical BDBV range.
- Uganda cases: `20 / 0.870 = 23.0`; Uganda deaths: `2 / 0.880 = 2.27`. These fractional corrected totals underscore the uncertainty of inference from very small numbers.

## Output and self-check

Written output: `forecasts/underreporting/2026-08-12.csv`.

- Header exactly matches the requested schema; there are 12 data rows, six per country.
- Every reporting rate is in `(0,1]`; every underreporting rate is in `[0,1)`; every factor is at least 1.
- In every country/metric group, `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate` at the median and interval bounds, subject only to the required displayed rounding.
- Every row has `lo90 <= lo50 <= median <= hi50 <= hi90`.
- The two countries and the two metrics differ for data-supported reasons described above. No output assumes perfect ascertainment.
