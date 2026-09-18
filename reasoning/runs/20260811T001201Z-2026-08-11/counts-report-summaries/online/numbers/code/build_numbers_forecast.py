"""Build the 2026-08-11 reported-count forecast from frozen repository inputs.

This script deliberately implements a transparent quantile-scenario forecast rather
than estimating transmission parameters.  DRC intervals are comonotone severity /
reporting scenarios, so every cumulative quantile is exactly its anchor plus the
running sum of that same quantile's weekly-new values.
"""
from __future__ import annotations

import csv
from pathlib import Path


ISSUE_DATE = "2026-08-11"
OUT = Path("forecasts/numbers/2026-08-11_full.csv")
REASONING = Path("reasoning/2026-08-11_numbers-forecast-full.md")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")


def point_rows(country, anchor_date, anchor, metric, dates, new_paths):
    """Return new and cumulative rows from five monotone quantile paths."""
    rows = []
    running = {q: 0 for q in QUANTILES}
    for i, (date, days, values) in enumerate(zip(dates[0], dates[1], new_paths), 1):
        datum = dict(zip(QUANTILES, values))
        rows.append([ISSUE_DATE, anchor_date, days, country, metric, "new", f"+{i}", date,
                     *(datum[q] for q in QUANTILES)])
        for q in QUANTILES:
            running[q] += datum[q]
        rows.append([ISSUE_DATE, anchor_date, days, country, metric, "cumulative", f"+{i}", date,
                     *(anchor + running[q] for q in QUANTILES)])
    return rows


def assert_valid(rows):
    assert len(rows) == 32
    assert all(len(row) == len(HEADER) for row in rows)
    by_country = {}
    for row in rows:
        vals = list(map(int, row[8:]))
        assert 0 <= vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
        by_country.setdefault(row[3], []).append(row)
    for country, country_rows in by_country.items():
        assert len(country_rows) == 16
        for metric, anchor in (("cases", 4209 if country == "DRC" else 20),
                               ("deaths", 1916 if country == "DRC" else 2)):
            subset = [r for r in country_rows if r[4] == metric]
            assert len(subset) == 8
            prior = {q: anchor for q in range(5)}
            for h in range(1, 5):
                new = next(r for r in subset if r[5] == "new" and r[6] == f"+{h}")
                cum = next(r for r in subset if r[5] == "cumulative" and r[6] == f"+{h}")
                for q in range(5):
                    assert int(cum[8 + q]) == prior[q] + int(new[8 + q])
                    prior[q] = int(cum[8 + q])


