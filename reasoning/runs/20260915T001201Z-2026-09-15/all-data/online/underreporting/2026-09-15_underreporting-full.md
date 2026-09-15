# 2026-09-15 underreporting nowcast — Full / online / all-data

## Scope, issue date, and anchors

This is a **present-state nowcast of permanent under-ascertainment**, not a
forecast of transmission, regime, spillover, or future reported counts.  It
estimates the share of cumulative events associated with the country-specific
anchor which will never enter the confirmed national count.  It deliberately
does not add a late-reporting/backfill allowance to events occurring after the
anchor.

`forecast_date` is **2026-09-15** (the supplied UTC run date); frozen issue
time is `2026-09-15T00:49:06Z`, frozen source commit is
`5f29e89228320ed3229b0a017fb1fe86389ee8e5`, and task identifier is
`underreporting`.

The included affected countries are **DRC** and **Uganda**, as specified for
this cross-border event. DRC has ongoing reported transmission. Uganda's
recognised chain is controlled (the repository dashboard has zero active
contacts and no count after 28 July), but is retained to estimate permanent
capture of its finite affected-country event. France's recovered imported case
and any other medical-evacuation-only case are excluded: there is no local
transmission chain to nowcast.

| Country | Anchor date | Reported confirmed cases | Reported confirmed deaths | Count source |
|---|---:|---:|---:|---|
| DRC | 2026-09-12 | 7,200 | 3,475 | `data/processed/DRC_numerical_data_daily.csv`, latest paired row; official-INSP provenance in `data/processed/DRC_numerical_data_daily_metadata.json` (SitRep 121) |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; date/provenance in `data/processed/uganda/numerical_data_uganda_metadata.json` |

The DRC observed confirmed-case CFR at its anchor is
`3,475 / 7,200 = 0.48264` (48.3%). Uganda reports 18 recoveries, zero active
contacts, 821 contacts completing follow-up out of 831 listed
(`821 / 831 = 0.988`), and five local cases; the older Ugandan date is
therefore retained rather than inventing an as-of-15-September count.

## Evidence used

I read the newest numerical series and metadata; all current qualitative
summary collections in `data/{context,spread,npi,pharma}-summaries/`; the
acceptance, effectiveness, other-findings and flexible summary files in
`data/web_research`; `data/processed/README_bdbv2026_mobility_data.md`; and
the 2026-09-08 full, online, all-data reasoning file as a calibration prior,
not as an output to copy. NPI/pharmaceutical summaries did not provide an
independent ascertainment multiplier, so they were used only as corroborating
context and not double-counted.

Two external, high-level population-health benchmarks calibrate the elicitation
and do **not** replace the repository outbreak counts:

* The WHO [IHR Emergency Committee meeting report (28 August 2026)](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report) says multi-source triangulation put true DRC epidemic size at **three to four times** that reflected by surveillance (assessment as of 12 August). This is the principal DRC case-ascertainment benchmark: reporting rate `1/4 = 0.250` to `1/3 = 0.333`. The same report identifies deaths as relatively better ascertained than cases, incomplete contact tracing, and insecurity-limited surveillance. It is not mechanically applied to death counts.
* WHO's [Disease Outbreak News (16 May 2026)](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602) gives an approximately **30–50%** CFR range in the two previous BDBV outbreaks. This is a broad plausibility check, not an assumed true CFR; the repository's `flexible_summary.json` also records a 25–51% historical review range and cautions on unresolved outcomes.

The repository-specific surveillance signals are as follows.

* **DRC case ascertainment:** `context_summary.json` entry 0 documents an
  approximately six-week early detection interval; entry 13 found 45
  previously unnotified community deaths in a retrospective Mongbwalu review.
  The continuing, population-level reach problem is reinforced by entry 150's
  intermittent Haut-Uele reports/poor follow-up and entry 17's continuing
  reconciliation of health-zone, laboratory, and case-management figures.
  The WHO benchmark's low proportion of cases detected through listed-contact
  follow-up is consistent with this direction. `flexible_summary.json` entry
  71 records early sample backlogs and delayed results, while entry 93 records
  the WHO three-to-four-fold assessment. The current high apparent CFR (48.3%)
  is at the upper edge of the historical range and supports missed non-fatal
  cases, but it does not by itself identify a multiplier.
* **DRC death ascertainment:** `effectiveness_summary.json` entry 12 reports
  that 63% of reported deaths over the two weeks to 30 July, 67% in the next
  week, and 35/47 (74.5%) in a one-day Ituri snapshot occurred in the
  community; its 12–14 September additions describe continued community deaths
  plus bodies that could not be sampled or safely secured. These shares are
  emphatically not treated as the share of deaths missed, because many
  community deaths are found and reported. They do justify a broad low-capture
  tail alongside the retrospective 45-death finding. `acceptance_summary.json`
  entries 0, 40 and 41 document continuing resistance/attacks affecting
  burial-response reach; its entry 28 documents care seeking only at an advanced stage and community
  deaths before recognition. Conversely, deaths are more visible than
  non-fatal cases and are expected to have higher reporting capture.
