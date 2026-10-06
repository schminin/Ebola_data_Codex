# DRC Bundibugyo outbreak: consolidated population-level forecast

Forecast date: **2026-10-06**. Frozen information cutoff: **2026-10-06T14:39:38Z**. This is a non-actionable forecast of reported confirmed counts, turning-point probabilities, cross-border event probabilities, reporting completeness, and reporting delays.

## Shared frame and evidence

I used the runtime contract for the issue time and read the following repository files once for this pass: `data/processed/DRC_numerical_data_daily.csv`, its metadata JSON, the two Uganda numerical CSVs and metadata, the latest `context_summary.json` and run metadata, `spread_summary.json` and run metadata, `npi_summary.json`, `pharma_summary.json` and run metadata, all four `data/web_research/*_summary.json` files, `data/processed/README_bdbv2026_mobility_data.md`, the cross-border-movement README/metadata and processed passenger vector, and the mounted prior `reasoning/2026-09-29_all-forecast.md` plus its five CSVs. Mixed sources were used only for high-level epidemiological, surveillance, mobility, preparedness, intervention, or reporting findings.

The reference count series is the DRC national series, even where qualitative summaries report a different historical total. Its latest row on or before the cutoff is 2026-10-02:

- `anchor_date = 2026-10-02`, cases `8442`, deaths `4080`.
- The first four Sundays strictly after 2026-10-06 are 2026-10-11, 2026-10-18, 2026-10-25 and 2026-11-01.
- `days_from_anchor` is respectively 9, 16, 23 and 30.
- `current_week_ending = 2026-10-04`; its four horizon week endings are the same four Sundays.

The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**. `ANY_NEIGHBOUR` is their union. Countries with isolated imported or medically evacuated cases but no DRC land border are not in this set.

The latest six observed DRC increments in the reference series, 2026-09-27 through 2026-10-02, are cases `49, 55, 53, 76, 76, 66` and deaths `23, 30, 28, 36, 24, 38`. These are `375` cases and `179` deaths over six days, or about `62.5` and `29.8` reported events per day. The preceding 2026-09-20 through 2026-09-26 increments were cases `40, 47, 70, 56, 43, 78, 49` and deaths `27, 20, 20, 34, 19, 49, 23`; the comparison is noisy and is interpreted as active transmission plus reporting variation, not as a clean instantaneous rate.

The context and spread summaries describe early detection delay, retrospective additions and harmonisation, community deaths, incomplete body/alert ascertainment, access and insecurity barriers, and gaps in contact and point-of-entry reporting. They also identify active Ituri/North Kivu corridors and a quieter South Kivu signal. The NPI summaries record continuing surveillance, triage, IPC/WASH, screening and contact-follow-up work through the latest reporting period. The pharmaceutical/web summaries support considering vaccination/response activity as a modest mitigation influence but do not provide a population-level interim effect estimate that can be safely applied as a quantified step change in this four-week window. I therefore use a central flattening/declining reported path with a substantial rebound and backlog tail, rather than assuming either disappearance or a sudden intervention effect.

## Hand-built common predictive frame

For each metric I used a 100-path hand scenario distribution. Paths vary the weekly reported rate, backlog arrival, and endpoint regime: continued current trend, plateau, peak followed by decline, or reacceleration. Each path is cumulative by construction: its cumulative count equals the anchor plus the pathwise sum of its new counts. The CSV interval columns are the 5th, 10th, 15th, ..., 95th percentiles in the order `lo90, lo80, ..., lo10, median, hi10, ..., hi90`; all values were transcribed as integer path quantiles by hand.

The new-count quantile rows used in `numbers/2026-10-06.csv` are, in the required 19-column interval order:

