# Four-week reported-numbers forecast — 3 August 2026

## Scope and evidence

This offline, all-data forecast uses only the frozen repository. It forecasts **reported laboratory-confirmed cumulative cases and reported deaths**, not infections, under-ascertainment, curve-shape changes, or future spillover. `forecast_date` is the supplied run date, 2026-08-03. The 28 July companion reasoning file and prior CSV were read as priors for comparison only; the anchors, calculations, and output below were freshly selected from current data.

I read the currently available newest source files identified by repository file search:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The national confirmed columns are the basis for DRC. The metadata identifies the 1 August values as an INSP report fallback (SitRep 79), so it is more authoritative than aggregate/media alternatives.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. These agree on 20 cumulative confirmed cases as of 28 July; the numerical snapshot supplies two cumulative deaths.
- `data/{context,spread,npi,pharma}-summaries/{context,spread,npi,pharma}_summary.json` and `data/web_research/{acceptance_summary,effectiveness_summary,other_findings_summary,flexible_summary}.json`. They document DRC's active spread, incomplete contact follow-up, refusal/insecurity and response expansion; Uganda's completed contact follow-up and continuing reintroduction exposure; and uncertainty in observed surveillance trajectories.
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/{README.md,raw/cross-border.csv}`. The latter records seven static Uganda-bound PoEs totalling `4,150 + 1,846 + 3,137 + 3,964 + 919 + 9,158 + 7,326 = 30,500` mean weekly passengers. This is incomplete/static and is used only to justify a non-zero Uganda upper tail, not a time-varying importation rate.

The requested country scope is DRC and Uganda. DRC has ongoing confirmed transmission. The frozen spread summary says Uganda's Ministry of Health declared its episode over on 28 July (and the country row is `ended`), which is a status conflict with the requested "currently DRC and Uganda" scope. I therefore retain Uganda as explicitly required, with a zero central path and only a small reintroduction/reporting tail; I do not treat Germany's medevac-only case as domestic transmission.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Reported deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | INSP national confirmed series |
| Uganda | 2026-07-28 | 20 | 2 | Uganda MoH dashboard-derived series/snapshot |

The DRC time series contains weekly Sunday points on 5, 12, 19, and 26 July, which verifies the Sunday reporting-week convention. Because 3 August is a Monday, the four next Sunday week-endings are 9, 16, 23, and 30 August. Thus DRC `days_from_anchor` is 8, 15, 22, and 29; Uganda's is 12, 19, 26, and 33. `+0` is each country's anchor date.

## DRC hand calculations and choice of path

All arithmetic in this section uses the confirmed cumulative case/death columns in `DRC_numerical_data_daily.csv`.

Recent Sunday-to-Sunday reported increments are:

- 5–12 July: cases `1,963 - 1,624 = 339`; deaths `719 - 521 = 198`.
- 12–19 July: cases `2,423 - 1,963 = 460`; deaths `967 - 719 = 248`.
- 19–26 July: cases `3,262 - 2,423 = 839`; deaths `1,437 - 967 = 470`.
- 26 July–1 August is six days: cases `3,748 - 3,262 = 486`, or `486 × 7 / 6 = 567` per seven days; deaths `1,657 - 1,437 = 220`, or `220 × 7 / 6 = 257` per seven days.

The 19–26 July result contains a marked 22 July addition: cases `2,905 - 2,536 = 369` and deaths `1,269 - 1,033 = 236`. I regard that as partly delayed ascertainment/reporting rather than repeatable weekly incidence: the summaries report expanding diagnostics/detection and reporting constraints. The later six-day rate is lower, but no defensible DRC turning point is imposed: the spread summary records active zones with late-July confirmations, while the context/effectiveness summaries describe refusals, insecurity, incomplete contact monitoring and workforce disruption. I select a modestly rising central *reported* weekly-new case sequence of `650, 700, 750, 800`, above the mechanically scaled latest 567 but well below a repeat of the reporting spike. The associated central cumulative arithmetic is `3,748 + 650 = 4,398`; then `4,398 + 700 = 5,098`; then `5,098 + 750 = 5,848`; then `5,848 + 800 = 6,648`.

The anchor reported CFR is `1,657 / 3,748 = 0.4421 = 44.2%`. Recent incremental reported ratios are `198 / 339 = 58.4%`, `248 / 460 = 53.9%`, `470 / 839 = 56.0%`, and `220 / 486 = 45.3%`. Because deaths lag case reporting, central new-death increments use moderated, rising ratios inside this observed range: `320 / 650 = 49.2%`, `360 / 700 = 51.4%`, `400 / 750 = 53.3%`, and `440 / 800 = 55.0%`. Their cumulative central CFRs are `1,977 / 4,398 = 45.0%`, `2,337 / 5,098 = 45.8%`, `2,737 / 5,848 = 46.8%`, and `3,177 / 6,648 = 47.8%`.

The 50% and 90% bands represent uncertainty in **reported cumulative increments**, not an unobserved-infection multiplier. They widen strongly to allow for unstable reporting and geographic spread. Each cumulative endpoint is the anchor plus the running sum of its matching new-count endpoint; e.g., the +4 DRC case median is `3,748 + 650 + 700 + 750 + 800 = 6,648`, and its 90% upper is `3,748 + 1,200 + 1,500 + 1,800 + 2,200 = 10,448`. The matched +4 90% upper death CFR is `5,157 / 10,448 = 49.4%`; the lower counterpart is `2,277 / 4,948 = 46.0%`, both consistent with the data-supported reported-CFR range.

## Uganda thin-data calculation

The Uganda case series has `0` newly confirmed cases each day from 22 June through 28 July; its latest case was dated 21 June. The 28 July numeric snapshot reports 20 confirmed cases, 2 deaths, zero active contacts, zero admissions, and 18 recoveries. The directly observed reported CFR is therefore `2 / 20 = 10%`, but two deaths are too few for a tight fitted fatality distribution.

All Uganda median weekly new counts are zero. The deliberately non-zero 90% weekly new-case tails are `3, 4, 5, 6`, yielding cumulative 90% case uppers `20 + 3 = 23`, then `27`, `32`, and `38`. The corresponding 90% upper new-death tail is one death each week, so cumulative upper deaths are `3, 4, 5, 6`. The upper cumulative reported ratios are `3/23 = 13.0%`, `4/27 = 14.8%`, `5/32 = 15.6%`, and `6/38 = 15.8%`: a cautious small-count allowance around the observed 10%, rather than a claim of a new Ugandan wave. The static cross-border PoE data and the context summary's high reintroduction-risk statement justify retaining this tail despite the zero median.

## Self-check

- The CSV has the requested header and 32 rows: 16 each for DRC and Uganda (`2 metrics × 2 types × 4 horizons`).
- Every value is a non-negative integer and each row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
- Cumulative values are never below their anchors and equal anchor plus the running sum of matching weekly-new central or interval endpoints.
- Cumulative uncertainty widths widen through the four horizons for every country/metric; zero-median Uganda still has non-zero upper uncertainty.
- The DRC cumulative reported-CFR path and matched tails remain within the anchor/recent reported-CFR evidence above. Uganda is explicitly too thin for a fitted growth/CFR model.
