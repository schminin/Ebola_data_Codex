# 2026-09-01 underreporting nowcast — Full / online / all-data (v2)

## Scope, frozen issue time, and anchors

This is a **present-state nowcast of permanent under-ascertainment** at the
latest reliable national count in each included country. It is not a forecast of
future transmission, reported counts, a regime, or spillover, and it does not
mechanically add late-reported events. `reporting_rate` means reported confirmed
total divided by the eventual true total associated with the anchor; known
reconciliation and reporting lag are uncertainty, not an extra future count.

The required forecast date is 2026-09-01; frozen issue time is
2026-09-01T16:01:42Z and source commit is
`db1d6c81512cfb49f3f95bc5558c64430c33bd41`. This v2 file is used because the
same-date v1 reasoning file is a read-only mounted prior. I read that prior for
calibration only; I did not copy its estimates.

Included countries are **DRC** and **Uganda**, as specified in the task's
currently affected-country set. DRC has continuing reported transmission.
Uganda's recognised chain is retained as the cross-border affected country even
though the WHO committee records no new Ugandan cases since 16 July and control
of its transmission; its result is permanent capture of that recognised event,
not evidence of an ongoing Ugandan chain. France's single imported/recovered
responder case and Germany's medical-evacuation-only case are excluded: neither
has local transmission.

