# Reconciled full forecast set — 3 August 2026

**Issue time:** 2026-08-03T14:42:20Z. **Frozen source commit:**
`81c55f87c85c782fa63c2a8875e43b2a1ddbf311`. This is a four-week forecast
of **reported, confirmed** cases and deaths. It does not substitute suspected,
probable, retrospectively inferred, or modelled true infections for the
reported-confirmed outcome. `reasoning/2026-07-28_all-forecast-full.md` and
the mounted `prior_forecasts/all/` files were read as calibration references;
neither was copied. `tmp/generate_all_forecasts.py` is the reproducible
deterministic scenario calculation and validator; it writes only the five
requested outputs.

## Evidence, sources, and shared frame

The numerical anchors come only from frozen repository data. The final row of
`data/processed/DRC_numerical_data_daily.csv` is the 1 August INSP report:
**3,748 confirmed cases and 1,657 confirmed deaths**. The accompanying
metadata records its [INSP SitRep 79 PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf)
and [INSP report page](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) (both
dated 1 August 2026; accessed from the frozen run on 3 August). The 25 July to
1 August data increment is 548 cases and 252 deaths; the prior seven observed
days (18--25 July) had 856 and 475, respectively. Thus the latest week is
lower but is not read as a clean biological downturn: the DRC series has
missing report days, large confirmation steps, and contemporaneous reports of
record reconciliation and laboratory/data inconsistencies.

`data/processed/uganda/numerical_data_uganda_cases.csv`,
`numerical_data_uganda_numerical_values.csv`, and its metadata contain the
frozen Uganda dashboard snapshot dated 28 July: **20 confirmed cases and 2
deaths**, 15 imported and five local cases, zero current admissions, and 821
contacts completing follow-up. The repository provides the local snapshot and
its date but does not retain a public dashboard URL; no web count was used to
replace it. Uganda remains in the affected set because the contained chain had
not completed its 42-day closure period. The active countries are therefore
**DRC; Uganda**. Recovered medevac-only locations are excluded.

I read `data/{context,spread,npi,pharma}-summaries/`, all four named
`data/web_research/*_summary.json` files, and the mobility review. The 1
August DRC evidence records 80.1% national contact follow-up (below the 95%
operational target), missing usable data in several Ituri zones, incomplete
laboratory/data integration, refusals of referral and post-mortem sampling,
insecurity, and facility/IPC capacity deficits. It also records continued
active cases in Bunia, Nizi, Rwampara, Fataki, Mahagi and other zones; these
support ongoing growth risk. Counterweights are active screening, contact
follow-up, isolation, laboratory decentralisation and safe-burial activity.
No BDBV vaccine or therapeutic with in-window population efficacy is assumed:
the repository describes trials/preparation, not an efficacy-driven deployment.

The mobility input was used as a structural exposure prior, not a flow time
series. `README_bdbv2026_mobility_data.md` and the processed PoE vector show
seven Uganda-border PoEs with 4,357 mean daily/30,500 weekly passengers,
including high-volume Kamango and Mutwanga crossings. Their source is the
[Imperial MRC GIDA report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/)
(18 May 2026), explicitly a static partial border measure. It must not be
misread as current DRC departures or all crossings.

External reading informed method choices only, not outbreak totals: a real-time
[Ebola nowcasting/forecasting study](https://www.sciencedirect.com/science/article/pii/S1755436519300234)
(2019; accessed 3 August 2026) motivates separating changing reporting delay
from incidence; CDC's [nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)
(accessed 3 August 2026) describes estimating delay from dated snapshots; and
the [reporting-delay best-practices paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11516000/)
(2024; accessed 3 August 2026) warns that unadjusted real-time delays are
right-truncated. The historical BDBV severity check is WHO's [2026 disease
outbreak news](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606)
(17 July 2026; accessed 3 August), which reports 30% and 50% CFRs for the prior
Uganda and DRC BDBV outbreaks. These are benchmarks, not outside outbreak
observations.

`forecast_date` is **2026-08-03**. The Sunday horizons are **9, 16, 23 and 30
August**. DRC's country anchor date is 1 August, so offsets are **8, 15, 22,
29 days**; Uganda's is 28 July, so offsets are **12, 19, 26, 33 days**. The
late-reporting cohort is Sunday **2 August**. The joint spread file necessarily
has one source-frame anchor and uses the newest DRC anchor (1 August) and its
offsets; country rows retain their own anchor dates identically in every file
where they occur. The neighbour set is **Republic of the Congo, Central African
Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**.

## Numbers

DRC's central weekly reported-case path is **1,000, 1,150, 1,300, 1,450**, or
cumulative medians **4,748, 5,898, 7,198, 8,648**. It is a damped,
backlog-aware return toward the late-July high reporting regime, not a direct
exponential fit to the latest partial/revised week. Its +4 90% cumulative-case
range is **5,648--14,648**, with the interval applied to the increment before
adding the anchor. The broad upper fan accommodates continuing geographic
expansion, data harmonisation and incomplete detection; the lower fan retains
the possibility that response work and the recent apparent slowing represent a
real plateau.

