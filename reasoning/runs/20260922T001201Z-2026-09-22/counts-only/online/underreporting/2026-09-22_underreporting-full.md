# Current underreporting nowcast — 22 September 2026

## Scope, anchors, and evidence

This is a present-state nowcast of the **permanent ascertainment gap** at the stated `anchor_date`: events that occurred by the anchor but will never be included in reported confirmed counts. It is not a four-week forecast and deliberately excludes routine reporting delay, later confirmation, and data-backlog reconciliation. `forecast_date` is 2026-09-22; frozen issue time is 2026-09-22T00:29:23Z.

All current-outbreak numerical inputs below come from repository files, not the web.

- **DRC — included.** The final row of `data/processed/DRC_numerical_data_daily.csv` and its metadata is 2026-09-19: **7,672 confirmed cases**, **3,699 confirmed deaths**, 1,879 recoveries, and 886 people in isolation. The metadata identifies the official INSP SitRep 128 as the source for this date. This is the DRC anchor.
- **Uganda — included under the task's stated currently-affected-country scope.** `data/processed/uganda/numerical_data_uganda_cases.csv`, `..._numerical_values.csv`, and `..._metadata.json` have their final snapshot on 2026-07-28: **20 confirmed cases** and **2 deaths**. It records 15 imported and five local cases, so it is not the excluded single imported/recovered medevac-only pattern. This is the Uganda anchor. Its age at issue time is `2026-09-22 - 2026-07-28 = 56` days, which is uncertainty rather than evidence of 56 days of permanent missed events.
- **Excluded countries.** France's single imported case and Germany's medical-evacuation cases are excluded: neither meets the requested affected-country scope or has a qualifying current national time series. WHO's 10 September synthesis distinguishes the 20 Uganda cases and the French and German exported/medevac cases ([WHO DON617](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617)).

I read the mounted 15 September Full reasoning and prior CSV as calibration history only; no values were copied. This run instead uses the newer DRC source row and independently re-elicits the distributions below.

## Benchmarks, arithmetic, and quantile method

The applied species-matched reported-CFR comparator is **30–50%**, midpoint **40%**, from WHO's description of the two prior Bundibugyo events ([WHO DON602](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)). It is a directional relative-capture comparator, not an assumed infection-fatality rate and not an absolute ascertainment study. This use is deliberately conservative: population-level CFRs can be biased by differential reporting of cases versus deaths, preferential capture of severe cases, and reporting delays ([Atkins et al., *BMJ* 2015](https://www.bmj.com/content/350/bmj.h1115)).

For every country and metric I specify one reporting-rate distribution, `r = reported / true`, with

`logit(r) ~ Normal(logit(m), sigma^2)`.

The reported percentiles use standard-normal values `-1.644854, -0.674490, 0, +0.674490, +1.644854` for the 5th, 25th, 50th, 75th, and 95th percentiles. The output is a transformation of the *same unrounded draws*: `underreporting_rate = 1 - r` and `underreporting_factor = 1/r`. Consequently their lower/upper bounds are the reverse of the matching reporting-rate bounds. The `m` values synthesize the qualitative signals; `sigma` captures unresolved absolute coverage. The frozen data do not include a matched-list, capture-recapture, representative community-death, or direct ascertainment study, so no signal is falsely converted into a numeric count correction.

## Country and metric assessment

### DRC — anchor 2026-09-19 (7,672 cases; 3,699 deaths)

**CFR / relative-capture signal.** The observed confirmed CFR is `3,699 / 7,672 = 0.482143` (48.2%). Compared with the 40% midpoint comparator, the required relative reporting ratio is `r_cases / r_deaths ≈ 0.400000 / 0.482143 = 0.829630`. I set the two central reporting rates to `r_cases=0.540` and `r_deaths=0.650`; their ratio is `0.540 / 0.650 = 0.830769`, and the corrected-CFR cross-check is `0.482143 × 0.540 / 0.650 = 0.400542` (40.1%). Thus the high apparent CFR supports lower case than death capture, but does not identify either absolute rate.

