# 2026-08-18 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope, date, and anchors

- **Forecast date:** 2026-08-18, the supplied UTC run date. This is a present-state estimate of *permanent* non-ascertainment as of each country's count anchor. It is neither a forecast of future counts nor a late-reporting/backfill adjustment.
- **Included countries:** DRC and Uganda, as specified in the task. The DRC has ongoing reported transmission. Uganda's documented episode was declared over on 2026-07-28, but it is retained because the task defines it as a currently affected country; its rows quantify permanent non-ascertainment in the documented Ugandan episode, not a future re-importation risk.
- **Excluded countries:** France and Germany are excluded. `data/spread-summaries/spread_summary.json` describes each as a single imported/medically evacuated case with no reported local transmission. They are not country outbreaks for this output.
- **DRC anchor:** **2026-08-11, 4,566 confirmed cases and 2,128 confirmed deaths.** `data/processed/DRC_numerical_data_daily_metadata.json` identifies these as the last reliable INSP series values. Rows dated 2026-08-12 onward in `data/processed/DRC_numerical_data_daily.csv` are not used: the metadata explicitly flags a fallback whose 2026-08-15 fields are swapped/invalid (1 case and 4,194 deaths).
- **Uganda anchor:** **2026-07-28, 20 confirmed cases and 2 confirmed deaths.** These are the latest dashboard values in `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, confirmed by `data/processed/uganda/numerical_data_uganda_metadata.json`.

Hand-calculated observed confirmed-count CFRs are:

- DRC: `2,128 / 4,566 = 0.4661`, or **46.6%**.
- Uganda: `2 / 20 = 0.1000`, or **10.0%**.

The Uganda CFR has only two deaths and a mixed imported/local denominator, so it is not used as a direct completeness multiplier.

## Evidence read

I read the newest numerical series and their metadata named above; the current qualitative files in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the current acceptance, effectiveness, other-findings, and flexible summaries in `data/web_research/`; `data/raw/bdbv2026_mobility_data/manifest.json`; `data/processed/README_bdbv2026_mobility_data.md`; the processed Uganda-bound border passenger vector under `data/raw/bdbv2026_mobility_data/data/cross-border-movements/`; and the prior companion `reasoning/2026-08-12_underreporting.md` plus `prior_forecasts/underreporting/2026-08-12.csv` as prior calibration only. No prior figures were copied.

The mobility README says the seven covered points average 4,357 Uganda-bound passengers daily, but that vector is static, partial, and not an exhaustive crossing denominator. It is therefore a reason to retain uncertainty around cross-border detection, not an arithmetic correction. The NPI and pharma summaries describe response context but contain no defensible country-wide permanent-ascertainment rate; no response-activity count is mechanically converted to missed infections or deaths.

### DRC cases

Signals and net implications:

1. `data/web_research/other_findings_summary.json`, **"gap between reported and estimated true burden,"** records WHO statements reported as actual cases being more than double official figures and, separately, a true scale of **two to four times** the official figure. This is the direct case-scale benchmark. It is medium confidence and unreconciled, so it anchors rather than determines the distribution.
2. `data/web_research/effectiveness_summary.json`, **"contact tracing coverage,"** reports 60–70% (and in another report 80%) of new cases outside monitored contacts; the current context summary records Africa CDC's estimate of only **12–18%** actual contact-tracing coverage on 10 August because about eight contacts per confirmed case were listed versus an expected 40–60. The official 15 August listed-contact follow-up was 85.3%, but North Kivu was 79.0%, Haut-Uele 61.8%, and four Haut-Uele health zones were missing. These measures have different denominators, so they signal missing community cases and interval uncertainty rather than a direct multiplier.
3. `data/web_research/effectiveness_summary.json` documents waits over four days, departures before diagnosis, and hundreds of samples awaiting analysis. Its laboratory-access entry and `data/web_research/flexible_summary.json` (a low-confidence preprint) add physical access constraints, 32.1% Ituri volume-weighted positivity, and historical pending samples. `data/context-summaries/context_summary.json` records that Tshopo alert reporting was unavailable through the period ending 14 August and remained non-reporting on 15 August. These all lower case ascertainment, but recent improved detection can also generate backfill, which is excluded from permanent underreporting.
4. `data/web_research/acceptance_summary.json` records treatment-centre avoidance and late presentation; `data/context-summaries/context_summary.json` records escapees from care. Insecurity, remote access, and movement constraints are documented in `data/web_research/effectiveness_summary.json`. These raise the likelihood that some non-fatal as well as fatal infections never enter the confirmed series.
5. The 46.6% observed CFR is high. The applied, uncertain historical benchmark is `data/web_research/flexible_summary.json`, **"BDBV CFR benchmark range and evidence gaps"**: 25–51%, corroborated there by CDC MMWR. Since 46.6% is within that broad historical range, it supports only a moderate directional case-under-ascertainment signal—not a mechanical CFR ratio. It does rule against choosing a paired case/death correction that would imply an obviously implausible CFR.

### DRC deaths

Signals and net implications:

1. `data/web_research/effectiveness_summary.json`, **"share of deaths occurring outside treatment centres,"** reports 63% of confirmed deaths outside treatment centres over the two weeks to 30 July, 67% during the week before 7 August, and an Ituri snapshot of `35 / 47 = 74.5%` in the community. Community death does not mean unrecorded death, but it raises the probability of missed deaths.
2. The same file's **"safe and dignified burial capacity"** entry records shortfalls. The context summary records a body removed and remaining unswabbed in Haut-Uele on 14–15 August and 10 burial operations blocked in Mangala by insecurity and a stockout on 10 August. These are death-specific reasons for lower death capture.
3. The contact-listing, delay, access, Tshopo reporting, and care-seeking gaps above also apply to deaths. However, deaths are generally more visible than non-fatal cases; the death distribution therefore has a higher reporting-rate median than the case distribution. The paired median corrected CFR below remains inside the repository-cited historical 25–51% range.

### Uganda cases and deaths

The latest snapshot records 20 confirmed cases, 2 deaths, 18 recoveries, 15 imported and 5 local cases, 831 contacts listed, 821 completed follow-up, no active contacts, 2,482 persons tested, and 5,465 travellers screened. `data/spread-summaries/spread_summary.json` records that the last confirmed case was 21 June and that the outbreak was declared over on 28 July. `data/web_research/effectiveness_summary.json` and `data/web_research/acceptance_summary.json` say all identified cases were epidemiologically linked, transmission chains reconstructed, and all identified contacts placed in institutional quarantine. These are strong counter-signals to a large permanent undercount.

I nevertheless retain a nonzero tail because the data concern a small, cross-border-associated episode; the mobility vector is partial and static, and the same effectiveness summary records concern over porous unofficial crossings. Cases have a lower reporting-rate median than deaths because less severe infections are easier to miss. Deaths have a wider low-reporting tail because only two deaths are observed, not because the repository documents a Ugandan community-death problem.

## Combination and hand arithmetic

I elicited one correlated reporting-rate distribution for each country and metric. Contact, access, distrust, and laboratory gaps overlap, so I did not multiply them as independent probabilities. The five numbers below are the 5th, 25th, 50th, 75th, and 95th percentiles of `r = reported / true`.

| Country / metric | Reporting-rate distribution (p5, p25, p50, p75, p95) | Reconciliation |
|---|---:|---|
| DRC cases | 0.150, 0.220, 0.300, 0.400, 0.500 | Median factor 3.33 lies inside the repository-reported WHO two-to-four scale; the p5 allows for current unlisted cases, thin Tshopo reporting, and access gaps. |
| DRC deaths | 0.180, 0.270, 0.380, 0.500, 0.620 | Community deaths and interrupted burial visibility widen the lower tail; better average visibility than cases and CFR coherence raise the median reporting rate. |
| Uganda cases | 0.640, 0.760, 0.880, 0.950, 0.990 | Closed, linked-chain evidence supports high capture, with a modest residual border/small-outbreak tail. |
| Uganda deaths | 0.550, 0.750, 0.900, 0.960, 0.990 | Central death capture is slightly higher than cases, but the two-death denominator justifies a wider low-rate tail. |

For every percentile, `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`; because both transforms decrease in `r`, their percentile order is reversed. Examples, calculated by hand:

- DRC cases: median `1 - 0.300 = 0.700` and `1 / 0.300 = 3.333...`, reported as **3.33**. Its 90% factor bounds are `1 / 0.500 = 2.00` and `1 / 0.150 = 6.666... = 6.67`.
- DRC deaths: median `1 - 0.380 = 0.620` and `1 / 0.380 = 2.631... = 2.63`.
- Uganda cases: median `1 - 0.880 = 0.120` and `1 / 0.880 = 1.136... = 1.14`.
- Uganda deaths: median `1 - 0.900 = 0.100` and `1 / 0.900 = 1.111... = 1.11`.

Implied corrected totals are context only, not forecast output counts:

- DRC cases: `4,566 / 0.300 = 15,220` at the median; its 90% reporting-rate range implies `4,566 / 0.500 = 9,132` to `4,566 / 0.150 = 30,440`.
- DRC deaths: `2,128 / 0.380 = 5,600` at the median; its 90% range is `2,128 / 0.620 = 3,432.3` to `2,128 / 0.180 = 11,822.2`. The paired median implied CFR is `5,600 / 15,220 = 0.3679`, or **36.8%**, within the repository-cited uncertain historical benchmark.
- Uganda cases: `20 / 0.880 = 22.73`; Uganda deaths: `2 / 0.900 = 2.22`. Their fractional values emphasize small-number uncertainty.

## Output and self-check

Output: `forecasts/underreporting/2026-08-18.csv`.

- The header exactly matches the requested schema and there are 12 data rows: six per country.
- All reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least 1.
- For every country/metric, the median and both interval bounds are coherent transforms of the same reporting-rate quantiles: `u = 1-r` and `f = 1/r`, allowing only required display rounding.
- Each row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Country and metric differences follow the evidence above. No row assumes perfect ascertainment. The estimate is permanent undercount only; time-limited backlog and harmonisation changes are not added as missing totals.
