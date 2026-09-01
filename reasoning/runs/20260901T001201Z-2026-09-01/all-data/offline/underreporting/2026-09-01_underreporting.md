# 2026-09-01 underreporting nowcast — 2026 Bundibugyo outbreak

## Scope and anchor

- **Forecast date:** 2026-09-01 (the supplied UTC run date).
- **Quantity estimated:** permanent non-ascertainment as of each country's count anchor. This is a present-state nowcast, not a forecast of future infections, deaths, spillover, or ordinary reporting-delay/backfill.
- **Included countries:** DRC and Uganda, as directed in the task. DRC has ongoing reported transmission. Uganda is retained for the documented cross-border episode specified in scope, although its last dashboard snapshot and the qualitative evidence say it was declared Ebola-free on 2026-07-28; this estimate is therefore tied to its final reported national episode total, not a prediction of re-introduction.
- **Excluded countries:** France and Germany. `data/spread-summaries/spread_summary.json` identifies these as imported/medevac episodes without national onward transmission, so they are not country transmission episodes for this nowcast.

### Count anchors and arithmetic

- **DRC — 2026-08-28:** `data/processed/DRC_numerical_data_daily.csv` reports **5,945 confirmed cases** and **2,862 confirmed deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` identifies both authoritative national series as latest on that date with those values. Later rows (29–30 August) contain implausible regressions in a cumulative series, so are not a reliable joint anchor. Observed confirmed-count CFR: `2,862 / 5,945 = 0.48141`, or **48.1%**.
- **Uganda — 2026-07-28:** `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` give **20 confirmed cases** and **2 deaths** in the latest dashboard snapshot; `data/processed/uganda/numerical_data_uganda_cases.csv` has no later case. Observed confirmed-count CFR: `2 / 20 = 0.10000`, or **10.0%**.

## Evidence reviewed

I read the newest available numerical series and metadata, `data/{context,spread,npi,pharma}-summaries/*_summary.json`, `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`, `data/raw/bdbv2026_mobility_data/manifest.json`, the mobility description `data/processed/README_bdbv2026_mobility_data.md`, its cross-border README and processed PoE vector, and the prior `reasoning/2026-08-25_underreporting.md` and `prior_forecasts/underreporting/2026-08-25.csv` for comparison only. The NPI and pharma summaries document response activity and expansion but supply no defensible permanent-ascertainment denominator, so no intervention-activity count was converted into a reporting rate.

The mobility material is deliberately only a residual-uncertainty signal: its seven Uganda-bound PoEs total `448 + 566 + 131 + 264 + 1,308 + 593 + 1,047 = 4,357` mean daily passengers, but it is a static, incomplete, Uganda-entry extract with an unknown averaging window. It is not an exhaustive cross-border denominator.

The applied external benchmark is present in-repository: `data/web_research/flexible_summary.json` cites a historical BDBV CFR range of **25–51%** (and CDC corroboration of 25–50%). It is broad, historical and uncertain; it is used only as a coherence check, never as a mechanical ascertainment multiplier.

## Estimation method

For every country and metric I elicited a five-point distribution for the reporting rate, `r = reported / true`: the 5th, 25th, 50th, 75th and 95th percentiles. This is structured triangulation of incompatible surveillance signals, not a statistical pooling model. The CSV applies exactly the monotone transforms `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`; therefore their interval bounds reverse relative to `r`.

### DRC — cases

Signals, net direction and use:

1. `data/web_research/other_findings_summary.json` reports WHO statements that actual cases might exceed the official total by more than two-fold and, in a separate account, were **two to four times** official figures. This medium-confidence, direct scale signal anchors the central range rather than being treated as exact.
2. Contact detection is substantially incomplete. `data/context-summaries/context_summary.json` reports only about eight listed contacts per confirmed case versus an expected 40–60 and Africa CDC's **12–18%** actual-contact-tracing coverage estimate; its higher follow-up percentages are coverage of the listed denominator. The same source records 83.4% national follow-up on 22–23 August, falling to 80.9% on 24 August, with low Haut-Uélé/Bas-Uélé/North Kivu performance and multiple Ituri health zones missing data. `data/web_research/other_findings_summary.json` additionally records 60–70% (one account 80%) of new cases outside known contacts and nine in ten admissions at one Bunia centre not previously listed. These all lower case ascertainment.
3. `data/context-summaries/context_summary.json` documents intermittent surveillance in newly affected provinces, delayed/incomplete laboratory reporting and data integration, missing provincial reports, outstanding analyses, and weak access/transport and insecurity. Continued detection in newly affected places into late August (`data/spread-summaries/spread_summary.json`) means these gaps are pertinent to the 28-August anchor, not just early-outbreak history.
4. `data/web_research/acceptance_summary.json` documents mistrust, delayed care-seeking, reduced symptom reporting/contact participation and patients leaving facilities; it also records attacks on response teams through 29 August. These mechanisms preferentially leave non-presenting and less severe infections unconfirmed.
5. The observed 48.1% CFR lies within the repository-cited 25–51% historical range. It therefore does **not** identify a unique case multiplier; it merely rejects a central correction that would force an implausibly high corrected CFR after the paired death adjustment.

Combined reporting-rate percentiles: **[0.120, 0.180, 0.270, 0.380, 0.500]**. The median factor is `1 / 0.270 = 3.7037`, consistent with the central portion of the repository-cited two-to-four scale signal. Implied median corrected total for context only: `5,945 / 0.270 = 22,019` cases (rounded).

### DRC — deaths

Signals, net direction and use:

1. `data/context-summaries/context_summary.json` reports that about **60%** of confirmed deaths in the six weeks to 16 August occurred in the community; its daily examples are 63–71%, including 35/47 = **74.5%** in Ituri on 4 August. Community death is not identical to a missed death, but strongly increases the chance a death is never notified or confirmed.
2. The same file records unsafe-burial/notification risks: an unswabbed body removed by the community on 14–15 August, a body removed for town funeral ceremonies on 20 August, resistance to decontamination, and recent attacks interrupting a response team seeking to secure a body on 29 August. These lower permanent death ascertainment directly.
3. The national contact-list, laboratory, access, reporting and care-seeking gaps above apply to deaths too, while later confirmation/backfill is intentionally excluded. Deaths are more visible than non-fatal infections, so the distribution places their central reporting rate above the case rate.
4. Paired median coherence check: `(2,862 / 0.340) / (5,945 / 0.270) = 0.3823`, or **38.2%** corrected CFR, within the cited 25–51% historical range. This check does not fit the distribution to CFR.

Combined reporting-rate percentiles: **[0.160, 0.230, 0.340, 0.480, 0.600]**. Implied median corrected total for context only: `2,862 / 0.340 = 8,418` deaths (rounded).

### Uganda — cases

Signals, net direction and use:

1. The final dashboard snapshot has 20 cases: 15 imported, five local, 831 contacts listed and 821 completing follow-up, no active contact, 3,525 persons tested, 18 recoveries and two deaths (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).
2. `data/web_research/effectiveness_summary.json` reports the national declaration on 28 July that the episode was fully characterised and transmission interrupted; it also records early detection, contact follow-up and community cooperation as explanatory signals. These are strong evidence against a large permanent case deficit, though they are not proof of perfect ascertainment.
3. The residual lower tail reflects the very small episode, the DRC-border association and porous unofficial crossings noted in the same effectiveness summary. The static seven-PoE mobility extract is incomplete, so it prevents using border monitoring as evidence of 100% detection. The 10.0% observed CFR has only two deaths and is not a case-completeness multiplier.

Combined reporting-rate percentiles: **[0.620, 0.760, 0.870, 0.940, 0.980]**. Implied median corrected total for context only: `20 / 0.870 = 23` cases (rounded).

### Uganda — deaths

Deaths share the strong linkage, follow-up and declared-interruption signals, so the central reporting rate remains high. Yet two reported deaths make a permanent-death completeness inference intrinsically discrete; unidentified cross-border deaths outside detected chains cannot be ruled out by the partial mobility extract. The 10.0% observed CFR is therefore not mechanically transformed into a death or case multiplier.

Combined reporting-rate percentiles: **[0.500, 0.700, 0.860, 0.950, 0.990]**. Implied median corrected total for context only: `2 / 0.860 = 2.3` deaths.

## Output construction and self-check

`forecasts/underreporting/2026-09-01.csv` has the required header and 12 rows: six per included country, with no horizon column.

- DRC cases: `r = [0.120, 0.180, 0.270, 0.380, 0.500]`; median `1-r = 0.730`; median `1/r = 3.70`.
- DRC deaths: `r = [0.160, 0.230, 0.340, 0.480, 0.600]`; median `1-r = 0.660`; median `1/r = 2.94`.
- Uganda cases: `r = [0.620, 0.760, 0.870, 0.940, 0.980]`; median `1-r = 0.130`; median `1/r = 1.15`.
- Uganda deaths: `r = [0.500, 0.700, 0.860, 0.950, 0.990]`; median `1-r = 0.140`; median `1/r = 1.16`.

All output reporting rates are in `(0,1]`; all underreporting rates are in `[0,1)`; all factors are at least one. For each country-metric the median, 50% and 90% bounds are the same five reporting-rate points under exact monotone transforms (within output rounding), and every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`. The per-country distinction is evidence-based: DRC has unlisted contacts, incomplete new-province surveillance, access/mistrust and community-death/burial gaps, whereas Uganda's small cross-border episode had strong linkage and follow-up evidence. The death/case distinction is also evidence-based: DRC death notification is especially challenged by community deaths and unsafe burials but remains more visible than non-fatal disease; Uganda's two-death denominator retains a wider lower tail than its case estimate.

## Main uncertainty

The direct DRC two-to-four statement is a high-level reported estimate, not a matched capture–recapture study, and contact/death indicators have incompatible denominators. Geographic expansion and reporting interruptions can mix permanent non-ascertainment with late confirmation; the latter is deliberately excluded here. The historical CFR benchmark is broad and is used only as an uncertain coherence constraint.