| metric/horizon | quantile vector for new reported counts |
|---|---|
| cases +1 | 270, 320, 370, 420, 460, 490, 520, 550, 580, **610**, 640, 680, 720, 760, 820, 890, 980, 1100, 1250 |
| cases +2 | 170, 220, 260, 300, 340, 370, 400, 430, 460, **490**, 520, 560, 600, 650, 710, 780, 880, 1000, 1150 |
| cases +3 | 130, 170, 210, 250, 280, 310, 340, 370, 400, **430**, 460, 500, 540, 590, 650, 720, 820, 940, 1080 |
| cases +4 | 110, 145, 180, 215, 245, 275, 305, 335, 365, **395**, 425, 465, 505, 555, 615, 690, 790, 900, 1030 |
| deaths +1 | 100, 130, 160, 190, 215, 240, 265, 290, 315, **340**, 365, 390, 420, 450, 490, 540, 600, 680, 780 |
| deaths +2 | 80, 105, 130, 155, 180, 205, 230, 250, 270, **290**, 310, 335, 360, 390, 430, 470, 520, 590, 680 |
| deaths +3 | 60, 80, 100, 120, 140, 160, 180, 200, 220, **225**, 240, 265, 290, 315, 345, 380, 430, 490, 570 |
| deaths +4 | 50, 70, 90, 110, 130, 150, 170, 190, 210, **225**, 240, 260, 285, 310, 345, 390, 440, 510, 600 |

The central path is therefore 610, 490, 430, 395 new cases and 340, 290, 225, 225 new deaths. The first bridge is longer than a weekly interval, and its upper central level allows for the observed 62.5 cases/day and 29.8 deaths/day plus right-truncated reporting. Later case medians taper while the death path retains a delayed-reporting floor. The death path is not a fixed fraction of cases: the anchor ratio is `4080 / 8442`, about `0.48`, while the +1 central reported ratio is `340 / 610`, about `0.56`; this is a reporting-delay/ascertainment relationship, not a biological fatality estimate.

For +1, cumulative quantiles are exactly anchor plus the corresponding new quantile. For example, cases median `8442 + 610 = 9052` and deaths median `4080 + 340 = 4420`; the same addition gives every +1 cumulative cell. For later horizons I added each path's new counts first and then read cumulative quantiles, so marginal quantiles are not added. For example, the case +2 median cumulative is 9670, not a mechanical sum of the separately rounded +1 and +2 medians; the death +2 median is 4820. This is why later cumulative rows are deliberately not simple sums of the displayed marginal medians. The cumulative medians are 9052, 9670, 9980, 10350 for cases and 4420, 4820, 5140, 5360 for deaths. Interval width grows with horizon because more reporting opportunities and more possible regime changes accumulate.

## 1. Numbers

`forecasts/all/numbers/2026-10-06.csv` has 16 rows, with cases/deaths separated and `new`/`cumulative` separated. `new +1` covers the nine-day bridge from 2026-10-02 through 2026-10-11; `new +2` through `+4` each cover the seven days ending on the horizon. Late reports arriving in these periods are already in the reported-count paths. No never-reported burden is added to the national series.

The two tables above trace every `new` value. The cumulative rows in the CSV are the pathwise cumulative quantiles from the same scenario construction; their +1 arithmetic is explicit above. The current count source is only `DRC_numerical_data_daily.csv`, as required.

## 2. Turning points

The current reported regime is active and noisy, with cases around 62.5/day in the latest six-day read and deaths around 29.8/day, after a period with lower and variable daily increments. From 2026-09-26 to 2026-10-02, the simple cumulative-growth doubling-time proxy is about 92 days for cases (`0.693 / (ln(8442/8067)/6)`) and about 93 days for deaths (`0.693 / (ln(4080/3901)/6)`); these are descriptive cumulative proxies, not forecasts of biological growth. A generation interval is not supplied in the repository, so I do not claim a formal Rt. The recent increases on 30 September and 1 October could be backlog/reporting timing, so I assign a meaningful plateau and decline probability rather than treating them as definitive reacceleration. Deaths have an additional delay signal and are classified from their own series, never from cases.

On every one of the same 100 paths, I compared the endpoint new-count level at +k with the current regime. Net upward endpoint change was labelled `reacceleration`; near-zero net change was `plateau`; a net peak followed by sustained lower endpoint was `peak_decline`; otherwise it was `continued_trend`. An up-then-down path ending near the current level was labelled plateau. The path weights are:

