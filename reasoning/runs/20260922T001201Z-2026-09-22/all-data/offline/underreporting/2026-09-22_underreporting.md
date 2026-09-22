# 2026-09-22 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope, date, and count anchors

- **Forecast date:** 2026-09-22, supplied by the run context.
- **Meaning:** a present-state nowcast of permanent non-ascertainment at each country's count anchor. It is not a forecast of future incidence, deaths, transmission, spillover, or ordinary reporting-delay backfill.
- **Included countries:** DRC and Uganda, the two countries specified in the task as currently affected in the cross-border outbreak setting. The estimates retain country-specific anchors rather than pretending that Uganda has a 19 September surveillance count.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` records France as one imported case with no secondary transmission and records Germany as a medical evacuation of an infected responder, not national onward transmission. They are therefore excluded from country underreporting output.

**DRC anchor:** the final row of `data/processed/DRC_numerical_data_daily.csv`, corroborated by `data/processed/DRC_numerical_data_daily_metadata.json`, is **2026-09-19: 7,672 confirmed cases and 3,699 confirmed deaths**. The metadata attributes both to the national INSP daily series (SitRep 128). Hand calculation of the observed confirmed-count CFR: `3,699 / 7,672 = 0.48214`, or **48.2%**.

**Uganda anchor:** `data/processed/uganda/numerical_data_uganda_metadata.json` identifies the final dashboard date as **2026-07-28**. `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives **20 confirmed cases, two deaths, 18 recoveries, 831 contacts listed, 821 completing 21-day follow-up, and zero active contacts**. Hand calculation: `2 / 20 = 0.100`, or **10.0%** observed CFR; `821 / 831 = 0.9880`, or **98.8%** completion among listed contacts. The case series in `data/processed/uganda/numerical_data_uganda_cases.csv` remains at 20 through that date.

## Evidence read and how it was used