**Current surveillance / confirmation signal.** The live isolation stock is `886 / 7,672 = 0.115485` (11.5% of cumulative confirmed cases), showing a material active detection and confirmation burden. The most recent available investigation queue is stale (2026-08-05), with `14,673 / 4,053 = 3.620` people under investigation per confirmed case; it supports a broad low-case-capture tail but is not added to the denominator because alerts can be noncases or duplicates. In the seven days ending at the anchor, reported totals increased by `7,672 - 7,200 = 472` cases and `3,699 - 3,475 = 224` deaths, an increment CFR of `224 / 472 = 0.474576`; this reinforces the high-severity signal but cannot separately identify permanent coverage.

**Community, access, and death signal.** The repository contains no anchor-date community-death/unsafe-burial share, contact-follow-up denominator, care-seeking/abscondment measure, or quantified confirmation backlog. I therefore apply no invented numerical adjustment. High-level external context points in the under-ascertainment direction: WHO describes insecurity, displacement, mobility, and the need to scale surveillance/community work ([WHO DON615](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON615)); its September update says part of observed growth reflected strengthened surveillance and periodic reconciliation of previously unreported data ([WHO DON617](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617)). Reconciliation/backfill is excluded from this permanent-uncount estimate and widens the interval rather than increasing the factor. Deaths are generally more visible than nonfatal cases, motivating a higher central death-capture rate, but the absent community-death and access measures preserve a substantial low-capture death tail.

**Combination.** Cases use `m=0.540, sigma=1.000`; deaths use `m=0.650, sigma=1.050`. The reporting-rate percentiles (5th, 25th, 50th, 75th, 95th) are respectively:

- cases: `0.184747, 0.374222, 0.540000, 0.697376, 0.858780`;
- deaths: `0.248233, 0.477721, 0.650000, 0.790386, 0.912627`.

For context only, median implied totals are `7,672 / 0.540 = 14,207` cases and `3,699 / 0.650 = 5,691` deaths. They are not forecasts of future counts.

### Uganda — anchor 2026-07-28 (20 cases; 2 deaths)

**CFR signal.** The observed confirmed CFR is `2 / 20 = 0.100` (10.0%). Applying the 40% comparator algebraically would require relative capture above one, so it supplies no usable absolute completeness correction. With only two deaths, it is uninformative and is not used to assume perfect reporting.

**Surveillance, follow-up, and access signals.** At its anchor the repository snapshot records verified alerts `594 / 604 = 0.983444` (98.3%), completed contact follow-up `821 / 831 = 0.987967` (98.8%), zero active contacts under follow-up, and 3,525 people tested. Together these point to much stronger central capture than in DRC. The five locally acquired cases and 15 imported cases support inclusion. The frozen snapshot provides no community-death/unsafe-burial share, missed-contact measure after follow-up closed, care-seeking/abscondment measure, independent ascertainment study, or current confirmation-backlog fraction. Its 56-day staleness and small denominators therefore create a low reporting-rate tail, particularly for cases, without treating possible later dashboard updates as permanent missing events.

**Combination.** Cases use `m=0.850, sigma=1.100`; deaths use `m=0.900, sigma=1.100`. The reporting-rate percentiles (5th, 25th, 50th, 75th, 95th) are respectively:

- cases: `0.481324, 0.729613, 0.850000, 0.922481, 0.971912`;
- deaths: `0.595774, 0.810811, 0.900000, 0.949749, 0.982129`.

For context only, median implied totals are `20 / 0.850 = 23.5` cases and `2 / 0.900 = 2.22` deaths. WHO later described the country as having 20 confirmed cases after 42 days without a newly detected case, a contextual consistency check only—not a replacement for the frozen repository anchor ([WHO AFRO, 27 August](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown)).

## Output and self-check

Output: `forecasts/underreporting/2026-09-22_full.csv`. Validation code: `reasoning/code/validate_underreporting.py`.

- The CSV header exactly matches the required schema; it has 12 rows, six per country, and no horizon column.
- All unrounded reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least 1. No row assumes perfect capture.
- The validator checks each rounded row's ordering, range, country/metric coverage, six-row-per-country structure, and transformed cross-quantity coherence (allowing only the requested display rounding).
- DRC's lower case versus death capture follows the CFR relative-capture cross-check plus extensive surveillance/access uncertainty; Uganda's substantially higher capture follows its alert and follow-up completion signals, while its small, stale snapshot keeps wide tails. These are permanent-underreporting nowcasts at their anchors, not forecasts of transmission, spillover, or later reporting backfill.
