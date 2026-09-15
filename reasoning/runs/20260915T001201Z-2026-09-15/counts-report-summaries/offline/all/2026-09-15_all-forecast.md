# Bundibugyo outbreak: combined population-level forecast

Run date: 2026-09-15. Shared issue time: 2026-09-15T00:49:06Z. Frozen source commit: `5f29e89228320ed3229b0a017fb1fe86389ee8e5`. This is an offline, non-actionable forecast of reported confirmed surveillance counts and population-level probabilities.

## Evidence and source handling

I read and reused `data/processed/DRC_numerical_data_daily.csv` and its metadata, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and its metadata, the screened summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, and the prior companion `reasoning/2026-09-08_all-forecast.md` plus prior CSVs under `prior_forecasts/all/` for comparison/calibration only. No internet sources or code execution were used.

Only high-level surveillance, reporting-quality, health-system, geographic-spread, movement, response, and research-status findings were used. Protocol-like laboratory, clinical, pharmaceutical-implementation, or other operational biological material was excluded.

The current processed DRC series is more authoritative than conflicting aggregator values because it is the INSP/WHO-aligned processed national series. Its metadata records the processed-series fallback through 2026-09-12. The Uganda metadata states that the dashboard snapshot ends 2026-07-28; this is retained as the latest available national anchor and treated as stale surveillance, not as proof of no ongoing transmission.

## Shared frame

- Affected countries: `DRC` and `Uganda`. Both remain in scope as active/ongoing; no recovered medevac-only country is added.
- DRC anchor: 2026-09-12, 7,200 reported confirmed cases and 3,475 reported confirmed deaths.
- Uganda anchor: 2026-07-28, 20 reported confirmed cases and 2 reported confirmed deaths.
- Week-ending convention: Sunday. The next four reporting week-ends on or after the issue date are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11.
- DRC `days_from_anchor`: 8, 15, 22, 29. Uganda `days_from_anchor`: 54, 61, 68, 75.
- Current late-reporting cohorts: DRC week-ending 2026-09-13, with the numerical series complete through Saturday 2026-09-12; Uganda week-ending 2026-07-26, the last complete Sunday represented before the 2026-07-28 snapshot.
- Neighbours: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

The numbers and turning-point files use each country's own latest reliable anchor and the same four horizon dates. The spillover file uses the DRC anchor date, `source_countries=DRC;Uganda`, and the same horizon dates. The late-reporting horizon dates are cohort-relative: DRC 2026-09-13 through 2026-10-11 and Uganda 2026-07-26 through 2026-08-23.

## Derived surveillance arithmetic

The number forecasts are for reported confirmed cases and deaths, using cumulative confirmed fields rather than suspected counts.

For DRC, the latest comparable Sunday-to-Saturday increments from the numerical series are:

- 2026-08-23 to 2026-08-29: cases `6041 - 5584 = 457`; deaths `2911 - 2680 = 231`.
- 2026-08-30 to 2026-09-05: cases `6604 - 6100 = 504`; deaths `3175 - 2950 = 225`.
- 2026-09-06 to 2026-09-12: cases `7200 - 6686 = 514`; deaths `3475 - 3226 = 249`.

The case increments are therefore 457, 504, and 514, a modest upward reported-count trend rather than a supported decline. The latest death-to-case increment ratio is `249/514 = 0.484`; the three-window ratio is `(231+225+249)/(457+504+514) = 705/1475 = 0.478`. The cumulative confirmed ratio is `3475/7200 = 0.483`. I use an approximately 0.48 lagged death-to-case path, rounded to integer weekly counts, while allowing wide uncertainty for reporting delay and ascertainment.

For Uganda, the cases file has 20 cumulative confirmed cases on 2026-07-28, and the numerical-values snapshot has 2 cumulative confirmed deaths on that date. The cases file records no additional case after the last non-zero entry in June, but the snapshot is stale by the issue date. Thus the central path is low rather than zero, and the intervals are much wider than DRC's. The observed ratio is `2/20 = 0.10`, but its denominator and surveillance age are too small to use as a stable CFR; the upper death bounds are kept non-zero.

