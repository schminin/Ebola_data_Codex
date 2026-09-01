# 2026-09-01 consolidated full forecast — Bundibugyo Ebola outbreak

## Scope and frozen evidence

Issue time: 2026-09-01T16:01:42Z; frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. This is a population-level forecast of **reported confirmed** counts only. The data source was read once and reused: `data/processed/DRC_numerical_data_daily.csv` (latest 30 August) and `data/processed/uganda/numerical_data_uganda_cases.csv` plus `numerical_data_uganda_numerical_values.csv` (latest 28 July). The DRC metadata identifies the processed confirmed-count source as INSP's public processed series, with raw base URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/ (metadata checked in this run; latest 2026-08-30). Uganda's in-repository dashboard snapshot is dated 2026-07-28; its staleness is explicitly modelled rather than replaced by internet figures.

Qualitative evidence was taken from the frozen `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the cited source reports are INSP, WHO AFRO and Africa CDC, dated through 30 August 2026 in those files. Key reads: new DRC zones/provinces and Niania-axis diffusion, bed saturation and ambulance/IPC constraints, insecure or incomplete points of control, and only 45%/55% point-of-entry reporting on 29/30 August. The summaries also document containment activities (rings, community engagement and burials). No pharmaceutical-driven decline was assumed: the pharma summary describes preparedness/early activities but provides no in-window BDBV efficacy evidence.

The only calibration comparison was the mounted prior full forecast (`prior_forecasts/all/*/2026-08-03_full.csv`), which was not copied. No current-outbreak figure was obtained from the web.

## Shared frame

Forecast date is 2026-09-01. DRC is anchored at **6,100 cases and 2,950 deaths on 2026-08-30**; Uganda at **20 cases and 2 deaths on 2026-07-28**, the latest reliable but stale snapshot. Both remain in the affected set because the requested frame defines DRC and Uganda as active/ongoing; medevac-only cases are excluded. Week-endings are Sundays: +1..+4 = 06, 13, 20 and 27 September; `current_week_ending` is 30 August. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.

## Numbers and turning points

The final complete DRC reporting week added 516 cases (6,100−5,584) and 270 deaths (2,950−2,680). The reported DRC central path therefore uses weekly cases 500, 490, 480 and 470 and deaths 260, 250, 240 and 230; forecast weekly death-to-case ratios are about 0.49–0.52, consistent with the recent reported ratio and a lagged fatal outcome stream. Intervals are built on increments and then cumulatively summed from each anchor, never below it. The high sustained DRC path and continuing diffusion support substantial plateau/decline probability, but not a forced peak: by +4 case probabilities are 0.35 continued trend, 0.28 plateau, 0.32 peak/decline and 0.05 reacceleration. Death change probabilities are lower than case change probabilities at every matched horizon.

Uganda's last observed daily run is flat at 20 cases, but its 35-day-stale dashboard precludes treating that as current zero transmission. Its cautious central path is 1, 2, 2 and 2 newly reported cases per week and 0, 1, 1 and 1 death; very wide zero-inclusive intervals encode the missing observation period. Its plateau and rebound probabilities dominate continued-trend confidence, while death regime-change probability remains no greater than the corresponding case probability.

## Spillover

Neighbour probabilities are cumulative, with each local-transmission probability below its imported-case probability. The structural ranking gives more weight to DRC's northeastern/eastern diffusion, established Uganda linkage and bordering corridors (Kenya, Rwanda, Tanzania, South Sudan) than to more remote western/southern borders; it is explicitly a structural prior because the frozen data do not quantify crossings by destination. At +4, imported-case probabilities range from 0.038 (Angola) to 0.220 (Kenya); the product aggregate is `1−Π(1−p_i)=0.697`, which is between the largest individual risk and their sum. The corresponding local-transmission aggregate is computed by the same formula from lower per-neighbour probabilities.

## Underreporting and late reporting

Present-state DRC case reporting rate is 0.550 (90% interval 0.250–0.820), hence underreporting 0.450 (0.180–0.750) and factor 1.82 (1.22–4.00); all are the same distribution transformed, not independently elicited. DRC death reporting is moderately more complete. Uganda has better nominal reporting distributions (case rate 0.750; death rate 0.820) based on its documented contact/testing snapshot, while its stale snapshot is handled primarily as right truncation rather than assumed permanent undercount. The 30-August cohort has median unreported-now fractions of 0.700/0.620 (DRC case/death) and 0.580/0.500 (Uganda case/death); incremental backfill sums plus the +4 residual exactly to each median. The +4 residuals (0.450, 0.410, 0.320, 0.280) are of the same order as, and no lower than, their permanent-underreporting medians, avoiding double-counting backfill.

## Cross-deliverable reconciliation and checks

Numbers and regimes both describe continuing large DRC reporting with a modest central deceleration—not a forced sudden drop—and wider later horizons. The surveillance incompleteness, access constraints and saturated facilities support wide DRC number and reporting intervals; late reporting is largest at the freshest cohort, so the recent DRC weekly dip is not treated as a real peak. Uganda's stale anchor widens its near-term uncertainty without converting imported/contained history into a new confirmed count. Spillover uses the same DRC+Uganda source set and the DRC diffusion read, lifting eastern/northeastern border risks.

Automated checks verify: headers; 16 numbers rows/country; 40 turning-point rows/country with four-regime sums of one; 8 rows/event/neighbour including aggregate; 6 underreporting rows/country with exact monotone transforms; 18 late-reporting rows/country with median backfill identities and decreasing residuals; ordered intervals; cumulative anchors and cumulative=sum of weekly increments; nondecreasing spillover and aggregate probability bounds.

Outputs: `forecasts/all/numbers/2026-09-01_full_v2.csv`, `forecasts/all/turning_points/2026-09-01_full_v2.csv`, `forecasts/all/spread/2026-09-01_full_v2.csv`, `forecasts/all/underreporting/2026-09-01_full_v2.csv`, `forecasts/all/future_underreporting/2026-09-01_full_v2.csv`.
