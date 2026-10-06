# Turning-point forecast — 6 October 2026

## Scope and frame

This is a non-actionable, population-level forecast of the **reported** DRC confirmed-case and confirmed-death incidence curves. It estimates the probability that the net curve regime at each endpoint is materially different from the current regime; it does not forecast future count totals, individual risk, or operational actions. The forecast date is `2026-10-06`, the information cutoff is `2026-10-06T14:39:38Z`, and the forecast country is DRC only.

The latest DRC row on or before the cutoff with either target cumulative field is 2 October 2026. The first four Sundays strictly after the forecast date are 11, 18, and 25 October and 1 November. From the anchor, their leads are 9, 16, 23, and 30 days. Each is a point-in-time endpoint comparison, not a cumulative probability that a turn has appeared at any earlier date.

## Sources and safe-use filter

I read the current numerical series and metadata:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`

I also read the newest available high-level epidemiological summaries: `data/spread-summaries/spread_summary.json` and `run_output_2026-09-28.json`; `data/context-summaries/context_summary.json` and `context_run_2026-09-26.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json` and `run_output_2026-09-28.json`; and the safe public-health summaries in `data/web_research/effectiveness_summary.json`, `acceptance_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`. These sources include reports through 3 October in their report histories, with later access dates in the frozen repository. I read `data/processed/README_bdbv2026_mobility_data.md`, the cross-border mobility README, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`.

The previous task files read were `reasoning/2026-09-29_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-29.csv`. I used them as prior calibration material, not as a substitute for the current series. I did not use WHO-weekly numerical values as daily counts. Where external summaries gave qualitative assessments that differed from the national daily series, I retained the daily series for all current-outbreak arithmetic and used the other sources only to characterize heterogeneity and uncertainty.

Only population surveillance, response continuity, access, acceptance, reporting-quality, and static-mobility findings were used. Mixed-source operational biological, laboratory, diagnostic, clinical, treatment-protocol, and experimental material was excluded. No scripts or code were used to calculate the forecast or any intermediate quantity; the arithmetic below is hand-derived from the read CSV rows.

## Anchor and horizon frame

The 2 October row of `DRC_numerical_data_daily.csv` is:

`DRC,2026-10-02,8442,4080,2213,...`

Therefore:

- `anchor_date = 2026-10-02`
- cases anchor = **8,442 cumulative reported confirmed cases**
- deaths anchor = **4,080 cumulative reported confirmed deaths**

The horizon arithmetic is:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

The CSV probabilities concern new reported additions at those endpoints. The cumulative anchors are shown only to define the current trajectory; they are not forecast outcomes.

## Hand-derived read of new reported cases

For matched Friday-ending intervals, I subtracted the cumulative case value at the preceding listed Friday from the value at the interval end:

| interval end | hand calculation | new reported confirmed cases | ratio to preceding interval |
|---|---:|---:|---:|
| 5 Sep | `6,604 - 6,041` | 563 | — |
| 12 Sep | `7,200 - 6,604` | 596 | `596 / 563 = 1.06` |
| 19 Sep | `7,672 - 7,200` | 472 | `472 / 596 = 0.79` |
| 26 Sep | `8,067 - 7,672` | 395 | `395 / 472 = 0.84` |
| 2 Oct | `8,442 - 8,067` | 375 | `375 / 395 = 0.95` |

The latest weekly addition is `375 / 596 = 0.63` of the addition two listed intervals earlier. Thus reported case additions have declined for three successive comparisons after the 12 September high, but the most recent decline is small. The current read is **decelerating positive growth, close to a soft plateau**, rather than an established peak-and-decline.

As a cumulative-growth proxy over the latest 14 days, `8,442 / 7,672 = 1.10` (approximately 10.0% growth). Hand application of `r = ln(1.10) / 14` gives approximately `0.0068/day`; `ln(2) / 0.0068` is approximately **101 days** for cumulative doubling. This is not an incidence doubling time and is used only to show that cumulative growth remains positive while weekly additions are slowing. A robust incidence halving time was not imposed because the daily additions are lumpy and affected by reporting timing.

The daily increments in the last six intervals also show that the apparent smooth decline is not a smooth daily process: from 26 September through 2 October, the reported case additions are `49, 55, 53, 76, 76, 66` (from consecutive cumulative rows). The two 76-case days are compatible with batching or uneven reporting as well as with short-term variation in transmission.

