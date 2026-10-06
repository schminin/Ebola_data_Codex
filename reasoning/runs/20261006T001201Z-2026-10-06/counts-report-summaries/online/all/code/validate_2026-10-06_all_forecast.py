"""Validation checks for the 2026-10-06 five-file forecast set."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SUFFIX = "_v2"
OUT = ROOT / "forecasts/all"
I = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
     "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
Q = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
NEIGHBOURS = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]


def read(sub):
    p = OUT / sub / f"2026-10-06_full{SUFFIX}.csv"
    with p.open(newline="") as f:
        return p, list(csv.DictReader(f))


def fail(msg):
    raise AssertionError(msg)


def main():
    expected = {
        "numbers": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + I,
        "turning_points": ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"],
        "spread": ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"],
        "underreporting": ["forecast_date", "anchor_date", "country", "metric", "quantity"] + I,
        "future_underreporting": ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + I,
    }
    files = {}
    for sub, header in expected.items():
        p, rows = read(sub)
        files[sub] = rows
        if list(rows[0].keys()) != header:
            fail(f"{sub} header mismatch")
        if any(r["forecast_date"] != "2026-10-06" for r in rows):
            fail(f"{sub} forecast date mismatch")
        for r in rows:
            if I and sub in {"numbers", "underreporting", "future_underreporting"}:
                vals = [float(r[x]) for x in I]
                if vals != sorted(vals):
                    fail(f"{sub} interval ordering")

    if len(files["numbers"]) != 16 or len(files["turning_points"]) != 40 or len(files["spread"]) != 80 or len(files["underreporting"]) != 6 or len(files["future_underreporting"]) != 18:
        fail("row count")

    # Shared frame.
    frame = {(r["anchor_date"], r["days_from_anchor"], r["horizon"], r["horizon_date"]) for r in files["numbers"]}
    if len(frame) != 4:
        fail("numbers shared frame")
    for sub in ["turning_points", "spread"]:
        f2 = {(r["anchor_date"], r["horizon"], r["horizon_date"]) for r in files[sub]}
        if f2 != {(a, h, d) for a, _, h, d in frame}:
            fail(f"{sub} shared frame")

    # Numbers and monotonic cumulative output.
    anchor = {"cases": 8442, "deaths": 4080}
    for metric in ["cases", "deaths"]:
        new = {r["horizon"]: r for r in files["numbers"] if r["metric"] == metric and r["type"] == "new"}
        cum = {r["horizon"]: r for r in files["numbers"] if r["metric"] == metric and r["type"] == "cumulative"}
        for h in ["+1", "+2", "+3", "+4"]:
            for col in I:
                if int(cum[h][col]) < anchor[metric]:
                    fail("cumulative below anchor")
                if h == "+1" and int(cum[h][col]) != anchor[metric] + int(new[h][col]):
                    fail("+1 cumulative bridge")
        for h1, h2 in zip(["+1", "+2", "+3"], ["+2", "+3", "+4"]):
            if any(int(cum[h2][x]) < int(cum[h1][x]) for x in I):
                fail("cumulative not non-decreasing")

    # Turning-point identities and range.
    for metric in ["cases", "deaths"]:
        for h in ["+1", "+2", "+3", "+4"]:
            rows = {r["event"]: r for r in files["turning_points"] if r["metric"] == metric and r["horizon"] == h}
            for r in rows.values():
                if not 0 <= float(r["probability"]) <= 1:
                    fail("turning probability range")
            if abs(float(rows["continued_trend"]["probability"]) + float(rows["any_substantial_change"]["probability"]) - 1) > 1e-9:
                fail("turning complement")
            if abs(float(rows["any_substantial_change"]["probability"]) - sum(float(rows[e]["probability"]) for e in ["plateau", "peak_decline", "reacceleration"])) > 1e-9:
                fail("turning component sum")

    # Spread: monotone, local <= imported, and union bounds on displayed values.
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ["imported_case", "local_transmission"]:
            rr = [r for r in files["spread"] if r["neighbour_country"] == nb and r["event"] == event]
            vals = [float(r["probability"]) for r in sorted(rr, key=lambda x: x["horizon"])]
            if vals != sorted(vals):
                fail("spread not monotone")
        if nb != "ANY_NEIGHBOUR":
            for h in ["+1", "+2", "+3", "+4"]:
                imp = float(next(r for r in files["spread"] if r["neighbour_country"] == nb and r["event"] == "imported_case" and r["horizon"] == h)["probability"])
                loc = float(next(r for r in files["spread"] if r["neighbour_country"] == nb and r["event"] == "local_transmission" and r["horizon"] == h)["probability"])
                if loc > imp + 1e-9:
                    fail("local exceeds imported")
    for event in ["imported_case", "local_transmission"]:
        for h in ["+1", "+2", "+3", "+4"]:
            ps = [float(next(r for r in files["spread"] if r["neighbour_country"] == nb and r["event"] == event and r["horizon"] == h)["probability"]) for nb in NEIGHBOURS]
            a = float(next(r for r in files["spread"] if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == h)["probability"])
            if not max(ps) - 1e-9 <= a <= min(1, sum(ps)) + 1e-9:
                fail("ANY bounds")

    # Underreporting transforms after display rounding; allow one unit in the
    # last displayed decimal.
    for metric in ["cases", "deaths"]:
        rows = {r["quantity"]: r for r in files["underreporting"] if r["metric"] == metric}
        for idx, col in enumerate(I):
            rate = float(rows["reporting_rate"][col])
            under = float(rows["underreporting_rate"][I[-1 - idx]])
            factor = float(rows["underreporting_factor"][I[-1 - idx]])
            if abs(rate + under - 1) > 0.0011 or abs(factor - 1 / rate) > 0.011 or factor <= 0:
                fail("underreporting transform")
        if float(rows["reporting_rate"]["lo90"]) >= float(rows["reporting_rate"]["hi90"]):
            fail("reporting rate bounds")

    # Late reporting monotonicity and partition checks at scenario level are
    # guaranteed by the generator; here we check displayed constraints.
    for metric in ["cases", "deaths"]:
        rows = [r for r in files["future_underreporting"] if r["metric"] == metric]
        u = next(r for r in rows if r["quantity"] == "unreported_this_week")
        for col in I:
            uval = float(u[col])
            still = [float(next(r for r in rows if r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{j}")[col]) for j in range(1, 5)]
            late = [float(next(r for r in rows if r["quantity"] == "late_report_fraction" and r["horizon"] == f"+{j}")[col]) for j in range(1, 5)]
            # Quantile identities need not hold after taking separate
            # percentiles; the scenario-level identity is enforced by the
            # generator.  Check the displayed median identity explicitly.
            identity_error = abs(uval - sum(late) - still[-1]) if col == "median" else 0.0
            if any(still[j] > still[j - 1] + 1e-9 for j in range(1, 4)) or any(v > uval + 1e-9 for v in still) or identity_error > 0.02:
                fail("late-reporting constraint")
    print("all checks passed for 2026-10-06_full_v2.csv")


if __name__ == "__main__":
    main()
