# DRC Bundibugyo Ebola outbreak: reconciled forecast set

## Scope, evidence, and safety boundary

This is a non-actionable, population-level surveillance forecast for reported confirmed counts, turning-point probabilities, cross-border reporting risk, present-state reporting completeness, and recent-week reporting delay. The information cutoff is **2026-11-10T06:09:12Z** and the forecast date is **2026-11-10**. I used only repository material published or represented at or before that cutoff. Mixed-content sources were used only for high-level epidemiological, surveillance, mobility, access, and response findings; operational biological, diagnostic, treatment, laboratory, or protocol-like material was excluded.

Files read and reused across the five outputs were:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` for the national count reference and provenance caveat;
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` for the Uganda importation precedent;
- the newest repository summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{acceptance,effectiveness,other_findings}_summary.json`;
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, and the short-trip destination ranking file under `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/`;
- the mounted prior `reasoning/2026-11-03_all-forecast.md` and its five CSVs under `prior_forecasts/all/`.

The current qualitative summaries add relevant uncertainty rather than a new numerical count series: an early-November security event caused high-risk contacts under observation in Beni to flee temporarily; a 6 November summary records a 544-record vaccination-data discrepancy and the 7 November summary describes declining reporting completeness across six health zones; and a 7 November facility assessment identifies gaps in triage, emergency capacity, protective supplies, staffing, and follow-up in Musienene. Repository web-research summaries also contain unresolved reports about Beni patient-census classification and community deaths; I do not use their unverified raw tallies. These are reporting and access signals, not evidence for operational instructions.

## Shared frame

The latest DRC row on or before the cutoff carrying either requested cumulative metric is **2026-11-07**. The national series gives:

- cases: **10,920**;
- deaths: **5,323**.

These are the anchors used in every applicable CSV. The metadata says the 7 November values were a fallback from INSP report 177; the combined processed series is nevertheless the required reference series, so I use it and retain the provenance caveat.

The first four Sundays strictly after 10 November are **2026-11-15, 2026-11-22, 2026-11-29, and 2026-12-06**. Their `days_from_anchor` values are **8, 15, 22, and 29**. The late-reporting cohort week ends on the latest Sunday on or before the forecast date, **2026-11-08**. The shared neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**.

The current count arithmetic is:

- cases: 10,920 - 10,467 = **453** reported increases from 31 October to 7 November; the immediately preceding comparable seven-day increase was 10,467 - 9,964 = **503**;
- deaths: 5,323 - 5,103 = **220** over the same dates, versus 5,103 - 4,841 = **262** in the preceding comparable interval;
- the available case steps from 3 to 7 November are 73, 62, 75, and 42, while 2 and 8 November are absent; the death series has additional missing-date/truncation uncertainty;
- the cumulative reported death-to-case ratio at the anchor is 5,323 / 10,920, approximately **0.487**. This is a surveillance ratio, not a fatality estimate.

## 1. Reported numbers

The output is `forecasts/all/numbers/2026-11-10.csv`. I used a positively correlated hand-specified joint notification scenario: a high continued-flow band, a broad near-flat/plateau band, a gradual peak-decline band, and a smaller adverse rebound or backlog-clearance band. Median ascertainment is held stable over the window; explicit recent backfill is represented in the notification paths, not by changing the historical anchor. The pharmaceutical and other intervention summaries support ongoing vaccination/response and community-engagement activity as capable of gradual moderation in some paths, but they do not support a quantified immediate step-change in reported cases or deaths. Current access, security, staffing, and data-completeness signals keep the plateau and adverse paths material.

The bridge medians are calculated from the latest seven-day rates. For cases, 453 / 7 x 8 = **517.7**, rounded to **520**. For deaths, 220 / 7 x 8 = **251.4**; I use **255** because the missing death dates and pending reporting make the bridge less certain. Later median new counts are **470, 430, 390** for cases and **255, 215, 200** for deaths. Thus median cumulative paths are:

| metric | anchor | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|---:|
| cases | 10,920 | 11,440 | 11,910 | 12,340 | 12,730 |
| deaths | 5,323 | 5,578 | 5,813 | 6,028 | 6,228 |

For traceability, the 19-value vectors in the number rows are in the header order `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90`. The new-count vectors written are:

```text
cases +1:   280,330,370,410,450,480,500,510,515,520,545,580,630,700,790,900,1030,1200,1450
cases +2:   200,250,290,330,370,400,420,440,450,470,495,530,580,650,740,850,990,1150,1300
cases +3:   150,200,240,280,320,350,370,390,410,430,455,490,540,610,700,820,960,1110,1250
cases +4:   110,160,200,240,270,300,330,350,370,390,415,450,500,570,660,780,920,1060,1200
deaths +1:  135,165,185,210,225,240,250,253,254,255,270,295,330,380,440,520,620,760,950
deaths +2:  100,135,170,200,220,230,240,245,250,255,275,300,340,390,460,550,660,800,1000
deaths +3:  75,105,135,160,180,195,205,210,215,215,235,260,300,350,420,510,620,760,950
deaths +4:  60,90,120,145,165,180,185,190,195,200,220,245,285,335,405,495,600,740,900
```

At +1, cumulative values are the anchor plus the corresponding new vector, for example 10,920 + 520 = **11,440** and 5,323 + 255 = **5,578** at the median, and 10,920 + 280 = **11,200** at the case `lo90`. The later cumulative vectors in the CSV are read from the same correlated paths, not formed by adding marginal quantiles. They are non-decreasing over time and no lower than the anchor. Interval widths stay broad and become more right-skewed because the adverse paths can accumulate reporting backlog, while the count process is bounded below by zero; the later marginal cumulative quantiles therefore need not equal sums of the displayed new-count quantiles.

## 2. Turning points

The output is `forecasts/all/turning_points/2026-11-10.csv`. The reference is the reported weekly flow, not cumulative counts. Cases have moved from 503 in the preceding comparable week to 453 most recently; deaths moved from 262 to 220, but death timing is less reliable because of missing rows. I therefore describe cases as high but somewhat softer and near-flat, and deaths as high with a larger timing/backfill uncertainty.

Each joint notification path is classified at its endpoint against its own current flow: `continued_trend` preserves the current high-flow regime; `plateau` is a near-zero net endpoint change; `peak_decline` is a sustained lower endpoint after a peak; and `reacceleration` is a net rebound. An up-then-down path is classified by its endpoint as plateau, as required. The path weights used for cases by horizon are `(continued, plateau, peak_decline, reacceleration)` = **(.42,.28,.20,.10), (.39,.26,.23,.12), (.36,.24,.26,.14), (.33,.24,.29,.14)**. The resulting `any_substantial_change` values are .58, .61, .64, and .67. For deaths the weights are **(.40,.26,.20,.14), (.36,.25,.24,.15), (.33,.24,.27,.16), (.30,.24,.29,.17)**, giving .60, .64, .67, and .70. Thus every row follows `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`; the probabilities are not inferred from the cumulative curve or from a single median path.

## 3. Cross-border spillover

The output is `forecasts/all/spread/2026-11-10.csv`. The event is a country reporting at least one officially confirmed BDBV case after the cutoff and by the horizon; `local_transmission` is the subset with at least one confirmed case acquired within that country. These are not infection probabilities.

The Uganda numerical files record **20** cumulative confirmed cases, **2** deaths, **15** imported cases, and **5** local cases, with no new case after the 21 June entry through the 28 July file entry. This is an importation precedent, not current transmission. The mobility README and passenger table record seven Uganda-facing points of entry with **4,357 mean daily passengers** and **30,500 mean weekly passengers** in the static source snapshot; the README warns that this is neither a complete crossing inventory nor a current time series. I use it only to rank risk. The short-trip ranking places Ituri locations including Lita, Nizi, Bambu, Kilo, Nyankunde, Tchomia, Mahagi, and Aru prominently, and also includes Beni, Mutwanga, and other North Kivu locations. No comparable current neighbour-specific movement or preparedness measure is available for the other eight countries.

The spread summary records active late-period DRC episodes in Mahagi, Yakoma, and Wapinda. Mahagi is especially relevant to Uganda; Yakoma/Wapinda increase the Central African Republic-side concern. The sustained DRC case/death flow in the Numbers and Turning Points outputs supplies the common source for all hazards. Uganda receives the largest country risk, followed by South Sudan and the eastern-corridor neighbours; Angola and Zambia remain lowest. Local transmission is kept below importation for every country.

The country probability vectors, by horizon +1 to +4, are:

```text
Angola:                  imported .003,.006,.010,.014   local .001,.002,.003,.005
Burundi:                 imported .011,.021,.032,.043   local .003,.006,.010,.016
Central African Republic:imported .013,.025,.038,.050   local .005,.009,.014,.020
Republic of the Congo:   imported .009,.018,.027,.038   local .003,.006,.010,.014
Rwanda:                  imported .013,.025,.038,.052   local .004,.008,.013,.019
South Sudan:             imported .028,.055,.083,.110   local .009,.018,.028,.040
Tanzania:                imported .010,.020,.030,.042   local .003,.006,.010,.015
Uganda:                  imported .070,.135,.200,.265   local .030,.060,.095,.130
Zambia:                  imported .004,.008,.012,.018   local .001,.003,.005,.008
ANY_NEIGHBOUR:           imported .125,.205,.325,.445   local .055,.100,.155,.210
```

`ANY_NEIGHBOUR` uses a correlated common-source mixture: DRC incidence, cross-border exposure, and surveillance conditions move together, while country-specific opportunities are only partly independent. This avoids multiplying nine independent opportunities. The imported-country sums are .161, .313, .470, and .632; the ANY values .125, .205, .325, and .445 are at least the largest country probabilities (.070, .135, .200, .265) and no greater than those sums. The local sums are .059, .118, .188, and .267; .055, .100, .155, and .210 satisfy the corresponding max/sum bounds. Preparedness and control outside the DRC-facing evidence cannot be assessed quantitatively and is represented by wider judgment rather than asserted as observed.

## 4. Present-state underreporting

The output is `forecasts/all/underreporting/2026-11-10.csv`. This is the share of true onset/date-of-death events that will never be reported as confirmed by the anchor; pending reports belong in the next section. Signals supporting incomplete ascertainment include the original delayed detection, community-access and care-seeking barriers, response interruptions, unresolved community-death reports, the current data-completeness warnings, and the health-system gaps summarized above. The observed cumulative ratio 5,323 / 10,920 = approximately .487 is allowed as a consistency check but is not treated as a direct completeness estimator: there is no representative serosurvey, complete onset/death line list, or national all-cause mortality denominator in the repository. Suspected-case testing gaps and contact-follow-up completeness cannot be quantified from the frozen files.

I use one reporting-rate distribution per metric. The reporting-rate medians are **.360 for cases** and **.500 for deaths**, slightly below the prior .380 and .520 because of the new completeness warnings. Cases remain more under-ascertained than deaths in this surveillance frame. The exact reporting-rate vectors are the rows in the CSV; the case endpoints are .120--.680 and the death endpoints .190--.790. The transforms are hand-applied to the same ordered distribution:

- cases at the median: `1 - .360 = .640`, and `1 / .360 = 2.78`;
- deaths at the median: `1 - .500 = .500`, and `1 / .500 = 2.00`;
- case reporting bounds .120--.680 map to underreporting .320--.880 and factor 1.47--8.33 after reversing the quantile sides;
- death reporting bounds .190--.790 map to underreporting .210--.810 and factor 1.27--5.26.

All intermediate CSV values are the same monotone transforms, rounded to three decimals for rates and two decimals for factors; no quantity was independently fitted.

## 5. Recent-week late reporting

The output is `forecasts/all/future_underreporting/2026-11-10.csv`. The cohort is events by onset/date of death in the seven days ending **2026-11-08** that will eventually be confirmed. The current series has no 2 or 8 November row and the death series has additional missing-date uncertainty, so I raise the median initially unreported share to **.460 for cases** and **.380 for deaths**. These are recoverable reports only; permanently never-reported events are reserved for Section 4.

I used front-loaded but heavy-tailed delay scenarios. The median case partition is `.460` initially unreported, then `.215, .120, .065, .030` reported in weeks +1 to +4, leaving `.030` after +4; the median death partition is `.380` initially, then `.180, .100, .050, .025`, leaving `.025`. On each underlying scenario path the exact identity is enforced:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k = unreported_this_week - sum(late_report_+1 through +k)`. The displayed marginal quantiles may not satisfy the identity exactly because quantiles of a joint distribution do not add; the CSV does preserve [0,1] bounds and non-increasing residuals at every quantile level. For example, the median case residuals are .245, .125, .060, .030 and the median death residuals are .200, .100, .050, .025. The upper tails retain a dragged-backlog possibility rather than assuming immediate laboratory/report catch-up. There is no national empirical delay curve in the repository, so the shape and metric difference are judgmental and explicitly uncertain.

