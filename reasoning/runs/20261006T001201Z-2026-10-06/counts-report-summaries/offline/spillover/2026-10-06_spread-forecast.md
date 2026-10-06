# BDBV cross-border spillover forecast — 2026-10-06

## Scope and information set

This is a non-actionable, population-level forecast of officially confirmed Bundibugyo virus disease (BDBV) observations in DRC land neighbours. The source country is DRC only. I used the frozen runtime contract in `run-context.json`: forecast date 2026-10-06, shared issue time 2026-10-06T14:39:38Z, and offline repository data. I used only high-level surveillance, epidemiology, mobility, preparedness and border-surveillance findings. Operational biological or clinical details were not used.

Files read and used:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata file: the reference cumulative DRC case/death series and latest date.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and the Uganda metadata file: the Uganda outbreak totals, imported/local split and end of the mounted series.
- `data/spread-summaries/spread_summary.json`: country/health-zone spread pathways, last confirmed-case dates and statuses; the entry history runs through reports published 2026-10-03 and includes reporting through 2026-10-02.
- `data/spread-summaries/run_output_2026-09-28.json`: the latest spread-screening run available in the repository. Its notes distinguish confirmed cases from unconfirmed alerts and state that no new health zone was added in the two screened reports.
- `data/context-summaries/context_summary.json` and `context_run_2026-09-26.json`: WHO/Africa CDC risk assessments, regional priority tiers, mobility and preparedness context.
- `data/npi-summaries/npi_summary.json`: high-level surveillance, point-of-entry and community-surveillance context. The pharma summaries were reviewed for whether they supplied safe population-level evidence; no additional pharmaceutical detail was needed for this forecast.

The latest spread records show active DRC episodes through 2026-10-02, including ongoing Ituri and North Kivu activity. The same repository records Uganda's outbreak as declared over on 2026-07-28, while the regional assessment still describes Uganda and other countries on the DRC mobility corridors as at risk of re-introduction/importation. The spread-screening notes explicitly say that an unswabbed body arriving from Uganda and symptomatic travellers were unconfirmed alerts; I did not count them as international cases.

## Neighbour set and anchor

The nine land neighbours are Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia. Kenya, France, Germany and other non-neighbours are excluded. DRC is not a target row.

The DRC series has its latest row on or before the cutoff at 2026-10-02:

- cumulative confirmed cases = 8,442;
- cumulative confirmed deaths = 4,080.

Therefore `anchor_date = 2026-10-02` and `anchor = confirmed cases 8,442; confirmed deaths 4,080`. The latest series row is after the latest report-history publication date available in the spread summary but remains on or before the shared issue time, so it is eligible under the contract. The DRC CSV is the reference for these counts; other summaries are interpretive and are not substituted for the series.

The first four Sundays strictly after 2026-10-06 are 2026-10-11, 2026-10-18, 2026-10-25 and 2026-11-01. Counting calendar days from the anchor by hand gives 9, 16, 23 and 30 days, respectively. These are the `days_from_anchor` values in the CSV.

## Definitions

`imported_case` means at least one new officially confirmed BDBV case reported in that country after the information cutoff and by the horizon; the case may have any origin. `local_transmission` means at least one officially confirmed BDBV case acquired within that country, requiring at least one onward generation beyond an imported case, reported in the same window. Both are cumulative-by-horizon events, including countries that had earlier cases.

## Evidence-weighted driver assessment

The regional context summary reports DRC as Priority 1A; Uganda, South Sudan, Central African Republic, Republic of the Congo, Burundi and Rwanda as Priority 1B; and Angola, Tanzania and Zambia as Priority 2. It also describes the regional risk as high and identifies the Ituri–North Kivu corridor and mining-linked mobility as the principal transmission and cross-border concern. The assessment below combines that regional classification with the current spread entries, the observed Uganda importation precedent, general geographic/mobility knowledge, and countervailing preparedness. Exact neighbour-specific traveller volumes, border throughput, and current case-finding sensitivity were not available for most neighbours, so those components are judgmental and add uncertainty.

The two numbers in the last columns are manually assigned cumulative probabilities for a 30-day window after the information cutoff. They are not observed counts.

