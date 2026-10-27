#!/usr/bin/env python3
"""Schema and cross-deliverable checks for the 2026-10-27 forecast set."""

import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TAG = sys.argv[1] if len(sys.argv) > 1 else "2026-10-27_full_v3.csv"
BASE = ROOT / "forecasts/all"
NUM_H = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]


def load(sub):
    p = BASE / sub / TAG
    with p.open(newline="") as f:
        return list(csv.DictReader(f)), list(csv.reader(p.open(newline="")))[0]


def vals(row):
    return [float(row[x]) for x in NUM_H]


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    nums, hn = load("numbers")
    tp, ht = load("turning_points")
    sp, hs = load("spread")
    ur, hu = load("underreporting")
    fr, hf = load("future_underreporting")
    nh = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + NUM_H
    th = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    sh = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    uh = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + NUM_H
    fh = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + NUM_H
    check(hn == nh, "numbers header")
    check(ht == th, "turning header")
    check(hs == sh, "spread header")
    check(hu == uh, "underreporting header")
    check(hf == fh, "future-underreporting header")
    check(len(nums) == 16 and len(tp) == 40 and len(sp) == 80 and len(ur) == 6 and len(fr) == 18, "row counts")

    frames = [(r["forecast_date"], r["anchor_date"]) for r in nums] + [(r["forecast_date"], r["anchor_date"]) for r in tp] + [(r["forecast_date"], r["anchor_date"]) for r in sp] + [(r["forecast_date"], r["anchor_date"]) for r in ur] + [(r["forecast_date"], r["anchor_date"]) for r in fr]
    check(len(set(frames)) == 1 and frames[0] == ("2026-10-27", "2026-10-24"), "shared frame")
    check({r["country"] for r in nums + tp + ur + fr} == {"DRC"}, "country")

    for rows in (nums, ur, fr):
        for r in rows:
            v = vals(r)
            check(all(v[i] <= v[i + 1] + 1e-9 for i in range(18)), "interval ordering")

    for metric in ("cases", "deaths"):
        new = {r["horizon"]: vals(r) for r in nums if r["metric"] == metric and r["type"] == "new"}
        cum = {r["horizon"]: vals(r) for r in nums if r["metric"] == metric and r["type"] == "cumulative"}
        anchor = 9964 if metric == "cases" else 4841
        for h in ("+1", "+2", "+3", "+4"):
            check(all(x >= 0 for x in new[h]), "negative new")
            check(all(x >= anchor for x in cum[h]), "cumulative below anchor")
        for h1, h2 in zip(("+1", "+2", "+3"), ("+2", "+3", "+4")):
            check(all(cum[h1][i] <= cum[h2][i] for i in range(19)), "cumulative not monotone")
        check(all(cum["+1"][i] == anchor + new["+1"][i] for i in range(19)), "+1 cumulative bridge")

        rows = [r for r in tp if r["metric"] == metric]
        by_h = {h: {r["event"]: float(r["probability"]) for r in rows if r["horizon"] == h} for h in ("+1", "+2", "+3", "+4")}
        for h, p in by_h.items():
            check(abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= 1e-9, "turning identity one")
            check(abs(p["any_substantial_change"] - p["plateau"] - p["peak_decline"] - p["reacceleration"]) <= 1e-9, "turning identity two")

    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    for event in ("imported_case", "local_transmission"):
        for n in neighbours + ["ANY_NEIGHBOUR"]:
            p = [float(r["probability"]) for r in sp if r["event"] == event and r["neighbour_country"] == n]
            check(all(p[i] <= p[i + 1] + 0.001 for i in range(3)), "spillover not monotone")
    for h in ("+1", "+2", "+3", "+4"):
        for n in neighbours:
            imp = float(next(r["probability"] for r in sp if r["horizon"] == h and r["neighbour_country"] == n and r["event"] == "imported_case"))
            loc = float(next(r["probability"] for r in sp if r["horizon"] == h and r["neighbour_country"] == n and r["event"] == "local_transmission"))
            check(loc <= imp + 0.001, "local exceeds imported")
        for event in ("imported_case", "local_transmission"):
            ps = [float(next(r["probability"] for r in sp if r["horizon"] == h and r["neighbour_country"] == n and r["event"] == event)) for n in neighbours]
            anyp = float(next(r["probability"] for r in sp if r["horizon"] == h and r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event))
            check(max(ps) - 0.001 <= anyp <= min(1.0, sum(ps)) + 0.001, "ANY bounds")

    for metric in ("cases", "deaths"):
        rows = {r["quantity"]: vals(r) for r in ur if r["metric"] == metric}
        for i in range(19):
            check(abs(rows["underreporting_rate"][i] - (1 - rows["reporting_rate"][18 - i])) <= 0.002, "underreporting rate transform")
            check(abs(rows["underreporting_factor"][i] - 1 / rows["reporting_rate"][18 - i]) <= 0.02, "factor transform")

    for metric in ("cases", "deaths"):
        rows = {r["quantity"]: r for r in fr if r["metric"] == metric}
        u = vals(rows["unreported_this_week"])
        still = [vals(next(r for r in fr if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        for i in range(4):
            check(all(0 <= x <= 1 for x in still[i]), "late range")
            check(all(still[i][j] <= u[j] + 0.002 for j in range(19)), "still above current")
            if i:
                check(all(still[i][j] <= still[i - 1][j] + 0.002 for j in range(19)), "still not decreasing")
        late = [vals(next(r for r in fr if r["metric"] == metric and r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{k}")) for k in range(1, 5)]
        check(all(0 <= x <= 1 for q in late for x in q), "late range")
    print(f"PASS {TAG}: numbers={len(nums)} turning_points={len(tp)} spread={len(sp)} underreporting={len(ur)} future_underreporting={len(fr)}")


if __name__ == "__main__":
    main()