## Hand-derived read of new reported deaths

Using the same Friday-ending intervals and the cumulative confirmed-death column:

| interval end | hand calculation | new reported confirmed deaths | ratio to preceding interval |
|---|---:|---:|---:|
| 5 Sep | `3,175 - 2,911` | 264 | — |
| 12 Sep | `3,475 - 3,175` | 300 | `300 / 264 = 1.14` |
| 19 Sep | `3,699 - 3,475` | 224 | `224 / 300 = 0.75` |
| 26 Sep | `3,901 - 3,699` | 202 | `202 / 224 = 0.90` |
| 2 Oct | `4,080 - 3,901` | 179 | `179 / 202 = 0.89` |

The latest weekly death addition is `179 / 300 = 0.60` of the addition two listed intervals earlier. The death curve therefore reads as **decelerating positive growth, with a clearer short-term decline than cases**, but not as a confirmed endpoint peak. Recent daily death additions are `23, 30, 28, 36, 24, 38`, again showing reporting lumpy enough that a single low week should not be treated as a clean biological turn.

Over the latest 14 days, cumulative deaths grew by `4,080 / 3,699 = 1.10`, approximately 10.3%. Hand application of `r = ln(1.10) / 14` gives approximately `0.0070/day`; `ln(2) / 0.0070` is approximately **99 days** for cumulative doubling. As with cases, this is a positive cumulative-growth proxy, not a forecast of death counts and not an incidence doubling estimate.

Deaths are assessed from the death series itself. A case-to-death lag is plausible as a reporting-timing issue, but no fixed lag or cross-metric transformation was used: each metric receives its own endpoint probabilities. Death backfill and attribution/reconciliation make near-term death changes less certain than the raw weekly ratio alone suggests.

No Rt proxy was used. The data are cumulative confirmation/death dates rather than symptom-onset or generation-interval observations, and the forecast is about reported-curve shape; selecting a generation interval would add an unsupported model assumption without improving this endpoint classification.

## Evidence balance and confounders

Downward/plateau forces:

- Both metrics have three lower weekly additions after the 12 September high. This is the main quantitative evidence for plateau or peak-decline mass.
- The spread summary records that the 25 and 26 September reports had new confirmations in existing episodes and no newly affected health zone. This supports a temporary slowing, but it is not the final state of the series.
- Later spread updates through the 1 October report still document continuing activity in existing locations and continued response activity. The NPI summaries describe ongoing surveillance, community-engagement, hygiene/WASH, and facility-support actions, but they do not establish a national causal effect within this four-week window.
- The web effectiveness summary reports official assessments of improvement and fewer active zones, while also recording that provincial trends remained mixed and that several weeks of observation were needed. These qualitative reports support a nonzero plateau/decline probability, not a deterministic national decline.

Upward/reacceleration forces:

- The latest spread summary records that Alimbongo appeared as newly affected in North Kivu with four new confirmed cases on 2 October. It also records cases on 2 October in the already active Rungu and Kalunguta episodes, and a new case date in Kayna. This is a direct reason to retain reacceleration probability even while national weekly additions decline.
- The web effectiveness material describes continued access and acceptance problems, response disruption, and caution that falling reported infections may partly reflect insecurity and difficulty securing community cooperation. The context summary also records local surveillance/reporting-quality and supply constraints.
- The Kigonze transit-centre loss reported for 29 September removes response capacity in part of Ituri; its population-level effect on the national curve is unquantified, so it raises uncertainty rather than supplying a deterministic upward adjustment.
- The acceptance summary describes persistent resistance to some response activities and the effectiveness summary rates several surveillance, access, and response domains as mixed or not working. These are qualitative and geographically uneven, but they make a hidden or delayed reacceleration plausible.

Reporting artifacts are therefore explicitly part of the forecast rather than discarded. The daily national series has uneven increments, the latest available row is 2 October rather than the issue date, cumulative values may be revised, and deaths can be recorded after the associated case activity. Backlog release, delayed confirmation, incomplete alert entry, reporting gaps, and death reconciliation can each produce an apparent plateau, peak-decline, or later reacceleration in the reported curve.

The mobility material does not supply a dynamic national forcing term. The cross-border extract is a static mean for seven Uganda-side points of entry mapped to seven DRC health zones, totaling 30,500 mean weekly passengers, and is not a complete DRC exit series or a time series. I therefore used it only as background evidence that reintroduction and ascertainment remain plausible, not in the case/death arithmetic and not as a week-to-week predictor.