| metric/horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---:|---:|---:|---:|---:|
| cases +1 | 46 | 24 | 21 | 9 | 54 |
| cases +2 | 39 | 27 | 26 | 8 | 61 |
| cases +3 | 33 | 29 | 31 | 7 | 67 |
| cases +4 | 29 | 30 | 35 | 6 | 71 |
| deaths +1 | 49 | 22 | 20 | 9 | 51 |
| deaths +2 | 42 | 25 | 25 | 8 | 58 |
| deaths +3 | 35 | 27 | 31 | 7 | 65 |
| deaths +4 | 30 | 28 | 36 | 6 | 70 |

Dividing these path counts by 100 and rounding to two decimals gives every turning-point probability. For example, cases +1 are `plateau 0.24 + peak_decline 0.21 + reacceleration 0.09 = any_substantial_change 0.54`; `continued_trend 0.46 + any 0.54 = 1.00`. The same two identities hold for every metric and horizon. These are point-in-time probabilities and need not be monotone over horizons.

## 3. Cross-border spillover

The Uganda numerical file reports 20 confirmed cases by 2026-07-28, including 15 imported and 5 local cases, with 2 deaths, and no later Uganda case in the repository series. The mobility README and processed border vector give seven Uganda points of entry and 4357 mean daily passengers/30,500 mean weekly passengers in the supplied snapshot; the largest mapped daily flows are Kamango 1308, Mutwanga 1047, Mahagi 593, Aru 566 and Ariwara 448. This is a static, partial passenger snapshot, not a complete DRC-departure time series, so it is used only to rank relative exposure. The spread summary identifies the Ituri–Uganda corridor, North Kivu proximity to Rwanda, and the South Sudan-facing Dungu/Aru area as the most relevant pathways. South Kivu's quieter trajectory lowers, but does not remove, risk toward Burundi and Tanzania. Comparable current movement and preparedness measures are unavailable for Angola, Central African Republic, Republic of the Congo and Zambia; their lower risks are more uncertain.

The country-specific cumulative probabilities in `spread/2026-10-06.csv` are:

| neighbour | imported +1/+2/+3/+4 | local +1/+2/+3/+4 |
|---|---|---|
| Angola | 0.002 / 0.004 / 0.006 / 0.008 | 0.000 / 0.001 / 0.001 / 0.002 |
| Burundi | 0.025 / 0.040 / 0.055 / 0.070 | 0.006 / 0.012 / 0.020 / 0.028 |
| Central African Republic | 0.006 / 0.010 / 0.014 / 0.018 | 0.001 / 0.002 / 0.003 / 0.004 |
| Republic of the Congo | 0.003 / 0.006 / 0.009 / 0.012 | 0.001 / 0.002 / 0.003 / 0.004 |
| Rwanda | 0.035 / 0.055 / 0.075 / 0.095 | 0.008 / 0.016 / 0.028 / 0.040 |
| South Sudan | 0.060 / 0.095 / 0.130 / 0.165 | 0.010 / 0.020 / 0.032 / 0.045 |
| Tanzania | 0.010 / 0.020 / 0.030 / 0.040 | 0.003 / 0.006 / 0.010 / 0.014 |
| Uganda | 0.180 / 0.270 / 0.360 / 0.450 | 0.038 / 0.070 / 0.105 / 0.145 |
| Zambia | 0.001 / 0.002 / 0.003 / 0.004 | 0.000 / 0.000 / 0.001 / 0.001 |

These values are cumulative and non-decreasing. They incorporate the shared DRC trajectory: the active but flattening Ituri/North Kivu signal raises Uganda, South Sudan and Rwanda more than distant or weakly observed borders; the eventual decline probability prevents probabilities from being set at the earlier outbreak's levels. `local_transmission` is below `imported_case` for every country/horizon because establishment requires an import plus onward spread and adequate ascertainment.

For `ANY_NEIGHBOUR`, I assume conditional independence across countries after conditioning on the common DRC trajectory; this allows overlap without treating all events as perfectly dependent. I used `1 - product(1-p_i)` and rounded to three decimals. Hand checks from the country rows are:

