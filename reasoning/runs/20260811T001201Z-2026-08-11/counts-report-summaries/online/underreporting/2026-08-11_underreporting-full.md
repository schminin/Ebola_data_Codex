# Current permanent-underreporting nowcast — 2026-08-11

## Scope and anchor

This is a present-state estimate of the portion of infections and deaths that will
never enter the confirmed national totals. It is **not** a projection of future
counts and does not add an allowance for ordinary publication lag, retrospective
reclassification, or forthcoming backfill.

The forecast date is 2026-08-11 (the pipeline issue time is 2026-08-11T06:55:07Z).
I included DRC and Uganda, as required by the task scope. I excluded France and
Germany: the spread summary describes them as medical-evacuation/imported episodes,
not countries with established ongoing local transmission. The repository also
states that Uganda declared its May–June episode over on 2026-07-28; its inclusion
here therefore estimates the permanent undercount in that recent cross-border
episode, not ongoing Ugandan transmission.

| Country | Anchor date | Reported confirmed cases | Reported confirmed deaths | Source |
|---|---:|---:|---:|---|
| DRC | 2026-08-08 | 4,209 | 1,916 | `data/processed/DRC_numerical_data_daily.csv`, latest complete case/death row; source metadata identify the underlying national INSP series |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, national dashboard snapshot |

The DRC's 6–7 August rows are incomplete/revised, but the 8 August row contains
both requested cumulative outcomes and is the newest usable matching-date pair.
The country-specific anchors are intentional: Uganda's dashboard is last current
at 28 July, whereas the DRC numerical series is current at 8 August.

## Method and benchmark

For each country and outcome I model the permanent reporting rate `r = reported /
true` as a logit-normal distribution: `logit(r) ~ Normal(logit(m), s^2)`. The
reported median `m` is a transparent, correlated-evidence synthesis; evidence
streams were **not** treated as independent samples. The central 90% interval is
the 5th–95th percentile of that distribution. The distribution is then transformed
without re-fitting: underreporting rate is `1-r` and underreporting factor is `1/r`.

