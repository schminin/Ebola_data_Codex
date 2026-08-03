# Four-week reported-count forecast — 3 August 2026

## Scope and data basis

This is a forecast of **reported cumulative confirmed cases and confirmed deaths**, not infections, onset dates, transmission intensity, or under-ascertainment.  The issue date is 2026-08-03 (frozen-source time `2026-08-03T14:42:20Z`).  Sunday is used as the reporting week-end: 9, 16, 23 and 30 August.  The affected-country set required for this run is DRC and Uganda.  Uganda is retained even though the repository's spread summary says that its Ministry of Health declared its outbreak over on 28 July: the task defines a contained-but-not-closed chain and cross-border Uganda as in scope.

No live-outbreak figures were retrieved from the web.  All outbreak numbers below come from the frozen repository.

| Country | Anchor date | confirmed cases | confirmed deaths | frozen numerical source |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | `data/processed/DRC_numerical_data_daily.csv`, final row |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, final snapshot row; case series corroborated by `numerical_data_uganda_cases.csv` |

The DRC data metadata identifies the underlying official INSP report as report 079, dated 1 August, with the preserved source URL [INSP SitRep 079](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf), and its processed series source as [INRB-UMIE processed confirmed-case data](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) (metadata accessed in the frozen repository on 2026-08-03).  The Uganda metadata records its Ministry-of-Health dashboard snapshot as of 28 July 2026; it contains no upstream URL, so no non-repository Uganda figure was substituted.

Relevant qualitative evidence was read from `data/{context,spread,npi,pharma}-summaries/` (latest items through 2 August).  For DRC, the summaries describe expansion across five provinces, persistent resistance/refusal, insecurity, reporting and laboratory inconsistencies, incomplete contact follow-up (80.1% nationally on 1 August), strained treatment capacity and weak IPC.  Those conditions rule out a data-supported turning point and substantially widen the upper reporting tail.  For Uganda, the series records its final new confirmed report on 21 June and zeros through 28 July; the spread/context summaries say contacts completed follow-up but that continuing DRC transmission and cross-border mobility leave a high reintroduction risk.  That supports zero as the central path but a non-zero upper tail.

## Recent arithmetic and central path

DRC cumulative confirmed reports changed as follows:

| interval | cases | deaths |
|---|---:|---:|
| 12 Jul (1,963; 719) to 19 Jul (2,423; 967) | +460 | +248 |
| 19 Jul (2,423; 967) to 26 Jul (3,262; 1,437) | +839 | +470 |
| 26 Jul (3,262; 1,437) to 1 Aug (3,748; 1,657), six days | +486 | +220 |

The final interval annualizes to roughly +567 cases and +257 deaths per seven days, but this is not treated as evidence of a decline: it is six days, follows a large reporting week, and the repository explicitly flags data harmonisation, retrospective allocation and batch reporting.  The DRC case medians are therefore a deliberately modestly rising weekly reported flow of 620, 680, 750 and 825.  Their corresponding median cumulative counts are 4,368, 5,048, 5,798 and 6,623.

The observed DRC anchor CFR is `1,657 / 3,748 = 44.2%`.  The death model uses a one-reporting-week lag: its first median, 250, is `0.44 × 567` (the normalized last observed week); later values are `0.44 ×` the preceding forecast case median: 273, 299 and 330.  Its coherent lower-to-upper regime paths use CFRs of 35%, 40%, 44%, 48% and 55%, combined with matching lagged case-flow regimes.  The 4-week median increases are 2,875 cases and 1,152 deaths; the resulting end-of-horizon total CFR is `(1,657 + 1,152) / (3,748 + 2,875) = 42.4%`, close to the reported anchor and within the model's data-supported 35–55% band.  The low/high death paths are coupled to their case regimes rather than independently widened.

For timing plausibility only (not to import current counts), the one-week bucket lag is supported by Ebola literature: the 2014 West Africa analysis estimated mean onset-to-hospitalization 5.0 days and admission-to-death 4.2 days, as well as a mean serial interval of 15.3 days ([N Engl J Med / PMC, accessed 2026-08-03](https://pmc.ncbi.nlm.nih.gov/articles/PMC4235004/)).  WHO's disease overview reports a broad historical CFR range (25–90%) and 2–21 day incubation period ([WHO, accessed 2026-08-03](https://www.who.int/en/health-topics/ebola/ebola)); these are external plausibility checks, not substitutes for the current data-estimated CFR.

Uganda has no observed recent growth from which a continuous growth model would be defensible.  Its forecast is a zero-inflated reintroduction mixture: the median and lower bands add no new reports; upper paths permit a detected imported/small-chain scenario because DRC remains intense and linked by mobile corridors.  At +4 the reported-case cumulative median is 20 (90% interval 20–56); confirmed-death cumulative median is 2 (90% interval 2–9).  These upper death paths remain below a 20% incremental CFR (7 deaths / 36 cases at the 90% scenario), with the reporting-week lag represented by postponing most upper-tail deaths to later horizons.

## Interval construction and reproducibility

`tmp/build_numbers_forecast.py` constructs five persistent-regime quantile paths (`lo90`, `lo50`, `median`, `hi50`, `hi90`) for weekly reported counts.  DRC case dispersion widens by horizon on the log scale (approximately 0.35, 0.42, 0.49 and 0.56); Uganda's widening reflects increasing opportunity for importation/early local spread.  Regimes are serially coherent: for every quantile and horizon, cumulative count is exactly the country/metric anchor plus the running sum of the weekly-new values.  This avoids impossible combinations caused by independently quantiling weekly and cumulative draws; it is a distribution over durable reporting/transmission regimes, not a claim of independent week-to-week shocks.

Run:

```bash
python tmp/build_numbers_forecast.py
```

It writes `forecasts/numbers/2026-08-03_full.csv` and validates the header, 32 total rows / 16 per country, non-negativity, interval ordering, and exact cumulative accounting.  The CSV's `lo50`, `hi50`, `lo90`, and `hi90` columns are the 25th, 75th, 5th, and 95th percentile regime paths respectively; all intervals widen in cumulative uncertainty with horizon.  The `days_from_anchor` values are 8/15/22/29 for DRC and 12/19/26/33 for Uganda.

## Limits

Reported data are provisional and can be revised or backfilled, especially in DRC; the bands intentionally include that reporting uncertainty but do not estimate unascertained infections.  The forecast is for reported counts only.  It does not forecast a change in curve shape, spillover to other countries, or the true epidemic burden.