| country | anchor date | reported confirmed cases | reported confirmed deaths | source |
|---|---:|---:|---:|---|
| DRC | 2026-08-30 | 6,100 | 2,950 | `data/processed/DRC_numerical_data_daily.csv`, whose metadata identifies matching official INSP daily fields and values in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` |

The DRC anchor is the newest paired national observation and is internally
monotone in the processed daily series. Its descriptive confirmed-case CFR is
`2,950 / 6,100 = 0.4836` (48.4%). Uganda's descriptive confirmed-case CFR is
`2 / 20 = 0.100` (10.0%). Neither crude ratio is itself an ascertainment rate;
the first is also affected by outcome timing and differential confirmation.

## Evidence and applied benchmarks

I used the newest numerical series, every qualitative summary collection
(`data/{context,spread,npi,pharma}-summaries/`), the acceptance, effectiveness,
other-findings and flexible summaries under `data/web_research`, the mobility
description (`data/processed/README_bdbv2026_mobility_data.md`) and its
cross-border source. Mobility is an exposure/access covariate only: the seven
mapped Uganda-bound points of entry total 4,357 mean daily passengers, but the
README says they are static, non-exhaustive and not a surveillance denominator.

Two external high-level population-health benchmarks calibrate, but do not
replace, the repository evidence:

* The WHO [16 May Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)
  puts recognised BDBV-outbreak CFRs at approximately 30–50%. This is a broad
  plausibility benchmark, not an assumed true CFR.
* The WHO [28 August IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report)
  says its 12 August triangulation put the DRC's true epidemic size at three to
  four times surveillance, with low ascertainment causing case-based growth to
  understate transmission. This is the central external case-size benchmark,
  not an anchor count and not applied to deaths.

Earlier, wider model ranges are treated as tail context rather than copied:
`data/web_research/flexible_summary.json` records ECDC's 17 June appraisal of
early estimates, including 3.0–10.2 times reported infections, and explicitly
records its caution about aggregate data and later revisions. The current WHO
3–4-fold assessment receives more weight because it is later and triangulated.

## Signal synthesis and arithmetic

The four vectors below are elicited *marginal reporting-rate distributions* in
the order `(p05, p25, p50, p75, p95)`. Signals are correlated manifestations of
the same surveillance/access system, so I did **not** multiply them as
independent probabilities. I set the central level against the current WHO
benchmark and the observed CFR, then broadened both tails for the documented
coverage, community-death, access, and count-quality gaps. This is transparent
structured judgement, rather than a falsely precise fitted model.

| country / metric | signal values and direction | combined reporting-rate quantiles |
|---|---|---:|
| DRC cases | **CFR / current size:** observed `2,950/6,100 = 48.4%`, at the upper end of WHO's 30–50% historical benchmark, restraining the central capture rate from becoming extremely low. The current WHO 3–4-fold true-size statement corresponds to a central case capture around `1/3.5 = 0.286`; I use 0.290. **Contacts:** Africa CDC's 10-August assessment (context entry 181) says 82.7% follow-up refers only to listed contacts; about 8 listed per case vs 40–60 expected implies just 12–18% actual tracing coverage. At the new anchor, national listed-contact follow-up is `86.3%`, but Haut-Uele `68.5%`, Bas-Uele `63.3%`, and North Kivu `84.8%`; 29 August was only `82.4%` nationally. WHO's IHR report likewise gives ~13 contacts per case, ~20% cases found through contact follow-up, and ~40% eventually linked. **Case finding / access:** 60–70% of new cases were outside monitored contacts (effectiveness entry 30); delays of more than four days and hundreds of pending samples are documented (entry 1); conflict, mining mobility, inaccessible routes and incomplete point-of-control reporting (45% then 55% in Bas-Uele) further reduce permanent capture. These push downward and widen the lower tail. | **0.160, 0.230, 0.290, 0.360, 0.480** |
| DRC deaths | Deaths are more visible than non-fatal infections, so capture exceeds that for cases. But `63%` of confirmed deaths in the two weeks to 30 July, `67%` in the subsequent week, and `35/47 = 74.5%` in one Ituri 24-hour snapshot occurred outside treatment centres (effectiveness entry 12). Burial-team shortages (entry 2), recurrent community resistance, and the 29-August Mambasa attack that interrupted a funeral response (entries 39 and acceptance 41) lower capture of fatal events. The 25–26 August unreached/untested intercepted bodies and the security-disabled Avakubi point of control (context entries 200, 203 and 207) add a missed-death tail, but do not justify treating every community death as an Ebola death. | **0.250, 0.360, 0.470, 0.590, 0.710** |
| Uganda cases | The last dashboard reports `821/831 = 98.8%` completed contact follow-ups, zero active contacts, 15 imported and five local cases, and 18 recoveries. The WHO committee confirms no new cases since 16 July and control of Ugandan transmission. These support high capture of the recognised chain. The modest lower tail represents the 20-case denominator, unofficial cross-border movement, and the possibility of a fully unrecognised importation/short chain; it is not evidence of one. The repository's border-mobility description supports exposure uncertainty but says its 4,357 daily-passenger figure cannot be a completeness denominator. | **0.700, 0.830, 0.920, 0.965, 0.990** |
| Uganda deaths | Mortality surveillance and the documented linked chain support capture higher than for cases. The two-death numerator means one missed death or unrecognised small chain would materially change the ratio, retaining a lower tail. The permanent death-capture median remains high because the recognised chain had completed contact follow-up and no active contacts at the dashboard anchor. | **0.800, 0.900, 0.960, 0.985, 0.995** |

Cross-metric calibration is only a plausibility check: at the DRC medians, the
reporting-adjusted CFR is `0.4836 × 0.290 / 0.470 = 0.298` (29.8%), essentially
the lower edge of WHO's approximate historical 30–50% range. It is not used as
a direct estimator; outcome delay, care differences and death ascertainment
remain material. Uganda's two death events are too few for the same check.

For every reporting quantile `r`, the exported values are transformed before
rounding:

`underreporting_rate = 1 - r`

`underreporting_factor = 1 / r`

Both transforms reverse the reporting-rate quantiles. For example, for DRC
cases, factor p05 is `1/0.480 = 2.0833`, median is
`1/0.290 = 3.4483`, and factor p95 is `1/0.160 = 6.25`.

Implied corrected totals are contextual only: DRC medians are
`6,100/0.290 = 21,034` cases and `2,950/0.470 = 6,277` deaths; Uganda medians
are `20/0.920 = 21.7` cases and `2/0.960 = 2.08` deaths. They are not exported
as forecasts of future counts.

## Main uncertainty and self-check

The main DRC uncertainty is separation of events permanently missed in
insecure, mobile, unevenly reachable communities from events later reconciled
into official series. It is heightened by incomplete contact-list denominators,
laboratory/reporting backlog, and differences between provincial and national
coverage indicators. Uganda's uncertainty is mainly the tiny denominator and
an entirely unrecognised cross-border event, not continuing reported domestic
transmission.

`forecasts/underreporting/2026-09-01_full_v2.csv` has the exact required
ten-column header, no horizon columns, and 12 data rows (six per country). All
reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; and all
factors are at least one. Each row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤
hi90`. For every country/metric, rates and factors are the reversed-quantile
transforms of reporting rates before display rounding; the two identities hold
within the requested three-decimal rate and two-decimal factor rounding. The
case/death difference is justified by distinct documented case-finding versus
community-death/burial mechanisms.
