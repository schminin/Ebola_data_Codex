# Bundibugyo virus disease forecast — 3 August 2026

## Scope and common frame

This is a reported-confirmed-case forecast, frozen at the run issue time
`2026-08-03T14:42:20Z`. No prior reasoning or prior forecast files were
present in the mounted workspace. The affected-country scope is Democratic
Republic of the Congo (DRC) and Uganda, as specified by the task. Medical
evacuations reported in France and Germany were excluded: they are not local
transmission countries and are outside the requested affected-country frame.

The common anchor is **2026-08-01**, the latest reporting-date available for
the DRC in the source material. The anchor is 3,748 confirmed cases and 1,657
confirmed deaths for DRC; Uganda is carried forward at 20 confirmed cases and
2 deaths (its last confirmed case was 21 June). Holding Uganda's known totals
at the shared anchor avoids treating a different data cut as a change in the
country's contained chain. Forecast date is 2026-08-03. Sunday is the outbreak
reporting week-end; horizons are 9, 16, 23 and 30 August (8, 15, 22 and 29
days from the shared anchor). The recent cohort used for late reporting ends
Sunday 2026-08-02.

## Evidence used

* The [ECDC update of 3 August 2026](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda)
  reports DRC's 3,748 confirmed cases and 1,657 related deaths through 1
  August, 74 new confirmed cases and 36 deaths from the preceding daily report,
  50 affected health zones in five provinces, and that its counts remain under
  continuous review and harmonisation. It also records Uganda's 20 cases/2
  deaths, no case since 21 June, and its 28 July declaration of outbreak end.
* WHO's [17 July Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)
  documents the immediately preceding acceleration: 2,124 DRC cases and 828
  deaths by 15 July, 38 active health zones, contact follow-up gaps (78.1% in
  Ituri and 50.0% in Tshopo), conflict and access constraints, and warns that
  new reports can be sample backlogs rather than new infections. It also says
  Uganda's 20 cases were 15 imports and five linked secondary/health-worker
  cases, with no community transmission.
* WHO's [3 July Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612)
  similarly attributes part of the rise to scaled surveillance/testing, gives
  83.2% and 81.0% contact follow-up in Ituri/North Kivu at that time, and
  describes displaced/mobile populations, security incidents and disrupted
  surveillance. It explicitly notes that no travel or trade restriction is
  advised. These facts support both the backfill uncertainty and the
  cross-border structural prior.
* WHO AFRO's [weekly external situation report 11](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-3)
  (data through 26 July) characterises the DRC transmission as sustained,
  intensifying and geographically expanding, with high regional-spread risk
  along national and cross-border mobility corridors. The task's stipulation
  that no BDBV vaccine/therapeutic has in-window efficacy was retained: no
  pharmaceutical decline is assumed.

## Methods and judgment

### Numbers

The DRC central path uses a modestly decelerating **reported** weekly case
path (560, 520, 490, 460), rather than extrapolating every apparent daily jump.
The recent 17-day rise from 2,124 to 3,748 and the latest 74-case daily update
show continued high transmission, while the documentary backlog warning means
the observed rate is not a pure infection-growth signal. Reported deaths are
lagged relative to cases and use a roughly 44–46% recent reported CFR
(245, 238, 224, 210 weekly deaths). Bands broaden with horizon and cumulative
bands are directly placed on the increment since anchor, so no cumulative lower
bound falls below its known anchor.

Uganda has zero median weekly reporting incidence because its chain had no
new case for over six weeks, but every near-zero forecast retains a positive
upper tail for DRC-linked re-importation. This is why its cumulative medians
remain flat while upper intervals rise.

### Turning points

Regimes are mutually exclusive endpoint classifications, not probabilities of
ever touching a temporary high/low: continued trend, net rebound, plateau, or
peak followed by sustained decline. DRC has a growing probability of a net
peak/decline over four weeks due to response scale-up, but continued growth
remains material because of expansion, conflict, and incomplete follow-up.
Uganda is principally a low-incidence/contained continuation with a rising
re-importation tail. For each country/horizon, the death `any_substantial_change`
probability is no higher than the case value.

### Spillover

The neighbour set is exactly the requested DRC+Uganda land-border Step-2 set.
South Sudan receives the largest prior because active Ituri transmission is
near its border and sources flag mobile/displaced populations and mobility
corridors. Kenya, Rwanda, Tanzania and Burundi receive intermediate corridor
weights; CAR, Republic of the Congo, Zambia and Angola have lower short-window
priors. Uganda's realized importation/secondary-transmission episode increases
the importation prior, while its containment and the substantial preparedness
response suppress local-transmission values. These are structural probability
judgments, not observed cases in those countries. `ANY_NEIGHBOUR` was computed
as `1 - product(1 - country_probability)` independently for each event and
horizon.

### Underreporting and late reporting

Permanent underreporting is deliberately separated from recoverable reporting
delay. For DRC, incomplete contact follow-up, access/security constraints,
community detection concerns and diagnostic/backlog cautions imply wide
reporting-rate distributions (case median 0.300; death median 0.400). Uganda's
contained, intensively traced imported cluster has a higher reporting-rate
distribution (case median 0.750; death median 0.800), hence lower
underreporting than DRC. In each CSV row set, underreporting complements and
factors are exact transformations of the same reporting-rate quantiles, with
order reversal correctly applied.

Recent-week late-report fractions are a recoverable component only. DRC has a
larger, slower case-delay profile (median 44.0% initially unreported, 11.0%
still unreported after four weeks) than its death profile, consistent with
testing backlog and classification delay. Uganda's short, contained reporting
stream has lower delay but retains a non-zero uncertainty tail. Each quantile
column satisfies `unreported_this_week = sum(late_report_fraction +1..+4) +
still_unreported_fraction +4` exactly (up to displayed 0.001 rounding), and
residuals decline by horizon.

## Output checks

The generation check verified:

* Exact data-row counts: numbers 32, turning points 80, spread 80,
  underreporting 12, late reporting 36.
* Ordered 50%/90% intervals, non-negative integer number forecasts, and all
  DRC cumulative lower bounds at or above their anchor.
* Turning-point addition identities and death-change probability no greater
  than cases at the same horizon.
* Cumulative spillover monotonicity by construction, local transmission no
  greater than importation, and `max(country) <= ANY_NEIGHBOUR <= sum(country)`.
* Late-reporting fraction bounds, declining residuals, and the displayed
  backfill identity for every country/metric/quantile.
