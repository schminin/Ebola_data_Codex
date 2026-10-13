"""Independent CSV checks plus seed-based reproduction; no file mutations."""
import csv
import json
import sys
from datetime import date
from pathlib import Path
import numpy as np
import numbers_forecast_2026_10_13 as model

d=json.loads(Path(sys.argv[1]).read_text())
assert model.P==d['parameters']
for path,expected in d['hashes'].items():
    assert model.sha(path)==expected, path
assert model.sha(d['csv_path'])==d['csv_sha256']
with Path(d['csv_path']).open() as handle:
    reader=csv.DictReader(handle)
    assert reader.fieldnames==model.HEADER
    rows=list(reader)
ctx,series,ad,metric_dates,anchor=model.load_data()
targets=model.sundays(date.fromisoformat(ctx['forecast_date']))
assert d['fit']==model.fit(series,ad)
assert d['anchor']==anchor.tolist() and d['anchor_date']==str(ad)
model.validate_rows(rows,ctx,ad,anchor,targets)
paths,cums,checks=model.simulate(d['fit'],anchor,d['days_from_anchor'],d['calibration']['selected_scale'],model.P['final_paths'],model.P['final_seed'])
reproduced=model.rows_from_paths(ctx,ad,anchor,targets,paths,cums)
assert reproduced==d['rows']
assert rows==[{k:str(v) for k,v in r.items()} for r in reproduced]
assert checks==d['simulation']
assert np.all(np.diff(cums,axis=2)>=0)
print('PASS: 16 rows; exact header/calendar/bridge; integer ordered quantiles; cumulative bounds and identities; source/code/output hashes; all final quantiles reproduced.')
