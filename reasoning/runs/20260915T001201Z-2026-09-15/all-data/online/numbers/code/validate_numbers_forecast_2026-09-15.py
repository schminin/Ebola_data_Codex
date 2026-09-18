from __future__ import annotations

import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

path = Path("forecasts/numbers/2026-09-15_full.csv")
header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
with path.open(newline="") as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == header, reader.fieldnames
    rows = list(reader)

assert len(rows) == 32, len(rows)
assert Counter(r["country"] for r in rows) == {"DRC": 16, "Uganda": 16}
assert {(r["country"], r["metric"], r["type"], r["horizon"]) for r in rows} == {
    (c, m, t, f"+{h}") for c in ("DRC", "Uganda") for m in ("cases", "deaths")
    for t in ("new", "cumulative") for h in range(1, 5)
}

anchors = {("DRC", "cases"): 7200, ("DRC", "deaths"): 3475,
           ("Uganda", "cases"): 20, ("Uganda", "deaths"): 2}
by_key = {(r["country"], r["metric"], r["type"], r["horizon"]): r for r in rows}
for r in rows:
    vals = [int(r[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(v >= 0 for v in vals), r
    assert vals == sorted(vals), r
    assert date.fromisoformat(r["horizon_date"]).weekday() == 6, r
    assert int(r["days_from_anchor"]) == (date.fromisoformat(r["horizon_date"]) - date.fromisoformat(r["anchor_date"])).days, r
    if r["type"] == "cumulative":
        assert int(r["median"]) >= anchors[(r["country"], r["metric"])], r

for country in ("DRC", "Uganda"):
    for metric in ("cases", "deaths"):
        for h in range(1, 5):
            new = by_key[(country, metric, "new", f"+{h}")]
            cum = by_key[(country, metric, "cumulative", f"+{h}")]
            for col in ("median", "lo50", "hi50", "lo90", "hi90"):
                expected = anchors[(country, metric)] + sum(
                    int(by_key[(country, metric, "new", f"+{j}")][col]) for j in range(1, h + 1)
                )
                assert int(cum[col]) == expected, (country, metric, h, col, cum[col], expected)
        for type_ in ("new", "cumulative"):
            widths = []
            for h in range(1, 5):
                r = by_key[(country, metric, type_, f"+{h}")]
                widths.append((int(r["hi50"]) - int(r["lo50"]), int(r["hi90"]) - int(r["lo90"])))
            assert widths == sorted(widths), (country, metric, type_, widths)

print("validated 32 rows; 16 per country; ordered integer quantiles; Sunday horizons; cumulative identities; widening new and cumulative intervals")
