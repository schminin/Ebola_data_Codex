# Current underreporting nowcast — 2026-08-04

## Scope and interpretation

This is a present-state nowcast of the *permanent* undercount in reported
confirmed cases and deaths, as of each country's latest reliable count.  It is
not a forecast of incident infections, cross-border spread, response regime, or
ordinary late-reporting backfill. `forecast_date` is the supplied run date,
2026-08-04; there are no forecast horizons.

The requested country scope is **DRC and Uganda**. DRC has active confirmed
transmission: the 2 August spread summary reports 58 new confirmed cases in
Ituri, North Kivu and Haut-Uele, with Lubero newly affected
(`data/spread-summaries/spread_summary.json`). Uganda's recorded episode was
declared over on 28 July, but it remains in the user-specified current
cross-border scope and its estimate refers to the permanent undercount of that
episode at its last dashboard anchor. France is excluded: its one imported
self-reporting physician had no detected secondary transmission. Germany is
excluded: its reported patient was medically evacuated from DRC; neither is a
country with an ongoing transmitting outbreak in this dataset
(`data/spread-summaries/spread_summary.json`).

## Evidence read and anchors

I read the newest numerical series, their metadata, the current qualitative
summary files in `data/{context,spread,npi,pharma}-summaries/`, and the prior
offline companion `reasoning/2026-08-03_underreporting.md`. The prior was used
only to identify what needed rechecking; the quantiles below are re-elicited
from the new anchor and current signals, not copied.

* **DRC anchor: 2026-08-02.** The newest row in
  `data/processed/DRC_numerical_data_daily.csv` is the INSP fallback for sitrep
  80, identified in `data/processed/DRC_numerical_data_daily_metadata.json`:
  3,802 cumulative confirmed cases and 1,707 cumulative confirmed deaths.
  Reported CFR = `1,707 / 3,802 = 0.4487`, or **44.9%**.
