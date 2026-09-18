"""Build the integrated, counts-only Bundibugyo forecast for 2026-07-28.

All outbreak-count inputs are read from the frozen repository.  Scenario
quantiles are deliberately elicited once below so every output shares the
same anchors, Sunday horizons, and interpretation of reporting uncertainty.
"""
from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path


ROOT = Path("/work")
FORECAST_DATE = "2026-07-28"
SOURCE_COUNTRIES = "DRC;Uganda"
CURRENT_WEEK_ENDING = "2026-07-26"
HORIZON_DATES = {1: "2026-08-02", 2: "2026-08-09", 3: "2026-08-16", 4: "2026-08-23"}
ANCHORS = {
    "DRC": {"date": "2026-07-25", "cases": 3200, "deaths": 1405},
    "Uganda": {"date": "2026-07-21", "cases": 20, "deaths": 2},
}
Q_NAMES = ("lo90", "lo50", "median", "hi50", "hi90")


def qrow(values):
    """Return output-order quantiles from ascending internal values."""
    assert len(values) == 5 and list(values) == sorted(values)
    return dict(zip(Q_NAMES, values))


def days_from(anchor, horizon):
    return (date.fromisoformat(horizon) - date.fromisoformat(anchor)).days


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def fmt_probability(x):
    return f"{x:.2f}"


def fmt_rate(x):
    return f"{x:.3f}"


def fmt_factor(x):
    return f"{x:.2f}"


def check_interval(row, keys=("lo90", "lo50", "median", "hi50", "hi90")):
    vals = [float(row[k]) for k in keys]
    assert vals == sorted(vals), row


# Weekly new reported-confirmed count scenario quantiles, ordered as
# [5th, 25th, 50th, 75th, 95th].  DRC's week-one band explicitly absorbs
# the 22 July batch/backlog signal; Uganda's non-zero upper tails preserve
# uncertainty around the sparse, contained-but-not-closed chain.
NEW = {
    "DRC": {
        "cases": [[400, 750, 1000, 1300, 1900], [350, 700, 1100, 1600, 2500],
                  [250, 650, 1150, 1850, 3200], [200, 600, 1200, 2100, 4000]],
        "deaths": [[150, 280, 400, 580, 900], [100, 260, 450, 700, 1200],
                   [80, 250, 500, 850, 1500], [60, 240, 530, 1000, 1800]],
    },
    "Uganda": {
        "cases": [[0, 0, 1, 2, 5], [0, 0, 1, 3, 7], [0, 0, 1, 3, 8], [0, 0, 1, 4, 10]],
        "deaths": [[0, 0, 0, 0, 1], [0, 0, 0, 1, 1], [0, 0, 0, 1, 2], [0, 0, 0, 1, 2]],
    },
}


def build_numbers():
    rows = []
    for country, anchor in ANCHORS.items():
        for metric in ("cases", "deaths"):
            running = [0] * 5
            for h, values in enumerate(NEW[country][metric], 1):
                newq = qrow(values)
                running = [a + b for a, b in zip(running, values)]
                cumq = qrow([anchor[metric] + x for x in running])
                common = {
                    "forecast_date": FORECAST_DATE, "anchor_date": anchor["date"],
                    "days_from_anchor": days_from(anchor["date"], HORIZON_DATES[h]),
                    "country": country, "metric": metric, "horizon": f"+{h}",
                    "horizon_date": HORIZON_DATES[h],
                }
                for kind, quantiles in (("new", newq), ("cumulative", cumq)):
                    row = {**common, "type": kind, **{k: quantiles[k] for k in ("median", "lo50", "hi50", "lo90", "hi90")}}
                    rows.append(row)
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
    return header, rows


# Four exclusive endpoint regimes; continued trend plus the following three
# components equals one.  Death-change risk is constrained to be no greater
# than case-change risk at the same country/horizon.
REGIMES = {
    "DRC": {
        "cases": [(0.58, 0.10, 0.07, 0.25), (0.52, 0.12, 0.10, 0.26), (0.48, 0.13, 0.14, 0.25), (0.43, 0.15, 0.20, 0.22)],
        "deaths": [(0.65, 0.09, 0.07, 0.19), (0.59, 0.11, 0.09, 0.21), (0.55, 0.12, 0.12, 0.21), (0.51, 0.14, 0.15, 0.20)],
    },
    "Uganda": {
        "cases": [(0.62, 0.12, 0.07, 0.19), (0.58, 0.13, 0.08, 0.21), (0.55, 0.14, 0.08, 0.23), (0.52, 0.16, 0.07, 0.25)],
        "deaths": [(0.70, 0.08, 0.05, 0.17), (0.65, 0.10, 0.06, 0.19), (0.60, 0.12, 0.08, 0.20), (0.56, 0.14, 0.09, 0.21)],
    },
}


