# Turning-point regime forecast — 25 August 2026

## Scope and interpretation

This is a population-level forecast of the probability that the **reported curve's endpoint regime** differs substantially from its current regime, not a forecast of case/death counts, true burden, spillover, or reporting completeness. Each `+1` to `+4` row is a point-in-time classification on the listed Sunday; probabilities are not cumulative and are therefore not constrained to be monotonic.

Forecast issue date is 2026-08-25 (frozen issue time 2026-08-25T00:24:36Z; source commit `ba6be5703853bc3ad61de0b043758df6e326a461`). The next four Sunday reporting week-endings are 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. Sunday alignment is supported by the newest in-repository AfroWHO situation-report record dated Sunday 2026-08-16, alongside daily INSP records through 2026-08-22.

Included countries are DRC (active expanding epidemic) and Uganda (a contained cross-border chain included because it is not treated as formally closed in this task's affected-country frame). No other country has an active, ongoing transmission series in the supplied repository. Single imported/recovered cases elsewhere are excluded: they do not meet the stated active-chain criterion. Uganda's 28 July declaration is retained as evidence of containment, but the repository records conflicting accounts of the 42-day basis, so it is not used to erase the requested Uganda row.

`continued_trend` means persistence of the current reported growth/flat regime. `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive net endpoint regimes, and `any_substantial_change` is their sum. For Uganda's near-zero chain, a substantial change is principally renewed sustained reported transmission. Death probabilities are deliberately no higher than cases at each country/horizon because deaths generally respond after cases (approximately 1–3 weeks) and are especially susceptible to backfill.

## Sources and data handling

### Numerical anchors

- **DRC:** `data/processed/DRC_numerical_data_daily.csv`, whose metadata identifies the primary processed INSP sources at [INRB-UMIE/BDBV2026-Data](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and the analogous [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). The metadata was checked 2026-07-17 and records source observations to 2026-08-20; the local frozen series is the source for all arithmetic below. Its INSP fallback also records the 22 August report/post ([INSP, 22 August 2026](https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/)).
- **Uganda:** `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `numerical_data_uganda_metadata.json` recording dashboard as-of 2026-07-28, 20 cumulative confirmed cases and two deaths. This is a stale but frozen anchor, not evidence that reporting continued unchanged after 28 July.
- **Situation/context data:** in-repository INSP reports dated 14–22 August 2026 and Africa CDC/AFRO-WHO reports through 16–17 August, represented in `data/{context,spread,npi,pharma}-summaries/`. Recent response actions include infection-prevention rings (INSP, 18–23 August) and announced deployment-prioritisation of vaccine supply (INSP, 20 and 22 August); neither is assumed to have an immediate measured effect.
- **Independent high-level method context:** the repository's `data/web_research/flexible_summary.json` records the [CDC MMWR branching-process scenario analysis, 11 June 2026](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm), used only as support for regime/scenario uncertainty rather than point forecasting. The heuristic Rt proxy below is `exp(14r)`, with a 14-day generation interval stipulated by this task, not an estimated Rt.
- **Recent qualitative balance:** the repository records continuing surveillance/contact-listing gaps ([AP, 15 August 2026](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d)), mobility/reach difficulties around artisanal mining ([AP, 19 August 2026](https://apnews.com/article/congo-ituri-ebola-gold-mining-bf0ebdd8b41f4276b839e7f79a2df381)), and attacks/service disruption ([Radio Okapi, 19 August 2026](https://www.radiookapi.net/2026/08/19/actualite/sante/des-motards-vandalisent-des-vehicules-de-la-riposte-contre-ebola-aru); [Radio Okapi, 24 August 2026](https://www.radiookapi.net/2026/08/24/actualite/sante/ebola-vandalise-sur-fond-de-tensions-le-centre-de-sante-de-kandoyi-aru); [Euronews, 24 August 2026](https://www.euronews.com/health/2026/08/24/attacks-on-health-workers-in-dr-congo-making-ebola-fight-harder-red-cross-says)). Uganda containment evidence is retained from [Al Jazeera, 28 July 2026](https://www.aljazeera.com/news/2026/7/28/uganda-declares-end-to-ebola-outbreak), [AP, 28 July 2026](https://apnews.com/article/uganda-ebola-outbreak-064e8686c420e194638cd095e0bf89f2), and [El País, 30 July 2026](https://elpais.com/planeta-futuro/2026-07-30/asi-ha-logrado-uganda-poner-fin-al-ultimo-brote-de-ebola-pero-la-amenaza-persiste-en-la-frontera-con-la-republica-democratica-del-congo.html), as catalogued in `effectiveness_summary.json`.
- **Mobility context:** `data/processed/README_bdbv2026_mobility_data.md` (reviewed 12 August) documents seven Uganda-side points of entry with a static combined mean of 4,357 daily passengers. It is a non-time-aligned exposure covariate only, not a short-run incidence input.

## Anchor and recent-dynamics read

| Country / metric | Reliable anchor | Recent reported arithmetic | Current regime read |
|---|---:|---|---|
| DRC cases | 5,458 on 2026-08-21 | 4,209 (08-08) → 4,945 (08-15): +736/+17.5% in 7d; → 5,458 (08-21): +513/+10.4% in 6d. Over 13d, `r=ln(5458/4209)/13=0.0200/day`, doubling ≈34.6d, proxy `exp(14r)=1.32`. | Growing, but decelerating; a soft plateau is the leading substantial-change outcome. |
| DRC deaths | 2,557 on 2026-08-20 | 1,916 (08-08) → 2,557 (08-20), factor 1.335 in 12d: `r=0.0241/day`, doubling ≈28.8d, proxy 1.40. The final valid subinterval, 2,325 (08-15) → 2,557 (08-20), is +10.0% in 5d (`r=0.0190`, doubling ≈36.5d, proxy 1.30). | Still growing but recently slowing; the case-to-death lag argues against an early death turn. |
| Uganda cases | 20 on 2026-07-28 | The case series has 0 new cases on every reported date from 2026-06-22 through 2026-07-28. A zero-incidence series has no meaningful cumulative growth-rate/doubling-time estimate; its operational trend is flat. | Quiescent/contained; reacceleration, not a peak, is the material change risk. |
| Uganda deaths | 2 on 2026-07-28 | The 28 July dashboard snapshot remains 2 deaths and reports zero active contacts. No post-28 July numerical observation is supplied. | Quiescent/contained; a death change would normally trail any renewed case chain. |

The DRC 2026-08-12–14 case values of `1`, the 2026-08-16 case value of `1` paired with 4,257 deaths, and the 2026-08-22 fallback pair of 2,642 cases/2,065 deaths contradict surrounding cumulative values. They are excluded as malformed/backfill/extraction artifacts. The cases anchor is therefore 21 August (the last internally coherent case value); the deaths anchor is 20 August (the last internally coherent death value). This metric-specific anchoring produces the lead times in the CSV.

## Probability assessment

### DRC

The immediate modal regime is continued, slower growth (0.54 for cases and 0.63 for deaths at +1), but slowing reported case increments raise plateau probability to 0.26 at +1 and 0.28 at +2. By +4, plateau (0.24) plus peak/decline (0.22) slightly outweigh continued growth for cases; the non-monotonic plateau probabilities express an endpoint comparison, not cumulative chance of a turn. Infection-prevention activity, expanding ring response, and cooperation gains support a plateau/decline; they are balanced by incomplete contact listing/follow-up, insecurity, mining mobility, and disrupted facilities, which preserve both continued growth and reacceleration risk. Death-change probabilities remain lower than the matched case values, because mortality reports lag and the observed death series has backfill sensitivity.

### Uganda

Continued quiescence is the clear modal endpoint (cases 0.90 → 0.87; deaths 0.95 → 0.92 across +1 to +4). Reacceleration is 0.07 → 0.10 for cases and 0.02 → 0.05 for deaths, reflecting persistent border exposure from the expanding DRC outbreak while respecting the small, apparently interrupted chain and Uganda's reported containment. The central uncertainty is surveillance freshness: the numerical anchor is 28 days old at issue, so these are deliberately conservative regime probabilities, not confirmation of current absence.

## Leading indicators and uncertainty

Update the regime read with internally coherent daily/weekly reported increments after resolving the DRC cumulative-series contradictions; the fraction of new cases outside previously monitored contacts; contact-listing coverage on a consistent denominator; the duration and geographic extent of facility/response disruptions; and a current Ugandan surveillance update. A reported drop immediately after the malformed/backfill segment should not be interpreted as a transmission peak without corroboration. Reported counts also remain an imperfect view of transmission; this artifact intentionally forecasts their curve shape only.

## Output and validation

Output: `forecasts/turning_points/2026-08-25_full.csv`.

Validation script: `tmp/check_turning_points_2026-08-25.awk`, run with `awk -f tmp/check_turning_points_2026-08-25.awk forecasts/turning_points/2026-08-25_full.csv`. It checks the exact header, 80 total rows/40 per country, bounds, both probability identities within 0.01, event completeness, and the death-change constraint.