- imported marginal sums: `0.322, 0.502, 0.682, 0.862`; union values in the CSV: `0.291, 0.425, 0.543, 0.644`;
- local marginal sums: `0.067, 0.129, 0.203, 0.283`; union values in the CSV: `0.066, 0.123, 0.187, 0.255`.

At each horizon the union is at least the largest country probability and no greater than the marginal sum (or 1). For example, imported +4 is between `0.450` and `min(1,0.862)`, and local +4 is between `0.145` and `0.283`.

## 4. Present-state underreporting

This nowcast covers true cases by symptom onset and true deaths by date of death up to 2026-10-02 that are never eventually confirmed. Pending reports are excluded and handled in the late-reporting file. I triangulated the high observed death-to-case ratio (`4080/8442 ≈ 0.48`) with the summaries' community-death signals, incomplete alert/body ascertainment, suspected cases not reaching standard care, contact-follow-up gaps, access/security barriers and point-of-entry reporting gaps. No independent expected-CFR series is available in the repository, and recent deaths remain subject to delay, so the observed ratio is not treated as a direct ascertainment estimator. I could not assess a complete onset-to-confirmation line list, a complete community-death denominator, the fraction of all contacts truly enumerated rather than followed, or a national care-seeking survey. Those unmeasured components are represented by wide intervals.

I assume broadly stable ascertainment over the four forecast weeks, with modest improvement already reflected in the count scenarios. The hand reporting-rate distributions are:

- cases: `0.130, 0.160, 0.190, 0.220, 0.250, 0.280, 0.310, 0.340, 0.360, median 0.380, 0.400, 0.430, 0.460, 0.490, 0.520, 0.550, 0.580, 0.620, 0.680`;
- deaths: `0.200, 0.240, 0.280, 0.320, 0.360, 0.390, 0.420, 0.450, 0.470, median 0.480, 0.500, 0.530, 0.560, 0.590, 0.620, 0.650, 0.680, 0.720, 0.780`.

Deaths receive a somewhat higher central reporting rate because mortality alerts can identify some deaths outside routine case finding, while the wide low tail preserves community-death uncertainty. The CSV's underreporting-rate rows are the reversed one-minus transform of those vectors. For cases, `median underreporting = 1-0.380 = 0.620` and `median factor = 1/0.380 = 2.63`; the outer factor checks are `1/0.680 = 1.47` at lo90 and `1/0.130 = 7.69` at hi90. For deaths, `1-0.480 = 0.520` and `1/0.480 = 2.08`; outer factors are `1/0.780 = 1.28` and `1/0.200 = 5.00`. These monotone transforms, with interval sides reversed where appropriate, trace all 18 interval values in the six exported rows.

## 5. Recent-week late reporting

The late-reporting cohort is the seven days ending 2026-10-04, by symptom onset for cases and date of death for deaths. The DRC count series is right-truncated within that cohort because it ends on 2026-10-02. The current-week missing-report medians are 0.680 for cases and 0.580 for deaths. Cases get the larger delay allowance because case confirmation/reporting can lag onset and backlog clearance; death alerts can be detected sooner, though their community denominator is less complete. I could not assess a complete onset/death line list, metric-specific delay histogram, or a full right-censoring correction; this is why the intervals are broad.

Each underlying scenario partitions current-week missing reports into four incremental weekly arrivals and a residual after +4. Median scenario arithmetic is exact:

- cases: `0.680 = 0.240 (+1) + 0.140 (+2) + 0.100 (+3) + 0.070 (+4) + 0.130 (still after +4)`. Thus median still-unreported fractions at +1..+4 are `0.440, 0.300, 0.200, 0.130`.
- deaths: `0.580 = 0.210 + 0.140 + 0.090 + 0.060 + 0.080`; median still-unreported fractions are `0.370, 0.230, 0.140, 0.080`.

