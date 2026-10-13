# DRC Bundibugyo Ebola forecast set — 2026-10-13

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point probabilities, cross-border surveillance events, present-state reporting completeness, and delayed reporting. I used the frozen runtime frame `forecast_date=2026-10-13` and information cutoff `2026-10-13T00:38:29Z`. I used no internet and did not use or reproduce operational biological or clinical protocol material.

## Evidence read once for this pass

The count reference was `data/processed/DRC_numerical_data_daily.csv`; its metadata was `data/processed/DRC_numerical_data_daily_metadata.json`. I also read `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and the Uganda metadata. For qualitative evidence I read the repository summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the summaries under `data/web_research` (effectiveness, acceptance, other findings, and flexible findings). For mobility I read `data/processed/README_bdbv2026_mobility_data.md`, the mobility manifest, the cross-border-movement README and processed point-of-entry passenger table, the Flowminder README/processed matrices, and the short-trips README/ranking table. I also read the mounted prior `reasoning/2026-10-06_all-forecast.md` and its five 2026-10-06 CSVs. These were loaded as evidence and reused across the five outputs; I did not use the prior values as a substitute for the current series.

The safe high-level evidence is:

- The DRC series is active but irregular. The last two dated rows are 2026-10-09 (8,914 cases, 4,315 deaths) and 2026-10-10 (8,978 cases, 4,336 deaths). Rows for 2026-10-07 and 2026-10-08 have no case/death values. The jump from 8,728/4,205 on 2026-10-06 to 8,914/4,315 on 2026-10-09 is therefore a multi-day reporting interval, not a clean one-day incidence observation.
- The recent context/spread summaries describe continued activity in Ituri and North Kivu and newly active reporting in Bas-Uélé, with ongoing community, surveillance, IPC/WASH, triage, contact-follow-up and safe-burial work. They also document access, transport, data-continuity and triage limitations in some locations, as well as community and health-worker response constraints. I use those findings as reporting and control modifiers, not as operational instructions.
- The pharmaceutical summary records vaccination activity among frontline/health personnel, including an October Haut-Uélé campaign, but the web-research effectiveness material supplies no quantified population-level interim effect that can safely be imposed as a sharp count reduction in this four-week window. The forecast therefore allows modest mitigation in the regime mixture while retaining active-transmission and reporting-backlog scenarios.
- The Uganda case series reports 20 confirmed cases by 2026-07-28, 15 imported and 5 local, with 2 deaths and no later Uganda case in that repository series. This is an importation precedent, not proof of current transmission.
- The mobility README and processed border table give a static, partial snapshot with seven Uganda points of entry and mean daily passenger values of Ariwara 448, Aru 566, Binza 131, Boga 264, Kamango 1,308, Mahagi 593 and Mutwanga 1,047. The short-trip rankings put several Ituri/North Kivu locations and Aru/Mahagi corridors among the higher observed destinations in the supplied snapshot. These data rank relative exposure only; they do not provide a complete current cross-border denominator.

## Shared frame and hand arithmetic

The latest DRC row on or before the cutoff containing either reference metric is 2026-10-10. Therefore:

- `anchor_date = 2026-10-10`.
- `anchor cases = 8,978`; `anchor deaths = 4,336`.
- The first four Sundays strictly after 2026-10-13 are 2026-10-18, 2026-10-25, 2026-11-01 and 2026-11-08.
- `days_from_anchor` are 8, 15, 22 and 29 respectively.
- `current_week_ending = 2026-10-11`; the late-reporting horizon week endings are the same four Sundays as the count horizons.
- The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia. `ANY_NEIGHBOUR` is their union. Kenya is not included because it has no DRC land border, even though the spread summary records an imported case there.

From the reference series, the bridge from 2026-10-02 to 2026-10-10 is `8,978 - 8,442 = 536` cases and `4,336 - 4,080 = 256` deaths. Dividing by eight calendar days gives approximately 67 cases/day and 32 deaths/day in reported increments. The cumulative-growth doubling-time proxies are approximately:

- cases: `0.693 / ((ln(8978/8442))/8)`, with `8978/8442 ≈ 1.0634`, about 90 days;
- deaths: `0.693 / ((ln(4336/4080))/8)`, with `4336/4080 ≈ 1.0627`, about 91 days.

These are descriptive cumulative proxies only. No generation interval is supplied, so I do not claim a formal Rt. The latest case increments visible in the series are 102, 59, 62, 63, then a 186-case multi-day jump and 64; deaths are 66, 34, 30, 27, then a 110-death multi-day jump and 21. The missing rows and multi-day jumps are why the forecast gives material plateau and decline probability even though the longer-run reported curve is still rising.

## 1. Numbers: reported confirmed counts

I used 100 hand-defined joint scenario paths for each metric. Each path has non-negative integer new counts, its cumulative count is the anchor plus the pathwise sum of its new counts, and its endpoint regime is retained for the turning-point file. The following are the 19 quantiles in the exact CSV order `lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90`.

### New reported cases

| horizon | quantile vector |
|---|---|
| +1, 2026-10-18 | 240, 290, 330, 370, 400, 430, 460, 480, 500, **520**, 540, 580, 620, 670, 730, 810, 920, 1050, 1220 |
| +2, 2026-10-25 | 160, 200, 240, 280, 310, 340, 370, 390, 410, **430**, 450, 490, 530, 580, 640, 720, 820, 950, 1120 |
| +3, 2026-11-01 | 130, 165, 200, 235, 265, 295, 320, 340, 360, **380**, 400, 440, 480, 530, 590, 660, 750, 870, 1030 |
| +4, 2026-11-08 | 110, 140, 170, 200, 230, 255, 280, 300, 320, **340**, 360, 395, 430, 475, 530, 600, 690, 800, 950 |

### New reported deaths

| horizon | quantile vector |
|---|---|
| +1, 2026-10-18 | 95, 120, 145, 170, 190, 210, 230, 245, 260, **275**, 290, 320, 350, 390, 440, 500, 570, 660, 770 |
| +2, 2026-10-25 | 70, 90, 110, 130, 150, 170, 190, 205, 220, **235**, 250, 275, 305, 340, 390, 450, 520, 610, 720 |
| +3, 2026-11-01 | 55, 70, 85, 100, 115, 130, 145, 160, 175, **190**, 205, 230, 255, 285, 325, 375, 435, 510, 610 |
| +4, 2026-11-08 | 45, 60, 75, 90, 105, 120, 135, 150, 165, **180**, 195, 220, 245, 275, 315, 360, 420, 490, 590 |

The +1 cumulative vectors in `numbers/2026-10-13.csv` are direct hand additions. For cases, for example, `8,978 + 520 = 9,498` at the median and `8,978 + 240 = 9,218` at lo90. For deaths, `4,336 + 275 = 4,611` at the median and `4,336 + 95 = 4,431` at lo90. The remaining cumulative rows are the quantiles read from the same joint paths after pathwise addition, not sums of marginal quantiles. Their medians are cases 10,000, 10,580 and 10,800 at +2, +3 and +4, and deaths 4,740, 4,940 and 5,050. This preserves cumulative monotonicity and explains why later cumulative quantiles do not equal the displayed marginal median sums. Interval widths widen with horizon because rate uncertainty, regime uncertainty and reporting-backlog opportunities accumulate.

The count forecast is for reported confirmed counts only. I assume broadly stable ascertainment over the window, with any modest reporting improvement represented inside the paths through backlog and regime variation; I do not add the never-reported burden from the underreporting file to the count paths. Cases and deaths have separate paths, so the higher short-term death-to-case increment ratio is treated as a reporting-delay/ascertainment feature rather than a biological fatality inference.

For full cell-level traceability, the cumulative quantile vectors transcribed from the same paths are:

- cases +1: 9218, 9268, 9308, 9348, 9378, 9408, 9438, 9458, 9478, 9498, 9518, 9558, 9598, 9648, 9708, 9788, 9898, 10028, 10198;
- cases +2: 9390, 9460, 9520, 9580, 9640, 9700, 9760, 9830, 9900, 10000, 10100, 10220, 10360, 10520, 10720, 10980, 11280, 11650, 12200;
- cases +3: 9520, 9630, 9740, 9850, 9960, 10070, 10180, 10300, 10420, 10580, 10740, 10920, 11100, 11300, 11550, 11850, 12250, 12700, 13300;
- cases +4: 9630, 9770, 9900, 10030, 10150, 10270, 10390, 10520, 10650, 10800, 10950, 11150, 11350, 11580, 11850, 12150, 12600, 13100, 13900;
- deaths +1: 4431, 4456, 4481, 4506, 4526, 4546, 4566, 4581, 4596, 4611, 4626, 4656, 4686, 4726, 4776, 4836, 4906, 4996, 5106;
- deaths +2: 4500, 4525, 4550, 4575, 4600, 4625, 4650, 4680, 4710, 4740, 4770, 4810, 4850, 4900, 4970, 5060, 5170, 5310, 5490;
- deaths +3: 4555, 4595, 4635, 4675, 4715, 4755, 4795, 4840, 4890, 4940, 4990, 5050, 5110, 5180, 5270, 5390, 5540, 5730, 6010;
- deaths +4: 4600, 4650, 4700, 4750, 4800, 4850, 4900, 4950, 5000, 5050, 5100, 5170, 5240, 5320, 5420, 5540, 5690, 5880, 6210.

## 2. Turning points

Turning points use the new-count curve, never cumulative counts. On each of the same 100 paths, I compared the endpoint new level at +k with the current reported regime. `continued_trend` means the current noisy regime persists; a net upward endpoint is `reacceleration`; a near-zero endpoint change is `plateau`; and a path that reaches a peak and ends at a sustained lower level is `peak_decline`. An up-then-down path ending near the current level is plateau, as required. The resulting path counts, divided by 100, are:

| metric/horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---:|---:|---:|---:|---:|
| cases +1 | 44 | 25 | 22 | 9 | 56 |
| cases +2 | 38 | 27 | 27 | 8 | 62 |
| cases +3 | 32 | 29 | 32 | 7 | 68 |
| cases +4 | 28 | 30 | 36 | 6 | 72 |
| deaths +1 | 46 | 23 | 22 | 9 | 54 |
| deaths +2 | 40 | 25 | 27 | 8 | 60 |
| deaths +3 | 34 | 27 | 32 | 7 | 66 |
| deaths +4 | 29 | 28 | 36 | 7 | 71 |

For example, cases +1 have `any_substantial_change = 0.25 + 0.22 + 0.09 = 0.56`, and `continued_trend + any = 0.44 + 0.56 = 1.00`. Deaths +4 have `any = 0.28 + 0.36 + 0.07 = 0.71`, and `0.29 + 0.71 = 1.00`. The identities are the same for every row. These are point-in-time regime probabilities and are not required to be monotone over horizons. Death regimes are derived from the death paths, not inferred from cases.

The current dynamics support a central flattening/declining path because the recent jump is partly a reporting interval and because response activities continue. Reacceleration remains non-zero because active zones, access constraints, incomplete triage and the broad upper count tails leave room for renewed increases. The intervention evidence supports including a modest mitigation influence in the mixture, but not a quantified step change: observed vaccination is concentrated in frontline/health personnel and the repository provides no population-level interim effect estimate for this exact window.

## 3. Cross-border spillover

The event `imported_case` means at least one new officially confirmed BDBV case of any origin reported in that neighbour after the cutoff and by the horizon. `local_transmission` means at least one confirmed case acquired within that country in the same window. The latter is kept below the former because an import and onward transmission are both needed, plus sufficient ascertainment.

The country rows in the spread CSV are the following cumulative probabilities, ordered +1/+2/+3/+4:

| neighbour | imported case | local transmission |
|---|---|---|
| Angola | 0.002 / 0.004 / 0.006 / 0.008 | 0.000 / 0.001 / 0.001 / 0.002 |
| Burundi | 0.028 / 0.045 / 0.062 / 0.078 | 0.007 / 0.014 / 0.023 / 0.032 |
| Central African Republic | 0.007 / 0.012 / 0.017 / 0.022 | 0.001 / 0.002 / 0.004 / 0.006 |
| Republic of the Congo | 0.004 / 0.007 / 0.010 / 0.013 | 0.001 / 0.002 / 0.004 / 0.006 |
| Rwanda | 0.040 / 0.062 / 0.084 / 0.106 | 0.010 / 0.020 / 0.032 / 0.046 |
| South Sudan | 0.070 / 0.110 / 0.150 / 0.190 | 0.012 / 0.023 / 0.036 / 0.052 |
| Tanzania | 0.012 / 0.023 / 0.034 / 0.045 | 0.004 / 0.008 / 0.013 / 0.018 |
| Uganda | 0.200 / 0.300 / 0.390 / 0.480 | 0.045 / 0.082 / 0.120 / 0.162 |
| Zambia | 0.001 / 0.002 / 0.003 / 0.004 | 0.000 / 0.001 / 0.001 / 0.002 |

The hotspot read drives the ranking. Uganda is highest because the repository documents the earlier Uganda importation cluster, high-volume Uganda-facing points of entry in the static mobility snapshot, and the Ituri/North Kivu corridor. South Sudan is next because the active north-eastern DRC signal and the Aru/Dungu-facing pathway raise exposure. Rwanda follows because of North Kivu proximity and movement links. Burundi and Tanzania receive intermediate values through the South Kivu/eastern corridor, while Angola, Central African Republic, Republic of the Congo and Zambia are lower because the repository does not provide comparable current exposure or border-control measures for them. That lack of comparable current denominator, and the inability to distinguish every current DRC case's acquisition route, are explicitly unassessed drivers.

For `ANY_NEIGHBOUR`, I assume conditional independence across neighbour-specific events after conditioning on the common DRC trajectory. This is a simplifying dependence assumption: the shared DRC trajectory is handled in the country probabilities, then residual country-specific reporting and travel events are treated as independent. I calculated `1 - product(1-p_i)` by hand and rounded to three decimals. The imported union checks are:

- +1: marginal sum `0.364`, union `0.324`, between max `0.200` and sum;
- +2: marginal sum `0.565`, union `0.469`, between max `0.300` and sum;
- +3: marginal sum `0.756`, union `0.585`, between max `0.390` and sum;
- +4: marginal sum `0.946`, union `0.684`, between max `0.480` and sum.

The local union checks are:

- +1: sum `0.080`, union `0.078`, max `0.045`;
- +2: sum `0.158`, union `0.145`, max `0.082`;
- +3: sum `0.234`, union `0.216`, max `0.120`;
- +4: sum `0.326`, union `0.291`, max `0.162`.

All country probabilities are non-decreasing by horizon, all local probabilities are no greater than their corresponding imported probabilities, and the union bounds hold.

## 4. Present-state underreporting nowcast

This file covers true cases by symptom onset and true deaths by date of death through the anchor, excluding reports that are pending and therefore belong to the late-reporting file. I triangulated the high observed confirmed death-to-case ratio at the anchor, `4,336 / 8,978 ≈ 0.48`, with the repository's high-level signals of early detection delay, community deaths, incomplete alert/body ascertainment, suspected cases not reaching routine confirmation, contact-follow-up gaps, access/security barriers and point-of-entry reporting gaps. The observed ratio is not treated as an expected CFR because recent deaths are delayed and no independent expected-CFR series is available.

Signals I could not fully assess are a complete onset-to-confirmation line list, a complete community-death denominator, the proportion of all contacts truly enumerated rather than followed, a national care-seeking/access survey, and a full test-negative or suspected-case ascertainment denominator. Those gaps justify wide intervals. I use one reporting-rate distribution per metric, with deaths somewhat higher centrally because mortality alerts can identify some deaths outside routine case-finding, while retaining a wide low tail.

The reporting-rate vectors used in `underreporting/2026-10-13.csv` are:

- cases: 0.130, 0.160, 0.190, 0.220, 0.250, 0.280, 0.310, 0.340, 0.360, **0.380**, 0.400, 0.430, 0.460, 0.490, 0.520, 0.550, 0.580, 0.620, 0.680;
- deaths: 0.200, 0.240, 0.280, 0.320, 0.360, 0.390, 0.420, 0.450, 0.470, **0.480**, 0.500, 0.530, 0.560, 0.590, 0.620, 0.650, 0.680, 0.720, 0.780.

The underreporting-rate rows are the quantile-reversed transform `1 - reporting_rate`: cases have median `1-0.380=0.620`, and deaths have median `1-0.480=0.520`. The factor rows are the quantile-reversed reciprocal: cases have median `1/0.380=2.63`, lo90 `1/0.680=1.47`, and hi90 `1/0.130=7.69`; deaths have median `1/0.480=2.08`, lo90 `1/0.780=1.28`, and hi90 `1/0.200=5.00`. These calculations trace every interval cell in the six-row CSV, with rate values to three decimals and factors to two decimals.

## 5. Recent-week late reporting

The cohort is the seven days ending 2026-10-11, by symptom onset for cases and by date of death for deaths. The reference series has observations through 2026-10-10 and no count row for 2026-10-11, so this cohort is right-truncated by at least one day. A complete onset/death line list, metric-specific delay histogram and full right-censoring correction are unavailable. The multi-day count jump around 7–9 October also prevents a precise separation of incidence from delayed confirmation.

Each underlying scenario partitions the cohort's not-yet-reported share into four incremental arrivals and a residual after +4. The exported quantiles are read from those scenario partitions; separate displayed quantiles need not add exactly. The median arithmetic is exact at the scenario level:

- cases: `unreported_this_week=0.55`; late arrivals are `0.18 + 0.13 + 0.09 + 0.06`; residual after +4 is `0.55 - 0.46 = 0.09`. Thus median still-unreported values are `0.37, 0.24, 0.15, 0.09` at +1 through +4.
- deaths: `unreported_this_week=0.46`; late arrivals are `0.15 + 0.11 + 0.08 + 0.05`; residual after +4 is `0.46 - 0.39 = 0.07`. Thus median still-unreported values are `0.31, 0.20, 0.12, 0.07`.

On every underlying scenario, `unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4` and `still_+k = unreported_this_week - sum(late through +k)`. The exported still-unreported rows are non-increasing with horizon at every displayed quantile and are no greater than the corresponding current-week missingness quantile. The cases distribution allows a larger recoverable backlog than deaths because case confirmation after onset can be delayed by laboratory/reporting queues; the death distribution allows faster alert recognition but retains uncertainty from incomplete community-death ascertainment.

The full late-reporting quantile vectors, in the same 19-column order as the CSV, are:

| metric/quantity | quantile vector |
|---|---|
| cases unreported_this_week | 0.280, 0.350, 0.400, 0.450, 0.480, 0.500, 0.520, 0.530, 0.540, 0.550, 0.560, 0.600, 0.640, 0.690, 0.750, 0.820, 0.890, 0.950, 0.980 |
| cases late +1 | 0.040, 0.060, 0.080, 0.100, 0.120, 0.140, 0.150, 0.160, 0.170, 0.180, 0.190, 0.220, 0.250, 0.290, 0.340, 0.400, 0.470, 0.560, 0.680 |
| cases late +2 | 0.010, 0.030, 0.050, 0.070, 0.090, 0.100, 0.110, 0.120, 0.120, 0.130, 0.140, 0.160, 0.190, 0.220, 0.260, 0.310, 0.370, 0.440, 0.550 |
| cases late +3 | 0.005, 0.010, 0.020, 0.030, 0.040, 0.050, 0.060, 0.070, 0.080, 0.090, 0.100, 0.120, 0.140, 0.170, 0.200, 0.240, 0.290, 0.350, 0.450 |
| cases late +4 | 0.002, 0.005, 0.010, 0.015, 0.020, 0.025, 0.030, 0.040, 0.050, 0.060, 0.070, 0.080, 0.100, 0.120, 0.150, 0.180, 0.220, 0.280, 0.380 |
| cases still +1 | 0.100, 0.140, 0.180, 0.210, 0.240, 0.260, 0.280, 0.300, 0.320, 0.370, 0.390, 0.430, 0.480, 0.540, 0.610, 0.690, 0.770, 0.850, 0.930 |
| cases still +2 | 0.040, 0.070, 0.100, 0.130, 0.150, 0.170, 0.190, 0.210, 0.230, 0.240, 0.260, 0.290, 0.330, 0.380, 0.440, 0.510, 0.600, 0.700, 0.820 |
| cases still +3 | 0.020, 0.040, 0.060, 0.080, 0.100, 0.120, 0.130, 0.140, 0.150, 0.150, 0.170, 0.200, 0.240, 0.280, 0.340, 0.410, 0.500, 0.610, 0.740 |
| cases still +4 | 0.005, 0.010, 0.020, 0.030, 0.040, 0.050, 0.060, 0.070, 0.080, 0.090, 0.100, 0.130, 0.160, 0.200, 0.250, 0.310, 0.390, 0.490, 0.650 |
| deaths unreported_this_week | 0.220, 0.280, 0.330, 0.370, 0.400, 0.420, 0.440, 0.450, 0.460, 0.460, 0.470, 0.510, 0.550, 0.600, 0.660, 0.730, 0.810, 0.890, 0.970 |
| deaths late +1 | 0.030, 0.050, 0.070, 0.090, 0.100, 0.110, 0.120, 0.130, 0.140, 0.150, 0.160, 0.180, 0.210, 0.240, 0.280, 0.330, 0.390, 0.460, 0.580 |
| deaths late +2 | 0.015, 0.030, 0.045, 0.060, 0.070, 0.080, 0.090, 0.100, 0.105, 0.110, 0.120, 0.140, 0.160, 0.190, 0.230, 0.270, 0.330, 0.400, 0.500 |
| deaths late +3 | 0.005, 0.010, 0.020, 0.030, 0.040, 0.050, 0.060, 0.070, 0.075, 0.080, 0.090, 0.100, 0.120, 0.140, 0.170, 0.200, 0.250, 0.310, 0.400 |
| deaths late +4 | 0.002, 0.005, 0.010, 0.015, 0.020, 0.025, 0.030, 0.035, 0.040, 0.050, 0.060, 0.070, 0.080, 0.100, 0.120, 0.150, 0.190, 0.240, 0.340 |
| deaths still +1 | 0.080, 0.120, 0.150, 0.180, 0.210, 0.230, 0.250, 0.270, 0.290, 0.310, 0.320, 0.350, 0.390, 0.440, 0.500, 0.580, 0.670, 0.770, 0.880 |
| deaths still +2 | 0.030, 0.060, 0.090, 0.120, 0.140, 0.160, 0.180, 0.190, 0.200, 0.200, 0.220, 0.250, 0.290, 0.340, 0.400, 0.470, 0.560, 0.670, 0.800 |
| deaths still +3 | 0.010, 0.030, 0.050, 0.070, 0.090, 0.100, 0.110, 0.120, 0.120, 0.120, 0.140, 0.170, 0.200, 0.240, 0.290, 0.350, 0.430, 0.520, 0.650 |
| deaths still +4 | 0.003, 0.010, 0.020, 0.030, 0.040, 0.050, 0.060, 0.070, 0.070, 0.070, 0.080, 0.100, 0.130, 0.160, 0.200, 0.250, 0.320, 0.410, 0.560 |

Using the median present-state reporting rates and assuming this cohort has the same ascertainment as the nowcast, the implied share of true cohort events eventually confirmed by +k is `reporting_rate × (1 - still_unreported_+k)`:

- cases: `0.380×0.630=0.2394`, `0.380×0.760=0.2888`, `0.380×0.850=0.3230`, `0.380×0.910=0.3458`;
- deaths: `0.480×0.690=0.3312`, `0.480×0.800=0.3840`, `0.480×0.880=0.4224`, `0.480×0.930=0.4464`.

These are plausible for a recently right-truncated cohort with a substantial never-reported share. Reports arriving during the count horizons are included once in the reported-count paths; they are not added again from this file. The recent reported dip/jump pattern is consequently interpreted with the late-reporting distribution rather than as a one-for-one change in true incidence.

## Cross-deliverable reconciliation and prior comparison

The prior mounted forecast was the 2026-10-06 set with anchor 2026-10-02. Its median +1 new values were 610 cases and 340 deaths for 2026-10-11. The current reference series observed 536 cases and 256 deaths from 2026-10-02 through 2026-10-10, before the current horizon's endpoint is available in the series. I therefore shortened the first bridge from nine days to eight and reduced the new-count medians to 520 cases and 275 deaths while keeping upper tails for backlog/reacceleration. The prior reporting-rate medians were 0.380 cases and 0.480 deaths; I retained them because the new summaries show both continuing response activity and continuing access/triage/reporting gaps rather than a defensible quantified shift. The prior late-reporting cohort ended 2026-10-04 and had larger right truncation; the new one ends 2026-10-11 with only the 2026-10-11 count not present, so the median missing shares are lower (0.55 cases and 0.46 deaths) but still broad.

The reconciliation rules are:

1. Numbers and turning points use the same hand scenario paths. Turning-point probabilities are sums of path weights, not classifications of marginal medians.
2. Numbers are reported confirmed counts. Stable ascertainment is the baseline; never-reported cases/deaths affect interpretation through the underreporting file and do not get added to reported-count paths. Case and death ascertainment remain separate.
3. Underreporting covers the never-reported partition; late reporting covers the recoverable delay partition. The median partitions and implied report-by-+k shares are shown above.
4. Late reports arriving in +1 through +4 are already part of the count-path increments. The missing rows and multi-day jump in the source series are represented as backlog uncertainty rather than double-counted.
5. Spillover uses the same anchor and the same active Ituri/North Kivu/Bas-Uélé read. Higher DRC count and active-regime paths raise Uganda, South Sudan and Rwanda more than distant borders; plateau/decline paths keep the four-week risks below a deterministic continuation assumption.

## Self-check

- Numbers: 16 data rows; two metrics × two types × four horizons. New values are non-negative integers. Cumulative rows are at least the anchor and non-decreasing. At +1, every cumulative quantile equals the anchor plus the same-column new quantile.
- Turning points: 40 data rows; two metrics × five events × four horizons. Every row satisfies `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- Spread: 80 data rows; nine neighbours plus `ANY_NEIGHBOUR`, two events × four horizons. Country probabilities are non-decreasing, local is no greater than imported, and the hand-checked union bounds hold.
- Underreporting: 6 data rows; rate and factor transforms are monotone and coherent, with interval sides reversed for the transforms.
- Late reporting: 18 data rows; all fractions are in [0,1], still-unreported is non-increasing by horizon at every displayed quantile, and the underlying scenario identities are explicit.
- Shared frame: all applicable files use forecast date 2026-10-13, anchor date 2026-10-10, the same horizon dates and days-from-anchor. The late-reporting file additionally uses current week ending 2026-10-11.

The five CSVs are mutually coherent under the stated scenario, reporting, intervention, and cross-border dependence assumptions.