The pharmaceutical summary records high-level vaccination and supply activity, but no repository evidence establishes a broad, measured national pharmaceutical effect on the reported curve inside this four-week window. I consequently give ongoing response a modest downward/plateau influence while retaining substantial uncertainty; no operational biological or clinical details were used.

## Prior forecast comparison

The prior forecast used a 26 September anchor and had its first endpoint on 4 October. The frozen numerical series ends on 2 October, so no prior endpoint is directly observed and no completed backtest is claimed. Since the prior anchor, the available interim weekly additions declined from 395 to 375 cases and from 202 to 179 deaths. I lowered near-term `continued_trend` relative to the prior allocation and retained a larger reacceleration component because the new data also show a newly affected health zone and ongoing activity in multiple locations. The prior forecast's later horizon dates remain future endpoints for this run and were not treated as observations.

## Probability method and CSV traceability

The regime definitions are:

- `continued_trend`: the current decelerating-but-positive reported regime persists at the endpoint;
- `reacceleration`: a substantial upward change or renewed sustained transmission at the endpoint;
- `plateau`: net near-zero reported incidence relative to now at the endpoint;
- `peak_decline`: a clear peak followed by sustained reported decline at the endpoint;
- `any_substantial_change`: `plateau + peak_decline + reacceleration`.

The probabilities below are the direct source for every CSV value. Each tuple is `(continued_trend; any_substantial_change = plateau + peak_decline + reacceleration)`.

| metric | +1: 11 Oct | +2: 18 Oct | +3: 25 Oct | +4: 1 Nov |
|---|---|---|---|---|
| cases | `(0.42; 0.58 = 0.31 + 0.14 + 0.13)` | `(0.37; 0.63 = 0.30 + 0.19 + 0.14)` | `(0.35; 0.65 = 0.28 + 0.22 + 0.15)` | `(0.34; 0.66 = 0.26 + 0.24 + 0.16)` |
| deaths | `(0.50; 0.50 = 0.25 + 0.12 + 0.13)` | `(0.44; 0.56 = 0.28 + 0.15 + 0.13)` | `(0.40; 0.60 = 0.27 + 0.18 + 0.15)` | `(0.38; 0.62 = 0.26 + 0.21 + 0.15)` |

Judgment calls behind the table are:

1. The three declining weekly additions increase plateau/decline mass, but the latest case ratio of 0.95 and continued positive cumulative growth keep `continued_trend` as the single largest regime at every horizon.
2. `peak_decline` grows with lead time because one to four weeks allow a soft turn to become visibly sustained; this is an endpoint probability and is not a claim that every preceding endpoint also declined.
3. `plateau` is largest within the change bucket because the latest case week is nearly flat relative to the preceding week, while the death week is lower but still subject to lag and backfill.
4. Reacceleration is retained at 0.13–0.16 for cases and 0.13–0.15 for deaths because of the new/active locations, reporting gaps, access/acceptance constraints, and possible backlog or reconciliation. It is not driven by a point-count forecast.
5. Deaths have more near-term `continued_trend` mass than cases because death timing and reconciliation add inertia; the death regime remains determined only from new reported deaths.

## Leading indicators and key uncertainties

The most informative updates are revision-stable matched weekly additions; whether the case decline persists for another two reporting weeks; whether newly affected zones continue to appear; whether activity in Rungu, Kalunguta, Kayna, Alimbongo and other open episodes contracts or expands; reporting completeness and reconciliation notices; response access and community cooperation; restoration of disrupted response capacity; and evidence of broad, sustained intervention reach.

The main uncertainty is whether the recent slowing is a true reduction in transmission, a soft reporting plateau, or a mixture of local declines and new-location growth. The uncertainty is larger for deaths because of lag and backfill. The endpoint probabilities are therefore not forced to be monotone across horizons: an apparent turn may revert, and a later endpoint can show a different net regime.

## Self-check

The output is `forecasts/turning_points/2026-10-06.csv` with the exact requested header and 40 data rows: 2 metrics × 5 events × 4 horizons. For every metric-horizon cell, the table above shows `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration` exactly to two decimals. All probabilities are in `[0,1]`; dates and leads are the four required Sundays and their hand-counted distances from 2 October; and every CSV value is directly traceable to the probability table and judgment calls above.
