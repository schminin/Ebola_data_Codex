# Bundibugyo Ebola forecast — 2026-09-22

## Scope and shared frame

This is a non-actionable, population-level forecast of reported counts, dynamic-regime probabilities, cross-border spread probabilities, present-state reporting completeness, and recoverable reporting delays. It contains no operational biological, laboratory, clinical, treatment, or response instructions.

The run context fixes `forecast_date` at 2026-09-22 and the frozen issue time at 2026-09-22T00:29:23Z. The repository has no `data/` directory. Under the runtime contract, current-outbreak surveillance counts were not reconstructed from the internet. The prior Full reasoning/output set supplies the frozen-context anchor used here: 2026-08-23, with 5,584 confirmed cases and 2,680 confirmed deaths in the Democratic Republic of the Congo (DRC), and 20 confirmed cases and 2 deaths in Uganda. These are reported-count anchors, not estimates of all infections or deaths.

Affected countries are DRC and Uganda. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. The reporting week is Sunday-ending: 2026-09-20 is the most recent completed cohort, and the prospective endpoints are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. Their `days_from_anchor` values are 35, 42, 49, and 56. All outputs use these same dates.

## Public-health evidence used for calibration

The WHO [10 September Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617) describes continued geographic expansion in DRC, sustained increases in some affected areas, a high crude CFR, delayed detection, access constraints, and ongoing cross-border risk. The WHO [28 August update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616) similarly describes expansion across health zones and a large increase in reported burden. These updates are used qualitatively for trend, uncertainty, and reporting-completeness calibration only; their later cumulative counts do not replace the frozen repository anchor because the current `data/` directory is absent.

WHO's [June regional risk assessment/update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607) assesses DRC risk as very high, Uganda risk as high because of confirmed cross-border spread, and neighbouring-country risk as high in the setting of population mobility and variable readiness. This supports the spillover ordering and the use of a structural preparedness prior. No pharmaceutical-driven decline is included because no in-window efficacy evidence was available for this forecast.

Only high-level surveillance, mobility, risk, and reporting-context findings were used. Any operational material in linked sources was excluded.

## Methods and estimates

### Numbers

The DRC central reported-case path is 640, 660, 680, and 700 new cases at the four endpoints. Deaths use a lagging, smoothed path of 335, 345, 355, and 365, with the cumulative death-to-case relationship remaining close to the anchored crude CFR. The bands widen with horizon and allow both surveillance/backlog reconciliation and genuine transmission variation. Cumulative quantiles are the anchor plus the running sum of the corresponding weekly-new quantiles, so every cumulative lower bound is at least the anchor.

Uganda remains zero-centred in the median after its compact linked chain, with non-zero and widening upper tails for renewed importation or a rebound. Deaths are kept coherent with the case scale by using the same non-negative, integer, anchor-plus-increment construction.

### Turning points

The regimes classify net endpoint change at the end of each horizon relative to the current regime. DRC retains substantial continued-trend and reacceleration probability because the public evidence supports sustained transmission and geographic expansion; plateau and peak-decline mass grows at later endpoints. Uganda places most probability on continued contained dynamics, with a smaller rebound/importation tail. For every country, metric, and horizon, the three alternative regimes sum to `any_substantial_change`, which complements `continued_trend`. Death regime-change probability is no greater than the paired case probability.

### Spillover

The spillover estimates are cumulative structural priors, not point forecasts of individual events. They combine active DRC transmission, the realized DRC-to-Uganda precedent, the eastern DRC–western Uganda movement corridor, broader cross-border mobility, and country-level preparedness/interruption uncertainty. South Sudan, Kenya, Rwanda, Central African Republic, Tanzania, and Burundi receive higher probabilities than more distant or less connected neighbours. `local_transmission` is below `imported_case` for every country and horizon. `ANY_NEIGHBOUR` is calculated as `1 - product(1 - p_i)` from the unrounded country probabilities, then displayed to three decimals.

### Present-state underreporting

The reporting-rate distributions triangulate the high DRC CFR and delayed detection described by WHO with access, surveillance, and reconciliation uncertainty carried over from the frozen context. DRC case completeness is lower than death completeness. Uganda is more complete than DRC but not treated as perfect. Underreporting rate and factor are deterministic complement/reciprocal transforms of the same reporting-rate quantiles, preserving coherence.

### Recent-week backfill

For the 2026-09-20 cohort, `unreported_this_week` is the right-truncation share of that week's true count, distinct from permanent undercount. DRC receives a larger and slower recoverable delay than Uganda, and cases a larger delay than deaths. Each `still_unreported_fraction` row is calculated by subtracting cumulative late-report quantiles from the initial unreported quantiles, so the residual is non-increasing and the four-week residual identity holds exactly at the displayed precision.

The reproducible construction is [generate_all_forecast.py](code/generate_all_forecast.py).

## Cross-deliverable checks

The generated files contain 32 number rows, 80 turning-point rows, 80 spillover rows, 12 present-state underreporting rows, and 36 recent-week backfill rows. Validation checks confirm:

* shared forecast and anchor dates, Sunday horizon dates, and `days_from_anchor` values;
* non-negative integer count forecasts, ordered intervals, cumulative-anchor/running-sum identities, and cumulative increments at least as large as the anchor;
* turning-point complements, mutually exclusive regime sums, two-decimal formatting, and the death-change bound;
* cumulative spillover monotonicity, `local_transmission ≤ imported_case`, and the product aggregation bounds for `ANY_NEIGHBOUR`;
* reporting-rate complement/reciprocal transforms and Uganda's higher completeness than DRC;
* bounded, ordered late-reporting fractions, non-increasing residuals, and exact displayed-quantile residual identities.