def build_turning():
    rows = []
    for country, anchor in ANCHORS.items():
        for metric in ("cases", "deaths"):
            for h, (continued, plateau, decline, reaccel) in enumerate(REGIMES[country][metric], 1):
                any_change = plateau + decline + reaccel
                assert abs(continued + any_change - 1) < 1e-9
                probs = {
                    "continued_trend": continued, "any_substantial_change": any_change,
                    "plateau": plateau, "peak_decline": decline, "reacceleration": reaccel,
                }
                for event, probability in probs.items():
                    rows.append({"forecast_date": FORECAST_DATE, "anchor_date": anchor["date"],
                                 "days_from_anchor": days_from(anchor["date"], HORIZON_DATES[h]),
                                 "country": country, "metric": metric, "event": event,
                                 "horizon": f"+{h}", "horizon_date": HORIZON_DATES[h],
                                 "probability": fmt_probability(probability)})
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    return header, rows


# Cumulative importation probabilities.  These are transparent structural
# priors (no spatial line list/corridor summary is mounted), elevated by the
# realised DRC-to-Uganda event and the current DRC growth.
IMPORT = {
    "Republic of the Congo": [0.01, 0.02, 0.03, 0.04],
    "Central African Republic": [0.01, 0.02, 0.03, 0.04],
    "South Sudan": [0.04, 0.07, 0.10, 0.13],
    "Rwanda": [0.05, 0.08, 0.12, 0.16],
    "Burundi": [0.04, 0.06, 0.09, 0.12],
    "Tanzania": [0.03, 0.05, 0.07, 0.10],
    "Zambia": [0.01, 0.02, 0.03, 0.04],
    "Angola": [0.01, 0.01, 0.02, 0.02],
    "Kenya": [0.02, 0.03, 0.05, 0.06],
}
LOCAL = {
    "Republic of the Congo": [0.01, 0.01, 0.01, 0.02],
    "Central African Republic": [0.01, 0.01, 0.01, 0.02],
    "South Sudan": [0.01, 0.02, 0.03, 0.04],
    "Rwanda": [0.02, 0.03, 0.04, 0.05],
    "Burundi": [0.01, 0.02, 0.03, 0.04],
    "Tanzania": [0.01, 0.02, 0.03, 0.03],
    "Zambia": [0.01, 0.01, 0.01, 0.02],
    "Angola": [0.01, 0.01, 0.01, 0.01],
    "Kenya": [0.01, 0.01, 0.02, 0.02],
}


def build_spread():
    rows = []
    for event, table in (("imported_case", IMPORT), ("local_transmission", LOCAL)):
        for neighbour, values in table.items():
            assert values == sorted(values) and all(0 < x < 1 for x in values)
            for h, probability in enumerate(values, 1):
                rows.append({"forecast_date": FORECAST_DATE, "anchor_date": ANCHORS["DRC"]["date"],
                             "days_from_anchor": days_from(ANCHORS["DRC"]["date"], HORIZON_DATES[h]),
                             "source_countries": SOURCE_COUNTRIES, "neighbour_country": neighbour,
                             "event": event, "horizon": f"+{h}", "horizon_date": HORIZON_DATES[h],
                             "probability": fmt_probability(probability)})
        for h in range(4):
            probability = 1 - math.prod(1 - values[h] for values in table.values())
            rows.append({"forecast_date": FORECAST_DATE, "anchor_date": ANCHORS["DRC"]["date"],
                         "days_from_anchor": days_from(ANCHORS["DRC"]["date"], HORIZON_DATES[h + 1]),
                         "source_countries": SOURCE_COUNTRIES, "neighbour_country": "ANY_NEIGHBOUR",
                         "event": event, "horizon": f"+{h + 1}", "horizon_date": HORIZON_DATES[h + 1],
                         "probability": fmt_probability(probability)})
    header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    return header, rows


# Internal values are reporting-rate quantiles.  Underreporting and factor
# quantiles are exact monotone transforms of the same five scenarios.
REPORTING_RATE = {
    "DRC": {"cases": [0.300, 0.450, 0.580, 0.690, 0.820], "deaths": [0.420, 0.600, 0.720, 0.820, 0.900]},
    "Uganda": {"cases": [0.550, 0.680, 0.780, 0.860, 0.940], "deaths": [0.640, 0.760, 0.840, 0.900, 0.960]},
}


