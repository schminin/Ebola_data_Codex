# Cross-border BDBV spillover forecast — 2026-07-28

## Scope, sources, and evidence limits

This offline, counts-only forecast concerns an *observed* laboratory-confirmed BDBV importation or establishment of onward local transmission in neighbouring countries only. DRC and Uganda are source countries, never target rows. The repository was read on 2026-07-28; no internet data or executable analysis was used.

Sources actually read:

* `data/processed/DRC_numerical_data_daily.csv` — national DRC time series. Its latest row (2026-07-25) has **3,200 cumulative confirmed cases**, 1,405 cumulative confirmed deaths, 571 recovered cases, 340 suspected cases, 773 suspected cases in isolation, and 12,010 suspected cases under investigation. Over the seven days from 2026-07-18 to 2026-07-25, confirmed cases increased from 2,344 to 3,200: `3,200 − 2,344 = 856`; deaths increased from 930 to 1,405: `1,405 − 930 = 475`.
* `data/processed/DRC_numerical_data_daily_metadata.json` — confirms the 2026-07-25 latest date/value for the DRC confirmed-case and death fields and identifies their INRB/INSP sitrep provenance.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — latest listed date 2026-07-21, with 20 cumulative confirmed cases. No new confirmed case is listed from 2026-06-22 through 2026-07-21; the last listed new case is one on 2026-06-21.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — its 2026-07-21 snapshot records 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero current admissions, zero active contacts under follow-up, 821 contacts completing 21-day follow-up out of 831 ever listed, and 5,465 travellers screened.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — identifies 2026-07-21 as the dashboard and case-series end date.
* `reasoning/2026-07-27_spread-forecast.md` — read as a prior only; this assessment was independently assigned and does not reuse its probabilities.