The screened summaries provide the reporting-quality adjustments. The context summary records delayed initial detection, substantial ascertainment of suspected cases at death, persistent community-death shares, contact/alert resistance, low point-of-entry data entry in Ituri, and only 53.2% of validated suspected cases isolated/transferred during 31 August–6 September. It also records current access and IPC constraints and a recent threat to a community health worker after a death alert. The spread summary records active recent cases in North Kivu health zones including Mutwanga and Biena through 2026-09-12, a new active Sud Ubangi case on 2026-09-10, and the earlier realized DRC-to-Uganda spread. These findings support continued DRC transmission, wide ascertainment intervals, and a proximity-weighted spillover prior.

The pharma summary records ongoing use/preparation of response measures and vaccine-related activity, but no in-window efficacy estimate for a Bundibugyo-specific vaccine or therapeutic. I therefore impose no pharmaceutical-driven decline on the central paths.

## Numbers

`forecasts/all/numbers/2026-09-15.csv` contains 32 rows, 16 per country: weekly-new and cumulative cases/deaths at each of four horizons.

For DRC, the case medians are 530, 540, 550, and 560. The cumulative medians are running sums from 7,200: `7200+530=7730`, `+540=8270`, `+550=8820`, and `+560=9380`. The death medians are 255, 260, 265, and 270; cumulative medians are `3475+255=3730`, then 3,990, 4,255, and 4,525. The death-to-case weekly median ratios are `255/530=0.481`, `260/540=0.481`, `265/550=0.482`, and `270/560=0.482`, matching the data-derived approximately 0.48 path. Cumulative lower bounds are the anchor plus non-negative lower increment sums; for example, the +4 case lo50 is `7200+(430+420+410+400)=8860`, and the +4 death lo50 is `3475+(180+175+170+165)=4165`.

For Uganda, case medians are 1, 1, 1, and 2, giving cumulative medians 21, 22, 23, and 25 from the anchor 20. Death medians are 0, 0, 0, and 1, giving cumulative medians 2, 2, 2, and 3. The non-zero upper bounds preserve uncertainty from the stale snapshot and avoid treating a near-zero median as a zero upper tail. Bands widen with horizon and are much wider for Uganda.

## Turning points

`forecasts/all/turning_points/2026-09-15.csv` contains 80 rows, 40 per country. For each country, metric, and horizon, the four mutually exclusive regimes sum to one; `any_substantial_change` is the sum of plateau, peak-decline, and reacceleration. DRC case continued-trend probabilities are 0.65, 0.60, 0.57, and 0.54, consistent with the 457/504/514 case increments and the upward central path. Plateau probability increases modestly from 0.18 to 0.27, while peak-decline remains limited at 0.07–0.08 because the current series is still rising and the spread summary continues to identify active expansion.

DRC death change probabilities are lower than the matching case probabilities (0.28–0.37 versus 0.35–0.46) because deaths lag cases. Uganda probabilities are intentionally less certain and non-monotone across horizons because the latest national snapshot is old: cases have substantial plateau/change mass despite low central counts, while death change probabilities remain no greater than the corresponding case probabilities. These are point-in-time endpoint regime probabilities, not cumulative event probabilities.

## Spillover

`forecasts/all/spread/2026-09-15.csv` contains 80 rows: 8 per each of 9 neighbours and 8 aggregate rows. Country-specific imported-case probabilities are cumulative and weighted toward South Sudan, Rwanda, Burundi, Tanzania, Kenya, and the DRC–Uganda corridor; the more distant-country values are explicitly structural priors because no country-specific confirmed-case series is present for those neighbours. Local-transmission probabilities are lower than imported-case probabilities for every country and horizon.

For imported case, the country-level sums are approximately 0.247, 0.429, 0.642, and 0.891 by horizon. The aggregate values use the required complement calculation, rounded to three decimals: `1-product(1-p_i)` gives approximately 0.223, 0.359, 0.492, and 0.617. Thus each aggregate is no greater than the country-level sum and no smaller than the largest country probability. The corresponding local-transmission aggregate values are 0.079, 0.143, 0.238, and 0.359; they are non-decreasing, below the imported aggregates, and above the largest individual local probability at each horizon.

## Present-state underreporting

`forecasts/all/underreporting/2026-09-15.csv` carries one reporting-rate distribution through three coherent quantities for each metric. For DRC cases, the median reporting rate is 0.500, so underreporting is `1-0.500=0.500` and the factor is `1/0.500=2.00`. The 50% rate interval 0.380–0.620 maps to underreporting 0.620–0.380, stored ascending as 0.380–0.620, and factor 1.61–2.63; the 90% interval 0.220–0.780 maps to factor 1.28–4.55. For DRC deaths, the median rate is 0.580, underreporting is 0.420, and factor is `1/0.580=1.72`; the broad rate bounds map to the stored complement and reciprocal intervals.