The CSV contains the 19-quantile vectors from those scenario partitions. Quantiles of separate components need not add after rounding, but every underlying scenario satisfies `unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_+4` and `still_unreported_+k = unreported_this_week - sum(late_report_fraction through +k)`. The exported still-unreported rows are non-increasing with k at every quantile and are bounded by the corresponding current-week missingness distribution.

Using the median present-state rates above and assuming the cohort has the same ascertainment as the nowcast, the implied share of the true cohort confirmed by +k is `reporting_rate × (1-still_unreported_+k)`. For cases this is `0.380×0.560=0.2128`, `0.380×0.700=0.2660`, `0.380×0.800=0.3040`, `0.380×0.870=0.3306`. For deaths it is `0.480×0.630=0.3024`, `0.480×0.770=0.3696`, `0.480×0.860=0.4128`, `0.480×0.920=0.4416`. These shares are plausible for a recently right-truncated cohort with substantial never-reported burden. Late reports arriving during +1..+4 are included once in the Numbers paths; they are not added a second time. A short-term dip in reported counts is therefore interpreted jointly with this backlog rather than as a proportional drop in true incidence.

## Cross-deliverable coherence and prior comparison

The 2026-09-29 prior has the same prior anchor 2026-09-26 and median first-horizon new values of 340 cases and 205 deaths. The observed reference series from 2026-09-26 to the new anchor 2026-10-02 added 375 cases and 179 deaths in six days. This is higher than the prior case pace and slightly lower than the prior death bridge total, with daily variation and right truncation; the new forecast therefore uses a higher first-bridge case median (610 over nine days) and a higher first-bridge death median (340 over nine days) while retaining wide tails. The prior reporting-rate medians were 0.370 cases and 0.470 deaths; the new 0.380 and 0.480 are small upward adjustments for continuing response activity, not a claim that underreporting has been solved. The prior late-report medians were 0.700 cases and 0.600 deaths; the new 0.680 and 0.580 reflect the extra observed reporting but still allow a large right-truncated backlog.

The reconciliation is:

1. Numbers and turning points use the same 100-path new-count scenarios; turning-point probabilities are path classifications, not classifications of medians.
2. Numbers are reported confirmed counts. Stable ascertainment is the baseline; underreporting changes the interpretation of true burden and only modestly changes the reported-count paths through possible reporting improvement/backlog, never by adding the unreported burden to counts. Case and death paths remain separate.
3. Present underreporting is the never-reported partition. Late reporting is the recoverable delay partition. The median partitions and implied reported-by-+k arithmetic are shown above.
4. Backlog arrivals are included once in the Numbers paths and once in the late-reporting partition. The current-week right truncation explains why recent reported changes are not treated as direct incidence changes.
5. Spillover uses the same anchor and active-hotspot read. It is highest for Uganda, then South Sudan/Rwanda, because of the documented DRC trajectory, border corridors, and Uganda importation precedent; it is lower elsewhere where the repository lacks comparable current exposure data.

## Self-check

- Numbers: 16 data rows; 2 metrics × 2 types × 4 horizons; non-negative integer new counts; cumulative values are at least the anchor and non-decreasing; +1 cumulative equals anchor plus +1 new in every quantile column.
- Turning points: 40 data rows; 2 metrics × 5 events × 4 horizons; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration`; all regimes use new series.
- Spillover: 80 data rows; 9 neighbours plus `ANY_NEIGHBOUR`, 2 events × 4 horizons; country risks are non-decreasing, local is no greater than imported, and union bounds hold.
- Underreporting: 6 data rows; reporting rates are in `(0,1]`, transforms are coherent, and factor/rate interval directions are correct.
- Late reporting: 18 data rows; fractions are in `[0,1]`, still-unreported is non-increasing at every quantile, and the scenario identities are explicit.
- Shared frame: every applicable CSV uses `forecast_date=2026-10-06`, `anchor_date=2026-10-02`, the same horizon dates and `days_from_anchor`; late reporting additionally uses `current_week_ending=2026-10-04`.

The five outputs are mutually coherent population-level forecasts under the stated reporting, dependence, and scenario assumptions.
