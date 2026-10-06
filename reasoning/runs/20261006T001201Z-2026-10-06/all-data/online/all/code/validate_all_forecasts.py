#!/usr/bin/env python3
"""Structural and cross-file checks for a generated forecast set."""
import csv
import datetime as dt
from pathlib import Path

DATE = "2026-10-06"
STEM = "2026-10-06_full_v4"
ROOT = Path("forecasts/all")
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

HEADERS = {
    "numbers": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + QCOLS,
    "turning_points": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"],
    "spread": ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"],
    "underreporting": ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QCOLS,
    "future_underreporting": ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + QCOLS,
}


def load(name):
    p = ROOT / name / f"{STEM}.csv"
    with p.open(newline="") as f:
        r = csv.DictReader(f)
        rows = list(r)
        assert r.fieldnames == HEADERS[name], (name, r.fieldnames)
    assert all(x["forecast_date"] == DATE for x in rows)
    assert all(x["country"] == "DRC" for x in rows if "country" in x)
    return rows


def ordered(vals):
    return all(a <= b for a, b in zip(vals, vals[1:]))


def main():
    ns = {k: load(k) for k in HEADERS}
    assert len(ns["numbers"]) == 16
    assert len(ns["turning_points"]) == 40
    assert len(ns["spread"]) == 80
    assert len(ns["underreporting"]) == 6
    assert len(ns["future_underreporting"]) == 18

    for name in ("numbers", "underreporting", "future_underreporting"):
        for row in ns[name]:
            vals = [float(row[x]) for x in QCOLS]
            assert ordered(vals), (name, row)

    # Shared frame.
    num_frame = {(r["anchor_date"], r["horizon"], r["horizon_date"], r["days_from_anchor"]) for r in ns["numbers"]}
    tp_frame = {(r["anchor_date"], r["horizon"], r["horizon_date"], r["days_from_anchor"]) for r in ns["turning_points"]}
    assert num_frame == tp_frame
    sp_frame = {(r["anchor_date"], r["horizon"], r["horizon_date"]) for r in ns["spread"] if r["neighbour_country"] != "ANY_NEIGHBOUR"}
    assert sp_frame == {(a, h, d) for a, h, d, _ in num_frame}
    assert {r["anchor_date"] for r in ns["future_underreporting"]} == {"2026-10-02"}

    # Numbers: nonnegative integer intervals, cumulative monotonicity, and +1
    # shift identity from the one joint path construction.
    anchor = {"cases": 8442, "deaths": 4080}
    by = {(r["metric"], r["type"], r["horizon"]): r for r in ns["numbers"]}
    for r in ns["numbers"]:
        assert all(float(r[x]).is_integer() and float(r[x]) >= 0 for x in QCOLS)
    for metric in ("cases", "deaths"):
        for k in range(1, 5):
            c = by[(metric, "cumulative", f"+{k}")]
            n = by[(metric, "new", f"+{k}")]
            if k == 1:
                assert all(int(c[x]) == anchor[metric] + int(n[x]) for x in QCOLS), metric
            if k > 1:
                prev = by[(metric, "cumulative", f"+{k-1}")]
                assert all(int(c[x]) >= int(prev[x]) for x in QCOLS)
            assert all(int(c[x]) >= anchor[metric] for x in QCOLS)

    # Turning-point partitions and event names.
    expected_events = {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
    for metric in ("cases", "deaths"):
        for h in ("+1", "+2", "+3", "+4"):
            d = {(r["event"]): float(r["probability"]) for r in ns["turning_points"] if r["metric"] == metric and r["horizon"] == h}
            assert set(d) == expected_events
            assert abs(d["continued_trend"] + d["any_substantial_change"] - 1) < 1e-9
            assert abs(d["any_substantial_change"] - d["plateau"] - d["peak_decline"] - d["reacceleration"]) < 1e-9
            assert all(0 <= x <= 1 for x in d.values())

    # Spillover monotonicity, local <= imported, and rounded ANY bounds.
    sp = {(r["neighbour_country"], r["event"], r["horizon"]): float(r["probability"]) for r in ns["spread"]}
    for n in ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia", "ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            vals = [sp[(n, event, f"+{k}")] for k in range(1, 5)]
            assert ordered(vals), (n, event, vals)
        for k in range(1, 5):
            assert sp[(n, "local_transmission", f"+{k}")] <= sp[(n, "imported_case", f"+{k}")] + 1e-9
    for event in ("imported_case", "local_transmission"):
        for k in range(1, 5):
            ps = [sp[(n, event, f"+{k}")] for n in ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]]
            anyp = sp[("ANY_NEIGHBOUR", event, f"+{k}")]
            assert max(ps) <= anyp + 0.001
            assert anyp <= min(1.0, sum(ps)) + 0.001

    # Monotone transforms and late-reporting partition checks at the displayed
    # precision.  Exact identities are pathwise in the generator; quantiles are
    # checked for their required order and bounds here.
    ur = {(r["metric"], r["quantity"]): r for r in ns["underreporting"]}
    for metric in ("cases", "deaths"):
        rr = [float(ur[(metric, "reporting_rate")][x]) for x in QCOLS]
        uu = [float(ur[(metric, "underreporting_rate")][x]) for x in QCOLS]
        ff = [float(ur[(metric, "underreporting_factor")][x]) for x in QCOLS]
        assert all(abs(uu[i] - (1 - rr[-1-i])) <= 0.012 for i in range(19))
        assert all(0 <= x <= 1 for x in rr + uu)
        assert all(x >= 1 for x in ff)
    for r in ns["future_underreporting"]:
        assert all(0 <= float(r[x]) <= 1 for x in QCOLS)
    for metric in ("cases", "deaths"):
        for q in QCOLS:
            s = [float(r[q]) for r in ns["future_underreporting"] if r["metric"] == metric and r["quantity"] == "still_unreported_fraction"]
            assert all(s[i] >= s[i+1] - 0.001 for i in range(3))
            u0 = next(float(r[q]) for r in ns["future_underreporting"] if r["metric"] == metric and r["quantity"] == "unreported_this_week")
            assert all(x <= u0 + 0.001 for x in s)

    print("validated", {k: len(v) for k, v in ns.items()}, "stem", STEM)


if __name__ == "__main__":
    main()
