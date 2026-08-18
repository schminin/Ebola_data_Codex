# Turning-point forecast — 18 August 2026

## Scope and framing

This is an offline, population-level forecast of the probability that the *reported* cases or deaths curve changes shape over the next four weekly reporting endpoints. It estimates regime probabilities, not counts, burden, spillover, reporting completeness, or under-ascertainment.

- Forecast date: **2026-08-18**, from the run context.
- Frozen source commit: `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`; shared issue time: `2026-08-18T00:22:18Z`.
- Weekly endpoints: **2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13**. The context index contains Sunday situation-report dates including 2026-08-02, 2026-08-09, and 2026-08-16, supporting Sunday week-ending snapshots.
- Each endpoint is a point-in-time comparison with the anchor trajectory. Probabilities are not cumulative probabilities of a turn having occurred by that horizon.

The task explicitly scopes the current cross-border assessment to DRC and Uganda, so those two countries are included. Uganda is treated as a quiescent, contained surveillance chain: the in-repo web-research summary reports a formal end-of-outbreak declaration on 28 July, while the processed surveillance snapshot still provides the latest country-level series. Thus Uganda's substantial-change mass is concentrated in residual **reacceleration** risk rather than a presumed active epidemic. No other country is included. Provinces are not separate countries, and single imported/recovered events are excluded; for example, a South Kivu imported death is not treated as a third country-level chain.

## Evidence read