Uganda case reporting is centred at 0.300, giving underreporting 0.700 and factor 3.33. Uganda death reporting is centred at 0.400, giving underreporting 0.600 and factor 2.50. Each Uganda reporting-rate quantile is no greater than the corresponding DRC quantile, reflecting the stale small-number snapshot and missing intervening national surveillance rather than a claim of a measured exact ascertainment fraction. The DRC death rate is higher than the case rate because death ascertainment is more visible in the surveillance stream, but both remain incomplete given community-death and access signals.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-09-15.csv` contains 36 rows, 18 per country. This is recoverable right truncation and is not added to the present-state permanent undercount.

For DRC cases, the median partition is `0.620 = 0.060 + 0.030 + 0.020 + 0.010 + 0.500`: the four incremental backfill fractions plus the +4 residual. Residuals are 0.560, 0.530, 0.510, and 0.500. For deaths, `0.560 = 0.060 + 0.030 + 0.020 + 0.010 + 0.440`, with residuals 0.500, 0.470, 0.450, and 0.440. The large unreported-now fractions reflect the one-day shortfall to the DRC Sunday cohort and the documented reporting/ascertainment delays; the broad intervals widen interpretation of the near-term number path.

For the stale Uganda cohort, cases use `0.780 = 0.030 + 0.020 + 0.015 + 0.015 + 0.700`, with residuals 0.750, 0.730, 0.715, and 0.700. Deaths use `0.720 = 0.030 + 0.020 + 0.015 + 0.015 + 0.640`, with residuals 0.690, 0.670, 0.655, and 0.640. The slow backfill is a conservative representation of the absence of newer Uganda national data; it is not evidence that reporting has stopped permanently.

## Cross-deliverable coherence and reconciliation

1. Numbers and turning points agree: DRC medians rise modestly, continued-trend is the largest regime, plateau is material, and peak-decline remains limited. Uganda's low central path is paired with substantial plateau/change uncertainty rather than a closed-chain assertion.
2. Numbers and underreporting agree: DRC intervals widen with horizon and the case reporting-rate distribution is wider than a fully observed series; Uganda intervals are much wider because the anchor is 49 days before issue. DRC deaths follow the observed recent case/death increment relationship.
3. Late reporting and underreporting are separate: each cohort is partitioned into incremental backfill plus a residual, and the +4 residual is same-order or larger than the corresponding permanent underreporting median. No residual is added again to the present-state factor.
4. Late reporting and numbers agree: DRC's current cohort is incomplete at the anchor date, so the 0.620/0.560 unreported-now medians support wider near-term bands and caution against reading a short-term dip as a turn. Uganda's delayed cohort carries slower and wider delay uncertainty.
5. Spillover uses the same affected set and hotspot read as the other files. Active DRC cases near the eastern border, the realized DRC-to-Uganda precedent, continuing geographic extension, and reported movement corridors lift the nearer-neighbour probabilities. No additional affected country is silently introduced.
6. The pharmaceutical evidence provides no Bundibugyo-specific in-window efficacy estimate, so no pharmaceutical-driven decline is imposed.

## Self-check

- Numbers: 32 data rows, 16 per country; all interval columns are ordered; cumulative medians and bounds equal anchor plus running non-negative increments; all cumulative values are at least the anchor.
- Turning points: 80 data rows, 40 per country; regime sums equal 1.00 at each country/metric/horizon; `any_substantial_change` equals the three change regimes; death change probability is no greater than case change probability at matching horizons.
- Spillover: 80 data rows; 8 per neighbour and 8 aggregate; country probabilities are non-decreasing; local transmission is no greater than imported case; aggregate complement-product values satisfy max/sum bounds after rounding.
- Underreporting: 12 data rows, 6 per country; rate, complement, and reciprocal quantities use common quantile transforms; Uganda reporting-rate quantiles are no greater than DRC's.
- Late reporting: 36 data rows, 18 per country; fractions are bounded and ordered; median partition identities hold; residuals are non-increasing.
- Shared forecast date is 2026-09-15. Numbers/turning-point horizons are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11, with identical country-specific anchor/days columns wherever those columns occur. All figures trace to the repository files or arithmetic transformations documented here.
