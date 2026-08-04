# Recoverable reporting-delay nowcast — 4 August 2026

## Scope and frame

`forecast_date` is the supplied run date, **2026-08-04**.  I use a
Sunday–Saturday reporting week: the latest completed reporting week ends
**2026-08-01**.  Thus horizons +1 to +4 end 2026-08-08, 2026-08-15,
2026-08-22 and 2026-08-29.  The DRC anchor is **2026-08-02** (INSP report 80,
the latest national numerical observation); the Uganda anchor is
**2026-07-28** (the final mounted Uganda dashboard snapshot).

The output retains DRC and Uganda as the requested cross-border affected
countries.  DRC has ongoing transmission: `data/spread-summaries/spread_summary.json`
labels it active with a last confirmed case on 2 August.  Uganda is an unusual
conditional row: the same source says its last confirmed case was 21 June and
the Ministry of Health declared the outbreak over on 28 July.  Therefore its
fractions describe the reporting delay *if a true 26 July–1 August cohort
existed*, not evidence that transmission continues or that its reported zero
is an incidence estimate.  France and Germany are excluded: they are the
single imported/no-secondary-transmission and medevac-only episodes,
respectively.

`unreported_this_week` is the fraction of the occurrence-week cohort absent
from the report by 1 August; `late_report_fraction` is the incremental fraction
added in each subsequent week; and `still_unreported_fraction` is the remaining
cumulative fraction.  This is recoverable reporting delay/backfill.  The +4
remainder is only the bridge to the separately estimated permanent-undercount
tail; it must not be read as a four-week case forecast or as a claim that all
of it will be found.

## Evidence read and arithmetic

### DRC national time series

I read `data/processed/DRC_numerical_data_daily.csv` and
`data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata records
the latest INSP fallback as 2 August, report 80, with 3,802 confirmed cases and
1,707 confirmed deaths.  The series has report-date cumulative totals, not
onset dates and not a fixed-week vintage revision panel.  Consequently the
calculations below measure batching/right truncation in reports; they cannot
identify an empirical onset-to-report PMF.

| Arithmetic using dates and cumulative values in the processed series | Cases | Deaths |
| --- | ---: | ---: |
| 18 Jul to 25 Jul reported flow: 3,200 − 2,344; 1,405 − 930 | 856 | 475 |
| 25 Jul to 1 Aug reported flow: 3,748 − 3,200; 1,657 − 1,405 | 548 | 252 |
| 21 Jul to 22 Jul one-day batch: 2,905 − 2,536; 1,269 − 1,033 | 369 | 236 |
| Batch / 18–25 Jul flow: 369/856; 236/475 | 0.431 | 0.497 |
| 27 Jul to 30 Jul three-day flow: 3,605 − 3,360; 1,587 − 1,487 | 245 | 100 |
| That flow / 25 Jul–1 Aug flow: 245/548; 100/252 | 0.447 | 0.397 |
| First post-week day, 1 Aug to 2 Aug: 3,802 − 3,748; 1,707 − 1,657 | 54 | 50 |

The 2 August country summary describes 58 new cases whereas the national
INSP numerical cumulative change is 54.  I use 54 in arithmetic because it is
the direct national numeric INSP series; the four-case disagreement is itself
consistent with the source's noted classification/reconciliation problem and
is not silently averaged.

The delay interpretation comes from the following repository files actually
read:

* `data/context-summaries/context_summary.json` says that data are provisional
  owing to laboratory investigation, reclassification, retrospective geographic
  allocation, harmonisation and batch reporting; on 2 August it records North
  Kivu reclassification and inconsistent/stale provincial tables.
* The same file reports the prior North Kivu lab backlog cleared on 5 July, but
  only one of 13 planned Haut-Uélé laboratories was operating on 30 July and
  malformed or form-free Tshopo specimens impaired timely testing.  On 2 August
  Tshopo had supplied no reporting deck and no 1 August specimens, and
  Haut-Uélé supplied no alert indicators.  These are evidence for a +2–+4
  tail, not a numerical distribution.
* `data/npi-summaries/npi_summary.json` records decentralized testing across
  all five affected provinces, but again only one of 13 planned Haut-Uélé labs;
  it also explicitly records retrospective review of cases and community
  deaths.  This supports sizeable early catch-up after a report closes.
* For deaths, the context file reports 48% of North Kivu's 2 August suspected
  patients were community deaths and Ituri burial reporting was only 16/32
  health zones (0.500) on 2 August.  That directly supports more delayed
  retrospective death attribution than case confirmation.

The 0.431/0.497 historical batch shares and the 0.447/0.397 recent
three-day shares place the DRC central missing fractions near 0.44 for cases
and above 0.50 for deaths.  I use **0.440** and **0.520**, respectively:
the active report flow prevents treating the historical batch share as the
whole missing fraction, while the current missing provincial surveillance,
reclassification, and the 54/50 first post-week increment prevent a lower
right-truncation assessment.  The intervals span this structural ambiguity,
not sampling error.

### Uganda

I read `data/processed/uganda/numerical_data_uganda_cases.csv`,
`data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
`data/processed/uganda/numerical_data_uganda_metadata.json`.  The cases file
has a rise from 19 to 20 on 21 June and then **37 daily zero increments** from
22 June through 28 July.  The four dashboard snapshots on 17, 20, 21 and
28 July all hold at 20 confirmed cases and 2 deaths; the metadata dates that
dashboard 28 July.  The NPI summary says all Ugandan contacts completed their
21-day follow-up.  These observations favour a small conditional short-delay
component, but the stale dashboard and a zero observed current-week flow make
the denominator extremely uncertain.  I therefore use 0.080 (cases) and
0.110 (deaths) medians, with intentionally broad 90% intervals; the slightly
larger death tail reflects the national non-trauma death swabbing/reporting
programme recorded in the NPI summary, not a shared case/death delay.

