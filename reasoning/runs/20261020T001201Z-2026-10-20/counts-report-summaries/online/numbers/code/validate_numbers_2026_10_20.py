"""Independently check the labelled file and exactly reproduce its simulation quantiles."""
import csv
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import numbers_forecast_2026_10_20 as model

d = json.loads(Path(sys.argv[1]).read_text())
for path, expected in d["hashes"].items():
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == expected, path
with Path(d["csv_path"]).open() as stream:
    reader = csv.DictReader(stream)
    expected_header = "forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90".split(",")
    assert reader.fieldnames == expected_header
    rows = list(reader)
assert len(rows) == 16
for r in rows:
    for k in ["days_from_anchor", *model.QCOLS]:
        r[k] = int(r[k])
assert rows == d["rows"]
anchor = dt.date.fromisoformat(d["anchor_date"])
issue_date = dt.date.fromisoformat(d["runtime"]["forecast_date"])
cutoff = dt.datetime.fromisoformat(d["runtime"]["issue_time_utc"].replace("Z", "+00:00"))
data = model.load_data(cutoff)
assert anchor == max(day for day, v in data.items() if any(x is not None for x in v))
assert model.fit(data, anchor) == d["fit"]
assert model.P == d["parameters"]
targets = []
day = issue_date+dt.timedelta(days=1)
while len(targets) < 4:
    if day.weekday() == 6:
        targets.append(day)
    day += dt.timedelta(days=1)
assert list(map(str, targets)) == d["horizons"]
assert [(x-anchor).days for x in targets] == d["days_from_anchor"]
assert d["days_from_anchor"][0] == 7
model.validate(rows, d["fit"]["anchor"])
new, cum, _ = model.simulate(d["fit"], d["days_from_anchor"], d["calibration"]["selected_scale"], model.P["final_paths"], model.P["final_seed"])
assert np.array_equal(cum, np.array(d["fit"]["anchor"])+new.cumsum(axis=1))
assert np.all(cum[:, :, 1] <= cum[:, :, 0])
assert rows == model.rows_from_paths(new, cum, issue_date, anchor, targets)
assert model.prior_comparison(data, cutoff) == d["prior_comparison"]
print("PASS: header, 16 rows, dates/intervals, integer ordered quantiles, anchors, monotonicity, +1 translations, path identities, source hashes, prior scoring, and exact seeded reproduction.")
