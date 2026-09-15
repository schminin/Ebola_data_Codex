# 2026-09-15 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope and anchors

- **Forecast date:** 2026-09-15 (the supplied UTC run date).
- **Interpretation:** a present-state nowcast of permanent non-ascertainment at each country's latest reliable count anchor. It is not a forecast of future cases, deaths, transmission, spillover, or ordinary late-report backfill.
- **Included countries:** DRC and Uganda, as required for the currently affected cross-border setting. DRC has active reporting through 12 September. Uganda's latest country count is its 28 July end-declaration snapshot; the country is retained because it is the specified cross-border affected country, but the estimate does not assert ongoing Ugandan transmission after that declared endpoint.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` describes their episodes as single imported/medical-evacuation cases without national onward transmission; they are not output countries.

The DRC national count anchor is **2026-09-12**, from the INSP fallback record in `data/processed/DRC_numerical_data_daily_metadata.json`, which supplies 7,200 confirmed cases and 3,475 confirmed deaths; the same final row appears in `data/processed/DRC_numerical_data_daily.csv`. Hand calculation: `3,475 / 7,200 = 0.48264`, so the observed confirmed-count CFR is **48.3%**.

Uganda's national dashboard anchor is **2026-07-28**, documented by `data/processed/uganda/numerical_data_uganda_metadata.json` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: 20 confirmed cases, two deaths, 18 recoveries, 831 listed contacts, 821 contacts completing follow-up, and zero active contacts. Hand calculation: `2 / 20 = 0.100`, an observed CFR of **10.0%**. Retaining the country-specific anchor avoids representing Uganda as observed through the later DRC date.

## Evidence used and limits

I read the current numerical series and metadata; the latest qualitative summaries in `data/{context,spread,npi,pharma}-summaries/`; `data/web_research/{effectiveness,other_findings,acceptance,flexible}_summary.json`; `data/processed/README_bdbv2026_mobility_data.md`; the mobility manifest; and the Uganda–DRC cross-border vector and README. I also read `reasoning/2026-09-08_underreporting.md` only as a prior companion, not as a source of figures or a template to copy.

The NPI and pharmaceutical summaries document response activity but do not supply a defensible denominator for permanent ascertainment, so their activity counts are not converted into reporting completeness. The mobility README explicitly says its products are partial and should not be treated as exhaustive surveillance. The seven-point Uganda-entry extract totals `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357` mean daily passengers in `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`; its README says it is static, covers only seven points, has one to four contributing sitreps per point, and omits unofficial/unmapped crossings. It therefore broadens residual uncertainty for Uganda rather than yielding a multiplier.

**Applied benchmark (uncertain; repository-cited):** `data/web_research/flexible_summary.json` records a historical BDBV CFR range of **25–51%** (and a CDC-cited 25–50% range). It is a coherence check only, never a mechanical conversion of CFR into an ascertainment rate. The same file cautions that reported outbreak CFRs can index surveillance and administrative heterogeneity.

For every country-metric, I elicited reporting-rate quantiles `r = reported / true` in the order `[p05, p25, p50, p75, p95]`. These are structured judgments that triangulate incompatible surveillance signals, not a capture–recapture estimate. CSV `underreporting_rate` values are exactly `1-r`, and `underreporting_factor` values exactly `1/r`, with interval bounds reversed for the decreasing transforms before rounding.

## Signals and combination

### DRC cases

1. **Direct scale signal (largest weight):** `data/web_research/other_findings_summary.json` records a WHO Director-General warning that actual cases could be more than double official figures and a WHO estimate of **two to four times** official figures. This supports central reporting around one quarter to one half before accounting for newer field gaps, but is an earlier, non-exact statement rather than a current measurement.
2. **Contact-detection gap (lowers case reporting):** `data/web_research/effectiveness_summary.json` records roughly 97,000 contacts expected, about 10,000 identified and 8,500 actively followed, and 60–70% of new cases arising in communities. Its later AP summary reports 81% follow-up of *listed* contacts but only 19% of contacts expected from recent confirmed cases traced. `data/context-summaries/context_summary.json` carries the more current national warning that actual listing coverage was estimated at 12–18% on 10 August, and reports sub-threshold follow-up still present through 12 September (including Haut-Uele 70.7%, Tshopo 82.0%, and Bas-Uele 83.4%). These are not case-reporting rates, but strongly support a low case-completeness tail.
3. **Access, care-seeking, and data-quality gaps (lower/widen):** the context summary records active resistance to investigation, isolation and specimen collection in Tshopo; an escaped confirmed patient still at home there on 10 September; security-related non-functional controls in Ituri; incomplete alert entry; and reporting/harmonisation uncertainty. These mechanisms can leave milder and remote infections permanently outside confirmed counts. Harmonisation and late classification also mean some changes are backfill, so they widen uncertainty rather than being counted one-for-one as permanent omission.
4. **CFR check (neutral-to-moderating):** the 48.3% observed DRC CFR is inside the wide repository-cited 25–51% historical band. It does not by itself require a larger case multiplier, so the direct scale and current surveillance signals, rather than CFR, drive this assessment.

