# Permanent under-ascertainment nowcast — 2026-08-03

## Scope and anchor

`forecast_date` is 2026-08-03 (the supplied UTC run date).  This is a
present-state estimate of infections and deaths that will **never** enter the
reported confirmed totals, rather than a forecast of incidence, a four-week
projection, or a late-reporting/backfill adjustment.

The requested affected-country scope is **DRC and Uganda**.  DRC has ongoing
reported transmission.  Uganda is retained as the requested cross-border
country even though the repository's spread summary says its last confirmed
case was 2026-06-21 and that its Ministry of Health declared the episode over
on 2026-07-28; this makes its estimate an ascertainment nowcast of the
cross-border episode at its last reliable national count, not evidence of new
transmission.  Germany is excluded: the spread summary identifies its case as
a DRC-response-worker medical evacuation, not local transmission.

The DRC anchor is **2026-08-01**: `DRC_numerical_data_daily.csv` (INSP
situation report 79 in its metadata) reports 3,748 cumulative confirmed cases,
1,657 confirmed deaths, and 708 recoveries.  Its crude confirmed CFR is
`1,657 / 3,748 = 0.4421`; the closed-outcome ratio is
`1,657 / (1,657 + 708) = 0.7006`, with 1,383 reported cases not yet assigned a
recorded outcome.  The Uganda anchor is **2026-07-28**, the last row of its
case series and national snapshot: 20 confirmed cases, 2 deaths and 18
recoveries (`2/20 = 0.100`).

## Method and external benchmark

I parameterised a separate Beta distribution for the permanent reporting rate
(`reported / true`) in every country-metric cell.  The components below are
elicited reporting propensities, not assertions that an operational indicator
is a literal probability of case detection.  I combined partially independent
signals as a weighted centre and used low effective sample sizes in the Beta
distributions to retain the considerable unobserved-area uncertainty.  I drew
200,000 deterministic Monte-Carlo samples, took 5th/25th/50th/75th/95th
percentiles, and transformed the same draws as `1-r` and `1/r`; this preserves
cross-quantity coherence.

The CFR check used the historical Bundibugyo-virus range as a *benchmark*, not
as an assumed truth about this outbreak.  A CDC investigation reports a 40%
fatality proportion among acute laboratory-confirmed 2007 Uganda patients (and
34% in the full outbreak series); CDC's outbreak history reports 55% in the
2012 DRC Bundibugyo outbreak.  I therefore used 0.34--0.55 as a broad
comparative range, centred near 0.467.  DRC's crude 0.442 is inside this range,
so it does not justify a mechanical case multiplier.  The much higher
closed-outcome value is not used as a CFR multiplier because there are 1,383
unresolved reported cases.  This follows the warning that population CFRs need
case-to-death delay and country-specific relative reporting adjustment.

