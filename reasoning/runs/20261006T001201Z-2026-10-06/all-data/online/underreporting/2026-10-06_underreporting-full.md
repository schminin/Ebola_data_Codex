# 2026-10-06 DRC permanent-underreporting nowcast

## Scope, cutoff, and anchor

This is a **present-state nowcast of permanent under-ascertainment**: the fraction of DRC Bundibugyo Ebola cases (by symptom onset) and deaths (by date of death) on or before the anchor that will ever be reported as confirmed. It is not a forecast of future counts and not an estimate of reports that are merely delayed or pending. The forecast date is 2026-10-06 and the frozen information cutoff is 2026-10-06T14:39:38Z.

The latest row on or before that cutoff with either DRC cumulative metric is 2026-10-02. Both metrics are present in `data/processed/DRC_numerical_data_daily.csv`:

| Metric | Confirmed at anchor | Repository source |
|---|---:|---|
| Cases | 8,442 | `data/processed/DRC_numerical_data_daily.csv` |
| Deaths | 4,080 | `data/processed/DRC_numerical_data_daily.csv` |

The apparent confirmed-count CFR is 4,080 / 8,442 = 0.48329780 (48.33%). `data/processed/DRC_numerical_data_daily_metadata.json` identifies the official INSP-derived cumulative series and its 2026-10-02 latest values. All current-outbreak case and death counts in this note come from the repository, not the web.

I reviewed the newest numerical series and metadata; `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` (whose screened-report logs extend through reports published 2026-10-03); all summary files under `data/web_research/`; the mobility description at `data/processed/README_bdbv2026_mobility_data.md` and its raw-data inventory; the prior reasoning file; and both mounted 2026-09-29 prior CSVs. Mobility characterizes connectivity and access heterogeneity but has no direct measure of eventual case or death capture, so it is not converted into a reporting multiplier. The spread, NPI, and pharmaceutical summaries likewise provide no independent completeness audit and are not double-counted.

## Evidence and direction

| Signal | Value and arithmetic | Interpretation for permanent ascertainment |
|---|---|---|
| Independent case benchmark | WHO's 12-August multi-source triangulation estimated the true epidemic size at 3--4 times surveillance. This maps to reporting rates 1/4 = 0.250 through 1/3 = 0.333; the geometric midpoint would be 1/sqrt(3x4) = 0.288675. | Strong evidence for substantial missed cases; it supplies the case centre. |
| Current contact reach | The repository context summary reports national contact follow-up of 73.1% on 2 October, below the report's 95.0% target, after 75.9%, 82.0%, 78.7%, 80.6%, and 81.3% on 27 September--1 October. On 2 October provincial coverage ranged from 60.2% to 94.6%. | Lowers case capture. Follow-up among listed contacts is not the population reporting rate, and incomplete lists/chains mean it cannot be used as a direct multiplier. |
| Community detection and engagement | The repository context summary reports North Kivu community alerts at 39.8%, 42.6%, 39.4%, and 71.7% of expected levels on 29 September--2 October. Ituri community-engagement reporting covered 9 of 28 zones (32.1%) on 1 October. | Lowers case and death capture and widens the low-capture tail. These measures overlap with contact and access gaps, so they enter once as a combined judgement rather than multiplicatively. |
| Suspected cases not confirmed | The repository numerical series' cumulative suspected-case field last updates on 4 August, and its suspected-death field on 11 July; neither is contemporaneously comparable with the 2 October confirmed totals. A CDC public-health summary using data through 21 August reported confirmatory testing for 72% of validated alerts, but that is an older process indicator, not the fraction of true cases never confirmed. | Supports uncertainty below complete capture, but no suspected/confirmed multiplier is applied. Pending classification belongs to reporting delay, not permanent underreporting. |
| Care seeking, trust, security, and data quality | Repository context entries added since the prior anchor record persistent community resistance, incomplete reporting, one insecurity-related suspension of response activity on 28 September, refusal/avoidance episodes, and reduced routine service use. They also record internal inconsistencies and death allocations still being reconciled. | Access and trust barriers lower eventual capture; harmonization and unresolved allocations may instead arrive late, so reconciliation evidence broadens uncertainty but is not labelled permanent loss. |
| Community deaths and burial gaps | CDC's population-level monitoring summary reported that 59% of confirmed deaths in its 31 July--21 August window occurred outside treatment facilities, only 49% of affected health zones had a safe-burial team, and the share of deaths receiving safe burial was unavailable. The repository context adds two safe-burial failures on 29 September, another refusal on 2 October, and continuing family resistance affecting death ascertainment. | Missed deaths remain substantial enough to rule out near-complete death reporting and to widen the lower tail. |
| Relative visibility of deaths | WHO explicitly considered fatal outcomes more completely ascertained than cases. | Sets death reporting above case reporting, while the preceding community-death evidence prevents treating deaths as fully captured. |
| CFR consistency and outcome delay | Observed confirmed CFR = 4,080 / 8,442 = 48.33%. CDC summarizes 25%--50% CFRs in the two previous BDBV outbreaks. At the selected reporting medians, the implied true CFR is `(4,080 / 0.390) / (8,442 / 0.250) = 0.309806` (30.98%), inside that broad historical range. | The selected case/death relationship is coherent. CFR is only a consistency check: deaths among recent cases may not yet have occurred or been reported, and the historical range is broad, so no direct CFR deconvolution is performed. |