| Neighbour | Main spillover drivers and countervailing factors | 30-day imported | 30-day local |
|---|---|---:|---:|
| Uganda | Highest risk: direct border with active eastern DRC corridors; the mounted Uganda series records 20 cases, including 15 imported and 5 local, and the spread summary records a later truck-route importation. Uganda's outbreak was declared over, and border surveillance/preparedness were strong, so the forecast is for re-introduction rather than continuation. | 0.420 | 0.160 |
| South Sudan | High-priority country on the northern mobility corridors; current DRC activity in Ituri/Haut-Uele/Bas-Uele and the regional summary's explicit high-importation assessment support a material risk. No South Sudan case is recorded in the repository, and neighbour-specific flow/control data are incomplete. | 0.180 | 0.050 |
| Rwanda | Shares a highly mobile North Kivu/Goma-facing corridor and is a regional priority country. Current spread records show Goma itself ended early, while other North Kivu episodes remain active; preparedness and border controls counterbalance the exposure. No Rwanda case is recorded. | 0.140 | 0.040 |
| Burundi | Shares the South Kivu/Great Lakes movement system and is Priority 1B. South Kivu has no current active episode in the spread summary, lowering near-term exposure relative to Uganda/Rwanda; population movement remains a risk and exact border-flow data are unavailable. | 0.120 | 0.035 |
| Central African Republic | Northern/eastern DRC corridors and active or recently active Bas-Uele-area episodes provide a plausible route; the regional framework places CAR in the higher-priority group. There is no realised CAR case in the repository and no country-specific flow or control series. | 0.100 | 0.025 |
| Tanzania | Lake Tanganyika/Great Lakes movement creates a route from eastern DRC, and Tanzania is a Priority 2 country with repeated readiness assessment progress. The nearest South Kivu episode is not current, and no Tanzania case is recorded. | 0.080 | 0.020 |
| Republic of the Congo | A DRC land border and river/trade links create a route, but the active DRC burden is concentrated far to the east/northeast of this border. No Republic of the Congo case or border-specific flow estimate is in the repository. | 0.045 | 0.010 |
| Angola | DRC land border and substantial regional movement are countered by the distance from the active Ituri/North Kivu and northeastern episodes. Angola is Priority 2 and has improved readiness, but no Angola case or border-flow series is available. | 0.035 | 0.008 |
| Zambia | DRC land border and long-distance trade provide a low-probability route, but the active outbreak is geographically distant from the southern border. Zambia is Priority 2 with readiness improvement noted; no Zambia case or border-flow series is available. | 0.020 | 0.004 |

The local-transmission values are lower than their corresponding imported-case values because local transmission requires an importation plus onward spread. Uganda is the exception only in the sense that its observed outbreak provides a strong precedent for onward transmission; it is still assigned a lower local value than imported value.

## Manual probability calculation

For each neighbour and event, let `P30` be the manually assigned 30-day post-cutoff value in the table above. I used a simple linear cumulative interpolation over that post-cutoff window:

`p(horizon) = P30 × days_after_cutoff / 30`.

The hand counts for the probability window are 5, 12, 19 and 26 days after the 2026-10-06 cutoff, corresponding to the four Sunday dates. Thus the multipliers are 5/30 = 0.166667..., 12/30 = 0.400, 19/30 = 0.633333... and 26/30 = 0.866667.... Separately, the required metadata field `days_from_anchor` is 9, 16, 23 and 30. Values were rounded to three decimal places only when written to the CSV. This produces cumulative, non-decreasing probabilities and makes every row traceable to one of the 18 table entries.

Examples of the arithmetic:

- Uganda imported: `0.420×5/30 = 0.070`; `0.420×12/30 = 0.168`; `0.420×19/30 = 0.266`; `0.420×26/30 = 0.364`.
- South Sudan local: `0.050×5/30 = 0.0083 → 0.008`; `0.050×12/30 = 0.020`; `0.050×19/30 = 0.0317 → 0.032`; `0.050×26/30 = 0.0433 → 0.043`.
- Zambia local: `0.004×5/30 = 0.0007 → 0.001`; `0.004×12/30 = 0.0016 → 0.002`; `0.004×19/30 = 0.0025 → 0.003`; `0.004×26/30 = 0.0035 → 0.003`.

The same calculation was applied to each table row. For example, the 30-day imported values in neighbour order are 0.035, 0.120, 0.100, 0.045, 0.140, 0.180, 0.080, 0.420 and 0.020; applying the four multipliers gives the corresponding eight-row country blocks in the CSV, with the local-transmission column calculated independently from its lower P30 value.

## ANY_NEIGHBOUR calculation and dependence assumption

I assumed positive dependence through shared regional drivers: the same DRC transmission intensity, insecurity, mobility corridors and regional response conditions affect several neighbours together. To avoid treating nine country events as independent, I used a deliberately conservative overlap rule for each event/horizon:

`ANY = largest neighbour p + 0.25 × (sum of all nine neighbour p − largest neighbour p)`.

The 25% factor says that only one quarter of the non-largest country-specific probability mass is treated as additional distinct risk after shared-driver overlap. This is a judgmental positive-correlation approximation, not a claim that the events are exactly exchangeable.

The hand calculations use the rounded country probabilities shown in the CSV:

| Event/horizon | Sum of nine p | Largest p | Calculation | ANY written |
|---|---:|---:|---|---:|
| imported +1 | 0.190 | 0.070 | 0.070 + 0.25×(0.190−0.070) = 0.10000 | 0.100 |
| imported +2 | 0.456 | 0.168 | 0.168 + 0.25×(0.456−0.168) = 0.24000 | 0.240 |
| imported +3 | 0.723 | 0.266 | 0.266 + 0.25×(0.723−0.266) = 0.38025 | 0.380 |
| imported +4 | 0.987 | 0.364 | 0.364 + 0.25×(0.987−0.364) = 0.51975 | 0.520 |
| local +1 | 0.059 | 0.027 | 0.027 + 0.25×(0.059−0.027) = 0.03500 | 0.035 |
| local +2 | 0.141 | 0.064 | 0.064 + 0.25×(0.141−0.064) = 0.08325 | 0.083 |
| local +3 | 0.223 | 0.101 | 0.101 + 0.25×(0.223−0.101) = 0.13150 | 0.132 |
| local +4 | 0.305 | 0.139 | 0.139 + 0.25×(0.305−0.139) = 0.18050 | 0.181 |

Before rounding, every aggregate is at least the largest neighbour probability and no larger than the union upper bound `min(1, sum p)`: for example, imported +4 is `0.364 ≤ 0.51975 ≤ min(1,0.987)=0.987`, and local +4 is `0.139 ≤ 0.18050 ≤ 0.305`. The same inequalities hold for the other six rows shown in the table. The aggregate local-transmission values are also below the aggregate imported-case values at every horizon.

## Prior forecast comparison and update

The mounted prior is `prior_forecasts/spread/2026-09-22.csv`; no prior reasoning markdown was mounted. It used `DRC;Uganda` as source countries, included Kenya despite Kenya not being a DRC land neighbour, and its highest prior values were South Sudan imported +4 = 0.400, Rwanda = 0.330, Burundi = 0.220, Tanzania = 0.180, Zambia = 0.120, Angola = 0.090, Central African Republic = 0.260 and Republic of the Congo = 0.080. It did not contain Uganda as a neighbour target.

By the 2026-10-06 cutoff, the repository shows no newly reported case in any DRC land neighbour after the prior forecast date; Uganda's last confirmed case remains 2026-06-21 and its outbreak was declared over on 2026-07-28. The update therefore keeps Uganda as the highest-risk target because DRC transmission remains active and Uganda has realised importation/secondary-transmission precedent, but lowers the prior probabilities for the other neighbours in light of the absence of realised new neighbouring cases, Uganda's end-of-outbreak status and the lack of evidence of a current border-adjacent outbreak in most of them. It also corrects the source-country field to DRC alone and removes Kenya from the target set. The probability values in this run are new judgments from the stated P30 table, not copied from the prior CSV.

## Leading indicators to watch

- A new confirmed case in DRC health zones near Uganda, South Sudan, CAR or the Great Lakes borders; especially a new daily confirmation after the current 2026-10-02 series endpoint.
- Confirmed cases or sustained local chains in Uganda, South Sudan, Rwanda, Burundi, CAR or Tanzania, rather than unconfirmed alerts or transported bodies.
- Changes in last-confirmed-case dates for Beni/Oicha/Mutwanga and active Ituri/North Kivu or northeastern DRC episodes, plus evidence of spread along mining, trucking, river, displacement or lake corridors.
- Border-screening and cross-border surveillance continuity, alert verification performance, and any new WHO/Africa CDC regional risk or readiness assessment.

## Key uncertainties

The cutoff leaves the DRC series ending on 2026-10-02 rather than the issue date, and the repository does not provide comparable current incidence, traveller denominators, border throughput, or detection sensitivity for each neighbour. Several DRC cases are assigned to health zones after movement or retrospective harmonisation, so geographic proximity is informative but not a precise distance-to-border measure. A reported case is also a surveillance event, not necessarily the first infection in a country. The linear interpolation and the 25% shared-driver union rule are transparent calibration choices; they should be revised if a neighbour reports a confirmed case, if DRC activity near a border changes materially, or if a new country-specific risk assessment becomes available.