The DRC death median is **430, 500, 570, 630** each week (cumulative
**2,087, 2,587, 3,157, 3,787**), lagged conceptually from cases but recorded by
reporting week. The median four-week incremental reported CFR is
`2,130 / 4,900 = 43.5%`, close to the anchor reported CFR
`1,657 / 3,748 = 44.2%`; comparable fan endpoints keep death increments in a
roughly 40--45% case-increment band. Uganda's medians remain zero weekly new
cases/deaths and 20/2 cumulatively, but its +4 90% upper tails reach 45 cases
and 12 deaths, deliberately avoiding an artificial zero-risk tail.

## Turning points

The exclusive endpoint regimes compare the end-of-horizon reporting regime
with the current high, noisy DRC growth regime, not with the highest daily
confirmation step. DRC case continued-trend probabilities are
**0.57/0.52/0.49/0.46** at +1..+4; reacceleration is
**0.20/0.23/0.25/0.27**, plateau **0.14** throughout, and peak/decline
**0.09/0.11/0.12/0.13**. Consequently, the growing numbers path has
continued/reacceleration as its dominant mass while retaining a meaningful
response-driven or artefactual slowing alternative. DRC death
any-substantial-change is **0.38/0.43/0.46/0.49**, never above the matching
case value **0.43/0.48/0.51/0.54**.

Uganda's silent contained chain has case continued-trend probability
**0.67/0.62/0.58/0.54**; reacceleration grows **0.14 to 0.23** with exposure
time, but remains a minority outcome. Its death change mass is
**0.26/0.30/0.34/0.38**, always no greater than its paired case mass. All
probabilities are interior, rounded to two decimals, and each
`any_substantial_change` is exactly the sum of the three non-continuation
regimes.

## Cross-border spillover

The values are cumulative probabilities of at least one **confirmed** imported
case, and of at least one onward generation after importation. I combined the
active DRC border-adjacent spread, the realized DRC-to-Uganda precedent, the
static PoE/mobility corridors, and surveillance/readiness as a reducing but not
eliminating modifier. This is an evidence-informed structural prior rather than
a claim that a named country's flows were directly measured. South Sudan is
highest at +4 importation **0.270**, followed by Kenya **0.220**, Tanzania
**0.140**, Rwanda **0.130**, CAR **0.120**, and Burundi **0.110**; local
transmission remains lower everywhere (South Sudan **0.075**, Kenya **0.060**).

For each event and horizon `ANY_NEIGHBOUR = 1 - product(1-p_country)` before
rounding. Its importation path is **0.311, 0.499, 0.629, 0.716** and its local
transmission path **0.078, 0.143, 0.207, 0.259**. Thus each aggregate is
non-decreasing, above the maximum country probability and below the country
sum.

## Present underreporting and late reporting

The DRC case reporting-rate distribution is median **0.380** (90%
**0.200--0.600**): underreporting **0.620** and factor **2.63**. It synthesizes
the repository's captured two-to-four-times scale signal with unmonitored
contacts, access/trust/referral and post-mortem barriers, incomplete lab/data
systems, and community-death/burial-data gaps. Death reporting is better:
median rate **0.560** (90% **0.320--0.800**), factor **1.79**. The reporting
rate ratio yields an implied true-CFR diagnostic of
`0.442 × 0.380 / 0.560 = 0.300`, coherent with (but not fitted to) the WHO
historical BDBV range. Uganda's rates are higher and its factors lower for both
metrics: cases **0.820 / 1.22** and deaths **0.880 / 1.14** (rate/factor
medians), so Uganda's underreporting is no worse than DRC's.

For the 2 August cohort, DRC cases are currently 0.800 unreported at the
median; incremental recoverable reporting over +1..+4 is
**0.055, 0.030, 0.020, 0.015**, leaving **0.680**. DRC deaths are
0.680 initially unreported and retain 0.510 at +4. These residuals are the
same order as, and above, the corresponding permanent underreporting medians
(0.620 and 0.440), preventing backfill from being double counted as permanent
omission. Uganda's corresponding case/death residuals are 0.200/0.130 after
four weeks, lower but intentionally broad because its snapshot is stale.

## Reconciliation and validation

The DRC numbers fan is wide near term because the late-reporting nowcast is
large; its central rise is matched by continued/reacceleration dominance rather
than by an imposed peak. Its four-week reported-CFR path and higher death
ascertainment jointly yield the 30% implied true-CFR diagnostic, so the
case/death and underreporting stories do not conflict. Uganda's zero central
incidence matches continued silence, while positive tails and increasing
reacceleration retain it as a source country in the spillover calculation.
The same active-border hotspots and growing DRC upper regime set the South
Sudan/Kenya-led importation ranking; readiness ensures local transmission stays
below importation.

Running `python tmp/generate_all_forecasts.py` validated all requested file
shapes (32 numbers, 80 turning-point, 80 spread, 12 present-underreporting,
and 36 late-reporting rows), ordered intervals, non-negative integer counts,
exact cumulative-increment arithmetic, regime complements/sums and death
constraint, spillover monotonicity/aggregate bounds, reporting-rate transforms,
and every late-cohort identity/residual monotonicity. All emitted CSV headers,
dates, Sunday horizon dates, source-country labels, and country-specific shared
anchors are generated from the single frame above.
