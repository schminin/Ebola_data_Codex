# Cross-border BDBV spillover forecast — 2026-07-27

## Scope and data availability

This is a forecast of an observed BDBV importation or establishment of onward local transmission in *neighbouring countries only*. DRC and Uganda are sources, not targets. It is an offline, counts-only run using repository files read on 2026-07-27. The requested `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, `data/web_research/`, and a previous `reasoning/*_spread-forecast.md` file were absent; no claim about specific border controls, preparedness, population movement, mining, displacement, active-location proximity, WHO risk level, or a prior forecast is therefore made from evidence.

Sources actually read:

* `data/processed/DRC_numerical_data_daily.csv` — national DRC time series. The 2026-07-25 row reports 3,200 cumulative confirmed cases, 1,405 cumulative confirmed deaths, 571 recovered cases, 340 suspected cases, 773 suspected cases in isolation, and 12,010 suspected cases under investigation. From 2026-07-18 to 2026-07-25, confirmed cases rose 2,344 to 3,200 (3,200 − 2,344 = 856) and confirmed deaths 930 to 1,405 (1,405 − 930 = 475).
* `data/processed/DRC_numerical_data_daily_metadata.json` — records that the latest DRC confirmed-case and death series date is 2026-07-25 and identifies the upstream INRB/INSP sitrep fields.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — 20 cumulative confirmed cases on 2026-07-21; zero new confirmed cases on every listed date from 2026-06-22 through 2026-07-21.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — the 2026-07-21 snapshot reports 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero current admissions, zero active contacts under follow-up, 821 completed 21-day follow-ups out of 831 listed contacts, and 5,465 travellers screened.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — identifies the latest Uganda dashboard/case-series date as 2026-07-21.

## Anchor and horizons

`anchor_date` is **2026-07-25**, the latest reliable affected-country date: DRC’s 3,200 cumulative confirmed cases and 1,405 cumulative deaths. Uganda’s latest value is older (2026-07-21: 20 confirmed cases, 2 deaths). Thus DRC’s increasing national burden is the immediate quantitative pressure signal, while Uganda’s observed series is currently flat.

The forecast issue date is 2026-07-27. No context-summaries situation-report file was available to independently verify the reporting weekday; I use the prompt’s specified Sunday week-ending convention. The horizons are +1 2026-08-02 (8 days after anchor), +2 2026-08-09 (15), +3 2026-08-16 (22), and +4 2026-08-23 (29). Each probability is cumulative through the stated Sunday.

## Neighbour set and exclusions

Static land-border geography (per task framing) gives the union of DRC and Uganda neighbours, excluding the source countries: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. DRC and Uganda are excluded because they are affected sources. France and Germany, mentioned in the task only as non-contiguous medevac examples, are excluded because they do not share a land border with either source.

## Assessment and probability assignment

The DRC count acceleration and very large national investigation/isolation counts support a material, rising regional export pressure. Uganda’s data nevertheless show an epidemiologically important realised importation precedent (15 of 20 cumulative cases labelled imported) but no newly confirmed cases in its final 30 reported days and no active contacts/admissions at its latest snapshot. The source data do not locate transmission within either country, so they cannot establish which border is closest to active transmission.

All geographic connectivity/distance ranking below is consequently a **structural prior**, not a source-derived fact: countries adjoining both source-region pathways or commonly treated as nearer east/central-border pathways receive the higher short-term importation prior (Rwanda, South Sudan, Burundi, Tanzania); single-path or more distal pathways receive lower priors (Republic of the Congo, CAR, Kenya, Zambia, Angola). No country-specific PoE/border-control or preparedness adjustment was applied, because the relevant repositories are absent. Local-transmission values are deliberately below importation values: onward establishment requires an importation plus at least one generation; the current Uganda flat series/zero active-contact snapshot is weak, source-wide evidence against assuming unchecked establishment, not evidence about any target’s preparedness.

| Neighbour | Imported case, +1/+2/+3/+4 | Local transmission, +1/+2/+3/+4 | Driver judgement |
|---|---|---|---|
| Republic of the Congo | .03/.05/.07/.09 | .01/.02/.03/.04 | Structural prior: DRC border pathway; lower relative connectivity/distance tier. |
| Central African Republic | .03/.05/.08/.10 | .01/.02/.03/.05 | Structural prior: DRC border pathway; modest tier, accumulating over four weeks. |
| South Sudan | .05/.09/.13/.17 | .02/.04/.06/.08 | Structural prior: high-tier pathway adjoining the source set. |
| Rwanda | .06/.11/.16/.21 | .03/.05/.08/.11 | Structural prior: highest connectivity/proximity tier across the source set. |
| Burundi | .04/.07/.11/.15 | .02/.03/.05/.07 | Structural prior: upper-middle east/central pathway tier. |
| Tanzania | .04/.07/.10/.14 | .02/.03/.05/.06 | Structural prior: upper-middle Uganda-linked pathway tier. |
| Zambia | .02/.04/.06/.08 | .01/.01/.02/.03 | Structural prior: lower relative pathway tier. |
| Angola | .02/.03/.05/.07 | .01/.01/.02/.03 | Structural prior: lower relative pathway tier. |
| Kenya | .03/.05/.07/.10 | .01/.02/.03/.04 | Structural prior: modest Uganda-linked pathway tier. |

These are manual probability judgements, rounded to two decimals. No unrecorded epidemiological count, risk rating, movement statistic, or intervention effect was used.

## Aggregate calculation (manual arithmetic)

For each horizon and event, I used the stipulated approximate-independence formula across the nine neighbours: `P(ANY_NEIGHBOUR) = 1 − product(1 − p_i)`. This assumption is only an approximation: the DRC source surge and any regional mobility change would positively correlate risks, so the aggregate should not be read as a fully independent stochastic model.

In the table’s country order, the manual complement products and results were:

| Event | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Imported case | `1−(.97×.97×.95×.94×.96×.96×.98×.98×.97)=.2786→.28` | `1−(.95×.95×.91×.89×.93×.93×.96×.97×.95)=.4407→.44` | `1−(.93×.92×.87×.84×.89×.90×.94×.95×.93)=.5841→.58` | `1−(.91×.90×.83×.79×.85×.86×.92×.93×.90)=.6977→.70` |
| Local transmission | `1−(.99×.99×.98×.97×.98×.98×.99×.99×.99)=.1318→.13` | `1−(.98×.98×.96×.95×.97×.97×.99×.99×.98)=.2084→.21` | `1−(.97×.97×.94×.92×.95×.95×.98×.98×.97)=.3159→.32` | `1−(.96×.95×.92×.89×.93×.94×.97×.97×.96)=.4103→.41` |

## Leading indicators and uncertainty

Watch the next DRC national sitrep for whether the recent 856-confirmed-case/7-day increase persists, and for changes in isolation and investigation counts; watch Uganda for any new confirmed case after 2026-06-21, active contacts, admission counts, and the imported/local split. The critical uncertainty is location: national series cannot identify active border-adjacent transmission or corridor intensity. Additional uncertainty comes from absent target-country surveillance/PoE/preparedness evidence, absent WHO regional-risk assessments, and the aggregate’s correlation-sensitive independence approximation.

## Self-check

The CSV has 80 data rows: 9 neighbours × 2 events × 4 horizons (72), plus 8 `ANY_NEIGHBOUR` rows. All probabilities are in [0,1], are non-decreasing within each country/event, and local transmission does not exceed imported case. At every event/horizon the rounded aggregate is at least the largest country probability and no greater than the country-probability sum (for example, +4 imported: maximum .21, aggregate .70, sum 1.11; the unrounded formula was used before rounding). The CSV header and source-country field are exactly as specified.