* **Uganda anchor: 2026-07-28.**
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` reports
  20 cumulative confirmed cases, 2 deaths, 831 contacts listed, 821 completing
  follow-up, 2,482 persons tested, and zero active contacts. Its metadata
  (`data/processed/uganda/numerical_data_uganda_metadata.json`) dates this
  dashboard snapshot to 28 July. Reported CFR = `2 / 20 = 0.100`, or **10.0%**.

No read repository file supplies an expected BDBV CFR band or a
capture-recapture estimate. Consequently, no external or remembered CFR
benchmark was applied. The observed CFRs are descriptive ascertainment checks
only; they cannot separately identify severity, case detection, and death
detection.

## Signal triangulation and reporting-rate distributions

I estimate `r = reported / true` directly. Quantiles are shown as
`(p05, p25, p50, p75, p95)`. They are transparent judgemental combinations of
the listed in-repository signals, not fitted probabilities. The arithmetic
under each country shows how numerical indicators informed the direction and
width; no signal is treated as a literal reporting rate.

### DRC

**Cases: `r = (0.28, 0.38, 0.48, 0.60, 0.70)`.**

* **Contact and alert gaps — downward, large.** National follow-up was
  `14,466 / 18,276 = 0.7915` (79.2%), versus the stated 95% target. It was
  74.7% in North Kivu and 66.7% in Haut-Uele; Tshopo did not report, while
  Kambala, Logo and Damas had reported infections but no listed contacts
  (`context_summary.json`; `npi_summary.json`). Only 32.4% of confirmed
  infections had been detected through contact follow-up, with WHO attributing
  the gap to insecurity, mobility, delayed detection, resistance and incomplete
  investigation (`context_summary.json`). These facts support the low median
  and the 0.28 lower tail, but neither percentage is itself assumed to be the
  case reporting rate.
* **Testing and reporting completeness — downward, moderate.** Only one of 13
  planned Haut-Uele laboratories was operational; Tshopo had specimen/form
  failures and, on 1 August, no specimens or reporting deck. Haut-Uele's alert
  indicators were also absent, so the national 92.0% timely-alert figure
  covered only three provinces (`context_summary.json`; `npi_summary.json`).
  The previously reported North Kivu backlog ended on 5 July and is therefore
  not used as a current backlog multiplier.
* **Access, care seeking, and data reconciliation — downward, moderate.**
  Mistrust and delayed care-seeking persisted; patients refused or fled
  referral/isolation, including four Bunia ambulance refusals. Armed insecurity
  impeded investigation, referrals and surveillance. INSP also reported
  reclassification and unresolved inconsistencies, widening uncertainty rather
  than constituting a count correction (`context_summary.json`).
* **Countervailing capture — upward, limiting the tail.** Active case finding,
  mortality/community surveillance, decentralized diagnostics, and 98.0%
  symptom screening at reporting points of entry/control were functioning on 2
  August (`npi_summary.json`). These support the 0.60–0.70 upper quantiles,
  rather than near-complete capture.

At the median, implied permanent total cases are `3,802 / 0.48 = 7,920.8`
(about 7,921), only a contextual implication, not an additional forecast.

**Deaths: `r = (0.40, 0.55, 0.67, 0.78, 0.88)`.**

* **Community deaths and burial gaps — downward, large.** On 2 August,
  48% of North Kivu's daily suspected patients were community deaths, and
  deaths continued predominantly before designated-centre access
  (`context_summary.json`). Ituri burial-pillar reporting was only
  `16 / 32 = 0.500`; post-mortem/safe-burial refusals persisted despite an 82%
  daily burial-alert completion figure (`context_summary.json`). These direct
  mechanisms justify reporting materially below one and the 0.40 lower tail.
* **Unsafe/refused burials and access — downward, moderate.** Funeral risks,
  opposition to swabbing, refusal of care, and insecurity disrupting burial
  teams can leave a death untested or not linked to the outbreak
  (`context_summary.json`). This is distinct from missing milder infections,
  so death reporting is assessed separately.
* **Countervailing death capture — upward.** Dedicated burial teams completed
  81 safe and dignified burials in Ituri and 40 in North Kivu on 2 August, and
  response activities include retrospective community-death review and
  mortality surveillance (`npi_summary.json`). Fatal illness also has more
  opportunity to generate an alert than mild illness. Together these support a
  higher central reporting rate for deaths (0.67) than cases (0.48), while the
  incomplete community-death system keeps uncertainty substantial.

At the median, implied permanent total deaths are `1,707 / 0.67 = 2,547.8`
(about 2,548). The two separate median distributions imply a contextual
corrected-total CFR of `(1,707 / 0.67) / (3,802 / 0.48) = 2,547.8 / 7,920.8 =
0.3216` (32.2%); this is a consequence, not a CFR target or benchmark.

### Uganda

**Cases: `r = (0.70, 0.82, 0.90, 0.95, 0.98)`.**

* **Contact tracing/testing — upward, large.** The dashboard records
  `821 / 831 = 0.9880` (98.8%) contacts completing follow-up, zero active
  contacts, and 2,482 persons tested (`uganda/numerical_data_uganda_numerical_values.csv`).
  The NPI summary independently reports digital tracing, investigation of
  cross-border clusters, and that all contacts completed 21 days
  (`npi_summary.json`). This supports the 0.90 median and high upper tail.
* **Residual exposure and small-outbreak uncertainty — downward, modest but
  tail-widening.** DRC–Uganda trucking, informal crossings after border
  closures, and the late truck-driver case leave room for unlinked mild cases
  (`context_summary.json`; `spread_summary.json`). Completion applies to
  listed contacts, not necessarily every exposure, hence no perfect
  ascertainment and a 0.70 lower tail.
* **Care/access countermeasures — upward.** Isolation/quarantine, screening at
  official and unofficial crossings, and nationwide communication are described
  in `npi_summary.json`.

The median implied permanent total is `20 / 0.90 = 22.2` cases.

**Deaths: `r = (0.68, 0.82, 0.92, 0.97, 0.99)`.**

* **Death surveillance — upward, large.** Uganda enhanced nationwide
  surveillance and swabbing/reporting of non-trauma deaths, particularly in
  high-risk border districts and Kampala (`npi_summary.json`), so the central
  death rate is modestly above the case rate.
* **Small denominator and porous exposure — downward, tail-widening.** With
  only two reported deaths, a single unrecognised community death would
  materially alter the assessment; cross-border trucking and informal routes
  mean it cannot be excluded. This supports a lower 0.68 reporting tail despite
  strong surveillance, rather than claiming full ascertainment.

The median implied permanent total is `2 / 0.92 = 2.17` deaths.

## Quantile transforms, output, and self-check

For every selected reporting quantile `r_p`, I used the monotone transforms
`underreporting_rate_p = 1 - r_(1-p)` and
`underreporting_factor_p = 1 / r_(1-p)`. For example, DRC-case p25/p50/p75
reporting values are `0.38 / 0.48 / 0.60`; the corresponding ascending
underreporting values are `0.40 / 0.52 / 0.62` and factors are
`1.67 / 2.08 / 2.63`. Rates in the CSV are rounded to three decimal places and
factors to two.

`forecasts/underreporting/2026-08-04.csv` has the exact requested header,
12 rows (six for each country), and no horizon fields. I checked that all
reporting rates are in `(0,1]`, all underreporting rates are in `[0,1)`, and
all factors are at least one. For every country/metric, the median and all
bounds obey `u = 1 - r` and `f = 1 / r` within displayed rounding, including
the reversed bound direction; all rows satisfy
`lo90 <= lo50 <= median <= hi50 <= hi90`. The documented DRC–Uganda and
case–death differences follow the distinct current surveillance, access, and
death-ascertainment mechanisms above.
