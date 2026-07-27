# Four-week reported-number forecast — 27 July 2026

## Scope and issue date

This is a forecast of **reported, laboratory-confirmed cumulative and weekly-new
counts**, not infections, onset dates, curve shape, under-ascertainment, or a
new-country/spillover probability.  The run issue date is 2026-07-27
(frozen-data issue time 2026-07-27T21:22:44Z).  Affected countries are DRC and
Uganda: Uganda is retained because its cross-border chain is contained but has
not been declared closed; recovered medevac-only cases would not by themselves
be a country inclusion criterion.

The reporting week-end is Sunday.  The next four Sundays are 2026-08-02,
2026-08-09, 2026-08-16, and 2026-08-23.  Thus the first DRC period is 8 days
from its Saturday anchor and the first Uganda period is 12 days from its
Tuesday anchor; subsequent periods are 7 days.

## Frozen outbreak evidence used

| Country | Anchor (date; confirmed reported cases, deaths) | In-repository numerical source | Read and interpretation |
|---|---:|---|---|
| DRC | 2026-07-25; 3,200, 1,405 | `data/processed/DRC_numerical_data_daily.csv`, last row; provenance in `data/processed/DRC_numerical_data_daily_metadata.json` | The metadata identifies the upstream official INSP processed series and gives the [cases raw URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [deaths raw URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest 25 July 2026. |
| Uganda | 2026-07-21; 20, 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, last row; cases series in `data/processed/uganda/numerical_data_uganda_cases.csv` | `numerical_data_uganda_metadata.json` records the source dashboard as of 21 July 2026.  The frozen processed metadata contains no public dashboard URL, so no external figure was used or substituted. |

No `data/context-summaries/`, `data/spread-summaries/`, `data/web_research/`,
or prior `reasoning/*numbers-forecast-full.md` input was present in this
workspace; they were treated as unavailable rather than reconstructed from the
internet.  The qualitative sources actually available were
`data/npi-summaries/npi_summary.json` and
`data/pharma-summaries/pharma_summary.json`, both updated 27 July 2026.

### Recent-count read

* DRC rose from 2,267 cases / 893 deaths on 17 July to 3,200 / 1,405 on 25
  July: +933 cases and +512 deaths in 8 days.  The 22 July report alone added
  +369 cases and +236 deaths, so this is treated as a mixture of genuine high
  incidence and delayed ascertainment/backlog, not a daily rate to extrapolate.
  Excluding that single report gives +564 cases and +276 deaths over the same
  eight calendar days.  Other late case reports remained high (+77, +79, +50,
  +63, +68, +102, +125 on 18--25 July, apart from the backlog), so there is no
  numerical support for imposing a near-term turning point.
* DRC's observed cumulative confirmed-count CFR is `1,405 / 3,200 = 43.9%`.
  The central new-count forecast uses `1,445 deaths / 3,220 cases = 44.9%`
  across four weeks.  It shifts death reporting roughly one week behind cases
  in the construction; it does not imply individual-level outcomes occur at
  that exact delay.
* Uganda's 20 confirmed cases comprise 15 imported and 5 local cases, with 2
  deaths, 18 recoveries, 0 current admissions, 0 active contacts, and 831
  contacts completed follow-up in the 21 July frozen snapshot.  Its cases
  series has no additional confirmed case after 21 June.  This supports a zero
  median, while DRC's continuing growth means the upper tail must not be zero.

Context used to temper, rather than reverse, DRC's upward central trend:
the NPI summary records expanded active finding, contact follow-up, isolation,
cross-border surveillance, and 16 diagnostic laboratories/testing units by 19
July; the pharma summary records 22 treatment/care facilities and about 841
beds by 19 July.  For Uganda, the NPI summary records completed contact
follow-up, quarantine, screening, border measures, and travel restrictions.
These measures widen uncertainty and make an unbounded exponential projection
inappropriate, but the observed DRC series has not yet turned down.

## Method and external parameter evidence

The sole external materials below inform biological plausibility; they do not
provide any current-outbreak counts.

* WHO's [Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease), dated 25 April 2025 and accessed 27 July 2026, gives a
  2--21 day incubation range and notes that fatality varies considerably across
  Ebola outbreaks.  This motivates weekly rather than day-to-day projection and
  conservative uncertainty.
* A CDC *Emerging Infectious Diseases* investigation of the 2007 BDBV outbreak,
  [MacNeil et al. (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article), accessed 27 July 2026, reports 40% mortality among acute-specimen
  confirmed BDBV case-patients.  The DRC forecast therefore uses its own
  observed 43.9% reported-count CFR rather than importing a lower historical
  CFR.  Uganda's observed 2/20=10% is used only as a sparse-data constraint,
  not as proof that a future cluster would have that exact CFR.

`tmp/build_numbers_forecast.py` is the reproducible calculation.  It first
asserts the four anchor values above.  For DRC it applies a shared lognormal
reported-count severity/reporting multiplier to central weekly cases
`[760, 780, 820, 860]` (first interval has 8 days) with log-scale SD 0.45, and
to lagged deaths `[335, 350, 370, 390]` with SD 0.48.  Evaluated at normal
5th/25th/50th/75th/95th percentiles, this produces the intervals in the CSV.
The shared multiplier is intentional: it preserves the valid identity that
each cumulative quantile equals its anchor plus the running sum of that same
quantile's weekly-new increments.

For Uganda the program uses an empirical, ordered cross-border severity tail:
weekly case quantiles `(5,25,50,75,95%)` are `(0,0,0,1,3)`,
`(0,0,0,1,5)`, `(0,0,0,1,8)`, and `(0,0,0,1,12)`; death tails are delayed and
bounded at `(0,0,0,0,1)`, `(0,0,0,0,1)`, `(0,0,0,0,1)`, and
`(0,0,0,1,2)`.  At the outer four-week increment this is 5 deaths in 28 cases
(17.9%), consistent with the extreme uncertainty from only 2 observed deaths
in 20 cases and below the DRC reported-count central CFR.  This is a
scenario/quantile propagation model, not an assertion that an outbreak is
likely in Uganda.

## Output and checks

Output: `forecasts/numbers/2026-07-27_full.csv`.

The calculation validates 32 rows (16 per country), the exact required header,
integer non-negative values, `lo90 <= lo50 <= median <= hi50 <= hi90`,
non-decreasing cumulative 90% interval widths, cumulative counts no lower than
the country/metric anchor, and exact quantile-wise arithmetic
`cumulative = anchor + sum(weekly new)`.  DRC's four-week central endpoint is
6,420 cases (90% interval 4,736--9,950) and 2,850 deaths (2,061--4,588);
Uganda's is 20 cases (20--48) and 2 deaths (2--7).  These are reported-count
forecasts only; they do not forecast under-ascertainment, curve-shape change,
or spillover to another country.
