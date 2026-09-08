# 2026-09-08 underreporting nowcast — Full / online / all-data

## Scope and anchor

This is a **present-state nowcast of permanent under-ascertainment** at each
country's latest reliable reported national count. It estimates the fraction of
the cumulative events associated with that anchor that will never be captured
as confirmed counts. It is neither a forecast of future transmission nor a
mechanical allowance for late reporting/backfill.

`forecast_date` is 2026-09-08. The frozen issue time is
2026-09-08T00:39:10Z and the frozen source commit is
`79d81d2ebb870673624d6aebb4733bad9988cfda`.

Included countries are **DRC** and **Uganda**, the task-specified affected
countries. DRC has ongoing reported transmission. Uganda is retained as the
cross-border affected-country event despite its recognised chain being
controlled; this is an estimate of permanent capture of that finite event, not
evidence of continuing Ugandan transmission. France's recovered imported
responder and Germany's medical-evacuation-only case are excluded because they
are not local transmission.

| Country | Anchor date | Reported confirmed cases | Reported confirmed deaths | In-repository count source |
|---|---:|---:|---:|---|
| DRC | 2026-09-05 | 6,604 | 3,175 | `data/processed/DRC_numerical_data_daily.csv` (official INSP field provenance and matching latest values in `data/processed/DRC_numerical_data_daily_metadata.json`) |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; dashboard provenance and final dashboard date in `data/processed/uganda/numerical_data_uganda_metadata.json` |

The DRC series has a newest paired observation on 5 September; its observed
confirmed-case CFR is `3,175 / 6,604 = 0.4808` (48.1%). Uganda's dashboard
has no later count: it reports 20 cases, two deaths, 18 recoveries, zero active
contacts, 821 contacts completing follow-up out of 831 ever listed, and five
local cases. Thus 28 July is the appropriate country-specific anchor rather
than inventing a more recent count.

## Evidence read and benchmarks

I read the newest numerical series and metadata; all four qualitative summary
collections in `data/{context,spread,npi,pharma}-summaries/`; the acceptance,
effectiveness, other-findings and flexible summaries in `data/web_research/`;
the cross-border-mobility description
`data/processed/README_bdbv2026_mobility_data.md`; and the previous full,
online, all-data reasoning file as a calibration prior only. The NPI and
pharmaceutical summaries did not supply a separate numerical ascertainment
multiplier; their capacity/access findings are already reflected in the broader
surveillance and care-access evidence below.

Two external high-level population-health benchmarks calibrate the judgement;
neither supplies a current outbreak count:

* WHO's [28 August IHR Emergency Committee report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report)
  says its multi-source triangulation placed the DRC true epidemic size at
  three to four times the size visible in surveillance. This is the principal
  DRC **case**-capture benchmark, corresponding to reporting rates about
  `1/4 = 0.250` to `1/3 = 0.333` at its assessment date; it is not applied
  mechanically to deaths.
* WHO's [16 May Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)
  gives 30–50% CFRs for the two previous BDBV outbreaks. This is a broad
  plausibility benchmark only, not an assumed true CFR. The repository's
  `data/web_research/flexible_summary.json` independently records a 25–51%
  historical review range and cautions about missing outcome data.

Relevant repository signals were: a six-week early detection delay and 45
previously unnotified community deaths in a retrospective early Mongbwalu
review (`context_summary.json`, entries 0 and 13); provisional/harmonised
counts and late confirmation of deaths (entry 17); early and persistent
transport/reporting delays for laboratory results (entry 29); and weak,
denominator-sensitive contact coverage. In particular, the 5 September
national follow-up rate of 85.7% applies to listed contacts, while the
repository's Africa CDC synthesis estimates only 12–18% real tracing coverage
because roughly eight contacts per case were listed against 40–60 expected
(`context_summary.json`, entry 181). Bas-Uele, Haut-Uele and Tshopo were
still at 70.4%, 70.1% and 69.6%, respectively, and Bas-Uele point-of-control
reports were missing on 4–5 September (entries 206 and 214).

For fatal-event capture, `effectiveness_summary.json` entry 12 reports 63% of
confirmed deaths outside treatment centres over the two weeks to 30 July, 67%
in the following week, and a 35/47 (74.5%) Ituri 24-hour community-death
snapshot. These are not treated as the fraction of deaths missed: some
community deaths are found and confirmed. They instead justify a substantially
lower death-capture tail. Later source summaries record blocked burial
operations, resistance/removal of bodies, and security-prevented testing of
intercepted bodies (`context_summary.json`, entries 186, 194, 200 and 203).
Care avoidance, late presentation, patient abscondment and refusal of
referral remain documented in `acceptance_summary.json` entries 1 and 3.

