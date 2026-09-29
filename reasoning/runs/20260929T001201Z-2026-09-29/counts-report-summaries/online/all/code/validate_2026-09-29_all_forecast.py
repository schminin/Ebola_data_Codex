"""Structural and cross-deliverable checks for the generated forecast set."""
import csv
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STEM = "2026-09-29_full_v5"
Q = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
     "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
NUM_H = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q
TURN_H = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
SPREAD_H = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
UNDER_H = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q
LATE_H = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + Q


def load(kind):
    p = ROOT / f"forecasts/all/{kind}/{STEM}.csv"
    with p.open(newline="") as f:
        r = csv.DictReader(f)
        rows = list(r)
    return r.fieldnames, rows


def nums(row):
    return [float(row[x]) for x in Q]


def check_order(row):
    x = nums(row)
    assert all(x[i] <= x[i + 1] for i in range(18)), row


def main():
    headers = {"numbers": NUM_H, "turning_points": TURN_H, "spread": SPREAD_H,
               "underreporting": UNDER_H, "future_underreporting": LATE_H}
    allrows = {}
    for kind, expected in headers.items():
        got, rows = load(kind)
        assert got == expected, (kind, got)
        allrows[kind] = rows
    assert len(allrows["numbers"]) == 16
    assert len(allrows["turning_points"]) == 40
    assert len(allrows["spread"]) == 80
    assert len(allrows["underreporting"]) == 6
    assert len(allrows["future_underreporting"]) == 18

    # Shared frame.
    for rows in allrows.values():
        for r in rows:
            assert r["forecast_date"] == "2026-09-29"
            assert r["anchor_date"] == "2026-09-26"
    frame = [("+1", "2026-10-04", "8"), ("+2", "2026-10-11", "15"),
             ("+3", "2026-10-18", "22"), ("+4", "2026-10-25", "29")]
    for kind in ("numbers", "turning_points"):
        observed = sorted(set((r["horizon"], r["horizon_date"], r["days_from_anchor"]) for r in allrows[kind]))
        assert observed == frame, (kind, observed)
    assert sorted(set((r["horizon"], r["horizon_date"]) for r in allrows["spread"])) == [(x[0], x[1]) for x in frame]
    assert sorted(set((r["horizon"], r["horizon_week_ending"]) for r in allrows["future_underreporting"] if r["horizon"] != "0")) == [(x[0], x[1]) for x in frame]

    # Numbers.
    for r in allrows["numbers"]:
        check_order(r)
        if r["type"] == "cumulative":
            assert all(float(r[x]) >= float(r["lo90"]) for x in ["lo90"])
            assert all(float(r[x]) >= (8067 if r["metric"] == "cases" else 3901) for x in Q)
    for metric, anchor in [("cases", 8067), ("deaths", 3901)]:
        new = {r["horizon"]: r for r in allrows["numbers"] if r["metric"] == metric and r["type"] == "new"}
        cum = {r["horizon"]: r for r in allrows["numbers"] if r["metric"] == metric and r["type"] == "cumulative"}
        for x in Q:
            assert int(cum["+1"][x]) == anchor + int(new["+1"][x]), (metric, x)
            assert all(int(cum[f"+{k}"][x]) <= int(cum[f"+{k+1}"][x]) for k in range(1, 4)), (metric, x)

    # Turning points.
    for r in allrows["turning_points"]:
        p = float(r["probability"])
        assert 0 <= p <= 1
    for metric in ("cases", "deaths"):
        for h in range(1, 5):
            r = {(x["event"]): float(x["probability"]) for x in allrows["turning_points"] if x["metric"] == metric and x["horizon"] == f"+{h}"}
            assert abs(r["continued_trend"] + r["any_substantial_change"] - 1) <= 0.001
            assert abs(r["any_substantial_change"] - r["plateau"] - r["peak_decline"] - r["reacceleration"]) <= 0.001

    # Spillover.
    for r in allrows["spread"]:
        assert 0 <= float(r["probability"]) <= 1
    for nb in sorted(set(r["neighbour_country"] for r in allrows["spread"])):
        for event in ("imported_case", "local_transmission"):
            x = [float(r["probability"]) for r in allrows["spread"] if r["neighbour_country"] == nb and r["event"] == event]
            assert x == sorted(x), (nb, event, x)
        for h in range(1, 5):
            imp = float(next(r["probability"] for r in allrows["spread"] if r["neighbour_country"] == nb and r["event"] == "imported_case" and r["horizon"] == f"+{h}"))
            loc = float(next(r["probability"] for r in allrows["spread"] if r["neighbour_country"] == nb and r["event"] == "local_transmission" and r["horizon"] == f"+{h}"))
            assert loc <= imp
    for event in ("imported_case", "local_transmission"):
        for h in range(1, 5):
            anyp = float(next(r["probability"] for r in allrows["spread"] if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == f"+{h}"))
            ps = [float(r["probability"]) for r in allrows["spread"] if r["neighbour_country"] != "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == f"+{h}"]
            assert max(ps) - 0.001 <= anyp <= min(1, sum(ps)) + 0.001, (event, h, anyp, ps)

    # Underreporting transforms, allowing only display rounding tolerance.
    u = {(r["metric"], r["quantity"]): r for r in allrows["underreporting"]}
    for metric in ("cases", "deaths"):
        for i, x in enumerate(Q):
            j = Q[18 - i]
            assert abs(float(u[(metric, "underreporting_rate")][x]) - (1 - float(u[(metric, "reporting_rate")][j]))) <= 0.002
            assert abs(float(u[(metric, "underreporting_factor")][x]) - 1 / float(u[(metric, "reporting_rate")][j])) <= 0.02

    # Late reporting display ordering and monotone residuals.
    for r in allrows["future_underreporting"]:
        check_order(r)
        assert all(0 <= float(r[x]) <= 1 for x in Q)
    for metric in ("cases", "deaths"):
        residuals = []
        for h in range(1, 5):
            row = next(r for r in allrows["future_underreporting"] if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{h}")
            residuals.append(row)
        for x in Q:
            assert all(float(residuals[i][x]) >= float(residuals[i + 1][x]) for i in range(3))
            u0 = float(next(r for r in allrows["future_underreporting"] if r["metric"] == metric and r["quantity"] == "unreported_this_week")[x])
            assert all(float(r[x]) <= u0 + 0.001 for r in residuals)
    print("all checks passed", {k: len(v) for k, v in allrows.items()})


if __name__ == "__main__":
    main()
