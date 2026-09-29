#!/usr/bin/env python3
"""Structural and reconciliation checks for the five forecast CSVs."""
import csv
import os
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
DATE = "2026-09-29"
BASE = os.path.join(ROOT, "forecasts/all")
Q = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
     "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
EXPECTED = {
    "numbers": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q,
    "turning": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"],
    "spread": ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"],
    "under": ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q,
    "late": ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + Q,
}
FILES = {
    "numbers": "numbers/2026-09-29_full.csv",
    "turning": "turning_points/2026-09-29_full.csv",
    "spread": "spread/2026-09-29_full.csv",
    "under": "underreporting/2026-09-29_full.csv",
    "late": "future_underreporting/2026-09-29_full.csv",
}


def load(kind):
    with open(os.path.join(BASE, FILES[kind]), newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        assert r.fieldnames == EXPECTED[kind], (kind, r.fieldnames)
        return list(r)


def nums(row, keys=Q):
    return [float(row[k]) for k in keys]


def ordered(values):
    return all(values[i] <= values[i+1] + 1e-9 for i in range(len(values)-1))


def main():
    n = load("numbers"); t = load("turning"); s = load("spread"); u = load("under"); l = load("late")
    assert len(n) == 16 and len(t) == 40 and len(s) == 80 and len(u) == 6 and len(l) == 18
    assert all(r["forecast_date"] == DATE for rows in (n,t,s,u,l) for r in rows)
    assert all(r["country"] == "DRC" for rows in (n,u,l) for r in rows)
    assert {r["anchor_date"] for rows in (n,t,s,u,l) for r in rows} == {"2026-09-27"}
    assert {r["horizon_date"] for r in n+t} == {"2026-10-04", "2026-10-11", "2026-10-18", "2026-10-25"}
    assert {r["horizon_date"] for r in s} == {"2026-10-04", "2026-10-11", "2026-10-18", "2026-10-25"}

    # Numbers: ordered intervals, integer non-negative new counts, cumulative
    # translations and monotone cumulative paths.
    by = {(r["metric"], r["type"], r["horizon"]): r for r in n}
    for r in n:
        q = nums(r)
        assert ordered(q)
        if r["type"] == "new":
            assert all(x >= 0 and x.is_integer() for x in q)
        else:
            assert all(x >= (8116 if r["metric"] == "cases" else 3924) for x in q)
    for metric, anchor in (("cases",8116),("deaths",3924)):
        for qname in Q:
            assert float(by[(metric,"cumulative","+1")][qname]) == anchor + float(by[(metric,"new","+1")][qname])
        for typ in ("cumulative",):
            prev = None
            for k in range(1,5):
                vals = nums(by[(metric,typ,f"+{k}")])
                if prev is not None:
                    assert all(a <= b for a,b in zip(prev, vals))
                prev = vals

    # Turning points: event partition at the displayed precision.
    for metric in ("cases", "deaths"):
        for h in ("+1","+2","+3","+4"):
            rows = {(r["event"]): float(r["probability"]) for r in t if r["metric"] == metric and r["horizon"] == h}
            assert abs(rows["continued_trend"] + rows["any_substantial_change"] - 1) <= .001
            assert abs(rows["any_substantial_change"] - sum(rows[e] for e in ("plateau","peak_decline","reacceleration"))) <= .011
            assert all(0 <= p <= 1 for p in rows.values())

    # Spillover: ordered horizon risks and local risk below import risk.
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia", "ANY_NEIGHBOUR"]
    for nb in neighbours:
        for event in ("imported_case", "local_transmission"):
            rows = [r for r in s if r["neighbour_country"] == nb and r["event"] == event]
            vals = [float(r["probability"]) for r in sorted(rows, key=lambda x:x["horizon"])]
            assert ordered(vals)
            assert all(0 <= x <= 1 for x in vals)
        if nb != "ANY_NEIGHBOUR":
            for h in ("+1","+2","+3","+4"):
                i = float(next(r["probability"] for r in s if r["neighbour_country"]==nb and r["event"]=="imported_case" and r["horizon"]==h))
                q = float(next(r["probability"] for r in s if r["neighbour_country"]==nb and r["event"]=="local_transmission" and r["horizon"]==h))
                assert q <= i + .001
    for event in ("imported_case", "local_transmission"):
        for h in ("+1","+2","+3","+4"):
            vals = [float(r["probability"]) for r in s if r["neighbour_country"] != "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == h]
            anyp = float(next(r["probability"] for r in s if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == h))
            assert max(vals) - .001 <= anyp <= min(1, sum(vals)) + .001

    # Underreporting transforms, with display rounding tolerance.
    ur = {(r["metric"],r["quantity"]):r for r in u}
    for metric in ("cases","deaths"):
        for q in ("reporting_rate","underreporting_rate","underreporting_factor"):
            assert ordered(nums(ur[(metric,q)]))
        for i, name in enumerate(Q):
            rr = float(ur[(metric,"reporting_rate")][Q[-1-i]])
            under = float(ur[(metric,"underreporting_rate")][name])
            assert abs(under - (1-rr)) <= .002
            fac = float(ur[(metric,"underreporting_factor")][name])
            rr_same_tail = float(ur[(metric,"reporting_rate")][Q[-1-i]])
            assert abs(fac - 1/rr_same_tail) <= .04

    # Late reporting: residual is non-increasing and displayed identities are
    # within rounding tolerance at every quantile.
    for metric in ("cases","deaths"):
        urow = next(r for r in l if r["metric"]==metric and r["quantity"]=="unreported_this_week")
        for name in Q:
            u0 = float(urow[name]); total = 0.0; prev = u0
            for k in range(1,5):
                late = float(next(r for r in l if r["metric"]==metric and r["quantity"]=="late_report_fraction" and r["horizon"]==f"+{k}")[name])
                still = float(next(r for r in l if r["metric"]==metric and r["quantity"]=="still_unreported_fraction" and r["horizon"]==f"+{k}")[name])
                assert 0 <= still <= prev + .002 and still <= u0 + .002
                total += late
                prev = still
            assert abs(total + prev - u0) <= .006
    print("PASS: headers, row counts, shared frame, intervals, transforms, partitions, monotonicity, and reconciliations")


if __name__ == "__main__":
    main()