def build_underreporting():
    rows = []
    for country, anchor in ANCHORS.items():
        for metric, rates in REPORTING_RATE[country].items():
            transforms = {
                "reporting_rate": rates,
                "underreporting_rate": [1 - x for x in reversed(rates)],
                "underreporting_factor": [1 / x for x in reversed(rates)],
            }
            for quantity, vals in transforms.items():
                q = qrow(vals)
                formatter = fmt_factor if quantity == "underreporting_factor" else fmt_rate
                rows.append({"forecast_date": FORECAST_DATE, "anchor_date": anchor["date"], "country": country,
                             "metric": metric, "quantity": quantity,
                             "median": formatter(q["median"]), "lo50": formatter(q["lo50"]),
                             "hi50": formatter(q["hi50"]), "lo90": formatter(q["lo90"]), "hi90": formatter(q["hi90"])})
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity", "median", "lo50", "hi50", "lo90", "hi90"]
    return header, rows


# Delay scenarios: unreported now and four incremental backfill shares.  Each
# list is ordered at the same five scenario quantiles; residuals are derived,
# not elicited separately, which makes cohort accounting exact.
DELAY = {
    "DRC": {
        "cases": {"unreported": [0.55, 0.66, 0.75, 0.83, 0.91], "late": [[0.06, 0.09, 0.12, 0.15, 0.18], [0.04, 0.06, 0.08, 0.10, 0.12], [0.02, 0.03, 0.04, 0.05, 0.07], [0.01, 0.02, 0.03, 0.04, 0.05]]},
        "deaths": {"unreported": [0.50, 0.62, 0.70, 0.80, 0.91], "late": [[0.08, 0.11, 0.14, 0.17, 0.20], [0.06, 0.08, 0.10, 0.12, 0.15], [0.04, 0.05, 0.07, 0.08, 0.10], [0.02, 0.04, 0.04, 0.05, 0.06]]},
    },
    "Uganda": {
        "cases": {"unreported": [0.30, 0.38, 0.48, 0.58, 0.70], "late": [[0.04, 0.07, 0.10, 0.13, 0.16], [0.03, 0.05, 0.08, 0.10, 0.14], [0.02, 0.03, 0.05, 0.07, 0.09], [0.01, 0.02, 0.03, 0.04, 0.06]]},
        "deaths": {"unreported": [0.25, 0.33, 0.42, 0.52, 0.63], "late": [[0.04, 0.06, 0.09, 0.12, 0.15], [0.03, 0.05, 0.07, 0.10, 0.13], [0.02, 0.04, 0.05, 0.07, 0.09], [0.01, 0.02, 0.04, 0.05, 0.06]]},
    },
}


def build_late():
    rows = []
    for country, metric_data in DELAY.items():
        for metric, delay in metric_data.items():
            unreported = delay["unreported"]
            late = delay["late"]
            residual = list(unreported)
            q = qrow(unreported)
            rows.append({"forecast_date": FORECAST_DATE, "anchor_date": ANCHORS[country]["date"],
                         "current_week_ending": CURRENT_WEEK_ENDING, "country": country, "metric": metric,
                         "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": CURRENT_WEEK_ENDING,
                         "median": fmt_rate(q["median"]), "lo50": fmt_rate(q["lo50"]), "hi50": fmt_rate(q["hi50"]), "lo90": fmt_rate(q["lo90"]), "hi90": fmt_rate(q["hi90"])})
            for h, values in enumerate(late, 1):
                residual = [a - b for a, b in zip(residual, values)]
                for quantity, quantiles in (("late_report_fraction", values), ("still_unreported_fraction", residual)):
                    q = qrow(quantiles)
                    rows.append({"forecast_date": FORECAST_DATE, "anchor_date": ANCHORS[country]["date"],
                                 "current_week_ending": CURRENT_WEEK_ENDING, "country": country, "metric": metric,
                                 "quantity": quantity, "horizon": f"+{h}", "horizon_week_ending": HORIZON_DATES[h],
                                 "median": fmt_rate(q["median"]), "lo50": fmt_rate(q["lo50"]), "hi50": fmt_rate(q["hi50"]), "lo90": fmt_rate(q["lo90"]), "hi90": fmt_rate(q["hi90"])})
    header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
    return header, rows


