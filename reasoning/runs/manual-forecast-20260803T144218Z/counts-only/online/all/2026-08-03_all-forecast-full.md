# Integrated Bundibugyo forecast — 2026-08-03

## Scope, sources, and method

This is the `all` Full forecast issued at `2026-08-03T14:42:20Z`, using frozen
commit `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`. Every forecast in the numbers
file is for **reported confirmed** cases or deaths, not suspected/probable cases
or estimated infections. I read the prior
[`2026-07-28_all-forecast-full.md`](2026-07-28_all-forecast-full.md) and the
matching `prior_forecasts/all/` outputs as calibration references, but did not
copy them. The reproducible emitter and validation assertions are in
[`tmp/build_all_forecast.py`](../tmp/build_all_forecast.py).

The only outbreak-count sources are the frozen repository files:

- [`DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv)
  and [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).
  The metadata records INSP SitRep 79, dated 1 August 2026, including its
  authoritative INSP PDF/post URLs.
- Uganda's [`numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv),
  [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv),
  and [`numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json),
  which identifies the dashboard snapshot as 28 July 2026.

No online outbreak figure was used. External material was consulted only for
methods/constraints, on 3 August 2026. WHO's [Bundibugyo outbreak notice](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)
(16 May 2026) reports historical BVD CFRs around 30–50%, a 2–21 day incubation,
no licensed BDBV vaccine or specific therapy, the realised DRC-to-Uganda import,
and the cross-border/movement risk from Ituri. It describes surveillance,
isolation, contact tracing, laboratory confirmation and points-of-entry screening
as control mechanisms. Therefore this forecast has no pharmaceutical-driven
decline. The delay treatment follows [Abbott et al., “Assessing reporting delays
and the effective reproduction number”](https://doi.org/10.1016/j.epidem.2018.10.007)
(2019): very recent reported incidence is right-truncated, so I use explicit
delay scenarios and do not fit a literal last-day Rt.

## Shared frame and data read

Affected countries are **DRC** and **Uganda**. Uganda is retained because the
frozen snapshot records five local cases; zero current contacts/admissions is
strong containment evidence but not closure. Anchors are **DRC: 3,748 confirmed
cases and 1,657 confirmed deaths on 2026-08-01** and **Uganda: 20 cases and 2
deaths on 2026-07-28**. The next four Sunday reporting week-endings are 9, 16,
23 and 30 August 2026. Thus DRC `days_from_anchor` is 8/15/22/29, and Uganda's
is 12/19/26/33; these country/horizon frame values are identical in every table
that carries them. The spread table uses the newest source-side DRC frame.
`current_week_ending` for the late-reporting cohort is 2026-08-02.

The neighbours are **Republic of the Congo, Central African Republic, South
Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. In DRC, reported
cases/deaths rose 777/438 from 19 to 25 July and then 548/252 from 25 July to 1
August: slower, but still a high reported level. The reported anchor CFR is
`1657 / 3748 = 44.2%`. Uganda reported no new case from 9–28 July; the 28 July
snapshot gives 15 imported and 5 local cases, zero active contacts/current
admissions, 821 completed 21-day follow-ups and 2,482 people tested.

## Numbers and turning points

[`numbers/2026-08-03_full.csv`](../forecasts/all/numbers/2026-08-03_full.csv)
contains 16 rows per country. DRC median weekly new reported cases are
600/600/650/700, so median cumulative cases are 4,348/4,948/5,598/6,298. Median
weekly deaths are 270/280/285/300, producing 1,927/2,207/2,492/2,792 cumulative
deaths. New-death/new-case medians are 45.0%, 46.7%, 43.8%, and 42.9%, close to
the observed 44.2% CFR and inside the WHO historical BVD context; deaths are
lagged/smoothed and their 90% bands remain broad. Cumulative intervals are the
anchor plus the running like-quantile new-count increments, so no cumulative
quantile is below its anchor.

Uganda has zero median weekly new cases/deaths through +4, but its 90% case
tails are 3/4/5/7 per week and its +4 cumulative 90% tail is 39 cases; the +4
death tail is six cumulative deaths. This preserves a contained-but-not-closed
alternative rather than assigning zero probability to resumed reporting.

[`turning_points/2026-08-03_full.csv`](../forecasts/all/turning_points/2026-08-03_full.csv)
uses endpoint regimes, so a temporary rise ending flat is `plateau`. DRC case
continued-trend probabilities are .51/.48/.45/.42 and reacceleration
.16/.19/.20/.22; peak-decline is only .15/.13/.14/.15. These probabilities
reconcile with the positive numerical central path while reserving meaningful
plateau mass because the last weekly increment decelerated. At every country and
horizon the death `any_substantial_change` probability is no higher than that
for cases, reflecting the lagged mortality path. Uganda's continued current
plateau is .66 down to .55 and reacceleration .18 up to .23, agreeing with a
zero central path but retaining a local-chain tail. The four exclusive regimes
sum to one and `any_substantial_change` is their non-continuation sum.

## Spillover

[`spread/2026-08-03_full.csv`](../forecasts/all/spread/2026-08-03_full.csv)
contains 8 rows per neighbour and 8 for `ANY_NEIGHBOUR`. The country-specific
values are explicitly structural priors: this frozen workspace has no current
subnational line list or mobility corridor data. They use the realised export to
Uganda, DRC's still-high reported burden, WHO's evidence that Ituri's commercial
and migratory activity raises export risk (especially toward South Sudan), and
the mitigation supplied by surveillance/points-of-entry readiness. At +4, import
probabilities are highest for Rwanda (.160) and South Sudan (.155), and local
transmission is lower in every matching cell (.053 and .052).

`ANY_NEIGHBOUR` is calculated independently at each horizon as
`1 − product(1 − p_i)`, for each event type, and not by addition. All individual
and aggregate risks are strictly interior, non-decreasing across the cumulative
horizons, and the aggregate lies between the maximum individual probability and
the sum of individual probabilities. The moderate growing DRC median and its
reacceleration mass are the same interpretation that keeps these import priors
above a contained-outbreak baseline.

## Present ascertainment and recoverable delay

[`underreporting/2026-08-03_full.csv`](../forecasts/all/underreporting/2026-08-03_full.csv)
is a present-state estimate, not an adjustment added to the reported-count
forecast. DRC case/death median reporting rates are .620/.720, giving permanent
underreporting .380/.280 and factors 1.61/1.39; DRC case reporting's 90% interval
is .300–.880. The high observed CFR, 690 persons in isolation, and abrupt count
changes support that broad DRC case uncertainty. Uganda is better ascertained at
every stored quantile: median reporting .820/.870 and underreporting .180/.130,
consistent with its zero-contact, completed-follow-up and testing snapshot.
Each complement and inverse is calculated from the exact same five reporting-rate
scenarios, rather than elicited separately.

[`future_underreporting/2026-08-03_full.csv`](../forecasts/all/future_underreporting/2026-08-03_full.csv)
separates recoverable reporting delay from permanent undercount. The 2 August
cohort is exceptionally fresh (only one DRC data day lies before it), so DRC's
median currently-unreported case/death fractions are .780/.740. Median weekly
backfill increments leave .450/.320 residual at +4; Uganda starts at .550/.460
and leaves .245/.225. At every stored scenario quantile, exactly
`unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_fraction +4`,
and residuals decline by horizon. The +4 residuals are the same order as—and at
the median at least as large as—the permanent underreporting rates; they widen
near-term reported-count uncertainty rather than being double counted as true
burden.

## Cross-deliverable reconciliation and validation

DRC's slower-but-positive new-count central path, its continued/reacceleration
regime mass, and the elevated South Sudan/Rwanda import priors all use one
active-but-decelerating interpretation. Wide early number intervals follow the
same DRC delay and ascertainment uncertainty, while death paths preserve the
observed CFR and are more inert than cases. Uganda's flat central path, stronger
ascertainment, smaller delay tail and non-zero rebound/spillover implications
are one contained-but-not-closed interpretation. No vaccine or therapeutic
effect was used to force a decline.

The emitter asserted exact rows (32 numbers, 80 turning-point, 80 spread, 12
underreporting, 36 late-reporting); headers; every interval ordering; cumulative
scenario arithmetic; turning-point identities and death ≤ case changes; local ≤
import and aggregate spillover bounds; transform coherence; and late-reporting
identities/non-increasing residuals. The five CSVs are mutually coherent under
the shared frame.
