# Bundibugyo Ebola forecast set — 2026-09-01

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities. It uses only the frozen repository evidence for task `all` (offline; shared issue time `2026-09-01T00:41:05Z`). No operational biological or clinical implementation detail is used.

## Shared frame

- Forecast date: **2026-09-01**.
- Affected countries: **DRC; Uganda**. Uganda is retained because the repository surveillance summary and national snapshot document a contained but not administratively closed chain; recovered medevac-only records are not added.
- Reliable anchors: **DRC, 2026-08-28: 5,945 confirmed cases and 2,862 confirmed deaths** from `data/processed/DRC_numerical_data_daily.csv`; **Uganda, 2026-07-28: 20 confirmed cases and 2 deaths** from `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and the Uganda case series.
- The DRC rows on 2026-08-29 and 2026-08-30 are malformed (2,911/61 and 39/44 in the confirmed case/death fields); the DRC metadata documents a 2026-08-30 fallback change. They are therefore treated as truncation/data-quality artifacts, not as a real decline. Uganda's snapshot is explicitly only through 2026-07-28.
- Reporting week-ending is Sunday. The four forecast week-endings are **2026-09-06, 2026-09-13, 2026-09-20, 2026-09-27**. DRC days from anchor are **9, 16, 23, 30**; Uganda days are **40, 47, 54, 61**. The late-reporting cohort is week-ending **2026-08-30**.
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. `ANY_NEIGHBOUR` is the union event across this set.

## Evidence read

The primary numerical sources were `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and the Uganda metadata. I also read the repository context, spread, NPI, pharma, and web-research summaries, the prior forecast CSVs dated 2026-08-03, and the mobility description plus cross-border data under `data/raw/bdbv2026_mobility_data/`.

The surveillance summaries record delayed outbreak recognition, reporting/backlog problems, community deaths and access barriers. The effectiveness summary labels early detection, response reach, IPC, funding/laboratory capacity, and several facility disruptions as not working or only partly working; it labels vaccine/therapeutic evidence too early. The acceptance summary records persistent resistance, burial and responder-safety problems, with some local counter-signals. These are used only as high-level evidence for ascertainment and trend uncertainty.

The cross-border extract is a static snapshot of passengers entering Uganda through seven PoEs, not a complete border-flow series. Its weekly means sum to:

`4,150 + 1,846 + 3,137 + 3,964 + 919 + 9,158 + 7,326 = 30,500 passengers/week`.

The largest listed corridors are Busunga (9,158/week), Mpondwe (7,326), Goli (4,150), and Vurra (3,964). Uganda's national snapshot records 15 imported and 5 local cases, documenting the realized cross-border precedent used in the spillover prior.

## 1. Reported numbers

The reliable DRC series supports continued high but slowing reported incidence. Direct arithmetic from the read rows is:

- 2026-07-25 to 2026-08-01: cases `3748 - 3200 = 548`; deaths `1657 - 1405 = 252`.
- 2026-08-01 to 2026-08-08: cases `4209 - 3748 = 461`; deaths `1916 - 1657 = 259`.
- 2026-08-08 to 2026-08-15: cases `4945 - 4209 = 736`; deaths `2325 - 1916 = 409`.
- 2026-08-15 to 2026-08-22: cases `5514 - 4945 = 569`; deaths `2642 - 2325 = 317`.
- 2026-08-22 to 2026-08-28: cases `5945 - 5514 = 431`; deaths `2862 - 2642 = 220`.

The last complete reliable slice is therefore lower than the prior two case increments, but remains large; 2026-08-24 to 2026-08-28 alone adds `5945 - 5656 = 289` cases and `2862 - 2715 = 147` deaths. The central DRC new-case path of 500, 520, 540, and 560 per week is a conservative continuation of elevated reporting with mild deceleration, not a forced peak. The central death path of 270, 280, 290, and 300 is lagged and has an incident death/case ratio of approximately `270/500 = .54`, `280/520 = .54`, `290/540 = .54`, and `300/560 = .54`, consistent with the recent observed increments (approximately 0.46, 0.56, 0.56, 0.56, and 0.51).

For DRC cumulative cases, each central value is anchor plus the running sum: `5945+500=6445`, `+520=6965`, `+540=7505`, `+560=8065`. The cumulative death values similarly are `2862+270=3132`, `+280=3412`, `+290=3702`, and `+300=4002`. Interval bands are applied to the cumulative increment, so every cumulative lower bound is at least the anchor. The bands widen with horizon and the case/death 50% and 90% bounds preserve a plausible in-band increment CFR (for example, DRC +1 50% case/death bounds are 380/190=.50 and 650/360=.55).

Uganda's case series has no new confirmed case after the 2026-06-21 increment to 20, and the 2026-07-28 snapshot remains 20 cases and 2 deaths with zero active contacts under follow-up. The central Uganda path therefore stays at zero weekly cases except one in +4, and zero deaths, while retaining non-zero upper bounds because the snapshot is stale relative to the forecast date and the late-reporting cohort is unobserved. No pharmaceutical-driven decline is assumed: the repository pharma/effectiveness summaries do not document demonstrated in-window Bundibugyo efficacy.

## 2. Turning points

The DRC case probabilities give substantial weight to a continued high regime because all reliable recent increments remain positive, but assign increasing point-in-time probability to plateau or peak/decline as the recent weekly increment falls from 736 to 431 and response/access signals remain mixed. At +1 the DRC case regime probabilities are continued trend 0.52, plateau 0.18, peak/decline 0.06, and reacceleration 0.24; at +4 they are 0.40, 0.26, 0.17, and 0.17. Each row satisfies `any_substantial_change = plateau + peak_decline + reacceleration` and the four regimes sum to 1.