`data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, and `data/web_research/` are absent from this frozen workspace. Accordingly, there is no repository evidence on active-subnational locations, distance from a particular border, cross-border traffic/trade/mining/displacement, target-country preparedness or points-of-entry controls, or WHO regional risk level. No such country-specific claim is made below.

## Anchor and forecast calendar

The anchor is **3,200 cumulative confirmed DRC cases on 2026-07-25**, the latest reliable affected-country datum. Uganda's latest datum is four days older (20 confirmed cases on 2026-07-21). The DRC seven-day increase is evidence of strong current national source pressure; Uganda's final reported month of zero incident cases, zero current admissions, and zero active contacts is evidence against treating Uganda's recorded outbreak as currently expanding. Uganda's 15 imported of 20 cumulative cases is realised importation precedent, although the source does not identify the country of origin.

No `data/context-summaries/` situation report was available to verify a weekday. Per the task's specified Sunday convention, the next four Sunday week-endings on/after the 2026-07-28 forecast date are:

| Horizon | Horizon date | Days from 2026-07-25 |
|---|---:|---:|
| +1 | 2026-08-02 | 8 |
| +2 | 2026-08-09 | 15 |
| +3 | 2026-08-16 | 22 |
| +4 | 2026-08-23 | 29 |

All probabilities are cumulative through the listed Sunday.

## Neighbour set and exclusions

Using the task-specified static land-border geography, the union of DRC and Uganda neighbours, excluding the affected source countries, is: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. DRC and Uganda are excluded as sources. France and Germany are excluded because they are not contiguous neighbours; they are mentioned in the task only as isolated medevac-case examples.

## Probability assessment

The numerical evidence supports a non-zero and increasing regional importation risk: DRC's national confirmed burden grew by 856 in seven days, and Uganda documents historic imported cases. It cannot locate active transmission or quantify a country-specific corridor. Therefore, all between-neighbour differentiation is a **structural prior**, not evidence of actual movement, border porosity, controls, preparedness, or proximity to an active focus.

The structural prior gives the highest baseline to Rwanda, South Sudan, and Tanzania because they are exposed to the two-country source set in the static border frame; it assigns a middle tier to Burundi and Kenya and a lower tier to the other single-source border pathways. Small within-tier differences are deliberately subjective placeholders for unobserved connectivity/distance; they are not claims that one country has more traffic, weaker controls, or a closer active focus. Local-transmission probabilities are lower than importation probabilities because they require an importation plus at least one onward generation. The flat final Uganda series and zero active-contact/admission snapshot support avoiding high establishment probabilities, but do not establish target-country preparedness.

| Neighbour | Imported case +1 / +2 / +3 / +4 | Local transmission +1 / +2 / +3 / +4 | Assessment |
|---|---|---|---|
| Republic of the Congo | .03 / .05 / .07 / .09 | .01 / .02 / .03 / .04 | Structural prior: lower single-source pathway tier. |
| Central African Republic | .03 / .05 / .07 / .10 | .01 / .02 / .03 / .05 | Structural prior: lower single-source pathway tier with four-week accumulation. |
| South Sudan | .06 / .10 / .15 / .19 | .03 / .05 / .07 / .10 | Structural prior: two-source exposure tier. |
| Rwanda | .06 / .11 / .16 / .21 | .03 / .06 / .09 / .12 | Structural prior: two-source exposure tier; highest subjective within-tier baseline. |
| Burundi | .04 / .07 / .10 / .14 | .02 / .03 / .05 / .07 | Structural prior: middle single-source pathway tier. |
| Tanzania | .05 / .08 / .12 / .16 | .02 / .04 / .06 / .08 | Structural prior: two-source exposure tier; below Rwanda/South Sudan by subjective within-tier ordering. |
| Zambia | .02 / .04 / .06 / .08 | .01 / .01 / .02 / .03 | Structural prior: lower single-source pathway tier. |
| Angola | .02 / .03 / .05 / .07 | .01 / .01 / .02 / .03 | Structural prior: lower single-source pathway tier. |
| Kenya | .03 / .05 / .08 / .11 | .01 / .02 / .03 / .05 | Structural prior: middle single-source pathway tier. |

These are manual probability judgements rounded to two decimal places. No unrecorded epidemiological number, location, movement statistic, WHO rating, or intervention effect was used.

## ANY_NEIGHBOUR calculation

For each event and horizon, the aggregate uses the requested approximate-independence formula over the nine country probabilities in the table order:

`P(ANY_NEIGHBOUR) = 1 − product(1 − p_i)`.

Independence is an approximation only: DRC's surge and regional changes in mobility would positively correlate country risks. The products were calculated manually from the two-decimal country probabilities before rounding the result:

| Event | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Imported case | `1−(.97×.97×.94×.94×.96×.95×.98×.98×.97)=1−.7063466662=.2936533338→.29` | `1−(.95×.95×.90×.89×.93×.92×.96×.97×.95)=1−.5471634449=.4528365551→.45` | `1−(.93×.93×.85×.84×.90×.88×.94×.95×.92)=1−.4018172497=.5981827503→.60` | `1−(.91×.90×.81×.79×.86×.84×.92×.93×.89)=1−.2882932883=.7117067117→.71` |
| Local transmission | `1−(.99×.99×.97×.97×.98×.98×.99×.99×.99)=1−.8593529910=.1406470090→.14` | `1−(.98×.98×.95×.94×.97×.96×.99×.99×.98)=1−.7670842088=.2329157912→.23` | `1−(.97×.97×.93×.91×.95×.94×.98×.98×.97)=1−.6624348222=.3375651778→.34` | `1−(.96×.95×.90×.88×.93×.92×.97×.97×.95)=1−.5524053419=.4475946581→.45` |

## Leading indicators and uncertainty

Watch the next DRC numerical sitrep for whether the 856-confirmed-case seven-day rise persists and for changes in isolation/investigation counts. In Uganda, watch for a new case after 2026-06-21, a rise in active contacts or admissions, and changes to the imported/local split. The decisive uncertainty is unobserved active-case geography: national counts cannot say which border is near active transmission. Other key uncertainties are the absent target-country surveillance/PoE/preparedness and movement evidence, the lack of a repository WHO regional-risk assessment, reporting/detection variation implicit in an "observed" event, and correlation ignored by the aggregate approximation.

## Self-check

The CSV contains 80 data rows: 9 neighbours × 2 events × 4 horizons = 72, plus 8 `ANY_NEIGHBOUR` rows. The header exactly matches the requested schema. All probabilities are in [0,1], are non-decreasing by country/event across +1 to +4, and every local-transmission probability is less than or equal to its corresponding imported-case probability. Aggregate checks using the rounded country values are: imported max/sum/ANY = `.06/.34/.29`, `.11/.58/.45`, `.16/.86/.60`, `.21/1.15/.71`; local max/sum/ANY = `.03/.15/.14`, `.06/.26/.23`, `.09/.40/.34`, `.12/.57/.45` for +1 through +4. Thus `max_i p_i ≤ ANY ≤ sum_i p_i` for every event/horizon.