The external methodological guardrail is the warning that population CFRs must
account for outcome delay and country-specific relative case/death underreporting;
they cannot identify absolute ascertainment when case and death capture differ
([Atkins et al., BMJ 2015](https://www.bmj.com/content/350/bmj.h1115)). This is
also consistent with Ebola work that used community-burial data to infer varying
case ascertainment rather than treating reported cases as complete
([Dalziel et al., *PLOS NTD* 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806896/)).

The applied CFR benchmark is deliberately broad: WHO reports an average Ebola CFR
around 50%, with past-outbreak values from 25% to 90%, and explicitly includes
Bundibugyo virus among the large-outbreak-causing viruses
([WHO Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease)).
It is a plausibility check, not a species-, treatment-, or setting-specific fixed
true CFR and not a direct multiplier.

## Signal synthesis and arithmetic

### DRC — cases

Observed confirmed CFR is `1,916 / 4,209 = 0.455`. The median-corrected CFR is
`(1,916 / 0.650) / (4,209 / 0.600) = 0.421`, within WHO's broad 25–90% historical
range. Thus the CFR signal is neutral-to-weak: the apparent CFR is not elevated
relative to a 50% generic reference, so it does not itself support a large
missed-mild-case multiplier. It is not allowed to cancel direct surveillance evidence.

Direct evidence points to material permanent case loss: North Kivu generated only
36.6% of expected suspect alerts; only 32.4% of confirmed infections were detected
through contact follow-up; national follow-up was 83.4% but only 50.1% in Haut-Uélé;
and only 68.8% of validated suspects were investigated in the latest report.
Laboratory reporting remained incomplete in North Kivu, not decentralized in
Haut-Uélé, and absent from Tshopo. Refusal, flight/escape from care, insecurity,
and incomplete cross-pillar reporting all act in the same downward direction on
case ascertainment.

For the elicitation arithmetic, I assigned correlated signal centres of 0.50
(active case finding/contact gaps), 0.65 (laboratory/data-flow and access gaps),
and 0.80 (CFR-neutral plausibility check), with weights 0.50, 0.30, and 0.20:
`0.50×0.50 + 0.30×0.65 + 0.20×0.80 = 0.605`, rounded to the reporting-rate median
`m=0.600`. I used `s=0.70`, giving reporting-rate quantiles
`[0.322, 0.483, 0.600, 0.706, 0.826]` at `[5,25,50,75,95]%`.

### DRC — deaths

The same apparent-CFR arithmetic is not a positive death-capture estimate because
it confounds the two capture probabilities. However, it supports a corrected
median CFR of 42.1%, rather than forcing either capture probability to one.
Death-specific evidence warrants substantial but somewhat less severe undercount
than cases: 55.4% of confirmed deaths through 2 August occurred outside treatment
facilities (67.3% on 5 August), post-mortem and safe-burial refusal persisted, and
Ituri burial-pillar reporting covered only 10/29 health zones (34%) on 7 August.
Insecurity also disrupted burial work. These directly increase missed community
deaths; their presence in confirmed-death statistics prevents interpreting the
community share itself as a missed-death percentage.

I used correlated signal centres 0.55 (community death/burial coverage), 0.70
(facility/referral and data-flow coverage), and 0.75 (CFR plausibility), with
weights 0.50, 0.30, 0.20: `0.50×0.55 + 0.30×0.70 + 0.20×0.75 = 0.635`.
The rounded reporting-rate median is `m=0.650`, with `s=0.70`; its quantiles are
`[0.370, 0.537, 0.650, 0.749, 0.855]`.

### Uganda — cases

The dashboard anchor records 20 confirmed cases, of which 15 were imported and 5
were local, with 2 deaths, 18 recoveries, zero current admissions, zero active
contacts, 831 contacts ever listed (821 completing 21-day follow-up), 594 verified
alerts, and 2,482 persons tested. The observed CFR is `2/20 = 0.100`; the
median-corrected CFR is `(2/0.930)/(20/0.880) = 0.095`. Both are below WHO's very
broad historical range, so this small, selected cluster provides no evidence for
an elevated apparent CFR/missed-mild-case signal; its low denominator is a reason
to retain a lower-capture tail rather than infer perfect reporting.

All contacts completed follow-up, Uganda enhanced non-trauma-death surveillance,
and it used entry/exit screening at official and unofficial crossings. These are
strong signals toward high capture. Continued DRC mobility and possible informal
crossings, plus the small cluster, leave room for permanent missed infections.
The weighted correlated centres are 0.93 (contact/testing), 0.80 (border/mobility
gap), and 0.90 (small-cluster/CFR plausibility):
`0.50×0.93 + 0.30×0.80 + 0.20×0.90 = 0.885`, rounded to `m=0.880`.
With `s=0.70`, the reporting quantiles are `[0.699, 0.821, 0.880, 0.922, 0.959]`.

### Uganda — deaths

The same two deaths make a CFR-derived death-capture inference especially unstable.
Enhanced reporting/swabbing of non-trauma deaths, completed contact follow-up, and
the declared end of the linked episode support high death capture; porous-border
mobility and the possibility of unrecognised deaths prevent a perfect-capture
assumption. The signal centres are 0.97 (death surveillance), 0.95 (closure and
contact follow-up), and 0.78 (small-number/border uncertainty):
`0.50×0.97 + 0.30×0.95 + 0.20×0.78 = 0.926`, rounded to `m=0.930`.
With the deliberately broader small-number logit spread `s=0.80`, reporting
quantiles are `[0.781, 0.886, 0.930, 0.958, 0.980]`.

The DRC signal values above come from `data/context-summaries/context_summary.json`:
the latest INSP/Africa CDC/WHO report histories attached to the relevant entries
include INSP reports through 7 August. Uganda contact, death-surveillance, and
border-screening signals come from `data/npi-summaries/npi_summary.json`; country
status/exclusions come from `data/spread-summaries/spread_summary.json`. These
repository files, rather than the web, are the source of all current-outbreak
figures and operational signals.

## Implied corrected totals and uncertainty

At the medians, the implied true totals are approximately 7,015 DRC cases
(`4,209/0.600`) and 2,948 DRC deaths (`1,916/0.650`), and 23 Uganda cases
(`20/0.880`) and 2.2 Uganda deaths (`2/0.930`). They are contextual calculations,
not additional count forecasts. Principal uncertainty is structural: access and
community resistance may conceal events that are not later recoverable, whereas
some recent DRC count variation is ordinary delayed consolidation and is purposely
excluded from this permanent-undercount nowcast. CFR benchmark breadth, changing
care, heterogeneous geography, and Uganda's very small outcome counts are further
reasons for the wide tails.

## CSV self-check

`forecasts/underreporting/2026-08-11_full.csv` has the exact required header and
12 rows: 6 per included country (2 metrics × 3 quantities). Every unrounded
reporting-rate quantile is strictly between zero and one; every transformed
underreporting rate is in `[0,1)` and every factor is at least one. Before rounding,
each tuple uses `u=1-r` and `f=1/r` with reversed reporting quantiles for the
monotone-decreasing transforms. Thus median, 50%, and 90% bounds are coherent;
rounding to three-decimal rates and two-decimal factors preserves them within normal
rounding tolerance. Each row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
