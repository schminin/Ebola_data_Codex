import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

path = Path("forecasts/numbers/2026-09-15_full.csv")
required = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
with path.open(newline="") as f:
    rows = list(csv.DictReader(f))
assert list(rows[0]) == required
assert len(rows) == 32
assert {r["country"] for r in rows} == {"DRC", "Uganda"}
assert all(sum(r["country"] == c for r in rows) == 16 for c in {"DRC", "Uganda"})
anchors = {"DRC": {"cases": 7200, "deaths": 3475}, "Uganda": {"cases": 20, "deaths": 2}}
quantiles = ["lo90", "lo50", "median", "hi50", "hi90"]
groups = defaultdict(dict)
for r in rows:
    vals = [int(r[q]) for q in quantiles]
    assert all(v >= 0 for v in vals) and vals == sorted(vals)
    assert r["horizon"] in {"+1", "+2", "+3", "+4"}
    assert date.fromisoformat(r["horizon_date"]).weekday() == 6
    groups[(r["country"], r["metric"], r["type"])][r["horizon"]] = r
for c in anchors:
    for metric, anchor in anchors[c].items():
        new = groups[(c, metric, "new")]
        cumulative = groups[(c, metric, "cumulative")]
        assert set(new) == set(cumulative) == {"+1", "+2", "+3", "+4"}
        running = {q: 0 for q in quantiles}
        last_widths = {"50": -1, "90": -1}
        for h in ["+1", "+2", "+3", "+4"]:
            for q in quantiles:
                running[q] += int(new[h][q])
                assert int(cumulative[h][q]) == anchor + running[q]
                assert int(cumulative[h][q]) >= anchor
            widths = {
                "50": int(cumulative[h]["hi50"]) - int(cumulative[h]["lo50"]),
                "90": int(cumulative[h]["hi90"]) - int(cumulative[h]["lo90"]),
            }
            assert all(widths[k] >= last_widths[k] for k in widths)
            last_widths = widths
for c in anchors:
    for h in ["+1", "+2", "+3", "+4"]:
        cases = groups[(c, "cases", "cumulative")][h]
        deaths = groups[(c, "deaths", "cumulative")][h]
        for q in quantiles:
            cfr = int(deaths[q]) / int(cases[q])
            if c == "DRC":
                assert 0.47 <= cfr <= 0.50
            else:
                assert 0.09 <= cfr <= 0.15
print(f"validated {len(rows)} rows; DRC anchor 7200/3475; Uganda anchor 20/2")
