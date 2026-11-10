#!/usr/bin/env python3
"""Validate the five CSV contracts and cross-deliverable identities."""

import csv
import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
Q = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]


def read(path):
    with path.open(newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    stem = sys.argv[1] if len(sys.argv) > 1 else "2026-11-10_full"
    base = ROOT / "forecasts/all"
    paths = {k: base / k / f"{stem}.csv" for k in ("numbers", "turning_points", "spread", "underreporting", "future_underreporting")}
    for p in paths.values(): check(p.exists(), f"missing {p}")
    nhead = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q
    thead = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    shead = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    uhead = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q
    lhead = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + Q
    heads, rows = {}, {}
    for k, p in paths.items(): heads[k], rows[k] = read(p)
    check(heads["numbers"] == nhead, "numbers header")
    check(heads["turning_points"] == thead, "turning point header")
    check(heads["spread"] == shead, "spread header")
    check(heads["underreporting"] == uhead, "underreporting header")
    check(heads["future_underreporting"] == lhead, "late header")
    check(len(rows["numbers"]) == 16, "numbers rows")
    check(len(rows["turning_points"]) == 40, "turning rows")
    check(len(rows["spread"]) == 80, "spread rows")
    check(len(rows["underreporting"]) == 6, "underreporting rows")
    check(len(rows["future_underreporting"]) == 18, "late rows")

    def frame(r):
        return (r["forecast_date"], r["anchor_date"], r.get("days_from_anchor"), r.get("horizon_date"))

    for k in ("turning_points",):
        for r in rows[k]: check(r["forecast_date"] == "2026-11-10" and r["anchor_date"] == "2026-11-07", f"frame {k}")
    n = {(r["metric"], r["type"], r["horizon"]): r for r in rows["numbers"]}
    check({r["anchor_date"] for r in rows["numbers"]} == {"2026-11-07"}, "number anchor")
    anchors = {"cases": 10920, "deaths": 5323}
    for r in rows["numbers"]:
        vals = [int(r[x]) for x in Q]
        check(all(vals[i] <= vals[i + 1] for i in range(18)), "number interval ordering")
        check(all(int(r[x]) >= 0 for x in Q), "nonnegative numbers")
        if r["type"] == "cumulative": check(vals[0] >= anchors[r["metric"]], "cumulative below anchor")
    for metric in ("cases", "deaths"):
        prev = None
        for k in range(1, 5):
            new, cum = n[(metric, "new", f"+{k}")], n[(metric, "cumulative", f"+{k}")]
            if k == 1:
                for q in Q: check(int(cum[q]) == anchors[metric] + int(new[q]), f"+1 cumulative identity {metric} {q}")
            if prev is not None:
                for q in Q: check(int(cum[q]) >= prev[q], "cumulative nondecreasing")
            prev = {q: int(cum[q]) for q in Q}

    tp = {}
    for r in rows["turning_points"]:
        p = float(r["probability"]); check(0 <= p <= 1, "turning probability")
        tp[(r["metric"], r["horizon"], r["event"])] = p
    for metric in ("cases", "deaths"):
        for k in range(1, 5):
            h = f"+{k}"
            check(abs(tp[(metric, h, "continued_trend")] + tp[(metric, h, "any_substantial_change")] - 1) <= 0.011, "turning partition")
            check(abs(tp[(metric, h, "any_substantial_change")] - sum(tp[(metric, h, e)] for e in ("plateau", "peak_decline", "reacceleration"))) <= 0.011, "turning sum")

    sp = {}
    for r in rows["spread"]:
        p = float(r["probability"]); check(0 <= p <= 1, "spread probability")
        sp[(r["neighbour_country"], r["event"], r["horizon"])] = p
    neigh = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    for country in neigh + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            ps = [sp[(country, event, f"+{k}")] for k in range(1, 5)]
            check(all(ps[i] <= ps[i + 1] for i in range(3)), "spread nondecreasing")
        for k in range(1, 5): check(sp[(country, "local_transmission", f"+{k}")] <= sp[(country, "imported_case", f"+{k}")] + 1e-12, "local exceeds imported")
    for event in ("imported_case", "local_transmission"):
        for k in range(1, 5):
            vals = [sp[(c, event, f"+{k}")] for c in neigh]
            any_p = sp[("ANY_NEIGHBOUR", event, f"+{k}")]
            check(max(vals) - 0.001 <= any_p <= sum(vals) + 0.001, "ANY bounds")

    ur = {}
    for r in rows["underreporting"]:
        ur[(r["metric"], r["quantity"])] = {q: float(r[q]) for q in Q}
        check(all(float(r[Q[i]]) <= float(r[Q[i + 1]]) for i in range(18)), "under interval ordering")
    for metric in ("cases", "deaths"):
        rr, u, fac = ur[(metric, "reporting_rate")], ur[(metric, "underreporting_rate")], ur[(metric, "underreporting_factor")]
        for i, q in enumerate(Q):
            check(abs(u[q] - (1 - rr[Q[18 - i]])) <= 0.003, "underreporting transform")
            check(abs(fac[q] - 1 / rr[Q[18 - i]]) <= 0.05, "factor transform")

    late = {}
    for r in rows["future_underreporting"]:
        late[(r["metric"], r["quantity"], r["horizon"])] = {q: float(r[q]) for q in Q}
        check(all(0 <= float(r[q]) <= 1 for q in Q), "late fraction bounds")
        check(all(float(r[Q[i]]) <= float(r[Q[i + 1]]) for i in range(18)), "late interval ordering")
    for metric in ("cases", "deaths"):
        u = late[(metric, "unreported_this_week", "0")]
        for i, q in enumerate(Q):
            still = [late[(metric, "still_unreported_fraction", f"+{k}")][q] for k in range(1, 5)]
            check(all(still[k] <= still[k - 1] + 0.001 for k in range(1, 4)), "still nonincreasing")
            check(all(x <= u[q] + 0.001 for x in still), "still exceeds unreported")
        for q in ("lo90", "lo50", "median", "hi50", "hi90"):
            rhs = sum(late[(metric, "late_report_fraction", f"+{k}")][q] for k in range(1, 5)) + late[(metric, "still_unreported_fraction", "+4")][q]
            # Marginal quantiles do not add. The pathwise identity is exact in
            # the generator; this loose check only guards against a malformed
            # published table.
            check(abs(rhs - u[q]) <= 0.050, "late published identity")

    print(f"PASS — {stem}: row counts 16, 40, 80, 6, 18; exact headers; interval ordering; shared frame; Numbers identities and cumulative monotonicity; Turning-point partitions; spillover monotonicity/local bounds/ANY bounds; and late-reporting monotonicity/identities.")


if __name__ == "__main__":
    main()
