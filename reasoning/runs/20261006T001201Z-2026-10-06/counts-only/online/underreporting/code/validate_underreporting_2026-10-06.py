"""Read-only reconstruction and artifact checks; run from repository root."""
import csv
import hashlib
import importlib.util
import json
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("model", ROOT/"reasoning/code/underreporting_nowcast_2026-10-06.py")
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)
audit = json.loads((ROOT/"reasoning/code/2026-10-06_underreporting-audit.json").read_text())
runtime = json.loads((ROOT/"run-context.json").read_text())
source = ROOT/"data/processed/DRC_numerical_data_daily.csv"
assert hashlib.sha256(source.read_bytes()).hexdigest() == audit["source_sha256"]
assert runtime == audit["runtime"]
assert model.PARAMETERS == audit["parameters"]
with source.open() as f:
    rows = sorted([r for r in csv.DictReader(f) if r['nom']=='DRC' and r['date']<=runtime['issue_time_utc'][:10]], key=lambda r:r['date'])
anchor = max(r['date'] for r in rows if r['national_cumulative_confirmed_cases'] or r['national_cumulative_confirmed_deaths'])
def last(metric,at=anchor):
    return next(float(r['national_cumulative_confirmed_'+metric]) for r in reversed(rows)
                if r['date']<=at and r['national_cumulative_confirmed_'+metric])
c,d = last('cases'),last('deaths')
recent = {days:(c-last('cases',(date.fromisoformat(anchor)-timedelta(days=days)).isoformat()))/c
          for days,w in model.PARAMETERS['recency_window_days']}
q,z = model.mixture(d/c,recent)
with (ROOT/audit['csv_path']).open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == model.HEADER
    saved = list(reader)
assert len(saved)==6
assert len({(r['metric'],r['quantity']) for r in saved})==6
for r in saved:
    assert r['forecast_date']==runtime['forecast_date'] and r['anchor_date']==anchor and r['country']=='DRC'
    v=q[r['metric']]
    expected = v if r['quantity']=='reporting_rate' else [1-x for x in reversed(v)] if r['quantity']=='underreporting_rate' else [1/x for x in reversed(v)]
    digits=2 if r['quantity']=='underreporting_factor' else 3
    assert [r[label] for label in model.LABELS]==[f'{x:.{digits}f}' for x in expected]
    vals=[float(r[label]) for label in model.LABELS]
    assert vals==sorted(vals)
    assert all(x>=1 if digits==2 else 0<x<=1 if r['quantity']=='reporting_rate' else 0<=x<1 for x in vals)
note = ROOT/audit['reasoning_path']
assert note.exists()
assert all((ROOT/p).exists() for p in [audit['csv_path'], 'reasoning/code/underreporting_nowcast_2026-10-06.py'])
assert abs(z-audit['feasible_probability'])<1e-12
print('PASS: raw-source reconstruction reproduces every serialized CSV cell; header, six rows, dates, ranges, ordering, transformed quantiles, input hash and reasoning artifact verified.')
