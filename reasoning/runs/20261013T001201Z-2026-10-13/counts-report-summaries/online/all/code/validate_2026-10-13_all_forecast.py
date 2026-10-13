"""Structural and cross-deliverable checks for the 2026-10-13 forecast set."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "forecasts/all"
DATE = "2026-10-13"
SUFFIX = "_full.csv"
INTERVALS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
NUM_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVALS
TP_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
SPREAD_HEADER = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
UNDER_HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVALS
LATE_HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVALS


def load(kind):
    paths = sorted((BASE / kind).glob(f"{DATE}_full*.csv"))
    assert paths, f"missing {kind}"
    with paths[0].open() as f:
        r = csv.DictReader(f)
        rows = list(r)
        return r.fieldnames, rows


def interval_check(rows):
    for r in rows:
        vals = [float(r[x]) for x in INTERVALS]
        assert vals == sorted(vals), (r, vals)


def main():
    nh, numbers = load("numbers")
    th, turning = load("turning_points")
    sh, spread = load("spread")
    uh, under = load("underreporting")
    lh, late = load("future_underreporting")
    assert nh == NUM_HEADER and len(numbers) == 16
    assert th == TP_HEADER and len(turning) == 40
    assert sh == SPREAD_HEADER and len(spread) == 80
    assert uh == UNDER_HEADER and len(under) == 6
    assert lh == LATE_HEADER and len(late) == 18
    for rows in [numbers, under, late]: interval_check(rows)
    assert all(r["forecast_date"] == DATE for rows in [numbers, turning, spread, under, late] for r in rows)
    frame = {(r["anchor_date"], r["days_from_anchor"], r["horizon"], r["horizon_date"]) for r in numbers}
    assert len({(r["anchor_date"], r["days_from_anchor"], r["horizon"], r["horizon_date"]) for r in turning}) == 4
    assert all(r["country"] == "DRC" for r in numbers + turning + under + late)
    # Numbers: non-negative integer counts, cumulative monotone, and +1
    # cumulative quantiles exactly equal anchor plus +1 new quantiles.
    anchor = {"cases": 8978, "deaths": 4336}
    for metric in ["cases", "deaths"]:
        new = [r for r in numbers if r["metric"] == metric and r["type"] == "new"]
        cum = [r for r in numbers if r["metric"] == metric and r["type"] == "cumulative"]
        for r in new + cum:
            assert all(float(r[x]).is_integer() and float(r[x]) >= 0 for x in INTERVALS)
        c_by_h = {r["horizon"]: r for r in cum}
        for a, b in zip([c_by_h[f"+{i}"] for i in range(1, 4)], [c_by_h[f"+{i}"] for i in range(2, 5)]):
            assert all(float(b[x]) >= float(a[x]) for x in INTERVALS)
        n1 = next(r for r in new if r["horizon"] == "+1")
        c1 = next(r for r in cum if r["horizon"] == "+1")
        assert all(float(c1[x]) == anchor[metric] + float(n1[x]) for x in INTERVALS)
        assert all(float(r["lo90"]) >= anchor[metric] for r in cum)
    # Turning-point identities after required two-decimal display.
    for metric in ["cases", "deaths"]:
        for h in [f"+{i}" for i in range(1, 5)]:
            d = {r["event"]: float(r["probability"]) for r in turning if r["metric"] == metric and r["horizon"] == h}
            assert abs(d["continued_trend"] + d["any_substantial_change"] - 1) < 1e-9
            assert abs(d["any_substantial_change"] - d["plateau"] - d["peak_decline"] - d["reacceleration"]) < 1e-9
    # Spillover: cumulative, local <= imported, and union bounds.
    neighbours = [x for x in sorted({r["neighbour_country"] for r in spread}) if x != "ANY_NEIGHBOUR"]
    for ev in ["imported_case", "local_transmission"]:
        for nb in neighbours:
            a = [float(r["probability"]) for r in spread if r["neighbour_country"] == nb and r["event"] == ev]
            assert a == sorted(a)
    for h in [f"+{i}" for i in range(1, 5)]:
        for ev in ["imported_case", "local_transmission"]:
            vals = [float(r["probability"]) for r in spread if r["neighbour_country"] != "ANY_NEIGHBOUR" and r["event"] == ev and r["horizon"] == h]
            anyv = float(next(r for r in spread if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == ev and r["horizon"] == h)["probability"])
            assert max(vals) - 0.001 <= anyv <= min(1, sum(vals)) + 0.001
        imp = {r["neighbour_country"]: float(r["probability"]) for r in spread if r["event"] == "imported_case" and r["horizon"] == h}
        loc = {r["neighbour_country"]: float(r["probability"]) for r in spread if r["event"] == "local_transmission" and r["horizon"] == h}
        assert all(loc[x] <= imp[x] + 1e-9 for x in imp)
    # Underreporting transforms: displayed values are checked with rounding
    # tolerance, while monotonic ordering was checked above.
    for metric in ["cases", "deaths"]:
        rows = {r["quantity"]: r for r in under if r["metric"] == metric}
        for i, x in enumerate(INTERVALS):
            rr = float(rows["reporting_rate"][x]); ur = float(rows["underreporting_rate"][x]); uf = float(rows["underreporting_factor"][x])
            mirror = INTERVALS[-1 - i]
            assert abs(ur - (1 - float(rows["reporting_rate"][mirror]))) <= 0.002
            assert abs(uf - 1 / float(rows["reporting_rate"][mirror])) <= 0.03
    # Late reporting shape: initial unreported is common, still-unreported is
    # non-increasing at every displayed interval.
    for metric in ["cases", "deaths"]:
        u = next(r for r in late if r["metric"] == metric and r["quantity"] == "unreported_this_week")
        ss = [next(r for r in late if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{i}") for i in range(1, 5)]
        for x in INTERVALS:
            assert all(float(r[x]) <= float(u[x]) + 1e-9 for r in ss)
            assert [float(r[x]) for r in ss] == sorted((float(r[x]) for r in ss), reverse=True)
    print(f"all checks passed for {DATE}_full.csv")


if __name__ == "__main__":
    main()