Deaths have lower change probabilities than cases at every horizon because they are a lagged metric: DRC any-change is 0.40, 0.45, 0.50, 0.54 versus cases 0.48, 0.53, 0.57, 0.60. Uganda's zero-new-case sequence supports high continued-trend probabilities and low peak-decline probabilities; death change probabilities are still lower than case change probabilities. These are point-in-time endpoint classifications, so they are not required to be monotone across horizons.

## 3. Spillover

The neighbour probabilities combine (i) the active DRC source and retained Uganda chain, (ii) the realized DRC-to-Uganda precedent, (iii) the seven listed cross-border passenger corridors, and (iv) the repository's high-level spread and preparedness evidence. South Sudan, Rwanda, and the Great Lakes corridors receive the higher structural priors; the more distant or less directly connected neighbours receive lower priors. Preparedness is treated as a structural prior rather than as a measured effect because the mobility extract is static and the summary does not provide comparable country-level prevention effectiveness.

For every neighbour, `local_transmission` is below `imported_case` and both are cumulative non-decreasing probabilities. Aggregate values are the rounded union calculation `1 - product(1-p_i)`. For example, the imported-case union is approximately 0.16, 0.30, 0.44, and 0.56 at +1 through +4, while the local-transmission union is approximately 0.05, 0.11, 0.19, and 0.28. They satisfy the required bounds: each aggregate is at least the largest member probability and no larger than the sum of member probabilities.

## 4. Present-state underreporting

The DRC reporting-rate distributions are wide because the repository records delayed initial detection, continuing investigation/isolation workload, community and access barriers, and explicit late reporting/data-quality artifacts. The context/web summaries also report that 60–70% of new cases in Nizi were detected among people not already monitored as contacts and that deaths outside treatment centres were a major surveillance concern. The DRC point estimates are reporting rates 0.42 for cases and 0.50 for deaths; the corresponding median underreporting rates are `1-.42=.58` and `1-.50=.50`, with factors `1/.42=2.38` and `1/.50=2.00`.

Uganda's reporting rates are higher (0.72 cases and 0.78 deaths) because its case series is flat after June and its snapshot records zero active contacts under follow-up, but the old snapshot keeps the intervals wide. Thus Uganda's median underreporting rates (0.28 and 0.22) are no greater than DRC's. Each reporting-rate row, underreporting row, and factor row uses the same quantile ordering; the factor is the reciprocal of the reporting rate with reciprocal endpoints.

## 5. Recent-week late reporting

The DRC 2026-08-30 cohort is right-truncated: the last reliable cumulative data are 2026-08-28 and the later rows are malformed. The central fraction unreported now is 0.680 for cases and 0.600 for deaths. The deliberately slow backfill reflects the documented backlog and access problems: DRC case late-report fractions are 0.040, 0.020, 0.015, and 0.005, leaving `0.680-(.040+.020+.015+.005)=0.600` still unreported at +4; deaths leave `0.600-(.040+.025+.020+.010)=0.505`.

Uganda's current cohort is not covered by the 2026-07-28 snapshot, so its central unreported fractions are 0.520 for cases and 0.400 for deaths. The faster but uncertain backfill leaves cases `0.520-(.120+.060+.035+.015)=0.290` and deaths `0.400-(.060+.025+.015+.010)=0.290` at +4. In both countries, still-unreported fractions are non-increasing. The DRC +4 residuals are the same order as, and for cases slightly above, the permanent underreporting rates; Uganda's are the same order as its lower permanent undercount. This separates recoverable delay from permanent undercount rather than adding them together.

## Cross-deliverable reconciliation

1. The DRC numbers rise throughout the central path, so turning-point output retains high continued-trend/reacceleration mass and only moderate plateau/peak-decline mass. The modestly increasing plateau/decline probabilities reflect the observed deceleration and the repository's response constraints, not a claimed completed peak.
2. Broad DRC underreporting intervals and a large DRC current-week right-truncation fraction are carried into wide near-term number intervals. Deaths follow the same case path with a roughly 0.54 incident ratio, while the lower death change probability reflects lag.
3. Uganda's zero central growth is consistent with its high continued-trend probability, but the stale surveillance snapshot prevents narrow bounds. Its underreporting rates are lower than DRC's, while its current-week late-reporting uncertainty is still substantial because the cohort is outside the snapshot window.
4. Spillover uses the same two-country affected set and the DRC anchor. The DRC's sustained high counts, Uganda precedent, and listed border volumes raise the near-border structural probabilities; local transmission remains below importation. The absence of demonstrated in-window pharmaceutical efficacy means no artificial decline was inserted into numbers or spillover.

## Output files

- `forecasts/all/numbers/2026-09-01.csv`
- `forecasts/all/turning_points/2026-09-01.csv`
- `forecasts/all/spread/2026-09-01.csv`
- `forecasts/all/underreporting/2026-09-01.csv`
- `forecasts/all/future_underreporting/2026-09-01.csv`

The five files use the shared forecast date and the same country-specific anchors wherever those fields are present. Counts are non-negative integers; intervals are ascending; cumulative counts are anchor plus running weekly increments; regime rows sum to one; spillover rows are cumulative with local transmission below importation; underreporting quantities are reciprocal/complement transforms; and late-reporting residuals are non-increasing and satisfy the stated central identities.
