# 2026-07-27 Ebola underreporting nowcast (offline, counts-only)

## Scope and evidence

This is a present-state estimate of permanent under-ascertainment, not a one-to-four-week forecast and not an estimate of late backfill. `forecast_date` is 2026-07-27 (the supplied run date). The country-specific `anchor_date` is the latest date on which that country's numerical source reports its cumulative confirmed cases and deaths.

I read every available processed numerical input:

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.

The requested `data/context-summaries`, `data/spread-summaries`, `data/npi-summaries`, `data/pharma-summaries`, `data/web_research`, and a prior `reasoning/<date>_underreporting.md` were absent in this frozen workspace. Consequently, there is no repository evidence here on unsafe burials, community-death share, distrust, abscondment, insecurity/M23 access, or an expected BDBV CFR band. I do **not** substitute remembered/external values for them. In particular, there is no applied expected-CFR benchmark in this analysis.

The DRC metadata identifies the 2026-07-25 counts as INSP national cumulative series (3,200 confirmed cases and 1,405 confirmed deaths), so it is the authoritative available source and DRC anchor. Uganda metadata identifies a dashboard as-of 2026-07-21; its numerical snapshot has 20 cumulative confirmed cases and 2 deaths on that date, making it the Uganda anchor. The anchors are not harmonized to one calendar date and are deliberately retained separately.

Affected countries included are DRC and Uganda, as specified in the task. The Uganda snapshot separates its 20 reports into 5 local and 15 imported cases; this demonstrates reported local transmission, so Uganda is not treated as a single imported/recovered medevac-only country. No other country has a series in the frozen repository.

## Observed numerical signals

### DRC (anchor 2026-07-25)

Reported values are `C = 3,200` and `D = 1,405` from the final row of `DRC_numerical_data_daily.csv`. The observed all-cases fatality ratio is `D/C = 1,405 / 3,200 = 0.4390625 = 43.9%`. This is reported-count context only: with no in-repository expected CFR or outcome-delay model it cannot be turned into a numerical case-capture estimate, and was not used as one.

The same row records 12,010 suspected cases under investigation and 773 in isolation. Arithmetic relative to confirmed reports is:

* `12,010 / 3,200 = 3.753` under investigation per confirmed case;
* `773 / 3,200 = 0.242` in isolation per confirmed case.

These are a strong but nonspecific signal that a large investigation/testing workload remains outside confirmed counts, so they lower the case reporting rate and make its lower tail broad. They are not added to the case count: the series supplies no positivity, disposition, or duplicate-person information. They are weaker evidence for missed deaths, because the numerical data have no current community-death/unsafe-burial measure; I therefore put the DRC death reporting distribution higher than the case distribution, but retain a broad tail for deaths outside formal ascertainment. The previously populated suspected-death field is not current (its metadata says last value 91 on 2026-07-11) and was not combined with the 2026-07-25 death count.

No DRC contact-follow-up completion, laboratory turnaround/backlog, care-seeking, or access/insecurity indicator is present in the available files. Those signals therefore add uncertainty rather than a directional numerical adjustment.

### Uganda (anchor 2026-07-21)

The final snapshot reports `C = 20`, `D = 2`, 5 local cases, 15 imported cases, 18 recoveries, zero current admissions, 831 contacts listed all time, 821 contacts completing 21-day follow-up, 604 total alerts, 594 verified alerts, and 2,482 persons tested. Hand calculations are:

* observed all-cases fatality ratio: `2 / 20 = 0.100 = 10.0%` (not calibrated against an absent expected-CFR benchmark);
* contact completion: `821 / 831 = 0.987966... = 98.8%`;
* alert verification: `594 / 604 = 0.983444... = 98.3%`;
* tests per total alert: `2,482 / 604 = 4.109...`.

The high recorded contact completion, alert verification, and testing volume are direct numerical support for substantially more complete reporting than in DRC. They support a high case-capture median. The 2-death denominator is very small and no community-death data exist, so the death distribution retains a material lower-reporting tail even though its median is high. `active_contacts_under_follow_up = 0` is consistent with completed follow-up in this snapshot, but is not evidence of zero historical undercount.

## Reporting-rate distributions and combination

Each five-number vector below is the selected distribution for reporting rate `r = reported / true`, in `[p05, p25, p50, p75, p95]`. These are transparent structured judgements, not a fitted statistical model: the DRC investigation burden is the sole direct adverse signal in the available numeric data, while Uganda's follow-up/verification/testing coverage is the direct favourable signal. Unknown qualitative signals widen tails instead of being invented.

* DRC cases: `[0.250, 0.400, 0.550, 0.700, 0.850]`. The 3.753 pending-investigation/confirmed ratio drives the 0.550 median and 0.250 lower tail.
* DRC deaths: `[0.400, 0.550, 0.700, 0.820, 0.920]`. Lacking a current community-death measure, the median is a cautious assumption of better death capture than case capture, not a claim that deaths are completely captured.
* Uganda cases: `[0.750, 0.860, 0.920, 0.960, 0.985]`. The 98.8% follow-up, 98.3% alert-verification, and 4.109 tests/alert indicators support the high centre; the low tail admits missed mild/asymptomatic or non-alerting cases.
* Uganda deaths: `[0.720, 0.860, 0.950, 0.980, 0.995]`. The centre reflects the same surveillance evidence, while a 2-death total and missing community-death evidence justify the 0.720 lower tail. No distribution has perfect reporting as its upper endpoint.

For every vector I transformed quantiles coherently. At reporting-rate quantile `q`, the underreporting-rate quantile is `1 - r_(1-q)` and the factor quantile is `1 / r_(1-q)`. Thus, for example, DRC cases have median `1 - 0.550 = 0.450` and `1 / 0.550 = 1.81818...`, reported as 0.450 and 1.82; their 90% factor interval is `[1/0.850, 1/0.250] = [1.17647..., 4.000]`, or `[1.18, 4.00]`. The CSV contains the exact corresponding transforms for each country and metric, subject only to its stated display rounding.

For context only, median implied true totals are:

* DRC cases: `3,200 / 0.550 = 5,818.18...` (about 5,818); DRC deaths: `1,405 / 0.700 = 2,007.14...` (about 2,007).
* Uganda cases: `20 / 0.920 = 21.739...` (about 22); Uganda deaths: `2 / 0.950 = 2.105...` (about 2.1).

These implied totals are explanatory only and are not forecast-count output.

## Output checks

`forecasts/underreporting/2026-07-27.csv` has the required header and 12 rows: 6 rows each for DRC and Uganda (3 quantities x 2 metrics). Each reporting rate is strictly positive and at most 1; each underreporting rate is nonnegative and below 1; each factor is at least 1. Within display rounding, every median and interval bound obeys `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1 / reporting_rate` with tail reversal. All rows have `lo90 <= lo50 <= median <= hi50 <= hi90`; cases and deaths differ by the country-specific surveillance signals and missing-death evidence described above. Rates have three decimals and factors two decimals.
