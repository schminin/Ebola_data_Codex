# Bundibugyo Ebola forecast — 2026-09-15

## Scope and shared frame

This is a non-actionable, population-level forecast of reported counts, dynamic-regime probabilities, cross-border spread probabilities, reporting completeness, and recoverable reporting delays. It does not contain operational biological, clinical, laboratory, or response instructions.

The run context fixes `forecast_date` at 2026-09-15 and the frozen issue time at 2026-09-15T00:49:06Z. The repository contained no `data/` directory. Per the runtime contract, current-outbreak counts were not reconstructed from the internet. The previous Full reasoning/output set was read only for frozen-context continuity and calibration, not copied. The anchor therefore remains the latest reliable frozen-context anchor: 2026-08-23, with 5,584 confirmed cases and 2,680 confirmed deaths in Democratic Republic of the Congo (DRC), and 20 confirmed cases and 2 deaths in Uganda.

Affected countries are DRC and Uganda, as required by the task's contained-but-not-closed rule. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. The reporting week is Sunday-ending. The four prospective weekly endpoints are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11; they are 28, 35, 42, and 49 days after the frozen anchor. The late-reporting cohort is the completed Sunday-ending week 2026-09-13.

## Public-health evidence used for calibration

* WHO's [10 September Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617) describes ongoing DRC geographic expansion and sustained increases, while explicitly noting that part of growth is surveillance strengthening and data reconciliation. It also reports persistent informal cross-border movement and rates land-border-country risk as high.
* WHO's [20 August rapid risk assessment](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4) characterizes DRC risk as very high, with unidentified transmission chains and access constraints, and notes reported exportations without sustained transmission outside DRC at that assessment point.
* The same 10 September update states that evidence is insufficient for an in-window efficacy assumption for the available vaccine against Bundibugyo disease. No pharmaceutical-driven decline is included in the forecast.

Only high-level surveillance, mobility, risk, and completeness context were used. The current web material was not used to replace missing frozen surveillance counts.

## Methods and estimates

### Numbers

The DRC central path retains a high, gently rising weekly reported-case trajectory (625, 640, 660, and 680) and lagged deaths (320, 335, 345, and 355). This retains a central death-to-case relationship near one-half, consistent with the frozen anchor's observed ratio, while keeping wide asymmetric bands for genuine expansion, delayed reporting, and reconciliation artifacts. Cumulative quantiles equal the anchor plus the running sum of weekly-new quantiles, so all lower cumulative bounds remain at or above the anchor.

Uganda remains zero-centred after its compact contained chain, but has non-zero upper uncertainty tails that widen through the horizon; the same case/death tail construction avoids implausible death totals relative to case totals.

### Turning points

Regimes classify the net endpoint change against the current state. DRC retains the largest mass on continued trend, with growing plateau/decline probability by the later weeks and material reacceleration risk because sustained growth and geographic expansion are both reported. Uganda assigns most probability to continued contained dynamics and a smaller importation/rebound tail. For each country/metric/horizon, the three alternative-regime probabilities sum exactly to `any_substantial_change`, which complements `continued_trend`; each death-change probability is no greater than the paired case-change probability.

### Spillover

The probabilities are cumulative structural priors combining active DRC transmission, persistent movement corridors, the realized DRC-to-Uganda exportation precedent, and WHO's high land-border risk assessment. South Sudan, Kenya, Rwanda, Central African Republic, Tanzania, and Burundi receive relatively higher importation priors. Local-transmission probabilities are always below importation probabilities to represent preparedness and interruption uncertainty. `ANY_NEIGHBOUR` is calculated at full precision as `1 - product(1 - p_i)` before three-decimal display.

### Underreporting and recent-week backfill

DRC case reporting is lower than death reporting because access constraints, incomplete contact follow-up, and reconciliation can leave cases unobserved; both are broad distributions. Uganda has higher completeness, while retaining uncertainty below perfect reporting. Underreporting rate and factor are exact complement/reciprocal transforms of the same reporting-rate quantiles.

For the 2026-09-13 cohort, delay fractions represent recoverable right-truncation only, distinct from permanent undercount. DRC has larger and slower residual delay than Uganda; cases are assigned more delay than deaths. Each late-report increment is subtracted quantile-wise from the initial unreported fraction, producing the residual rows exactly.

## Consistency checks

The generated files have 32 numbers rows, 80 turning-point rows, 80 spread rows, 12 present-state underreporting rows, and 36 late-reporting rows. Automated checks confirm date alignment, Sunday endpoints, count quantile ordering, nonnegative integers, cumulative-anchor/running-sum identities, turning-point complements and death bounds, spillover monotonicity and product aggregation, reporting-rate transforms, and all late-reporting residual identities.
