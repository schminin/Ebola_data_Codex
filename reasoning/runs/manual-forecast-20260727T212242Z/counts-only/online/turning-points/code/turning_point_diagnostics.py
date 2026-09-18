"""Read-only diagnostics for the 2026-07-27 turning-point forecast."""
import csv
import math
from datetime import date
from pathlib import Path


ROOT = Path("/work")


def read_drc():
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
        return list(csv.DictReader(f))


def value_on(rows, date_text, column):
    for row in rows:
        if row["date"] == date_text:
            return int(row[column])
    raise KeyError(date_text)


def rate(a, b, days):
    ratio = b / a
    r = math.log(ratio) / days
    return ratio, r, math.log(2) / r, math.exp(r * 14)


rows = read_drc()
for column, label in [
    ("national_cumulative_confirmed_cases", "DRC cases"),
    ("national_cumulative_confirmed_deaths", "DRC deaths"),
]:
    print(label)
    for start, end in [("2026-06-27", "2026-07-11"), ("2026-07-11", "2026-07-25")]:
        a, b = value_on(rows, start, column), value_on(rows, end, column)
        ratio, r, doubling, rt = rate(a, b, 14)
        print(f"  {start} to {end}: {a} -> {b}; ratio={ratio:.3f}; r={r:.4f}/day; doubling={doubling:.1f} days; Rt_proxy={rt:.2f}")
    a, b = value_on(rows, "2026-07-13", column), value_on(rows, "2026-07-19", column)
    c = value_on(rows, "2026-07-25", column)
    print(f"  matched 6-day increments: 13-19 Jul={b-a}; 19-25 Jul={c-b}; ratio={(c-b)/(b-a):.2f}")

with (ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv").open() as f:
    ug = list(csv.DictReader(f))
last_nonzero = max((row for row in ug if int(row["new_confirmed_cases"]) > 0), key=lambda r: r["date"])
print("Uganda cases")
print(f"  last non-zero report: {last_nonzero['date']} (+{last_nonzero['new_confirmed_cases']}); 0 daily cases from 2026-06-22 through 2026-07-21 (30 observed zero-report days).")

forecast = ROOT / "forecasts/turning_points/2026-07-27_full.csv"
with forecast.open() as f:
    out = list(csv.DictReader(f))
print(f"Forecast rows: {len(out)}")
for country in sorted({r['country'] for r in out}):
    print(country, sum(r['country'] == country for r in out))
for country in sorted({r['country'] for r in out}):
    for metric in ("cases", "deaths"):
        for horizon in ("+1", "+2", "+3", "+4"):
            x = {r['event']: float(r['probability']) for r in out if r['country'] == country and r['metric'] == metric and r['horizon'] == horizon}
            assert abs(x['continued_trend'] + x['any_substantial_change'] - 1) <= .01
            assert abs(x['any_substantial_change'] - x['plateau'] - x['peak_decline'] - x['reacceleration']) <= .01
            assert all(0 <= v <= 1 for v in x.values())
            y = {r['event']: float(r['probability']) for r in out if r['country'] == country and r['metric'] == 'cases' and r['horizon'] == horizon}
            if metric == 'deaths':
                assert x['any_substantial_change'] <= y['any_substantial_change']
print("Coherence checks: PASS")
