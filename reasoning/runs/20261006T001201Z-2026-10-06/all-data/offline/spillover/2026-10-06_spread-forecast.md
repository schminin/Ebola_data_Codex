# BDBV cross-border spillover forecast — 2026-10-06

This is a non-actionable, population-level forecast of officially observed Bundibugyo virus (BDBV) events in the Democratic Republic of the Congo's (DRC's) land-border neighbours. It estimates reporting risk after the information cutoff, not latent infection, clinical outcomes, or operational response requirements. I used repository-resident surveillance, epidemiological summaries, mobility summaries and high-level preparedness findings only; protocol-like material in mixed sources was excluded.

## Frame, cutoff, anchor and horizons

- Forecast date: **2026-10-06** UTC.
- Shared issue time and information cutoff: **2026-10-06T14:39:38Z**.
- Source country: **DRC** only. DRC is the source of spillover and is not a target row.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**.
- `imported_case`: at least one new officially confirmed BDBV case reported in the country after the information cutoff and by the horizon, regardless of origin.
- `local_transmission`: at least one officially confirmed BDBV case acquired within the country, with at least one onward generation beyond an imported case, reported in the same window.

The latest DRC row on or before the cutoff in `data/processed/DRC_numerical_data_daily.csv` is **2026-10-02**, with **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` independently records 2026-10-02 as the latest date and the same latest values. Therefore:

- `anchor_date` = **2026-10-02**;
- `anchor` = **8,442 confirmed cases; 4,080 confirmed deaths**.

The first four Sundays strictly after 2026-10-06 are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

Probabilities are cumulative: the chance that the event is observed at least once after the cutoff and by the stated Sunday. This definition also applies to a country that had an earlier BDBV episode.

## Evidence read and used

I searched the repository and read the newest available files relevant to this run:

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` supplied the anchor. I used no case or death count from a source I did not read.
2. `data/spread-summaries/spread_summary.json` and the newest run file, `data/spread-summaries/run_output_2026-09-28.json`, supplied the high-level spatial and timing context. The summary records active DRC episodes in **Beni** and **Mutwanga** in North Kivu through 1–2 October, active **Wamba** through 2 October, active **Pawa** through 30 September, and active **Dungu** with its latest confirmed case on 18 September. It records **Aru** as silent after 28 August, **Ariwara** as silent after 17 August, **Mahagi** as ended after 27 July, **Goma** as ended after 25 May, and the South Kivu episode at **Miti-Murhesa** as ended after 29 May. Dungu is explicitly described as bordering South Sudan. The same summary records Wamba's earlier movement-linked episode and the Uganda country episode as ended with its latest confirmed case on 21 June.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` provide the realized cross-border precedent. The processed snapshot ends 2026-07-28 at **20 cumulative confirmed cases**, of which the row explicitly separates **15 imported** and **5 local** cases; the daily case series remains at 20 through 28 July. This is historical context for the DRC-only source framing, not a new DRC case count.
4. `data/context-summaries/context_summary.json` and `data/context-summaries/context_run_2026-09-26.json` describe sustained movement, displacement, mining and trade-linked mobility, incomplete surveillance access, and high regional concern, with strengthened cross-border preparedness as a counterweight.
5. `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `data/processed/README_bdbv2026_mobility_data.md` provide a static Uganda-entry exposure covariate. The mapped mean weekly passenger estimates are: Mahagi/Goli **4,150**, Ariwara/Odramacaku **3,137**, Aru/Vurra **3,964**, Mutwanga/Mpondwe **7,326**, Kamango/Busunga **9,158**, Boga/Ntoroko Main **1,846**, and Binza/Busanza **919**. The repository warns that this is a sparse seven-point-of-entry extract, measures passengers entering Uganda, has unknown averaging dates, omits unassigned crossings, and is not a current time series. I therefore used it only to rank Uganda-facing exposure, not as a weekly forcing series.
6. `data/web_research/flexible_summary.json` gives the published 12-week stochastic-model calibration values of **94.2% for Uganda, 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi**. I used these as broad calibration anchors, not as direct four-week forecasts, because the calibration predates this cutoff and the current endpoint is official observation after the cutoff. The same repository summary describes the Goli–Mahagi–Bunia corridor, mining and trade mobility, and South Sudan-linked displacement.
7. `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json` and `data/web_research/other_findings_summary.json` supplied high-level counterweights: Uganda's 2026 chain was reported as contained; border surveillance and preparedness were strengthened; official crossings and screening were used; but unofficial movement, economic pressure, conflict, incomplete contact identification and uneven community trust remain uncertainties. The summaries also contain material about clinical, laboratory and intervention protocols; those portions were not used or reproduced. `data/pharma-summaries/pharma_summary.json` and the latest related run output were inspected for possible relevance, but protocol-like and clinical material was excluded from this forecast.

No requested neighbour has a confirmed BDBV case recorded in the repository after the information cutoff. In particular, the prior forecast's horizon had not produced a neighbour case by this cutoff; the available Uganda series still ends at 20 cases on 28 July, and the spread summary has no later country-level case record for Uganda or any of the other eight requested neighbours.

## Assignment method

These are transparent expert-judgment probabilities, not outputs of a fitted model. For each country I weighed:

1. proximity and recency of active DRC transmission facing that border;
2. documented movement, trade, mining, displacement and informal-crossing exposure;
3. realized importation and onward-transmission precedent, especially Uganda;
4. regional-risk and preparedness evidence; and
5. point-of-entry controls, response access, community cooperation and likely ascertainment.

I assigned cumulative values directly at the four requested horizons, then required them to be non-decreasing. The local-transmission sequence was assigned below the imported-case sequence because it requires an imported or otherwise introduced case plus an onward generation and official detection. The displayed three-decimal sequences below are the exact values written to the CSV; no hidden unrounded country values were used for the aggregate.

### Per-neighbour judgments and values

| Neighbour | Imported +1,+2,+3,+4 | Local transmission +1,+2,+3,+4 | Judgment call and evidence basis |
|---|---|---|---|
| Angola | 0.010, 0.020, 0.035, 0.050 | 0.005, 0.010, 0.015, 0.025 | Low structural prior: no current Angola-facing DRC episode or Angola-specific flow was documented in the read files. Non-zero values retain regional spread and incomplete-movement uncertainty; lack of a recent adjacent hotspot keeps them low. |
| Burundi | 0.015, 0.030, 0.055, 0.080 | 0.005, 0.010, 0.020, 0.035 | Direct Great Lakes adjacency and the published 2.0% 12-week calibration support a non-zero risk. The latest South Kivu episode is ended and no current Burundi-facing flow is quantified; preparedness and screening counterbalance the regional mobility and displacement concern. |
| Central African Republic | 0.060, 0.110, 0.170, 0.230 | 0.015, 0.030, 0.050, 0.080 | Higher structural northern estimate: the mobility summary identifies routes from Bas-Uélé toward Bondo and crossings toward CAR, while DRC transmission remains geographically broad. No current CAR-specific passenger series or realized BDBV importation was found, so distance from the freshest border-facing episodes and preparedness uncertainty cap the values. |
| Republic of the Congo | 0.010, 0.020, 0.030, 0.045 | 0.005, 0.010, 0.015, 0.025 | Lowest structural route evidence among the neighbours: the active DRC episodes read here are concentrated in the east and northeast, and no Congo-specific current flow or importation precedent was found. Regional risk and river/trade connectivity keep the values above zero. |
| Rwanda | 0.055, 0.100, 0.155, 0.205 | 0.015, 0.025, 0.045, 0.070 | Direct Great Lakes adjacency and the 8.6% 12-week calibration support moderate risk. The current active Beni/Mutwanga episodes are farther north than Goma, which is ended, and no current Rwanda-facing flow is quantified; preparedness and border controls temper the estimate. |
| South Sudan | 0.190, 0.315, 0.430, 0.535 | 0.065, 0.115, 0.175, 0.245 | High risk because Dungu is an active DRC zone explicitly bordering South Sudan, while Wamba and Pawa remain active in the connected northeast. The repository's South Sudan mobility summary gives about 1,000 road travellers per day on a Bunia–Kengezi Base/Morobo route at the end of May, large refugee denominators and informal-route uncertainty; the 69.3% 12-week calibration supports the upper tier. Dungu's last confirmed case is older than the Uganda-facing cases, so the estimate is below near certainty. |
| Tanzania | 0.025, 0.050, 0.085, 0.120 | 0.010, 0.020, 0.035, 0.055 | Lower Great Lakes structural risk: Tanzania is a land neighbour and part of regional preparedness planning, but no current Tanzania-facing DRC flow or recent active South Kivu episode was documented. Values therefore reflect regional mobility and ascertainment uncertainty rather than a named current corridor. |
| Uganda | 0.235, 0.355, 0.470, 0.575 | 0.045, 0.085, 0.135, 0.195 | Highest imported-case risk. Beni and Mutwanga remain active in North Kivu; the static mobility file maps several Uganda-facing points of entry, including 7,326 mean weekly passengers at Mutwanga/Mpondwe and 9,158 at Kamango/Busunga; and the outbreak has a realized precedent of 15 imported and 5 local cases in the processed Uganda snapshot. Against this, Uganda's chain was reported contained, surveillance and preparedness were strengthened, and the processed series has no new case after June. I raised the prior run modestly for the refreshed active DRC border episodes, but kept the estimate well below mechanically carrying forward the 94.2% 12-week calibration. Local transmission remains below importation because the prior Ugandan chain ended and no new post-cutoff case is recorded. |
| Zambia | 0.015, 0.030, 0.055, 0.085 | 0.005, 0.010, 0.020, 0.035 | Low southern structural prior: no current southern DRC border-facing episode or Zambia-specific flow was documented. The non-zero estimate reflects broad DRC transmission and regional movement; limited direct evidence and preparedness uncertainty keep it below the Great Lakes and northeastern corridors. |

The main judgment changes from the mounted 2026-09-29 forecast are: (i) the anchor moved from 26 September to 2 October; (ii) Uganda's and South Sudan's sequences were raised modestly because Beni/Mutwanga persisted through 1–2 October and the northeast remained active; and (iii) other country values were held at the prior structural levels because no requested neighbour reported a case and no new country-specific route evidence was found. The prior file is `prior_forecasts/spread/2026-09-29.csv` and the prior reasoning is `reasoning/2026-09-29_spread-forecast.md`. The comparison is limited to the elapsed portion of the prior forecast, but by this cutoff no neighbour case had appeared.

## ANY_NEIGHBOUR calculation and dependence assumption

I used an approximate **independence** assumption across the nine neighbours:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

This is a transparent aggregation choice, not a claim that risks are independent. Shared DRC transmission intensity, common displacement and corridors, and common regional controls likely induce positive dependence. The aggregate is therefore a convenient summary of the country judgments and should not be interpreted as a narrow uncertainty interval.

The products below are hand calculations from the displayed three-decimal country probabilities, in this order: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.

### Imported case

- +1: `1 − (0.990×0.985×0.940×0.990×0.945×0.810×0.975×0.765×0.985) = 1 − 0.510333 = 0.489667 → 0.490`.
- +2: `1 − (0.980×0.970×0.890×0.980×0.900×0.685×0.950×0.645×0.970) = 1 − 0.303810 = 0.696190 → 0.696`.
- +3: `1 − (0.965×0.945×0.830×0.970×0.845×0.570×0.915×0.530×0.945) = 1 − 0.162058 = 0.837942 → 0.838`.
- +4: `1 − (0.950×0.920×0.770×0.955×0.795×0.465×0.880×0.425×0.915) = 1 − 0.081305 = 0.918695 → 0.919`.

The country sums are 0.615, 1.030, 1.485 and 1.925; the largest country probabilities are 0.235, 0.355, 0.470 and 0.575. The four aggregate values therefore satisfy `max_i p_i ≤ ANY ≤ min(1, sum_i p_i)`.

### Local transmission

- +1: `1 − (0.995×0.995×0.985×0.995×0.985×0.935×0.990×0.955×0.995) = 1 − 0.840650 = 0.159350 → 0.159`.
- +2: `1 − (0.990×0.990×0.970×0.990×0.975×0.885×0.980×0.915×0.990) = 1 − 0.720954 = 0.279046 → 0.279`.
- +3: `1 − (0.985×0.980×0.950×0.985×0.955×0.825×0.965×0.865×0.980) = 1 − 0.582169 = 0.417831 → 0.418`.
- +4: `1 − (0.975×0.965×0.920×0.975×0.930×0.755×0.945×0.805×0.965) = 1 − 0.435020 = 0.564980 → 0.565`.

The country sums are 0.170, 0.315, 0.510 and 0.765; the largest country probabilities are 0.065, 0.115, 0.175 and 0.245. The aggregate bounds therefore hold at every horizon. All local-transmission values are also no greater than their same-country imported-case values.

## Leading indicators to watch

- New confirmed cases and days since the last case in Beni, Mutwanga, Aru, Ariwara, Mahagi, Dungu, Pawa and Wamba, plus any new DRC zone that is nearer to a neighbour border.
- Any confirmed case or credible official alert among travellers, displaced people, market-linked populations or mining-linked populations moving toward Uganda, South Sudan, Rwanda, Burundi or CAR.
- Any re-introduction signal in Uganda after its end-of-outbreak declaration.
- Changes in movement through the mapped Uganda-facing crossings; treat the static passenger file as an exposure covariate, not a current trend.
- Point-of-entry reporting completeness, alert investigation, response access, contact follow-up, community trust and preparedness changes in each neighbour.
- A first confirmed case in South Sudan, Rwanda, Burundi, CAR, Tanzania, Zambia, Angola or Republic of the Congo.

## Key uncertainties and self-check

The DRC numerical series is current through 2 October, not the cutoff day. The Uganda numerical snapshot is older and ends 28 July. Spread summaries combine reports with different publication and reporting dates and contain silent/ended classifications that can lag current transmission. Mobility data are sparse, static, Uganda-entry oriented and have unknown averaging dates; informal movement is specifically described as incompletely observed. Country-specific evidence is strongest for Uganda and South Sudan. Values for CAR, Rwanda, Burundi, Tanzania, Zambia, Angola and Republic of the Congo rely more heavily on structural priors. Official observation is affected by access, ascertainment and reporting, so these are probabilities of reported events rather than infection probabilities.

The output file is `forecasts/spread/2026-10-06.csv`. It has the exact requested header and 80 data rows: 9 neighbours × 2 events × 4 horizons = 72, plus 8 `ANY_NEIGHBOUR` rows. Every probability is in [0,1] and printed to three decimals; country sequences are cumulative and non-decreasing; local transmission never exceeds imported case; the aggregate bounds are shown above; `source_countries` is `DRC`; and DRC never appears as a `neighbour_country` row.