Mobility informs uncertainty, not a denominator: its static seven mapped
Uganda-bound points of entry total 4,357 mean daily passengers, but the
README says the mapping is non-exhaustive, Uganda-side, and not a time series.
For Uganda, the high completed-follow-up proportion and zero active contacts
support high capture of the recognised chain. WHO's IHR report records no new
Ugandan cases since 16 July and rapid control of transmission. The residual
tail represents the small denominator and a completely unrecognised
cross-border event/short chain; it is not evidence that one occurred.

## Synthesis and arithmetic

I elicited one marginal reporting-rate distribution per country and metric.
The signals are correlated expressions of the same access, trust, security and
surveillance system, so they were not multiplied as independent probabilities.
For DRC cases, I centered on the WHO 3–4-fold benchmark and widened downward
for incomplete contact listing, access gaps, continued delayed results and
count harmonisation; the 48.1% observed CFR, at the high end of the historical
benchmark, constrains the upper amount of missed non-fatal infection. For DRC
deaths, higher visibility than non-fatal infection raises central capture, but
the community-death/burial and access evidence produces a broad lower tail.

| Country / metric | Main direction and arithmetic | Reporting-rate quantiles `(p05, p25, p50, p75, p95)` |
|---|---|---:|
| DRC cases | WHO's 3–4× central benchmark implies `0.250–0.333`; the retained median `0.285` is factor `1/0.285 = 3.51`. Incomplete contact listing, uneven provincial follow-up, insecure/non-functional controls and delayed/harmonised reporting push the lower tail to 0.150. The high observed CFR and real surveillance effort prevent a still lower central estimate. | **0.150, 0.220, 0.285, 0.355, 0.470** |
| DRC deaths | Deaths have stronger visibility than cases, so median reporting is `0.465`, but the outside-facility death share, unsafe-burial/access constraints and untested bodies justify p05 `0.230`. The reported CFR then plausibly calibrates to `0.4808 × 0.285 / 0.465 = 0.2948` (29.5%), close to the lower historical benchmark; this is a check, not a direct estimator. | **0.230, 0.345, 0.465, 0.585, 0.700** |
| Uganda cases | `821/831 = 0.988` completed listed-contact follow-up, zero active contacts and control of the recognised 20-case chain support high capture. The small denominator and non-exhaustive cross-border exposure retain a p05 of 0.700 rather than assuming perfect capture. | **0.700, 0.830, 0.920, 0.965, 0.990** |
| Uganda deaths | Linked-chain mortality surveillance supports capture above case capture. With only two reported deaths, one unrecognised death would be influential, hence p05 0.800; no evidence supports a perfect reporting rate. | **0.800, 0.900, 0.960, 0.985, 0.995** |

For each reporting quantile `r`, I transformed values before rounding:

`underreporting_rate = 1 - r`

`underreporting_factor = 1 / r`

Because both transformations reverse the reporting quantiles, exported
`lo50`/`hi50` and `lo90`/`hi90` are the respective reversed transforms. For
example, DRC case factors are p05 `1/0.470 = 2.13`, median
`1/0.285 = 3.51`, and p95 `1/0.150 = 6.67` after display rounding.

Implied corrected totals are context only, not forecast outputs: DRC medians
are `6,604 / 0.285 = 23,172` cases and `3,175 / 0.465 = 6,828` deaths;
Uganda medians are `20 / 0.920 = 21.7` cases and `2 / 0.960 = 2.08` deaths.

## Uncertainty and self-check

The dominant DRC uncertainty is the distinction between events permanently
missed in insecure/mobile communities and those still awaiting reconciliation.
The WHO benchmark predates the 5 September anchor, contact metrics have
incompatible denominators, and community-death proportions do not equal
unreported-death proportions. Uganda's uncertainty is dominated by its tiny
denominator and potential unrecognised importation, not reported ongoing
transmission.

`forecasts/underreporting/2026-09-08_full.csv` has the required exact
ten-column header and 12 rows, six per country, with no horizon columns.
Every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and
every factor is at least one. Within each country/metric, rate bounds ascend;
underreporting rates and factors are reversed-quantile transforms, and both
identities (`1 - reporting_rate` and `1 / reporting_rate`) hold within the
requested 3-decimal rate and 2-decimal factor display rounding.