def validate(numbers, turning, spread, under, late):
    assert len(numbers) == 32 and len(turning) == 80 and len(spread) == 80 and len(under) == 12 and len(late) == 36
    for row in numbers + under + late:
        check_interval(row)
    # Every cumulative series is anchor plus running new-count quantiles.
    for country, anchor in ANCHORS.items():
        for metric in ("cases", "deaths"):
            running = [0] * 5
            series = [r for r in numbers if r["country"] == country and r["metric"] == metric]
            for h in range(1, 5):
                n = next(r for r in series if r["horizon"] == f"+{h}" and r["type"] == "new")
                c = next(r for r in series if r["horizon"] == f"+{h}" and r["type"] == "cumulative")
                running = [x + int(n[k]) for x, k in zip(running, Q_NAMES)]
                assert [int(c[k]) for k in Q_NAMES] == [anchor[metric] + x for x in running]
    for country in ANCHORS:
        for h in range(1, 5):
            case = {r["event"]: float(r["probability"]) for r in turning if r["country"] == country and r["metric"] == "cases" and r["horizon"] == f"+{h}"}
            death = {r["event"]: float(r["probability"]) for r in turning if r["country"] == country and r["metric"] == "deaths" and r["horizon"] == f"+{h}"}
            assert abs(case["continued_trend"] + case["any_substantial_change"] - 1) < 1e-9
            assert abs(death["continued_trend"] + death["any_substantial_change"] - 1) < 1e-9
            assert death["any_substantial_change"] <= case["any_substantial_change"]
    for event in ("imported_case", "local_transmission"):
        agg = [float(next(r["probability"] for r in spread if r["event"] == event and r["neighbour_country"] == "ANY_NEIGHBOUR" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
        assert agg == sorted(agg)
        for h in range(1, 5):
            individual = [float(r["probability"]) for r in spread if r["event"] == event and r["neighbour_country"] != "ANY_NEIGHBOUR" and r["horizon"] == f"+{h}"]
            assert max(individual) <= agg[h - 1] <= sum(individual)
        for neighbour in IMPORT:
            imp = float(next(r["probability"] for r in spread if r["event"] == "imported_case" and r["neighbour_country"] == neighbour and r["horizon"] == f"+{h}"))
            local = float(next(r["probability"] for r in spread if r["event"] == "local_transmission" and r["neighbour_country"] == neighbour and r["horizon"] == f"+{h}"))
            assert local <= imp
    # Exact delay accounting in the underlying, unrounded scenario arrays.
    for country, metric_data in DELAY.items():
        for metric, delay in metric_data.items():
            residual = list(delay["unreported"])
            for values in delay["late"]:
                residual = [a - b for a, b in zip(residual, values)]
                assert all(0 <= x <= 1 for x in residual) and residual == sorted(residual)
            expected = [delay["unreported"][i] - sum(x[i] for x in delay["late"]) for i in range(5)]
            assert all(abs(a - b) < 1e-12 for a, b in zip(residual, expected))


def main():
    # Frozen source anchors are checked before emitting any forecast.
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        drc = list(csv.DictReader(f))[-1]
    with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
        uga = list(csv.DictReader(f))[-1]
    assert (drc["date"], int(drc["national_cumulative_confirmed_cases"]), int(drc["national_cumulative_confirmed_deaths"])) == ("2026-07-25", 3200, 1405)
    assert (uga["date"], int(uga["cumulative_confirmed_cases"]), int(uga["cumulative_deaths"])) == ("2026-07-21", 20, 2)
    n_header, numbers = build_numbers()
    t_header, turning = build_turning()
    s_header, spread = build_spread()
    u_header, under = build_underreporting()
    l_header, late = build_late()
    validate(numbers, turning, spread, under, late)
    write_csv(ROOT / "forecasts/all/numbers/2026-07-28_full.csv", n_header, numbers)
    write_csv(ROOT / "forecasts/all/turning_points/2026-07-28_full.csv", t_header, turning)
    write_csv(ROOT / "forecasts/all/spread/2026-07-28_full.csv", s_header, spread)
    write_csv(ROOT / "forecasts/all/underreporting/2026-07-28_full.csv", u_header, under)
    write_csv(ROOT / "forecasts/all/future_underreporting/2026-07-28_full.csv", l_header, late)
    print("validated rows: numbers=32 turning=80 spread=80 underreporting=12 late=36")


if __name__ == "__main__":
    main()
