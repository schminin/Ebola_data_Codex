# Four-week reported-number forecast — 28 July 2026

## Scope and calendar

This is a forecast of **reported laboratory-confirmed counts**: weekly new
reports and cumulative reports.  It does not forecast infections or onset
dates, reporting completeness, curve-shape changes, or spillover to a new
country.  The run issue date is 2026-07-28 (frozen source issue time
2026-07-28T00:25:52Z).  The affected countries retained are DRC and Uganda:
Uganda has a contained but not formally closed cross-border chain; recovered
medevac-only cases were not used as a country-inclusion basis.

The reporting week-end is Sunday, verified from the established weekly
forecast convention and the dated daily series.  The four Sundays on or after
the issue date are 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23.  `+0`
is each country's latest reliable source date, so its four `days_from_anchor`
values are 8, 15, 22, and 29 for DRC and 12, 19, 26, and 33 for Uganda.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Frozen numerical evidence and provenance |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | Last row of `data/processed/DRC_numerical_data_daily.csv`. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the upstream INRB processed [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each latest 25 July; its authoritative INSP fallback is [SitRep 72](https://insp.cd/sitrep-n072-mvb_25-07-2026/), dated 25 July 2026. |
| Uganda | 2026-07-21 | 20 | 2 | Last row of `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; daily confirmed cases in `data/processed/uganda/numerical_data_uganda_cases.csv`. `data/processed/uganda/numerical_data_uganda_metadata.json` records a Ministry dashboard snapshot as of Tuesday 21 July 2026. The frozen metadata contains no public dashboard URL, so no non-repository count was substituted. |

The prior file `reasoning/2026-07-27_numbers-forecast-full.md` was read as a
prior only; this run rebuilds the anchors and intervals from the frozen series
and current run date.  `data/context-summaries/`, `data/spread-summaries/`,
and `data/web_research/` are absent and were treated as unavailable, not
reconstructed online.  The available qualitative inputs were
`data/npi-summaries/npi_summary.json` and
`data/pharma-summaries/pharma_summary.json`.

### Recent-count read

* DRC increased from 2,267 cases / 893 deaths on 17 July to 3,200 / 1,405 on
  25 July: **+933 cases and +512 deaths in eight calendar days**.  Its case
  increments were +77, +79, +50, +63, **+369**, +68, +102, and +125; deaths
  were +37, +37, +32, +34, **+236**, +40, +45, and +51.  The 22 July jump is
  treated as a mixture of transmission and delayed confirmation/death
  reporting.  Removing that single report leaves +564 cases and +276 deaths,
  while the other reports remain high.  Therefore the data do not support a
  near-term falling-turning-point assumption.
* DRC's anchor reported-count CFR is `1,405 / 3,200 = 43.9%`.  The central
  four-week increments are 3,120 cases and 1,335 deaths (`42.8%`); this small
  reduction is a reporting-lag adjustment, not a claim of a clinical CFR
  decline.  At the outer quantiles, four-week incremental CFRs are 42.9%
  (`606 / 1,489`) and 44.6% (`2,941 / 6,540`), retaining a data-supported
  relationship.
* Uganda had no confirmed case added after 21 June in its daily series.  On the
  21 July snapshot, its 20 confirmed cases comprised 15 imported and 5 local,
  with 2 deaths, 18 recoveries, zero admissions and zero active contacts; 831
  contacts had completed follow-up.  This supports a zero central weekly-new
  path, but not a zero upper bound while the chain is not closed.

The qualitative records temper, but do not reverse, DRC's positive central
trend: they record expanded active finding, contact follow-up, isolation,
cross-border surveillance, diagnostic capacity (16 labs/testing units by 19
July), and 22 treatment/care facilities with about 841 beds.  They also record
essential-medicine shortages in affected DRC facilities, which argues against
narrower mortality uncertainty.  For Uganda, they record completed follow-up,
quarantine/isolation, enhanced death surveillance, border screening and
temporary movement restrictions; these make a large resurgence less central
but do not justify ruling it out.

## Model and externally sourced biological frame

No online source supplied an outbreak count.  Web research was used only for
the following biological/calibration context (accessed 28 July 2026):

* WHO, [Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease), 24 April 2025: BDBV is one of the viruses causing large
  Ebola outbreaks; incubation is 2--21 days; historic Ebola CFRs vary 25--90%;
  and control depends on surveillance, contacts, laboratory services, IPC and
  safe burials.  This supports weekly aggregation, reporting-delay uncertainty
  and avoiding an unbounded deterministic extrapolation.
* MacNeil et al., CDC *Emerging Infectious Diseases*, ["Proportion of Deaths
  and Clinical Features in Bundibugyo Ebola Virus Infection, Uganda"](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article), December 2010: the 2007
  BDBV investigation had 56 laboratory-confirmed cases and approximately 40%
  mortality.  It is a plausibility check only; DRC's own 43.9% reported CFR is
  the forecast's primary death calibration.

The reproducible calculation is `tmp/build_numbers_forecast.py`.  It first
asserts the four source anchor values, then uses five ordered common scenarios
(5th, 25th, 50th, 75th, 95th percentiles).  For DRC, the central weekly cases
are `[720, 760, 800, 840]`; the first covers eight days and the rest seven.
Each is multiplied by `exp(0.45*z)`, where `z` is the corresponding standard
normal quantile, then rounded to a non-negative integer.  The 0.45 log-scale
spread is a deliberately conservative reporting/incidence multiplier given the
high late reports and the 22 July artifact; it makes the DRC 90% new-case
bands `[343, 1,509]`, `[363, 1,593]`, `[382, 1,677]`, and `[401, 1,761]`.

DRC central reported deaths are `[300, 320, 345, 370]`, placed in reporting
weeks after the associated case burden (a one-week lag convention) and scaled
by `exp(0.48*z)`.  This slightly wider spread reflects death-reporting delays
and facility/medicine uncertainty.  The shared within-metric scenario
multiplier is intentional: at every percentile, **cumulative = anchor + the
running sum of new**, rather than treating separate weekly interval endpoints
as independent samples.

Uganda uses an explicit sparse cross-border-chain scenario distribution,
rather than fitting a growth rate to zeros.  Its weekly new-case
`(5th,25th,50th,75th,95th)` scenarios are `(0,0,0,1,3)`, `(0,0,0,1,5)`,
`(0,0,0,1,8)`, `(0,0,0,1,12)`; reported-death scenarios are
`(0,0,0,0,1)`, `(0,0,0,0,1)`, `(0,0,0,0,1)`, `(0,0,0,1,2)`.  Thus the median
does not falsely generate a cluster, while the non-zero upper tail accounts
for an undetected/late-reported cross-border chain.  At the outer four-week
upper scenario it yields 5 deaths in 28 added cases (17.9%), between Uganda's
very sparse observed 10% (`2/20`) and the historical BDBV check, and the
lagged first-week death allowance is conservatively compatible with deaths
from previously confirmed cases.

## Output and self-check

Output: `forecasts/numbers/2026-07-28_full.csv`.

The script validates 32 rows (16 per country), the exact requested header,
integer non-negative values, `lo90 <= lo50 <= median <= hi50 <= hi90`,
non-decreasing cumulative paths and 90% widths, cumulative values no lower
than the country/metric anchors, and exact same-quantile cumulative arithmetic.
DRC's four-week central endpoint is 6,320 cases (90% 4,689--9,740) and 2,740
deaths (2,011--4,346); Uganda's is 20 cases (20--48) and 2 deaths (2--7).
These are forecasts of reported counts only, not curve-shape change, spillover,
or under-ascertainment.