The bounded web inputs are all population-level epidemiological sources:

- [WHO, second IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and accessed 2026-10-06: 3--4-fold under-ascertainment, relatively higher ascertainment of fatal outcomes, incomplete contact chains, and surveillance/access constraints.
- [CDC MMWR, historical BDBV risk assessment](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e2.htm), published 2026-06-11 and accessed 2026-10-06: 25%--50% historical case-fatality range.
- [CDC MMWR, DRC outbreak monitoring indicators](https://www.cdc.gov/mmwr/volumes/75/wr/mm7535e1.htm), published 2026-09-10 and accessed 2026-10-06: the high-level contact, alert-confirmation, community-death, and burial-coverage indicators summarized above. No operational or clinical material from the source is used.

The permitted evidence does **not** provide a linked onset-to-outcome line list, a probability sample of community illness or deaths, capture-recapture source overlap, a contemporaneous suspected-to-final-classification cohort, or an eventual classification audit. Those absences are the main reason for wide intervals.

## Distribution and calculation

There is exactly one distribution for each metric's reporting rate, `r = ever reported confirmed / true`. It is an elicited piecewise-linear inverse CDF. This avoids falsely treating the correlated contact, community-reporting, access, and resistance indicators as independent probabilities.

### Centres

For cases, `WHO_CASE_FACTOR_LOW = 3.0`, `WHO_CASE_FACTOR_HIGH = 4.0`, and the named `CASE_CURRENT_GAP_POSITION = 1.0`. Thus

```
case median factor = 3 + 1.0 * (4 - 3) = 4.0
case median reporting rate = 1 / 4.0 = 0.250
```

Selecting the 4-fold endpoint, rather than the 3--4 midpoint, is the judgement attached to the newly worsened follow-up and continuing community-detection evidence. It is not a multiplication of operational percentages.

For deaths, the named `DEATH_RELATIVE_VISIBILITY_BASE_RATE = 0.550` represents WHO's relative-visibility finding. The named combined `DEATH_CURRENT_GAP_PENALTY = 0.160` represents community deaths, incomplete mortality surveillance, burial refusals, insecurity/access, and data-quality gaps:

```
death median reporting rate = 0.550 - 0.160 = 0.390
```

### Uncertainty knots

The following inverse-CDF knots are obtained by adding the named offsets in the script to each median. The p05/p95 distances are deliberately large because none of the missing gold-standard ascertainment measurements is available.

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases reporting rate | 0.250 - 0.145 = 0.105 | 0.250 - 0.075 = 0.175 | 0.250 | 0.250 + 0.080 = 0.330 | 0.250 + 0.180 = 0.430 |
| Deaths reporting rate | 0.390 - 0.240 = 0.150 | 0.390 - 0.135 = 0.255 | 0.390 | 0.390 + 0.135 = 0.525 | 0.390 + 0.275 = 0.665 |

The requested p10, p15, ..., p90 values are linear interpolations between adjacent knots. The runtime contract is `reasoning/code/underreporting_nowcast_2026-10-06.py`; it reads the anchor from the DRC series, constructs these distributions from the named parameters, applies all transforms before rounding, writes the version-safe CSV, and validates it.

For a requested quantile `q`, the two decreasing transformations reverse the reporting-rate quantile:

```
underreporting_rate(q)   = 1 - reporting_rate(1 - q)
underreporting_factor(q) = 1 / reporting_rate(1 - q)
```

Examples that reproduce the headline factor intervals are:

```
cases:  lo90 = 1 / 0.430 = 2.32558 -> 2.33
        median = 1 / 0.250 = 4.00
        hi90 = 1 / 0.105 = 9.52381 -> 9.52

deaths: lo90 = 1 / 0.665 = 1.50376 -> 1.50
        median = 1 / 0.390 = 2.56410 -> 2.56
        hi90 = 1 / 0.150 = 6.66667 -> 6.67
```

Rates are rounded to three decimals and factors to two only after transformation.

## Interpretation and implied totals

| Metric | Reporting median (90% interval) | Underreporting median (90% interval) | Factor median (90% interval) | Implied true total at median, context only |
|---|---:|---:|---:|---:|
| Cases | 0.250 (0.105--0.430) | 0.750 (0.570--0.895) | 4.00 (2.33--9.52) | 8,442 / 0.250 = 33,768.00 |
| Deaths | 0.390 (0.150--0.665) | 0.610 (0.335--0.850) | 2.56 (1.50--6.67) | 4,080 / 0.390 = 10,461.54 |

The implied totals are not output count forecasts; they are shown only to make the reporting rates interpretable. Death reporting is higher because fatal events are relatively more visible, but its interval remains wide because many deaths occur in the community and death-notification/burial coverage is incomplete.

## Comparison with the mounted prior

The latest mounted prior is `prior_forecasts/underreporting/2026-09-29_full_v2.csv`, which matches `reasoning/2026-09-29_underreporting-full.md`. (The earlier unversioned CSV is also mounted; the `_v2` file is the later run.) Its 2026-09-26 anchor was 8,067 cases and 3,901 deaths. The current anchor is higher by 375 cases and 179 deaths, but this does not validate permanent underreporting because it mixes events after 26 September with ordinary late reporting and reconciliation.

The apparent CFR barely changed: 3,901 / 8,067 = 48.3575% previously versus 4,080 / 8,442 = 48.3298% now, a decline of 0.0277 percentage points. No direct ascertainment audit became available. What did change was the surveillance evidence after the prior anchor: national contact follow-up ended at 73.1%, community reporting remained incomplete, and resistance, burial, and insecurity gaps persisted. Accordingly:

- Case median reporting moves 0.260 -> 0.250, so the median factor moves 3.85 -> 4.00; its reporting p05--p95 widens from 0.115--0.440 to 0.105--0.430.
- Death median reporting moves 0.410 -> 0.390, so the median factor moves 2.44 -> 2.56; its reporting p05--p95 widens from 0.170--0.680 to 0.150--0.665.

These are deliberately modest changes: the new evidence is directional and correlated, not a new direct estimate of eventual capture.

## Output validation

Output: `forecasts/underreporting/2026-10-06_full.csv`.

The generator and a post-write check confirm:

- exactly six data rows (two metrics x three quantities);
- the exact required 24-column header and no horizon columns;
- all reporting rates in (0,1], underreporting rates in [0,1), and factors >= 1;
- for each metric, all three quantities are transforms of the same unrounded reporting-rate distribution, with reversed bounds, before requested rounding;
- `lo90 <= lo80 <= ... <= lo10 <= median <= hi10 <= ... <= hi90` on every row;
- DRC only, common anchor 2026-10-02, and separate case/death distributions justified by relative fatal-event visibility and documented death-specific gaps;
- every CSV value is produced by the cited script and named parameters above; current-outbreak case/death counts trace only to the repository series, and every web input is linked and dated.

This remains a present-state estimate of events through the anchor that are **never** reported, distinct from reports that arrive late and from any +1..+4-week count, regime, or spillover forecast.
