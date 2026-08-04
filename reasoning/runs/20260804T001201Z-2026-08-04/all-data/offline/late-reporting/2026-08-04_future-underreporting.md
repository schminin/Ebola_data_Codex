# Reporting-delay / late-report nowcast — 4 August 2026

## Scope and frame

- **Forecast date / frozen issue time:** 4 August 2026; `2026-08-04T07:57:49Z`.
- **Current reporting-week cohort:** week ending **2 August 2026** (27 July–2 August), the most recent Sunday-ended reporting week at the supplied issue time. Horizons +1 through +4 end 9, 16, 23 and 30 August.
- **Anchors:** DRC **2 August 2026**; Uganda **28 July 2026**. Thus, DRC has a complete seven-day calendar interval in the national report-date series, whereas Uganda's dashboard is missing the last five cohort days.
- **Countries:** DRC and Uganda, per the task's currently affected-country scope. The DRC national record explicitly reports 58 new confirmed cases on 2 August and ongoing transmission in five provinces (`data/spread-summaries/spread_summary.json`). Uganda's national episode was declared over on 28 July (last confirmed case 21 June), but it is retained as the specified cross-border country and its entries are conditional completeness fractions for a current-week cohort, not an assertion that it had an undisclosed case. France is excluded (one imported clinician and no secondary transmission); Germany is excluded (a DRC-infected humanitarian worker medically evacuated for treatment): neither is an in-country transmission cohort (`data/spread-summaries/spread_summary.json`).

This is a **recoverable reporting-delay/backfill nowcast**, not a four-week report-count forecast. `still_unreported_fraction` at +4 is the portion of this occurrence-week cohort still absent after four weeks; it is a bridge to, but is not itself an estimate of, permanent undercount.

## Evidence read and its use

1. **Numerical series / authoritative anchor.** `data/processed/DRC_numerical_data_daily.csv` reaches 2 August at 3,802 confirmed cases and 1,707 confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the 2 August values as an INSP fallback (report no. 80) and records the national daily-series provenance. The DRC values are national cumulative **report-date totals**, not onset-date cohorts. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and their metadata all end 28 July; they retain 20 cases, two deaths, no current admissions and no active contacts, and every recorded daily case increment from 22 June to 28 July is zero.
2. **Right-truncation and backlog mechanisms.** `data/context-summaries/context_summary.json` says DRC data remain provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation, harmonisation and batch reporting; on 2 August INSP recorded retrospective North Kivu reclassification, inconsistent Ituri workforce totals/outcomes and stale Haut-Uélé care tables. The same file documents earlier multi-day laboratory confirmation delays and a North Kivu backlog cleared by 5 July, but current constraints: only one of 13 planned Haut-Uélé laboratories operating on 30 July, Tshopo specimen/form problems impairing timeliness, no Tshopo reporting deck and no Tshopo 1 August specimens, and no Haut-Uélé alert indicators on 2 August.
3. **Delay shape and deaths.** On 2 August, only 16/32 (50%) Ituri health zones supplied burial-pillar reports; 48% of that day's North Kivu suspected patients were community deaths, and the treatment-centre mortality was 35% (`data/context-summaries/context_summary.json`). `data/web_research/effectiveness_summary.json` additionally records the Africa CDC statement that 63% of confirmed deaths in the preceding two weeks occurred outside treatment centres. These are reasons for a slower, higher death-attribution tail, rather than evidence that deaths never enter surveillance.
4. **Offsetting speed-up.** `data/npi-summaries/npi_summary.json` says DRC diagnostic testing was decentralised through mobile/point-of-care capacity, PCR and GeneXpert and continued in all five affected provinces on 2 August. The prior North Kivu lab backlog had cleared, supporting a front-loaded +1/+2 recovery. Counterweights are incomplete contact follow-up (14,466/18,276 = 79.2% on 2 August), ongoing retrospective reviews of cases/community deaths, and continuing testing gaps. `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/acceptance_summary.json` were read: improved detection/testing can surface older cases, while response-worker disruption, low trust and unsafe-burial resistance plausibly prolong ascertainment and death attribution. They do not supply a fitted delay PMF.
5. **Uganda and mobility context.** Uganda had digital contact tracing, all contacts completing follow-up, and enhanced swabbing/reporting of non-trauma deaths (`data/npi-summaries/npi_summary.json`); this favors prompt release after a dashboard update. WHO nevertheless assessed high reintroduction risk owing to active DRC transmission and cross-border corridors (`data/context-summaries/context_summary.json`). `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` report seven Uganda-side mapped PoEs with 4,357 mean daily passengers (448 + 566 + 131 + 264 + 1,308 + 593 + 1,047). The README makes clear this is an incomplete static snapshot, not a time series or delay distribution; it supports retaining the conditional Uganda tail but is not used to calculate one.
6. **Prior calibration only.** The available `reasoning/2026-08-03_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-03.csv` were read as prior/checks, not copied. The new 2 August DRC observation changes the current cohort from a six-day partial series to a full calendar week.

## Hand arithmetic from the numerical series

### DRC: report-date batch signal and current-week truncation

| Period / endpoint | Cases | Case arithmetic | Deaths | Death arithmetic |
|---|---:|---:|---:|---:|
| 19 Jul | 2,423 | — | 967 | — |
| 26 Jul | 3,262 | 3,262 − 2,423 = **839** | 1,437 | 1,437 − 967 = **470** |
| 27 Jul | 3,360 | 98 | 1,487 | 50 |
| 30 Jul | 3,605 | 3,605 − 3,360 = **245** | 1,587 | 1,587 − 1,487 = **100** |
| 31 Jul | 3,674 | 69 | 1,621 | 34 |
| 1 Aug | 3,748 | 74 | 1,657 | 36 |
| 2 Aug | 3,802 | 54 | 1,707 | 50 |