## Chosen delay PMF and mapping

All entries are fractions of the true 26 July–1 August cohort.  “On time” is
the complement of the headline missing fraction; “residual” is the +4
still-unreported value.

| Country / metric | On time | +1 | +2 | +3 | +4 | Residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.560 | 0.210 | 0.110 | 0.070 | 0.030 | 0.020 |
| DRC deaths | 0.480 | 0.210 | 0.150 | 0.080 | 0.050 | 0.030 |
| Uganda cases, conditional | 0.920 | 0.040 | 0.020 | 0.012 | 0.004 | 0.004 |
| Uganda deaths, conditional | 0.890 | 0.045 | 0.030 | 0.020 | 0.008 | 0.007 |

For example, DRC cases: `1 − 0.560 = 0.440`; after +1,
`0.440 − 0.210 = 0.230`; after +2, `0.230 − 0.110 = 0.120`; then
`0.120 − 0.070 = 0.050`, `0.050 − 0.030 = 0.020`.
The median accounting identities are:

* DRC cases: `0.440 = 0.210 + 0.110 + 0.070 + 0.030 + 0.020`.
* DRC deaths: `0.520 = 0.210 + 0.150 + 0.080 + 0.050 + 0.030`.
* Uganda cases: `0.080 = 0.040 + 0.020 + 0.012 + 0.004 + 0.004`.
* Uganda deaths: `0.110 = 0.045 + 0.030 + 0.020 + 0.008 + 0.007`.

For context only, if the 25 July–1 August report-date flows are treated as the
on-time part of this cohort, DRC implies `548/0.560 = 979` cases and
`252/0.480 = 525` deaths (rounded).  The median implied late report amounts
are then cases 206, 108, 69 and 29 over +1…+4 (20 residual) and deaths 110,
79, 42 and 26 (16 residual).  These are an illustration of the fractions,
not reallocation of report-date totals to onset week.  Uganda has no analogous
count because its observed current-week report-date flow is zero.

## Checks and uncertainty

The CSV has 36 data rows: 18 for each country.  All fractions are strictly
between 0 and 1; every interval is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`;
and median still-unreported fractions are non-increasing.  The arithmetic above
shows the required median reconciliation to three decimals.  The dominant
uncertainty is that national increments mix incident confirmations with delayed
confirmation, reclassification, and geographic harmonisation, while the
mounted data contain neither onset dates nor frozen historical revisions for a
fixed cohort.  These estimates therefore quantify recoverable reporting
delay—not permanent undercount—and the residual at +4 is deliberately retained
as the bridge to, rather than an estimate of, that separate tail.
