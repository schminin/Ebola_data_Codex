#!/usr/bin/env python3
"""Build and validate the 2026-08-03 reported-count forecast.

All outbreak counts are read from the mounted processed inputs.  DRC uses a
one-factor lognormal reported-week increment model: uncertainty is shared
across horizons so percentile cumulative paths equal the anchor plus the
corresponding percentile weekly increments.  Uganda uses a discrete,
equally-weighted scenario distribution, appropriate for its long flat series.
"""

import csv
import math
from datetime import date
from pathlib import Path
from statistics import NormalDist


ROOT = Path(__file__).resolve().parents[1]
ISSUE = date(2026, 8, 3)
OUT = ROOT / "forecasts/numbers/2026-08-03_full.csv"
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
PS = {"lo90": 0.05, "lo50": 0.25, "median": 0.50, "hi50": 0.75, "hi90": 0.95}


def rint(x):
    """Non-negative half-up integer rounding."""
    return max(0, int(math.floor(x + 0.5)))


def sunday_horizons():
    # Forecast date is Monday; next four outbreak reporting week endings are Sundays.
    return [date(2026, 8, d) for d in (9, 16, 23, 30)]


def source_anchors():
    """Read, rather than hard-code, latest complete country anchors."""
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        drc = list(csv.DictReader(f))
    latest_drc = max(
        (r for r in drc if r["national_cumulative_confirmed_cases"] and r["national_cumulative_confirmed_deaths"]),
        key=lambda r: r["date"],
    )
    with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
        ug = list(csv.DictReader(f))
    latest_ug = max(ug, key=lambda r: r["date"])
    return {
        "DRC": (date.fromisoformat(latest_drc["date"]), {
            "cases": int(latest_drc["national_cumulative_confirmed_cases"]),
            "deaths": int(latest_drc["national_cumulative_confirmed_deaths"]),
        }),
        "Uganda": (date.fromisoformat(latest_ug["date"]), {
            "cases": int(latest_ug["cumulative_confirmed_cases"]),
            "deaths": int(latest_ug["cumulative_deaths"]),
        }),
    }


def drc_quantiles():
    # Median weekly new reports and log-scale SD, informed by 339, 460, 839,
    # and approximately 567 cases in the latest 7-day-equivalent observations.
    cases_median = [650, 800, 1000, 1250]
    cases_sigma = [0.45, 0.55, 0.65, 0.75]
    # Death reporting is lagged one reported week: first value represents the
    # latest observed case cohort; later values use 54% of preceding case medians.
    deaths_median = [300, 351, 432, 540]
    deaths_sigma = [0.40, 0.50, 0.60, 0.70]
    normal = NormalDist()
    result = {"cases": {}, "deaths": {}}
    for metric, medians, sigmas in [
        ("cases", cases_median, cases_sigma),
        ("deaths", deaths_median, deaths_sigma),
    ]:
        for label, p in PS.items():
            z = normal.inv_cdf(p)
            result[metric][label] = [rint(m * math.exp(s * z)) for m, s in zip(medians, sigmas)]
    return result


def uganda_quantiles():
    # A fixed 100,000-member discrete scenario distribution: 72% no reports,
    # 22% limited linked reports, and 6% recurrence/resurgence reports.
    scenarios = {
        "cases": ([0, 0, 0, 0], [1, 1, 2, 3], [3, 5, 8, 12]),
        "deaths": ([0, 0, 0, 0], [0, 0, 0, 1], [1, 2, 3, 5]),
    }
    weights = (72000, 22000, 6000)
    output = {"cases": {}, "deaths": {}}
    # Nearest-rank quantiles of the explicitly enumerated mixture.  The 5th,
    # 25th, 50th, 75th, 95th percentiles land in scenarios 0,0,0,1,2.
    indices = {label: math.ceil(p * 100000) for label, p in PS.items()}
    for metric, paths in scenarios.items():
        for label, i in indices.items():
            scenario = 0 if i <= weights[0] else 1 if i <= weights[0] + weights[1] else 2
            output[metric][label] = paths[scenario]
    return output


def add_country(rows, country, anchor_date, anchors, quantiles):
    horizons = sunday_horizons()
    for metric in ("cases", "deaths"):
        # New increments first, followed by anchor + running same-percentile sum.
        for typ in ("new", "cumulative"):
            running = {label: anchors[metric] for label in PS}
            for i, horizon_date in enumerate(horizons):
                values = {}
                for label in PS:
                    new_value = quantiles[metric][label][i]
                    if typ == "cumulative":
                        running[label] += new_value
                        values[label] = running[label]
                    else:
                        values[label] = new_value
                rows.append([
                    ISSUE.isoformat(), anchor_date.isoformat(), (horizon_date-anchor_date).days,
                    country, metric, typ, f"+{i+1}", horizon_date.isoformat(),
                    values["median"], values["lo50"], values["hi50"], values["lo90"], values["hi90"],
                ])


def validate(rows, anchors):
    assert len(rows) == 32 and rows and HEADER == [
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"
    ]
    for country in ("DRC", "Uganda"):
        own = [r for r in rows if r[3] == country]
        assert len(own) == 16
        for metric in ("cases", "deaths"):
            new = [r for r in own if r[4] == metric and r[5] == "new"]
            cumulative = [r for r in own if r[4] == metric and r[5] == "cumulative"]
            assert len(new) == len(cumulative) == 4
            for n, c in zip(new, cumulative):
                vals_n = list(map(int, n[8:]))
                vals_c = list(map(int, c[8:]))
                assert all(x >= 0 for x in vals_n + vals_c)
                assert vals_n[3] <= vals_n[1] <= vals_n[0] <= vals_n[2] <= vals_n[4]
                assert vals_c[3] <= vals_c[1] <= vals_c[0] <= vals_c[2] <= vals_c[4]
                assert min(vals_c) >= anchors[country][1][metric]
            # Cumulative same-percentile identity, and non-decreasing interval width.
            for col in range(8, 13):
                run = anchors[country][1][metric]
                for n, c in zip(new, cumulative):
                    run += int(n[col])
                    assert int(c[col]) == run
            for series in (new, cumulative):
                for lower, upper in ((11, 12), (9, 10)):
                    widths = [int(r[upper]) - int(r[lower]) for r in series]
                    assert widths == sorted(widths)
        # all horizon dates Sundays and date distances are source-anchor specific
        assert all(date.fromisoformat(r[7]).weekday() == 6 for r in own)


def main():
    source = source_anchors()
    anchors = {k: v for k, v in source.items()}
    rows = []
    add_country(rows, "DRC", *source["DRC"], drc_quantiles())
    add_country(rows, "Uganda", *source["Uganda"], uganda_quantiles())
    validate(rows, anchors)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(OUT)


if __name__ == "__main__":
    main()
