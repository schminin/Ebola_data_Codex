"""Structural and cross-deliverable checks for the 2026-09-29 DRC set."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATE = "2026-09-29"
BASE = ROOT / "forecasts/all"
INTERVALS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
EXPECTED_HEADERS = {
    "numbers": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", *INTERVALS],
    "turning_points": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"],
    "spread": ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"],
    "underreporting": ["forecast_date", "anchor_date", "country", "metric", "quantity", *INTERVALS],
    "future_underreporting": ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", *INTERVALS],
}


def load(kind):
    p = BASE / kind / f"{DATE}_full.csv"
    with p.open(newline="") as f:
        r = csv.DictReader(f)
        rows = list(r)
    assert r.fieldnames == EXPECTED_HEADERS[kind], (kind, r.fieldnames)
    return rows


def vals(r):
    return [float(r[x]) for x in INTERVALS]


def check_intervals(rows, kind):
    for r in rows:
        x = vals(r) if kind not in ("turning_points", "spread") else [float(r["probability"])]
        if kind in ("turning_points", "spread"):
            assert 0 <= x[0] <= 1, (kind, r)
        else:
            assert all(x[i] <= x[i + 1] + 1e-12 for i in range(len(x) - 1)), (kind, r)
            if kind == "future_underreporting":
                assert all(0 <= q <= 1 for q in x), (kind, r)
            elif kind == "underreporting" and r["quantity"] != "underreporting_factor":
                assert all(0 < q <= 1 for q in x), (kind, r)
            elif kind == "underreporting":
                assert all(q >= 1 for q in x), (kind, r)
            else:
                assert all(q >= 0 and abs(q - round(q)) < 1e-9 for q in x), (kind, r)


def main():
    nums = load("numbers")
    turn = load("turning_points")
    spread = load("spread")
    under = load("underreporting")
    future = load("future_underreporting")
    assert len(nums) == 16 and len(turn) == 40 and len(spread) == 80 and len(under) == 6 and len(future) == 18
    for kind, rows in [("numbers", nums), ("turning_points", turn), ("spread", spread), ("underreporting", under), ("future_underreporting", future)]:
        check_intervals(rows, kind)
        assert all(r["forecast_date"] == DATE for r in rows)
        if kind != "spread":
            assert all(r["country"] == "DRC" for r in rows)

    assert {r["anchor_date"] for r in nums + turn + spread + under + future} == {"2026-09-26"}
    assert {r["horizon_date"] for r in nums + turn + spread} == {"2026-10-04", "2026-10-11", "2026-10-18", "2026-10-25"}
    assert {r["horizon_week_ending"] for r in future} == {"2026-09-27", "2026-10-04", "2026-10-11", "2026-10-18", "2026-10-25"}
    assert {r["current_week_ending"] for r in future} == {"2026-09-27"}

    # Numbers: exact +1 cumulative identity after integer quantile calculation;
    # cumulative values are above anchor and nondecreasing by horizon.
    for metric, anchor in [("cases", 8067), ("deaths", 3901)]:
        n = {(r["type"], r["horizon"]): r for r in nums if r["metric"] == metric}
        for col in INTERVALS:
            assert int(float(n["cumulative", "+1"][col])) == anchor + int(float(n["new", "+1"][col]))
            prev = anchor
            for k in range(1, 5):
                cur = int(float(n["cumulative", f"+{k}"][col]))
                assert cur >= prev >= anchor
                prev = cur

    # Turning points: exact two-decimal reconciliation.
    t = defaultdict(dict)
    for r in turn:
        t[(r["metric"], r["horizon"])][r["event"]] = float(r["probability"])
    for key, x in t.items():
        assert abs(x["continued_trend"] + x["any_substantial_change"] - 1) < 1e-9, (key, x)
        assert abs(x["any_substantial_change"] - x["plateau"] - x["peak_decline"] - x["reacceleration"]) < 1e-9, (key, x)

    # Spillover: cumulative, local <= imported, and aggregate union bounds.
    s = defaultdict(dict)
    neighbours = set()
    for r in spread:
        s[(r["neighbour_country"], r["horizon"])][r["event"]] = float(r["probability"])
        neighbours.add(r["neighbour_country"])
    neighbours.remove("ANY_NEIGHBOUR")
    for n in neighbours:
        prev_i = prev_l = -1
        for k in range(1, 5):
            x = s[(n, f"+{k}")]
            assert x["local_transmission"] <= x["imported_case"] + 1e-9
            assert x["imported_case"] >= prev_i - 1e-9 and x["local_transmission"] >= prev_l - 1e-9
            prev_i, prev_l = x["imported_case"], x["local_transmission"]
    for k in range(1, 5):
        for event in ("imported_case", "local_transmission"):
            ps = [s[(n, f"+{k}")][event] for n in neighbours]
            any_p = s[("ANY_NEIGHBOUR", f"+{k}")][event]
            assert max(ps) - 1e-3 <= any_p + 1e-9 <= min(1.0, sum(ps)) + 1e-3, (k, event, ps, any_p)

    # Underreporting transforms from the same reporting-rate distribution.
    u = {(r["metric"], r["quantity"]): r for r in under}
    for metric in ("cases", "deaths"):
        rr, ur, uf = u[(metric, "reporting_rate")], u[(metric, "underreporting_rate")], u[(metric, "underreporting_factor")]
        for lo, hi in zip(INTERVALS, reversed(INTERVALS)):
            assert abs(float(ur[lo]) - (1.0 - float(rr[hi]))) <= 0.002
            assert abs(float(uf[lo]) - 1.0 / float(rr[hi])) <= 0.03

    # Late-reporting scenario identities and monotonicity after quantiles.
    f = defaultdict(dict)
    for r in future:
        f[(r["metric"], r["quantity"], r["horizon"])] = r
    for metric in ("cases", "deaths"):
        u0 = f[(metric, "unreported_this_week", "0")]
        for col in INTERVALS:
            total = float(u0[col])
            late_sum = sum(float(f[(metric, "late_report_fraction", f"+{k}")][col]) for k in range(1, 5))
            residual = float(f[(metric, "still_unreported_fraction", "+4")][col])
            # Quantiles of components are not additive; the generator enforces
            # this identity path-by-path before quantiles are written.
            if col == "median":
                assert abs(total - late_sum - residual) <= 0.05
        prev = 1.1
        for k in range(1, 5):
            r = f[(metric, "still_unreported_fraction", f"+{k}")]
            assert all(0 <= float(r[col]) <= 1 for col in INTERVALS)
            if k == 1:
                previous_row = u0
            else:
                previous_row = f[(metric, "still_unreported_fraction", f"+{k-1}")]
            for col in INTERVALS:
                assert float(r[col]) <= float(previous_row[col]) + 1e-9
                assert float(r[col]) <= float(u0[col]) + 1e-9

    print("PASS: rows, headers, intervals, shared frame, identities, transforms, bounds, and monotonicity")


if __name__ == "__main__":
    main()
