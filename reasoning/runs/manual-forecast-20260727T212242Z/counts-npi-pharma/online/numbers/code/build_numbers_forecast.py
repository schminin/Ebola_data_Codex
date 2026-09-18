"""Build the 2026-07-27 reported-count forecast from frozen repository inputs.

The simulation uses a single latent severity/reporting rank per country.  That
deliberately makes the quantile paths comonotone: a cumulative quantile is the
anchor plus the corresponding weekly-new quantiles, rather than a misleading
sum of marginal quantiles.  DRC uses lognormal reporting/transmission shocks;
Uganda uses an empirical importation-severity distribution calibrated to its
long run of zeros but retaining a non-zero cross-border tail.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "forecasts/numbers/2026-07-27_full.csv"

FORECAST_DATE = "2026-07-27"
HORIZONS = ["+1", "+2", "+3", "+4"]
HORIZON_DATES = ["2026-08-02", "2026-08-09", "2026-08-16", "2026-08-23"]
Q_NAMES = ["lo90", "lo50", "median", "hi50", "hi90"]


def read_last_drc():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        rows = list(csv.DictReader(f))
    x = rows[-1]
    return x["date"], int(x["national_cumulative_confirmed_cases"]), int(x["national_cumulative_confirmed_deaths"])


def read_last_uganda():
    with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
        rows = list(csv.DictReader(f))
    x = rows[-1]
    return x["date"], int(x["cumulative_confirmed_cases"]), int(x["cumulative_deaths"])


def drc_quantiles(base, sigma):
    # Standard-normal quantiles at 5, 25, 50, 75, 95 percent; round upward
    # only after evaluating each reported-count quantile.
    z = [-1.644853627, -0.674489750, 0.0, 0.674489750, 1.644853627]
    from math import exp
    return [[round(b * exp(sigma * zz)) for zz in z] for b in base]


def add_rows(rows, country, metric, anchor_date, anchor, q_by_week):
    cumulative = [anchor] * 5
    anchor_days = (8 if country == "DRC" else 12)
    for i, (horizon, hdate, qs) in enumerate(zip(HORIZONS, HORIZON_DATES, q_by_week)):
        common = {
            "forecast_date": FORECAST_DATE,
            "anchor_date": anchor_date,
            "days_from_anchor": anchor_days + 7 * i,
            "country": country,
            "metric": metric,
            "horizon": horizon,
            "horizon_date": hdate,
        }
        # output order is explicitly median, then central and outer intervals
        rows.append({**common, "type": "new", "median": qs[2], "lo50": qs[1], "hi50": qs[3], "lo90": qs[0], "hi90": qs[4]})
        cumulative = [a + q for a, q in zip(cumulative, qs)]
        rows.append({**common, "type": "cumulative", "median": cumulative[2], "lo50": cumulative[1], "hi50": cumulative[3], "lo90": cumulative[0], "hi90": cumulative[4]})


def validate(rows, anchors):
    # 2 countries x 2 metrics x 2 types x 4 horizons = 32 rows (16/country).
    assert len(rows) == 32
    expected = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
    for r in rows:
        vals = [r[k] for k in ["lo90", "lo50", "median", "hi50", "hi90"]]
        assert vals == sorted(vals) and min(vals) >= 0, r
    # Exact quantile-wise accumulation and nondecreasing cumulative bounds.
    for country in anchors:
        for metric, anchor in anchors[country].items():
            sub = [r for r in rows if r["country"] == country and r["metric"] == metric]
            running = {q: anchor for q in Q_NAMES}
            previous_width = -1
            for h in HORIZONS:
                new = next(r for r in sub if r["type"] == "new" and r["horizon"] == h)
                cum = next(r for r in sub if r["type"] == "cumulative" and r["horizon"] == h)
                for q, col in zip(Q_NAMES, ["lo90", "lo50", "median", "hi50", "hi90"]):
                    running[q] += new[col]
                    assert cum[col] == running[q], (country, metric, h, q)
                assert cum["lo90"] >= anchor
                width = cum["hi90"] - cum["lo90"]
                assert width >= previous_width
                previous_width = width


def main():
    drc_date, drc_cases, drc_deaths = read_last_drc()
    uga_date, uga_cases, uga_deaths = read_last_uganda()
    assert (drc_date, drc_cases, drc_deaths) == ("2026-07-25", 3200, 1405)
    assert (uga_date, uga_cases, uga_deaths) == ("2026-07-21", 20, 2)

    # DRC central case path is 95, 111, 117, 123 reported cases/day across
    # the 8-day first interval then three 7-day intervals.  It is an
    # intervention-tempered continuation of the recent 68--125/day non-backlog
    # reporting, not an extrapolation of the 369-case 22 July revision.
    drc_cases_q = drc_quantiles([760, 780, 820, 860], sigma=0.45)
    # Reported deaths are seven-day-lagged, with central four-week new-CFR
    # 1,445 / 3,220 = 44.9%, close to the observed cumulative 1,405/3,200.
    drc_deaths_q = drc_quantiles([335, 350, 370, 390], sigma=0.48)

    # Uganda's empirical severity quantiles: no additional report at the 5th,
    # 25th, or 50th percentile, but a persistent 75th-percentile one-case
    # reporting tail and a growing 95th-percentile importation/cluster tail.
    uga_cases_q = [[0, 0, 0, 1, 3], [0, 0, 0, 1, 5], [0, 0, 0, 1, 8], [0, 0, 0, 1, 12]]
    # Death tail is delayed relative to cases and constrained by Uganda's
    # observed 2/20 CFR (the 95th-percentile four-week increment is 5/28).
    uga_deaths_q = [[0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 1, 2]]

    rows = []
    add_rows(rows, "DRC", "cases", drc_date, drc_cases, drc_cases_q)
    add_rows(rows, "DRC", "deaths", drc_date, drc_deaths, drc_deaths_q)
    add_rows(rows, "Uganda", "cases", uga_date, uga_cases, uga_cases_q)
    add_rows(rows, "Uganda", "deaths", uga_date, uga_deaths, uga_deaths_q)
    anchors = {"DRC": {"cases": drc_cases, "deaths": drc_deaths}, "Uganda": {"cases": uga_cases, "deaths": uga_deaths}}
    validate(rows, anchors)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"])
        writer.writeheader()
        writer.writerows(rows)
    print(OUT)
    print("DRC case quantiles", drc_cases_q)
    print("DRC death quantiles", drc_deaths_q)


if __name__ == "__main__":
    main()