Sources: [CDC, Proportion of Deaths and Clinical Features in Bundibugyo Ebola
Virus Infection, Uganda](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article);
[CDC, History of Ebola Outbreaks](https://www.cdc.gov/ebola/outbreaks/index.html);
and [Garske et al., *Under-reporting and case fatality estimates for emerging
epidemics*](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707560/).  The latter is
also the methodological reason not to identify case and death reporting rates
from a single cumulative CFR alone.

## Signal synthesis

### DRC

**Cases.**  A positive testing/response component of 0.85 reflects active
case-finding, retrospective review, 19 reported diagnostic units, and broad
isolation capacity in the repository's NPI/pharma summaries.  I down-weighted
it with a contact-detection component of 0.60: only 80.1% of contacts under
follow-up were seen on 1 August and only 32.4% of confirmed infections had
been detected through contact follow-up.  The access/data component is 0.55:
insecurity, displacement, refusals and patients leaving/refusing referral
impeded detection; only 87.2% of alerts were investigated within 24 hours,
Tshopo was at 25%, and Haut-Uele supplied no alert indicators.  The transparent
centre calculation is `0.25*0.85 + 0.40*0.60 + 0.35*0.55 = 0.645`.  I encoded
this as `Beta(7,4)` (mean 0.636; simulated median 0.644), deliberately broad
to allow undetected mild/community cases and inaccessible areas.  The CFR
check is approximately neutral (0.442 within 0.34--0.55); it prevents treating
the elevated closed-outcome fraction as evidence for a much larger multiplier.

**Deaths.**  Death ascertainment has stronger direct mechanisms than cases,
but important gaps.  The community-death/burial component is 0.70: unsafe body
handling, resistance to post-mortem swabbing and attacks on burial teams remain,
and just 13/32 (40.6%) Ituri health zones supplied burial-pillar data on 1
August.  The care-location component is 0.78, because 62.8% of deaths during
20--26 July occurred outside designated treatment centres; it is not lower
because those deaths can still be identified through mortality surveillance.
The lab/data component is 0.86 despite missing provincial data and specimen
quality problems.  The centre is
`0.40*0.70 + 0.35*0.78 + 0.25*0.86 = 0.768`; `Beta(6.6,2)` has mean 0.767 and
simulated median 0.789.  Its long lower tail represents deaths never swabbed or
lost where burial reporting was incomplete.  These mechanisms justify a higher
median death reporting rate than the case reporting rate, while retaining a
wide death interval.

At the medians, the implied corrected totals are about **5,820 cases**
(90% 4,420--9,530) and **2,100 deaths** (1,740--3,250).  These are contextual
expectations only; the CSV intentionally reports rates and factors.

### Uganda

**Cases.**  The high centre is supported by 831 contacts listed all-time with
all follow-up completed, 594 verified alerts, 2,482 people tested, isolation
capacity, and use of digital contact tracing.  A porous-border/mobility
component remains important: frequent DRC trucking and possible informal
crossings can bypass formal screening.  The centre is
`0.40*0.95` (completed contact follow-up) `+ 0.35*0.85` (alerts/testing)
`+ 0.25*0.65` (informal-crossing access) `= 0.840`.  `Beta(15,3)` (mean 0.833;
simulated median 0.846) allows a material lower tail for missed mild infections
but not perfect ascertainment.

**Deaths.**  Uganda enhanced swabbing and reporting of non-trauma deaths
nationwide, especially in high-risk border districts, and had completed
follow-up of listed contacts.  Combining mortality surveillance 0.97, contact
closure 0.95 and informal-crossing risk 0.75 gives
`0.40*0.97 + 0.35*0.95 + 0.25*0.75 = 0.908`.  `Beta(22,2)` (mean 0.917;
simulated median 0.928) reflects the better death-capture system while keeping
the upper factor tail above one.  The observed 2/20 CFR is too small and too
selection-sensitive to invert against a historical CFR: doing so would
mistake a 20-person, intensively traced cross-border cluster for a population
denominator.  It is treated as uncertainty, not evidence for a large hidden
death burden.

Median implied corrected totals are about **24 cases** (90% 21--30) and
**2.2 deaths** (2.0--2.5).  These fractional values are expectations, not a
claim that a fraction of a person exists.

## Checks

The CSV has 12 rows: 6 per country (three quantities for each of cases and
deaths), no horizon column, and the requested header.  All reporting rates are
strictly between zero and one, all underreporting rates are in `[0,1)`, and all
factors are at least one.  For each country/metric, the underreporting-rate
quantiles reverse the reporting-rate quantiles (`q_p(1-r)=1-q_(1-p)(r)`), and
the factor quantiles reverse similarly (`q_p(1/r)=1/q_(1-p)(r)`).  Values are
rounded only after transformation (rates: three decimals; factors: two), so
the printed rows agree within rounding and each row is ordered
`lo90 <= lo50 <= median <= hi50 <= hi90`.

Repository evidence consulted: `data/processed/DRC_numerical_data_daily.csv`
and metadata; `data/processed/uganda/numerical_data_uganda_cases.csv`,
`numerical_data_uganda_numerical_values.csv`, and metadata;
`data/{context,spread,npi,pharma}-summaries/*_summary.json`.  The particular
operational values quoted above trace to INSP, WHO AFRO and Africa CDC records
embedded in those summary files.
