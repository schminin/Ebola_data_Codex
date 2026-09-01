# 2026-09-01 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope and anchors

- **Forecast date:** 2026-09-01 (the supplied UTC run date). This is a present-state estimate of permanent non-ascertainment at each count anchor, not a forecast of future infections, deaths, transmission, spillover, or ordinary reporting-delay backfill.
- **Included countries:** DRC and Uganda, as specified in the task. DRC has ongoing reported transmission: `data/processed/DRC_numerical_data_daily.csv` continues to 30 August and `data/spread-summaries/spread_summary.json` records active DRC health-zone episodes into late August. Uganda's latest national snapshot is an earlier final-episode snapshot; it is included because the task defines it as affected. Its row describes completeness of that reported cross-border episode, not ongoing Ugandan transmission.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` describes imported/medical-evacuation episodes without national onward transmission, so they are excluded.

### Reported-count arithmetic

1. **DRC — 2026-08-30:** `data/processed/DRC_numerical_data_daily.csv` reports 6,100 confirmed cases and 2,950 confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies these as the latest authoritative national series values on the same date. Observed CFR: `2,950 / 6,100 = 0.48361` = **48.4%**.
2. **Uganda — 2026-07-28:** `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives 20 confirmed cases and two deaths; `data/processed/uganda/numerical_data_uganda_cases.csv` has no later case, and its metadata gives that snapshot date. Observed CFR: `2 / 20 = 0.10000` = **10.0%**.

## Evidence read and method

I read the newest numerical series and metadata; the current `context`, `spread`, `npi`, and `pharma` summaries; `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`; the mobility manifest/description; the cross-border README/vector; and the mounted same-date prior reasoning/forecast for comparison only. The prior was not copied. NPI and pharmaceutical summaries supply response-activity context but no defensible permanent-ascertainment denominator, so no activity count was converted into completeness.

The mobility file is only a residual-uncertainty signal: its seven Uganda-bound points total `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357` mean daily passengers (`data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`). Its README says this is a static, incomplete Uganda-entry extract based on one to four sitrep observations per point, not an exhaustive crossing denominator. `data/processed/README_bdbv2026_mobility_data.md` likewise cautions against treating mobility products as exhaustive surveillance.

**Applied benchmark (uncertain and in-repository):** `data/web_research/flexible_summary.json` records historical BDBV CFR of **25–51%** (with 25–50% CDC corroboration). It is used only as a paired case/death coherence check, never as a mechanical multiplier.

For each country/metric I elicited a five-quantile reporting-rate distribution, `r = reported / true`: `[p05, p25, p50, p75, p95]`. This is structured triangulation of indicators with incompatible denominators, not a statistical pooling model. The CSV applies the exact monotone transforms `underreporting_rate = 1-r` and `underreporting_factor = 1/r`; their interval bounds reverse relative to `r`.

## Signals and estimates

### DRC cases

1. `data/web_research/other_findings_summary.json` records WHO-reported statements that actual cases might exceed official figures by more than twofold and, separately, be **two to four times** official figures. This is the direct central-scale signal, treated as uncertain.
2. That file and `data/web_research/effectiveness_summary.json` record about 97,000 expected contacts but only about 10,000 identified and 8,500 actively followed; 60–70% (another account 80%) of new cases were outside known contacts. DRC lists about 10 contacts per patient versus more than 40 in Uganda, and nine in ten admissions at a Bunia centre were not on prior lists. The denominators differ, so these widen uncertainty but all point to missed cases.
3. `data/context-summaries/context_summary.json` records intermittent/missing provincial alert, contact, laboratory and point-of-entry reporting; delayed harmonisation; and insecurity/access constraints. It explicitly says the Tshopo gaps limit a reliable epidemiological picture. `data/spread-summaries/spread_summary.json` records ongoing new affected locations near the anchor.
4. `data/web_research/acceptance_summary.json` records mistrust, delayed/absent symptom reporting and care-seeking, reduced tracing participation, and people avoiding or leaving facilities. These mechanisms particularly reduce confirmation of non-presenting and less severe infection.
5. The 48.4% observed CFR is within the 25–51% historical range and cannot identify a unique case multiplier.

Combined reporting-rate quantiles: **[0.120, 0.180, 0.270, 0.380, 0.500]**. Median factor: `1 / 0.270 = 3.7037`, or **3.70**. Implied median corrected total, for context only: `6,100 / 0.270 = 22,593` cases.

### DRC deaths

1. `data/web_research/flexible_summary.json` records an AFRO statement that approximately two-thirds of deaths occurred in communities among people who never reached a health facility; `data/web_research/acceptance_summary.json` independently records more than 60% in the community. Community death is not identical to missed death but increases the permanent non-notification/confirmation risk.
2. `data/web_research/acceptance_summary.json` records resistance to safe-burial teams. `data/context-summaries/context_summary.json` records insecurity affecting death-response activity and explicitly links it with delayed confirmation and under-estimation; `data/web_research/other_findings_summary.json` records a 29 August attack on a funeral-response team. These signals lower death ascertainment.
3. The DRC contact, access, data-harmonisation and care-seeking gaps also apply to deaths. Deaths are nevertheless more visible than non-fatal infections, so central death reporting is above central case reporting.
4. Paired median coherence: `(2,950 / 0.340) / (6,100 / 0.270) = 8,676.47 / 22,592.59 = 0.38405` = **38.4%**, within the historical 25–51% band. This is a check, not a fitted target.

Combined reporting-rate quantiles: **[0.160, 0.230, 0.340, 0.480, 0.600]**. Implied median corrected total: `2,950 / 0.340 = 8,676` deaths.

### Uganda cases

1. The final snapshot reports 20 cases (15 imported, five local), 831 contacts listed, 821 completing follow-up, zero active contacts, 3,525 persons tested, 18 recoveries and two deaths (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).
2. `data/web_research/effectiveness_summary.json` records the 28 July declaration that the episode was fully characterised and transmission interrupted, with early detection, follow-up, strengthened surveillance and community cooperation. These argue against a large permanent deficit, but do not establish perfect ascertainment.
3. The lower tail remains because the episode is small, porous unofficial crossings are documented, and the seven-point mobility extract is incomplete. The 10.0% observed CFR has only two deaths and is not a case multiplier.

Combined reporting-rate quantiles: **[0.620, 0.760, 0.870, 0.940, 0.980]**. Implied median corrected total: `20 / 0.870 = 23` cases (rounded).

### Uganda deaths

Deaths share the strong linkage, follow-up and interruption signals, hence a high central rate. But a two-death denominator is intrinsically discrete, and deaths outside detected cross-border chains cannot be excluded by an incomplete points-of-entry extract. The observed CFR is therefore not mechanically transformed into a multiplier.

Combined reporting-rate quantiles: **[0.500, 0.700, 0.860, 0.950, 0.990]**. Implied median corrected total: `2 / 0.860 = 2.3` deaths.

## Self-check and uncertainty

`forecasts/underreporting/2026-09-01.csv` has the requested header, no horizon columns, and 12 rows: six per country. Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least one. For every country-metric the five reporting quantiles were transformed through `1-r` and `1/r` with reversed bounds; e.g., DRC cases median 0.270 becomes 0.730 and 3.70, and p95 reporting 0.500 becomes p05 underreporting 0.500 and 2.00. Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.

The direct DRC two-to-four statement is high-level rather than capture–recapture evidence, and contact/community-death measures have incompatible denominators. Geographic expansion, reporting interruptions and data reconciliation can mix permanent non-ascertainment with late confirmation; this nowcast intentionally estimates only the former. The historical CFR benchmark is broad and serves solely as an uncertain coherence constraint.