For 27 July–2 August, the complete calendar-week report-date increment is **3,802 − 3,262 = 540 cases** and **1,707 − 1,437 = 270 deaths**. Relative to 20–26 July, these are **540/839 = 0.644** and **270/470 = 0.574**. The 30 July batch is **245/540 = 0.454** of current-week reported cases and **100/270 = 0.370** of deaths. The INSP-derived spread summary describes 58 newly confirmed cases on 2 August, while the authoritative national cumulative line rises by 54; these are reconciled by using the latter's net revision for all arithmetic, consistent with the same day's documented retrospective reclassification. These are not occurrence-week incidences—the batch may include older diagnoses, and the line includes reclassification—but they demonstrate volatile report-date filling and substantial right-truncation even after the complete calendar week is available.

Compared with the prior six-day view, 2 August adds **54 cases** and **50 deaths**. The full-week availability and prompt last-day case update lower the DRC case missing median to 0.580 (from a more incomplete six-day assessment), while the late community-death and burial evidence sustains a higher death median of 0.700 and a longer residual.

### Uganda: endpoint truncation, not incidence

The 27 July–2 August cohort has only dashboard dates 27–28 July: **2/7 = 0.286** observed calendar days, so **5/7 = 0.714** fall after its 28 July anchor. Its zero increments cannot identify an empirical occurrence-to-report distribution; the case and death estimates are conditional reporting-completeness judgements driven by this endpoint gap, tempered by completed tracing and death swabbing. They are not an inference of hidden Uganda incidence.

## Chosen median delay PMFs and mapping

All entries are fractions of the true 27 July–2 August occurrence-week cohort.

| Country | Metric | Missing at week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing at +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.580 | 0.250 | 0.150 | 0.070 | 0.040 | 0.070 |
| DRC | deaths | 0.700 | 0.210 | 0.160 | 0.110 | 0.060 | 0.160 |
| Uganda | cases | 0.700 | 0.450 | 0.130 | 0.050 | 0.020 | 0.050 |
| Uganda | deaths | 0.770 | 0.470 | 0.140 | 0.060 | 0.030 | 0.070 |

The DRC case PMF is front-loaded (+1/+2 = 0.400) because the backlog-clearing and decentralised testing evidence supports catch-up, but leaves 0.110 across +3/+4 and residual because provincial reporting, specimen and reclassification gaps persist. DRC deaths are less front-loaded (+1/+2 = 0.370) and retain 0.160 after +4 because community-death detection, safe-burial reporting and retrospective attribution take longer. Uganda is deliberately dominated by +1, the likely first dashboard release after its five-day endpoint gap; its residual is modest but the intervals are wide because no current cohort events are observed.

Median coherence arithmetic:

- DRC cases: 0.580 − 0.250 = 0.330; −0.150 = 0.180; −0.070 = 0.110; −0.040 = **0.070**. Sum: 0.250 + 0.150 + 0.070 + 0.040 + 0.070 = **0.580**.
- DRC deaths: 0.700 − 0.210 = 0.490; −0.160 = 0.330; −0.110 = 0.220; −0.060 = **0.160**. Sum = **0.700**.
- Uganda cases: 0.700 − 0.450 = 0.250; −0.130 = 0.120; −0.050 = 0.070; −0.020 = **0.050**. Sum = **0.700**.
- Uganda deaths: 0.770 − 0.470 = 0.300; −0.140 = 0.160; −0.060 = 0.100; −0.030 = **0.070**. Sum = **0.770**.

The CSV maps these PMFs as: `unreported_this_week` at horizon 0 = missing at week 0; `late_report_fraction` = each incremental PMF component; and `still_unreported_fraction` = the successively subtracted cumulative residual. The 50%/90% ranges are judgemental uncertainty ranges for an unidentifiable occurrence-to-report allocation, not fitted empirical quantiles: the repository has neither historical data vintages nor an onset-date line list.

## Implied late numbers for scale only — not a count forecast

Using the DRC report-date weekly increment only as a deliberately strong proxy for on-time reports gives illustrative cohort sizes of **540 / (1 − 0.580) = 1,286** cases and **270 / (1 − 0.700) = 900** deaths (rounded). Applying the medians would correspond to approximately case late reports +1/+2/+3/+4 of **321/193/90/51**, with **90** still absent at +4; and death late reports of **189/144/99/54**, with **144** still absent. These are not report-count forecasts: the observed numerator blends older cohorts, new confirmations and revisions. Uganda has a zero current-week reported numerator, so the analogous division is undefined and no count context is inferred.

## Validation and uncertainty

`forecasts/future_underreporting/2026-08-04.csv` contains 36 rows (18 for each country). All fractions lie in [0,1]; every interval is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; every median cumulative residual is non-increasing; and the four median identities above hold exactly to three decimals.

The key limitation is that national DRC totals are report-date cumulative totals: neither the 30 July batch nor the next dashboard update can be assigned to this particular occurrence week. The permanent-underreporting signal (including the separate WHO scale concern) is intentionally not folded into these delay fractions. The +4 `still_unreported_fraction` is only the cohort share expected still to be absent by that time, not a claim that it is never captured.
