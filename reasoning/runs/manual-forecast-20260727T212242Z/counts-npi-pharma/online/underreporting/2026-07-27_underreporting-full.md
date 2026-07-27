# Permanent-underreporting nowcast — 27 July 2026

## Scope and anchor

This is a present-state estimate of the fraction of infections and deaths that will
never enter the reported **confirmed** totals.  It is not a forecast of cases,
transmission, spillover, or future reporting backfill.  `forecast_date` is
2026-07-27 (the pipeline issue date).  The country-specific `anchor_date` is the
latest reliable national count available in the frozen repository:

| Country | anchor | reported confirmed cases | reported confirmed deaths | source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`, row 2026-07-25; provenance in `DRC_numerical_data_daily_metadata.json` (INSP) |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, row 2026-07-21; provenance in `uganda/numerical_data_uganda_metadata.json` |

DRC and Uganda are included, as specified by the run contract.  Uganda is not
treated as a medevac-only country: its dashboard splits its 20 confirmed cases
into 15 imported and **5 local** cases.  No other country has a reported ongoing
transmission series in the supplied data, so none is included.  The 15 imported
Ugandan cases are not used to infer that a third country is affected.

The requested qualitative `data/context-summaries`, `data/spread-summaries`, and
`data/web_research` directories are absent in this frozen workspace.  I used the
available NPI/pharma summaries and did not reconstruct outbreak counts from the
internet.  No matching prior `reasoning/<date>_underreporting-full.md` was
present.

## Method

I elicited one country--metric distribution for the permanent reporting rate
`r = reported / true`.  Its five stored quantiles are the 5th, 25th, 50th, 75th,
and 95th percentiles shown below; a monotone piecewise-linear quantile function
between them is the working distribution.  The CSV reports exact monotone
transforms of the *same* distribution: underreporting `u = 1-r` and factor
`f = 1/r`.  Thus, for example, the 5th percentile of `f` is the reciprocal of
the 95th percentile of `r`; this prevents contradictory central estimates and
intervals.

The CFR input is deliberately a soft relative-ascertainment calibration, not a
literal estimate of current individual mortality.  With reported deaths `D_r`,
reported cases `C_r`, true clinical CFR `p`, and reporting rates `r_d,r_c`,
the identity is `D_r/C_r = p * r_d/r_c`, hence `r_c/r_d = p/(D_r/C_r)`.
This is the direction used in the calibration.  It is necessary because a
same-day cumulative CFR is biased by unresolved cases and unequal case/death
notification delays.  This caution follows the delay/reporting analysis in
[Lipsitch et al., *Under-reporting and case fatality estimates for emerging epidemics*](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707560/).

The applied external benchmark is historical, species-relevant reported BVD CFR,
not a claim about this outbreak's current outcome risk: the 2007 Bundibugyo
outbreak is reported as 39 deaths/146 cases = 26.7% in a
[WHO AFRO historical table](https://www.afro.who.int/sites/default/files/Ministerial%20meeting%20Presentations%20-%20EVD%20in%20Uganda.pdf),
and as 39/116 = 33.6% in an [Africa Health source indexed by WHO AFRO](https://indexmedicus.afro.who.int/iah/fulltext/Community%20contribution%20to%20the%20control%20of%20Ebola.pdf).
I therefore use 0.27--0.34 only as a broad comparator.  The denominator
disagreement itself is a reason to retain wide uncertainty.  WHO's general
Ebola fact sheet gives a much wider historical 25--90% range and about 50%
average, reinforcing that it must not be used as a fixed current CFR
([WHO](https://www.who.int/news-room/fact-sheets/detail/ebola-disease)).

## Signals and combination

### DRC

**Cases.**  The anchor's naive reported CFR is `1,405 / 3,200 = 0.439`.
The BVD comparator gives `r_c/r_d = 0.27--0.34 / 0.439 = 0.615--0.775`:
an elevated apparent CFR therefore points to case reporting below death
reporting.  I did not use the resolved-count ratio `1,405/(1,405+571)=0.711`
as an outcome CFR: 1,224 reported cases have no recorded outcome at the anchor,
so that ratio is strongly selected toward early deaths.  This CFR signal pulls
case reporting down.

The INSP row also records 340 suspected cases, 773 suspected cases in isolation,
and 12,010 entries labelled "suspected cases under investigation."  These are
not converted to unreported cases (the metadata do not establish uniqueness or
eventual confirmation), but their large/ambiguous investigation pool supports a
substantial lower tail for `r_c`, rather than perfect surveillance.  There was
also a one-day reconciliation from 2,536 to 2,905 confirmed cases and 1,033 to
1,269 deaths on 21--22 July (14.6% and 22.8%, respectively).  That is evidence
of reporting/cadence instability and widens uncertainty only; it is **not**
added as permanent undercount.

Access and contact coverage pull the case rate down: the NPI summary says field
deployment to Nizi and Bambu was suspended for insecurity.  No numeric
contact-follow-up completion, refusal/abscondment rate, community-death share,
or laboratory turnaround/backlog is supplied, so none is fabricated.  The
opposing, ascertainment-improving evidence is active retrospective review of
community deaths/case finding, and 16 diagnostic laboratories/testing units in
Ituri and North Kivu by 19 July (`data/npi-summaries/npi_summary.json`).
Combining these signals, with the CFR calibration anchoring the relation to a
somewhat higher death rate, gives case `r_c` quantiles **0.350, 0.500, 0.600,
0.720, 0.850**.  The median implies `3,200/0.600 = 5,333` true cases (context
only, not an output count).

**Deaths.**  Death reporting is assigned a higher median than case reporting:
the 1,405 confirmed deaths, mortality surveillance, retrospective community
death review, safe-and-dignified-burial capacity, and outreach dispatch of burial
teams all support better fatal-case capture.  Insecurity and the lack of a
numeric community-death/unsafe-burial coverage statistic retain a material
lower tail; laboratory and count reconciliation limitations apply here too.
The combined death `r_d` quantiles are **0.550, 0.700, 0.800, 0.880, 0.950**.
The median implies `1,405/0.800 = 1,756` true deaths.  The median calibration
ratio `r_c/r_d = 0.600/0.800 = 0.750` lies within the CFR-derived 0.615--0.775
range.

### Uganda

**Cases.**  Uganda's anchor has 20 confirmed cases, 15 imported and 5 local,
18 recoveries, zero active contacts and zero admissions.  Its surveillance
dashboard records 831 contacts ever listed, 821 completing 21-day follow-up
(`821/831 = 98.8%`), 594 verified alerts, and 2,482 persons tested.  The NPI
summary additionally reports digital tracing, mandatory follow-up and enhanced
cross-border surveillance.  These are strong upward signals for case reporting.
They do not prove complete ascertainment among unlinked/mild infections or over
porous routes, so I retain a 30% lower reporting tail: case `r_c` quantiles
are **0.700, 0.830, 0.900, 0.950, 0.990**.  Median implied true cases are
`20/0.900 = 22.2`.

**Deaths.**  The observed and resolved reported CFR is `2/20 = 0.100`.
Against the 0.27--0.34 historical BVD comparator it is a downward signal for
death reporting *relative to cases*, but it is not mechanically inverted:
there are only two deaths, the case mix is largely imported, and timely ETU
care can change mortality.  It therefore shifts the death distribution lower
and makes it much wider, rather than declaring 70--75% of deaths missed.
In the opposing direction, Uganda enhanced nationwide swabbing/reporting of
non-trauma deaths, particularly at borders and in Kampala, and has intensive
contact follow-up (`npi_summary.json`).  No community-death share, unsafe-burial
count, death-testing completeness, or lab backlog is provided.  The combined
death `r_d` quantiles are **0.350, 0.600, 0.700, 0.850, 0.980**, implying a
median `2/0.700 = 2.86` true deaths.  The small numerator, rather than evidence
that Uganda's death surveillance is intrinsically weaker than DRC's, is the
main reason its interval is wider.

## Output and checks

`forecasts/underreporting/2026-07-27_full.csv` has 12 rows: six rows per
country (three coherent quantities for each of cases and deaths), exact requested
header, no horizon column, rates to three decimals and factors to two.

Checked from the unrounded quantile knots:

* every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is at least 1;
* for every country--metric and every reported percentile, `u = 1-r` and `f = 1/r`; displayed factor differences are only two-decimal rounding;
* all quantiles obey `lo90 <= lo50 <= median <= hi50 <= hi90`;
* case/death differences follow the explicitly separate surveillance mechanisms above, rather than applying one country-wide multiplier.

The main unresolved uncertainty is permanent ascertainment outside the
surveillance net.  It should not be conflated with confirmed cases/deaths that
were already infected before the anchor and will be appended in a later sitrep.