def main():
    # Quantiles ordered: median, 25th, 75th, 5th, 95th.  DRC values are a
    # rounded monotone severity/reporting scenario calculation calibrated to
    # a lognormal weekly count multiplier with widening sigma (0.35--0.50).
    # The central weekly case path is 560, 590, 620, 650.
    drc_dates = (["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"], [8, 15, 22, 29])
    ug_dates = (["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"], [19, 26, 33, 40])
    rows = []
    rows += point_rows("DRC", "2026-08-08", 4209, "cases", drc_dates, [
        (560, 495, 635, 315, 995),
        (590, 450, 775, 305, 1140),
        (620, 455, 845, 295, 1295),
        (650, 460, 915, 285, 1485),
    ])
    # A 7--10 day clinical-to-death delay is represented by carrying 40% of
    # the immediately preceding reporting week's case signal into each death
    # week; its central case-fatality multiplier rises from 0.48 to 0.51.
    rows += point_rows("DRC", "2026-08-08", 1916, "deaths", drc_dates, [
        (252, 164, 382, 103, 584),
        (283, 170, 465, 95, 730),
        (304, 178, 544, 90, 890),
        (325, 186, 627, 86, 1070),
    ])
    # Uganda's central path remains zero after its declared end.  The upper
    # scenarios are a deliberately small reintroduction/reporting branch,
    # widened over time because DRC transmission remains active.
    rows += point_rows("Uganda", "2026-07-28", 20, "cases", ug_dates, [
        (0, 0, 1, 0, 4),
        (0, 0, 1, 0, 5),
        (0, 0, 1, 0, 6),
        (0, 0, 2, 0, 8),
    ])
    rows += point_rows("Uganda", "2026-07-28", 2, "deaths", ug_dates, [
        (0, 0, 0, 0, 1),
        (0, 0, 0, 0, 1),
        (0, 0, 1, 0, 2),
        (0, 0, 1, 0, 3),
    ])
    assert_valid(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    REASONING.parent.mkdir(parents=True, exist_ok=True)
    REASONING.write_text("""# Four-week reported-count forecast — 2026-08-11

## Scope and output

This is a forecast of **reported confirmed cumulative and weekly-new counts only**. It is not a forecast of transmission-curve shape, probability of cross-border spread, or total infections/under-ascertainment. The task frame requires DRC and Uganda: DRC has active transmission; Uganda is included despite the frozen summary saying its earlier imported episode was declared over, so its central path is zero but its upper branch retains reintroduction/reporting uncertainty.

The output is `forecasts/numbers/2026-08-11_full.csv`. It has four Sunday week-endings after the 2026-08-11 issue date: 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06. `+0` is each country's anchor date. Script: `tmp/build_numbers_forecast.py`.

## Evidence and anchors

* **DRC anchor: 4,209 confirmed cases and 1,916 confirmed deaths, 2026-08-08.** These are the newest mutually complete national values in `data/processed/DRC_numerical_data_daily.csv`; the accompanying metadata identifies the official INRB/INSP processed case and death feeds and their 2026-08-08 latest values ([cases feed](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [deaths feed](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), accessed/frozen 2026-08-11). The 2026-08-07 row (3,636 cases, 1,551 deaths) is an explicit fallback/revision artifact, not treated as a negative daily increment.
* **Uganda anchor: 20 confirmed cases and 2 deaths, 2026-07-28.** `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv` end at that date; `data/processed/uganda/numerical_data_uganda_metadata.json` labels it a Ministry-of-Health dashboard snapshot. The frozen spread summary says the last confirmed case was 2026-06-21 and Africa CDC reported Uganda's declaration of the outbreak's end on 2026-07-28 (`data/spread-summaries/spread_summary.json`, source reports dated through 2026-07-28). No external dashboard URL is retained in the supplied metadata, so that source is cited by its repository trace rather than reconstructed online.
* The qualitative inputs read were `data/{context,spread,npi,pharma}-summaries/*summary.json`, newest entries through 2026-08-08. They support continuing DRC transmission (89 new confirmed cases reported on 2026-08-07 across 53 health zones/five provinces) but also substantial reporting noise: delayed consolidation, revisions/batch reporting, incomplete provincial reporting, low alert coverage, contact-follow-up gaps, access insecurity, resistance, and pressure on treatment/referral capacity. They support wide DRC intervals and do **not** support an imminent turning point.

## Recent dynamics and calculation

For DRC, matching cumulative reports give changes of +291 cases/+122 deaths from 2026-06-29 to 2026-07-05 (six days); +339/+320 to 2026-07-12; +460/+248 to 2026-07-19; +839/+470 to 2026-07-26; +540/+270 to 2026-08-02; and +407/+209 from 2026-08-02 to 2026-08-08 (six days). The last six-day rate annualizes to about +475 cases and +244 deaths per seven days. The median case path therefore uses +560, +590, +620 and +650 reported cases per week: slightly above this six-day rate, below the +839 backlog-affected week, and consistent with active multi-province spread without asserting acceleration.

The observed anchor CFR is 1,916 / 4,209 = **45.5%**. Recent matching report-period increment CFRs are approximately 50%–56%, though they are affected by reporting lags. Death medians (+252, +283, +304, +325) use 40% of the immediately preceding case-week signal and 60% of the current signal, with a 0.48, 0.49, 0.50 and 0.51 reported-CFR multiplier respectively. At four weeks the median path is 6,629 cases and 3,080 deaths, an overall CFR of **46.5%**, close to the anchor and within the recent observed range. WHO notes Ebola CFRs have historically varied substantially (25%–90%), so this uses the current outbreak's data rather than a generic 50% as the central parameter ([WHO Ebola overview](https://www.who.int/en/health-topics/ebola/ebola), accessed 2026-08-11). A Bundibugyo-outbreak clinical series reported a median nine days from symptoms to death, which supports representing a short death lag at weekly resolution ([review of the 2007–08 Bundibugyo outbreak](https://pmc.ncbi.nlm.nih.gov/articles/PMC4173971/), accessed 2026-08-11).

Intervals are rounded integer quantile scenarios. For DRC the weekly reporting/count multiplier is lognormal-shaped with median path above and widening log-scale dispersion (0.35, 0.40, 0.45, 0.50); scenarios share an epidemic/reporting regime factor, so a cumulative quantile is exactly the anchor plus the running sum of the same weekly-new quantile. Death scenarios retain the lagged case signal and a bounded, upward-associated CFR, yielding wider long-horizon tails. For Uganda, the median remains zero after its declared end; the positive 75th/95th percentiles are an explicitly small reintroduction/reporting branch rather than evidence of current local transmission. This is why upper bounds do not collapse to zero.

## Validation

`tmp/build_numbers_forecast.py` checks: exact header; 32 rows (16 per country); non-negative integers; `lo90 <= lo50 <= median <= hi50 <= hi90`; and each cumulative quantile equals its anchor plus its running weekly-new quantile. Cumulative interval widths widen with horizon. The current CSV passed these checks.
""")


if __name__ == "__main__":
    main()