* **Uganda cases and deaths:** the latest repository dashboard has 20 linked
  confirmed cases, two deaths, 18 recoveries, no active contacts, and 98.8%
  completion among listed contacts. `effectiveness_summary.json` entry 9 and
  `acceptance_summary.json` entry 18 record the official end-of-outbreak
  statement: the chain was documented, confirmed cases were epidemiologically
  linked, and identified contacts were quarantined. These signals support high
  capture of the recognised chain.
  The residual lower tail permits a small, wholly unrecognised short chain or
  cross-border event; it is not evidence one occurred. The mobility README is
  used only to preserve that uncertainty: its seven mapped Uganda-bound points
  of entry total 4,357 mean daily passengers but are neither exhaustive nor a
  time series. `acceptance_summary.json` entry 31 similarly records unofficial
  crossings as a residual exposure concern, not a denominator.

## Distribution synthesis and arithmetic

I elicited one marginal distribution of **reporting rate** `r = reported / true`
for each country × metric. The listed signals are correlated manifestations of
access, security, trust, and surveillance and were therefore triangulated by
judgement rather than multiplied as independent probabilities. Quantiles below
are `(p05, p25, p50, p75, p95)`.

| Country / metric | Combination of evidence and arithmetic | Reporting-rate quantiles |
|---|---|---:|
| DRC cases | WHO's three-to-four-fold benchmark implies a central `0.250–0.333` range. I center just below its midpoint at `0.275` (factor `1/0.275 = 3.64`) because the anchor has expanded into areas with intermittent reports, continuing community reach gaps, and harmonisation. The upper tail is constrained by substantial observed surveillance and the 48.3% apparent CFR; the lower tail allows inaccessible/mobile communities beyond enumerated contacts. | **0.140, 0.205, 0.275, 0.350, 0.465** |
| DRC deaths | More visibility than non-fatal illness raises median capture to `0.450` (factor `2.22`), but retrospective unnotified deaths, persistent majority-community death shares, unsafe-burial/access barriers, and missed sampling justify `p05 = 0.210`. As a plausibility check, applying case/death capture to the observed CFR gives `0.48264 × 0.275 / 0.450 = 0.2949` (29.5%), approximately the lower edge of the historical 30–50% benchmark. This is a check, not a direct estimator. | **0.210, 0.325, 0.450, 0.565, 0.690** |
| Uganda cases | The 98.8% listed-contact follow-up, zero active contacts, resolved chain, and fully linked reported cases support `0.910` median reporting. A non-exhaustive-crossing and tiny-denominator tail yields `p05 = 0.680`, while the upper tail remains below perfect capture. | **0.680, 0.820, 0.910, 0.960, 0.985** |
| Uganda deaths | Deaths in the documented chain have relatively high visibility, so median reporting is `0.950`, higher than cases. With only two reported deaths, one missed death would materially change inference; `p05 = 0.780` retains that uncertainty while no evidence warrants perfect capture. | **0.780, 0.880, 0.950, 0.980, 0.995** |

For each unrounded reporting quantile `r`, transforms were applied before
display rounding:

`underreporting_rate = 1 - r`

`underreporting_factor = 1 / r`

Both transforms reverse the reporting quantile order. For example, the DRC
case factor interval is `1/0.465 = 2.15` at its lower 90% bound, median
`1/0.275 = 3.64`, and `1/0.140 = 7.14` at its upper 90% bound.

Implied corrected totals are context only, not forecast outputs: DRC medians
are `7,200 / 0.275 = 26,182` cases and `3,475 / 0.450 = 7,722` deaths;
Uganda medians are `20 / 0.910 = 22.0` cases and `2 / 0.950 = 2.11` deaths.

## Uncertainty and self-check

The main DRC uncertainty is separating permanent invisibility in
insecure/mobile communities from events that will still be reconciled in
official data; the latter is deliberately excluded from this undercount
nowcast. Community-death shares do not equal missed-death shares, and the WHO
case multiplier predates the 12 September anchor, so both are used as
triangulation rather than direct denominators. Uganda's uncertainty is
principally its very small denominator and the possibility of a missed short
cross-border chain, not evidence of ongoing reported transmission.

`forecasts/underreporting/2026-09-15_full.csv` has the exact required
ten-column header, no horizon fields, and 12 rows (six per country). Every
reporting rate lies in `(0,1]`, every underreporting rate in `[0,1)`, and every
factor is at least one. Within each country/metric the rate quantiles ascend;
underreporting-rate and factor bounds are reversed monotone transforms and
both identities hold within requested display rounding. Cases and deaths differ
in every country for the mechanisms set out above.