Combination: I start with the repository-reported two-to-four-times signal (roughly `r = 0.25–0.50`), retain `r = 0.250` at the centre because current tracking gaps remain severe, extend the low-reporting tail for the 12–18% actual-listing signal and insecurity, and retain a non-perfect upper tail because reconciliation and current response activity can capture some additional cases. The resulting case reporting quantiles are **[0.100, 0.160, 0.250, 0.360, 0.480]**. Median arithmetic: `1 / 0.250 = 4.00`; implied corrected total for context only: `7,200 / 0.250 = 28,800` cases.

### DRC deaths

1. **Community-death and burial signal (lowers death reporting):** the context summary documents missed or untested bodies, resistance and interrupted access. Most recently, at Ituri points of control on 12 September only 2 of 5 intercepted bodies (40%) were swabbed or secured; three passed without swab documentation. It also records low DHIS2 alert entry and insecurity limiting control-point operation. These are direct reasons some deaths will never enter confirmed-death totals.
2. **Death visibility offsets, but does not remove, the deficit:** deaths create more facility, family, burial and community signals than non-fatal illness, so the central death reporting rate is set higher than the case rate. This offset is limited by repeated burial refusal, attacks and access gaps in `data/context-summaries/context_summary.json`, and by the continuing burial-capacity and attack reports in `data/web_research/effectiveness_summary.json`.
3. **Shared surveillance and reconciliation uncertainty (widens):** incomplete contact work, alert gaps, late confirmation, and health-zone/laboratory/case-management harmonisation apply to deaths as well. They do not justify equating death completeness to case completeness.
4. **Paired CFR coherence check:** median implied deaths are `3,475 / 0.300 = 11,583.33`; median implied cases are `7,200 / 0.250 = 28,800`. Thus implied CFR is `11,583.33 / 28,800 = 0.40220` = **40.2%**, within the repository-cited 25–51% benchmark. This checks coherence; it was not fitted to that benchmark.

Combination: the visibly missed bodies set a lower tail, while greater death visibility sets a reporting rate above the case rate. Reporting quantiles are **[0.120, 0.200, 0.300, 0.420, 0.570]**. Median arithmetic: `1 / 0.300 = 3.33333`, reported as **3.33**. Implied median corrected total: `3,475 / 0.300 = 11,583` deaths (rounded).

### Uganda cases

1. **High-completeness signal:** the final dashboard snapshot reports 831 contacts listed, 821 completing follow-up, and no active contacts. `data/spread-summaries/spread_summary.json` and `data/web_research/acceptance_summary.json` record the 28 July declaration that transmission was interrupted after 20 cases, with officials describing reconstructed chains and follow-up; the web-research effectiveness summary attributes containment to early detection, contact follow-up, strengthened surveillance and community cooperation. These support high, but not perfect, case ascertainment.
2. **Residual case gap (widens lower tail):** only 20 cases were reported, cross-border exposure existed, and the mobility dataset is explicitly incomplete. The cross-border README says it does not include all crossings, while the acceptance summary records concern about porous unofficial crossings. These facts prevent setting reporting at 1.0.
3. **CFR check:** two deaths among 20 cases is too sparse to calibrate a case multiplier, and the observed 10.0% is not mechanically compared with the uncertain historical benchmark.

Combination: high contact completion and an ended, linked chain place most probability near high completeness, while the small total and incomplete border observation create a meaningful lower tail. Case reporting quantiles are **[0.620, 0.760, 0.870, 0.940, 0.980]**. Median arithmetic: `1 / 0.870 = 1.14943`, reported as **1.15**. Implied median corrected total: `20 / 0.870 = 22.99`, about **23** cases.

### Uganda deaths

Deaths share the linked-chain, surveillance and completed-follow-up evidence, supporting high central completeness. But only two deaths were reported, so the discrete small denominator and the possibility of deaths outside detected cross-border chains generate a broader lower tail than for cases. No source supports perfect death reporting or a CFR-derived multiplier.

Combination: death reporting quantiles are **[0.500, 0.700, 0.860, 0.950, 0.990]**. Median arithmetic: `1 / 0.860 = 1.16279`, reported as **1.16**. Implied median corrected total: `2 / 0.860 = 2.33` deaths.

## Self-check

`forecasts/underreporting/2026-09-15.csv` has the requested header, no horizon fields, and **12 rows**: six each for DRC and Uganda. All reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; and all factors are at least one. The entries use exact transforms before rounding: for example DRC cases `r=0.250` gives `1-r=0.750` and `1/r=4.00`; its reporting p95 of `0.480` maps to underreporting/factor p05 of `0.520` and `2.08`. The same check holds for the median and both bounds of every country-metric, within the prescribed rate/factor rounding.

Every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. The DRC death distribution differs from its case distribution because death events are more visible but demonstrably still missed at community/control-point level. Uganda's two death observations justify more low-completeness uncertainty than its well-enumerated case chains. The main remaining uncertainty is the separation of permanent non-ascertainment from late confirmation, reclassification and harmonisation—especially in DRC; this nowcast intentionally estimates only the former at the stated anchors.
