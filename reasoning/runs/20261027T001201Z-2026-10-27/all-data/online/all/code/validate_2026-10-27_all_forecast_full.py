"""Self-checks for the five 2026-10-27 forecast artifacts."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
META = dict(line.strip().split("=", 1) for line in (ROOT / "tmp/forecast_run_2026-10-27.txt").read_text().splitlines() if "=" in line)
FILES = {k: Path(v) for k, v in META.items() if k in {"numbers", "turning_points", "spread", "underreporting", "future_underreporting"}}
Q = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]


def rows(k):
    with FILES[k].open(newline="") as f:
        return list(csv.DictReader(f))


def values(r):
    return [float(r[x]) for x in Q]


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    n, t, s, u, l = (rows(k) for k in ["numbers", "turning_points", "spread", "underreporting", "future_underreporting"])
    check(len(n) == 16, "numbers row count")
    check(len(t) == 40, "turning-point row count")
    check(len(s) == 80, "spread row count")
    check(len(u) == 6, "underreporting row count")
    check(len(l) == 18, "late-reporting row count")

    expected_headers = {
        "numbers": "forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
        "turning_points": "forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability",
        "spread": "forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability",
        "underreporting": "forecast_date,anchor_date,country,metric,quantity,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
        "future_underreporting": "forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
    }
    for k, f in FILES.items():
        with f.open() as fh:
            header = fh.readline().strip()
        check(header == expected_headers[k], f"header {k}")

    for r in n + u + l:
        check(all(a <= b + 1e-12 for a, b in zip(values(r), values(r)[1:])), "interval ordering")

    # Shared frame.
    for group in [n, t, s, l]:
        check({r["forecast_date"] for r in group} == {"2026-10-27"}, "forecast date")
        check({r["anchor_date"] for r in group} == {"2026-10-24"}, "anchor date")
    check({r["current_week_ending"] for r in l} == {"2026-10-25"}, "current week ending")

    # Numbers: +1 cumulative is anchor + +1 new at every quantile; all later
    # cumulative quantiles are nondecreasing and at least the anchor.
    for metric in ["cases", "deaths"]:
        new = {r["horizon"]: r for r in n if r["metric"] == metric and r["type"] == "new"}
        cum = {r["horizon"]: r for r in n if r["metric"] == metric and r["type"] == "cumulative"}
        anchor = 9964 if metric == "cases" else 4841
        for q in Q:
            check(int(cum["+1"][q]) == anchor + int(new["+1"][q]), f"+1 cumulative {metric} {q}")
            cvals = [int(cum[f"+{k}"][q]) for k in range(1, 5)]
            check(cvals[0] >= anchor and all(a <= b for a, b in zip(cvals, cvals[1:])), f"cumulative monotonic {metric} {q}")

    # Turning points: rounded probabilities retain the required identities.
    for metric in ["cases", "deaths"]:
        for h in ["+1", "+2", "+3", "+4"]:
            d = {(r["event"]): float(r["probability"]) for r in t if r["metric"] == metric and r["horizon"] == h}
            check(abs(d["continued_trend"] + d["any_substantial_change"] - 1) <= 0.011, "turning complement")
            check(abs(d["any_substantial_change"] - d["plateau"] - d["peak_decline"] - d["reacceleration"]) <= 0.011, "turning partition")

    # Spillover: cumulative, local <= imported, and union bounds.  Bounds are
    # checked with one rounding unit of tolerance.
    countries = sorted({r["neighbour_country"] for r in s})
    for c in countries:
        for e in ["imported_case", "local_transmission"]:
            prev = -1
            for h in ["+1", "+2", "+3", "+4"]:
                p = next(float(r["probability"]) for r in s if r["neighbour_country"] == c and r["event"] == e and r["horizon"] == h)
                check(p + 0.001 >= prev, "spillover monotone")
                prev = p
        for h in ["+1", "+2", "+3", "+4"]:
            imp = next(float(r["probability"]) for r in s if r["neighbour_country"] == c and r["event"] == "imported_case" and r["horizon"] == h)
            loc = next(float(r["probability"]) for r in s if r["neighbour_country"] == c and r["event"] == "local_transmission" and r["horizon"] == h)
            check(loc <= imp + 0.001, "local exceeds imported")
    for e in ["imported_case", "local_transmission"]:
        for h in ["+1", "+2", "+3", "+4"]:
            vals = [float(r["probability"]) for r in s if r["neighbour_country"] not in {"ANY_NEIGHBOUR"} and r["event"] == e and r["horizon"] == h]
            anyp = next(float(r["probability"]) for r in s if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == e and r["horizon"] == h)
            check(max(vals) - 0.001 <= anyp <= min(1, sum(vals)) + 0.001, "ANY bounds")

    # Late report fractions: still-unreported is non-increasing at every
    # quantile and does not exceed the current missing share.
    for metric in ["cases", "deaths"]:
        base = next(r for r in l if r["metric"] == metric and r["quantity"] == "unreported_this_week")
        for q in Q:
            sv = [float(next(r for r in l if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}")[q]) for k in range(1, 5)]
            check(all(a + 1e-12 >= b for a, b in zip(sv, sv[1:])), "still-unreported monotone")
            check(all(x <= float(base[q]) + 1e-12 for x in sv), "still-unreported bound")
    print("PASS: row counts, exact headers, intervals, shared frame, numbers, turning points, spillover, and late-reporting checks")


if __name__ == "__main__":
    main()