Combining the late-report residuals with the present reporting-rate medians gives the implied share of a comparable true cohort ever reported by +k as `reporting_rate x (1 - still_unreported_+k)`. For cases, using residuals .245/.125/.060/.030 gives approximately **.272/.315/.338/.349** at +1/+2/+3/+4; for deaths, using .200/.100/.050/.025 gives **.400/.450/.475/.488**. At horizon 0 the corresponding shares are .360 x (1-.460) = **.194** for cases and .500 x (1-.380) = **.310** for deaths. These are plausible as a delay layer over permanent underreporting: they do not treat the missing current rows as never-reported events.

## Cross-deliverable reconciliation

Numbers and turning points use the same correlated notification scenarios. The turning-point probabilities are path-weight sums from the four flow regimes, and are therefore probabilities about new reported cases/deaths rather than cumulative counts. Numbers target confirmed reports; stable median ascertainment is assumed, while delayed reports and backlog release are included in the reported-flow paths. The separate case and death reporting-rate distributions preserve different ascertainment and the roughly one-half observed death-to-case increment without forcing equal completeness.

Late reporting and underreporting partition missingness into two non-overlapping pieces: the former is a report that eventually arrives after the current week, and the latter never arrives as a confirmed report by the anchor. Late reports in the +1 bridge and later weekly intervals are included in the Numbers paths, so the recent dip is interpreted partly as right truncation rather than an automatic transmission decline. Spillover uses the same 10,920/5,323 anchor, the same sustained-but-softer DRC flow, and the same adverse/rebound tail; Mahagi, Yakoma, Wapinda, Uganda's historical cases, the static Uganda-border passenger exposure, and the short-trip ranking determine the geographic ordering.