The numerical anchors and calculations below use only files read in this repository:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- The newest available high-level material in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the summaries under `data/web_research/`. Only population-health findings were used; operational biological or clinical material was not used.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`.
- `reasoning/2026-08-12_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-12.csv` were used only as prior calibration references. Their values were not copied.

## Anchors and arithmetic

### DRC

The last coherent authoritative numerical record is **2026-08-11: 4,566 cumulative confirmed cases and 2,128 cumulative confirmed deaths**. The DRC metadata identifies the later 15 August fallback as a changed output with cases recorded as `1` and deaths as `4,194`; those later rows are not interpreted as a real epidemiological reversal. The CSV also has a downward revision on 7 August and a missing death value on 6 August. I therefore use 11 August as the anchor date for both metrics.

**Cases — accelerating reported growth, with substantial revision noise.**

- Seven-day addition, 27 July–3 August: `3,874 - 3,360 = 514`.
- Seven-day addition, 4–11 August: `4,566 - 3,973 = 593`.
- Week-over-week addition ratio: `593 / 514 = 1.15`.
- Fourteen-day growth using the stable 27 July–10 August endpoints: `4,449 / 3,360 = 1.324`.
- Growth rate: `r = ln(1.324) / 14 = 0.0200 per day`.
- Implied doubling time: `ln(2) / 0.0200 = 34.7 days`.
- Fourteen-day Rt proxy: `exp(0.0200 × 14) = 1.324`.

The read is **continued growth with modest acceleration**, not a current plateau. A near-term plateau is plausible because response activity is expanding, but the positive addition ratio and response-access constraints leave continued growth as the modal endpoint regime at all four horizons. By +4, `peak_decline` is the most likely individual change regime because there is more time for a turning point, although `continued_trend` remains the single most likely overall regime.

**Deaths — increasing, but less decision-relevant for the immediate endpoint than cases.**

- Seven-day addition, 27 July–3 August: `1,751 - 1,487 = 264`.
- Seven-day addition, 4–11 August: `2,128 - 1,801 = 327`.
- Week-over-week addition ratio: `327 / 264 = 1.24`.
- Fourteen-day growth using 27 July–10 August: `2,061 / 1,487 = 1.386`.
- Growth rate: `r = ln(1.386) / 14 = 0.0233 per day`.
- Implied doubling time: `ln(2) / 0.0233 = 29.7 days`.
- Fourteen-day reported-growth proxy: `exp(0.0233 × 14) = 1.386`.

The reported death curve is **still increasing**, but it is noisy and lags cases by approximately 1–3 weeks as specified in the task. The death probabilities of any substantial change are therefore kept below the corresponding case probabilities at every endpoint. Backfill and revisions are especially plausible for deaths: the source has a missing 6 August death value, a downward revision on 7 August, and the malformed post-anchor fallback.

### Uganda

The latest available country snapshot and case series anchor on **2026-07-28: 20 cumulative confirmed cases and 2 cumulative deaths**. The snapshot also records 5 local cases, 15 imported cases, 18 recoveries, and 0 active contacts under follow-up. The latest case series remains at 20 from 21 June through the last recorded date, 28 July; repeated dates in the file are treated as duplicated reporting rows, not additional incidence.

**Cases — reported quiescence.**

- Latest seven-day addition: `20 - 20 = 0`.
- Prior seven-day addition: `20 - 20 = 0`.
- Over the recorded 21 June–28 July flat interval: `20 / 20 = 1.00`.
- Reported cumulative-growth rate: `r = ln(1.00) / 37 = 0 per day`.
- Arithmetic doubling-time descriptor: undefined/infinite because the reported cumulative series is flat.
- Fourteen-day reported-growth proxy: `exp(0 × 14) = 1.00`.

This is a **reported plateau/quiescence**, not an estimate that biological transmission has a true Rt of exactly 1. The latest snapshot's 0 active contacts and 18 recoveries support continued quiescence. The residual upward tail comes from the long reporting gap, ongoing DRC transmission, and static border-exposure context—not from a count forecast or a spillover model.

**Deaths — flat and sparse.**

- The numerical snapshot reports `2 - 2 = 0` additional deaths from 17–28 July.
- `r = ln(2 / 2) / 11 = 0 per day`; the reported-growth proxy is `exp(0 × 14) = 1.00`.

The death series is too sparse for a strong shape signal and is held below case-change risk. The most likely endpoint regime is continued quiescence; any change is primarily a small reacceleration tail, not a predicted death count.

## Confounders and balance of forces

### DRC cases

Upward pressure comes from the positive case addition ratio (`1.15`), continuing multi-area transmission in the high-level spread summaries, incomplete contact listing/follow-up, and access and community-acceptance constraints in the latest context and response summaries. The context summary reports a national headline contact-follow-up rate of 82.7% on 10 August but notes that it covered listed contacts only, with estimated actual coverage of 12–18% because listing was incomplete; it reports 83.2% on 14 August and 85.3% on 15 August, while North Kivu and Haut-Uele remained below the national level and some health-zone reports were missing. These are reasons to preserve a reacceleration tail and to avoid overconfidence in a near-term peak.

Downward pressure comes from continued response scale-up, community engagement, surveillance, and infection-prevention activity documented in the context, spread, and NPI summaries. Those forces make a plateau increasingly plausible across the horizon and make peak-then-decline the leading individual change regime at +4.

The main confounder is reporting, not a demonstrated turn: the DRC numerical file has missing and revised daily values, a downward 7 August revision, and an invalid post-anchor fallback. The latest context summary also describes intermittent reporting in Tshopo, including low completeness on 11–13 August and missing provincial reporting for the periods ending 14–15 August. Apparent short-lived plateaus or declines should therefore be discounted unless they persist in revision-stable weekly additions.

### DRC deaths

The death addition ratio (`1.24`) supports continued reported growth, but death backfill and the case-to-death lag make a contemporaneous peak less observable than a case peak. Response scale-up is a counterforce, while weak access, incomplete surveillance, and delayed ascertainment preserve upward and reporting uncertainty. This balance yields lower any-change probabilities than for cases and keeps `continued_trend` modal at every endpoint.

### Uganda cases

The strongest downward/quiescent forces are the flat case series, 0 active contacts, and the reported formal end-of-outbreak declaration. The upward force is residual uncertainty from the stale 28 July anchor while DRC remains active, plus the possibility that a later report would reveal a delayed addition. The mobility README describes a static seven-PoE border dataset totaling 4,357 mean daily passengers and 30,500 mean weekly passengers; its observation window is unknown and it is not a time series, so it is used only to avoid a zero reacceleration probability.

### Uganda deaths

The two-death cumulative series is flat, and its small size plus the expected lag from cases makes a change still less likely than in cases. The tiny nonzero reacceleration tail reflects the same stale-reporting and cross-border surveillance uncertainty, not a predicted death level.

## Probability interpretation

For DRC cases, the assigned `any_substantial_change` probabilities at +1 to +4 are **0.24, 0.33, 0.39, 0.46**; the main change mass shifts toward plateau and peak-decline. For DRC deaths they are **0.20, 0.27, 0.34, 0.41**, below cases at every matching horizon. For Uganda cases they are **0.08, 0.12, 0.16, 0.20**, dominated by reacceleration. For Uganda deaths they are **0.05, 0.08, 0.11, 0.14**, also below cases.

Each row classifies the **net regime at that endpoint versus now**. A path that rises and then returns near the anchor is classified as `plateau`, as required. The horizon probabilities are endpoint snapshots; they are not forced to be cumulative or monotonic probabilities of having already turned. All assigned probabilities are interior to [0,1] and rounded to two decimals.

## Leading indicators and key uncertainties

- Revision-stable DRC seven-day case and death additions, with consistent dates and no fallback revisions.
- Whether the reported positive case addition ratio persists after the 6–8 August anomalies and the post-11 August malformed rows are corrected.
- National and provincial completeness, especially Tshopo, North Kivu, and Haut-Uele; contact listing and follow-up should be interpreted together rather than using the headline follow-up percentage alone.
- Evidence of a sustained fall in DRC weekly additions after reporting-delay adjustment, which would distinguish a true peak-decline from a reporting lull.
- Uganda's next dated national surveillance update, especially any new local case, active contacts, or death; distinguish a delayed report from sustained renewed transmission.
- Whether the static border passenger context changes in a dated surveillance series. The mobility files do not support a time-aligned movement forecast.

## Output and self-check

Output: `forecasts/turning_points/2026-08-18.csv`.

- 80 data rows: 40 for DRC and 40 for Uganda (2 metrics × 5 events × 4 horizons).
- Header exactly matches the requested nine fields.
- For every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration` exactly to the displayed precision.
- All probabilities are within [0,1] and displayed to two decimals.
- Death `any_substantial_change` is no higher than case `any_substantial_change` at the same horizon for both countries.
- The file contains probabilities of reported curve-shape regimes, not case or death counts, spillover, or under-ascertainment estimates.