I read the newest processed DRC and Uganda numerical series and metadata; the qualitative summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the four `data/web_research/*_summary.json` files; `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; and the Uganda–DRC cross-border README/vector. I also read `reasoning/2026-09-15_underreporting.md` and `prior_forecasts/underreporting/2026-09-15.csv` as prior estimates only. I did not copy their values.

The NPI and pharmaceutical summaries demonstrate response activity but do not provide a denominator for permanently missed cases or deaths, so their activity totals were not converted into ascertainment probabilities. The mobility README and cross-border README explicitly describe incomplete coverage; they inform uncertainty rather than a reporting multiplier. The seven observed PoEs sum to `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357` mean daily passengers in `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`; its README says these are only seven Uganda-side PoEs, not an exhaustive crossing inventory or a time series.

**Uncertain repository-cited benchmark:** `data/web_research/flexible_summary.json` records a historical BDBV CFR range of **25–51%** (including a CDC-cited 25–50% range). It is used only as a plausibility check, not as a formula for ascertainment. Its same source file also records the later, institutional WHO IHR Emergency Committee statement that triangulation put the true DRC epidemic size at **three to four times** surveillance size at the 12 August assessment. That is the strongest direct scale signal available here, but it is not a new count at the September anchor.

For each country and metric I elicited five reporting-rate quantiles in the order `[p05, p25, p50, p75, p95]`, where `r = reported / true`. These are transparent structured judgments combining the evidence below, rather than a capture–recapture estimate. I applied the exact monotone transforms before rounding: `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`; bounds reverse for both decreasing transforms.

## Signals and distributions

### DRC cases

1. **Direct scale signal (largest weight):** the WHO IHR Committee entry in `data/web_research/flexible_summary.json` says its 12 August multi-method assessment put true epidemic size at three to four times surveillance size. This maps approximately to reporting `1/4` to `1/3` (0.250–0.333), and is the central anchor for the distribution.
2. **Contact detection gap (lowers completeness and extends the lower tail):** `data/web_research/effectiveness_summary.json` reports about 97,000 contacts expected, 10,000 identified and 8,500 actively followed. The descriptive arithmetic is `10,000 / 97,000 = 10.3%` ever identified and `8,500 / 97,000 = 8.8%` actively followed against the expected-contact denominator; it also records a later 81% follow-up among *listed* contacts but only 19% of expected contacts traced. The same file records 60–70% of new cases arising outside monitored contacts (another account gives 80%). These are not case-reporting rates, but strongly support a sizeable unseen-case component.
3. **Access, care-seeking, and laboratory signals (lower/widen):** `data/web_research/acceptance_summary.json` records a 42% fall in essential-health-service use in four main hotspots between April and June. `data/web_research/effectiveness_summary.json` records waits of more than four days for some results, patients leaving before diagnosis, and a report that hundreds of samples awaited analysis. Those mechanisms can leave infections permanently outside confirmed counts; the backlog component also creates late-confirmation uncertainty and is not counted one-for-one as permanent omission.
4. **Current direct data-quality signals (lower/widen):** `data/context-summaries/context_summary.json`, sourced to the 19 September INSP report, records low entry of alerts into DHIS2 Tracker at Rwampara and Bunia. The same file records 17 September refusals of contact listing and household decontamination in Butembo and Biena, and a threat after a community health worker reported a community death in Tshopo. These indicate continuing detection barriers at the current anchor.
5. **CFR check (modest support, not calibration):** the observed 48.2% CFR is inside but near the high end of the repository-cited 25–51% band. It is consistent with missed milder cases but, because the benchmark is broad and uncertain, it does not mechanically set the multiplier.

**Combination:** I centre near the WHO 3–4× direct signal, mildly favouring the lower reporting end because the September contact, alert-entry and access gaps remain live, while retaining an upper tail below perfect ascertainment. Case reporting quantiles are **[0.140, 0.220, 0.290, 0.350, 0.450]**. Median arithmetic: `1 / 0.290 = 3.44828`, reported as **3.45**; context-only corrected total: `7,672 / 0.290 = 26,455.17`, about **26,455 cases**.

### DRC deaths

1. **Direct community-death and body-management signal (lowers death completeness):** `data/web_research/effectiveness_summary.json` records that 63% of confirmed deaths over the preceding two weeks occurred outside treatment centres, and continuing burial capacity/attack gaps. More recently, `data/context-summaries/context_summary.json` records that only two of five intercepted bodies in Tchomia and Mahagi were swabbed or secured on 12 September: `2 / 5 = 0.400`, or **40%**. It also records one validated body not swabbed on 14 September and ten bodies not swabbed on 15 September because of inadequate inputs/teams and family refusal. These direct signals justify a substantial missed-death tail.
2. **Greater visibility than non-fatal illness (raises death reporting relative to cases):** a death can generate facility, family, burial, and community signals. That visibility is why the central death reporting rate is higher than the case rate, not why it is assumed complete; the body-management failures above bound the offset.
3. **Shared surveillance and access uncertainty (widens):** the current low DHIS2 alert entry, refusals, threats, insecure/remote access, and known historical classification/harmonisation problems in the context, effectiveness, and spread summaries apply to deaths as well. They justify width, but reporting backlog and reclassification are not treated as permanent omission.
4. **Paired-CFR coherence check:** median implied deaths are `3,699 / 0.360 = 10,275`; median implied cases are `7,672 / 0.290 = 26,455.17`. Thus implied CFR is `10,275 / 26,455.17 = 0.3884`, or **38.8%**, within the repository-cited 25–51% benchmark. This is a check, not a fitted target.

**Combination:** direct missed-body evidence gives the lower reporting tail; the greater visibility of fatal events shifts the full distribution above the case distribution. Death reporting quantiles are **[0.180, 0.280, 0.360, 0.460, 0.600]**. Median arithmetic: `1 / 0.360 = 2.77778`, reported as **2.78**; implied median corrected total: `3,699 / 0.360 = 10,275 deaths`.

### Uganda cases

1. **High-completeness signal:** the final dashboard snapshot has 821 of 831 listed contacts completing follow-up (`821 / 831 = 98.8%`) and zero active contacts. `data/web_research/effectiveness_summary.json` records containment of the Ugandan transmission chain through detection, contact follow-up, strengthened surveillance and community cooperation; `data/spread-summaries/spread_summary.json` and `data/web_research/other_findings_summary.json` record the 28 July end-of-outbreak declaration, while noting a disagreement over its stated 42-day basis. Together these support high, but not perfect, case ascertainment.
2. **Residual border and denominator gap (lowers/widens):** the dashboard reports only 20 cases, so small absolute omissions matter. The cross-border dataset is static, limited to seven PoEs and explicitly not a complete crossing inventory; `data/web_research/acceptance_summary.json` also records a local official's concern that undocumented movement remained high. This evidence does not quantify missing cases, but rules out treating the surveillance system as exhaustive.
3. **Historical comparator (weak, non-mechanical):** the 16 September entry in `data/web_research/flexible_summary.json` reports a 15% model-derived underascertainment rate in the historical 2007 Uganda BDBV outbreak. It is not a 2026 measurement and is used only to keep the central assessment below perfect capture.
4. **CFR check:** `2 / 20 = 10.0%` is based on only two deaths and a mixed cross-border case count. It is too sparse and too context-specific for CFR to calibrate a case multiplier.

**Combination:** the near-complete listed-contact follow-up pulls reporting high; the small total, incomplete border observation and non-zero historical comparator create the lower tail. Case reporting quantiles are **[0.650, 0.800, 0.880, 0.940, 0.985]**. Median arithmetic: `1 / 0.880 = 1.13636`, reported as **1.14**; context-only corrected total: `20 / 0.880 = 22.73`, about **23 cases**.

### Uganda deaths

1. **High-completeness signal:** deaths share the linked-chain, final-snapshot, and completed-follow-up evidence above, so the central reporting rate is high.
2. **Small-number and border uncertainty (lowers/widens):** there are only two reported deaths. A single unobserved death changes the true total materially, and the incomplete border/undocumented-crossing evidence applies to fatal events as well as cases. This warrants a lower p05 than for Uganda cases.
3. **No mechanical CFR conversion:** the two observed deaths and 10.0% reported CFR do not support a death multiplier from the broad historical BDBV CFR range. The distribution is therefore based on surveillance-chain evidence and discrete-count uncertainty, not a severity assumption.

**Combination:** death reporting quantiles are **[0.550, 0.720, 0.860, 0.940, 0.990]**. Median arithmetic: `1 / 0.860 = 1.16279`, reported as **1.16**; implied median corrected total: `2 / 0.860 = 2.33 deaths`. The paired median implied CFR is `(2 / 0.860) / (20 / 0.880) = 0.1023`, or **10.2%**; this is reported only as internal arithmetic, not a calibrated severity estimate.

## Output transforms and manual self-check

The output is `forecasts/underreporting/2026-09-22.csv`. It has the required header and exactly 12 rows: six per country, with no horizon fields. Rates are rounded to three decimals and factors to two decimals.

For each country/metric, the reporting quintuple and exact transforms used before rounding are:

| Country / metric | reporting `r` [p05, p25, p50, p75, p95] | underreporting `1-r` [p05, p25, p50, p75, p95] | factor `1/r` [p05, p25, p50, p75, p95] |
|---|---|---|---|
| DRC cases | [0.140, 0.220, 0.290, 0.350, 0.450] | [0.550, 0.650, 0.710, 0.780, 0.860] | [2.22, 2.86, 3.45, 4.55, 7.14] |
| DRC deaths | [0.180, 0.280, 0.360, 0.460, 0.600] | [0.400, 0.540, 0.640, 0.720, 0.820] | [1.67, 2.17, 2.78, 3.57, 5.56] |
| Uganda cases | [0.650, 0.800, 0.880, 0.940, 0.985] | [0.015, 0.060, 0.120, 0.200, 0.350] | [1.02, 1.06, 1.14, 1.25, 1.54] |
| Uganda deaths | [0.550, 0.720, 0.860, 0.940, 0.990] | [0.010, 0.060, 0.140, 0.280, 0.450] | [1.01, 1.06, 1.16, 1.39, 1.82] |

Manual examples of reversed bounds: DRC cases reporting p95 `0.450` maps to underreporting/factor p05 `1 - 0.450 = 0.550` and `1 / 0.450 = 2.222...`, written 2.22; Uganda deaths reporting p05 `0.550` maps to p95 `1 - 0.550 = 0.450` and `1 / 0.550 = 1.818...`, written 1.82. The CSV's `lo50`/`hi50` and `lo90`/`hi90` present these in ascending order.

- Every reporting rate is in `(0, 1]`; every underreporting rate is in `[0, 1)`; every factor is at least 1.
- For every country/metric, the median and both interval bounds are coherent under `1-r` and `1/r` within the required rounding.
- Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cases and deaths differ in every country for documented reasons: death visibility raises central completeness in DRC but missed bodies preserve a wide tail; Uganda's two death observations create more low-completeness uncertainty than its enumerated case chain.

The principal remaining uncertainty is distinguishing permanent non-ascertainment from delayed confirmation, data cleaning, reclassification, and harmonisation—especially in DRC. This nowcast estimates only the former at the named anchors and should not be read as a four-week count forecast.