The prior 3 November forecast anchored on 31 October at 10,467 cases and 5,103 deaths. Its cumulative +1 medians for 8 November were 11,037 cases and 5,403 deaths; the available new anchor on 7 November is 10,920 and 5,323, respectively. The next-horizon comparison is more direct: the prior +2 medians for 15 November were 11,535 cases and 5,665 deaths, versus this forecast's 11,440 and 5,578. I shifted the central flow down after the observed 453/220 recent increases, widened the right tails for the current data gaps and disruption signals, lowered present reporting-rate medians, raised the initially unreported cohort shares, and modestly raised neighbour risks near active eastern/northern corridors. The prior's central story of sustained high notification with gradual moderation is retained.

## Manual self-check

- `numbers/2026-11-10.csv`: 16 data rows; +1 cumulative is anchor plus +1 new at every displayed quantile; cumulative values are non-decreasing and at least the anchor; all vectors are non-negative and ordered.
- `turning_points/2026-11-10.csv`: 40 data rows; each continuation plus any-change pair is 1.00, and any-change is the sum of the three named change regimes; probabilities are for new flows.
- `spread/2026-11-10.csv`: 80 data rows; country probabilities are cumulative and non-decreasing, local is never above imported, and the ANY rows satisfy max/sum bounds under the stated dependence assumption.
- `underreporting/2026-11-10.csv`: 6 data rows; all quantities are transforms of the one reporting-rate distribution with reversed bounds where required.
- `future_underreporting/2026-11-10.csv`: 18 data rows; fractions are within [0,1], residuals are non-increasing and no larger than the initial unreported vector at each displayed quantile; exact partition identities are enforced on underlying scenarios.

All five headers match the requested contracts, and the shared forecast date, anchor date, horizon dates, and days-from-anchor are identical wherever required. All calculations and checks in this note were done by hand; no script or code was used to calculate forecast values or intermediate quantities.
