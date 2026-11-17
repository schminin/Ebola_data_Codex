"""Independent standard-library validation of the exported forecast contract."""
import csv
import datetime as dt
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
path = Path(sys.argv[1])
contract = json.loads((root/'run-context.json').read_text())
forecast_date = dt.date.fromisoformat(contract['forecast_date'])
cutoff = dt.datetime.fromisoformat(contract['issue_time_utc'].replace('Z', '+00:00')).date()
quantile_columns = ['lo'+str(w) for w in range(90, 0, -10)] + ['median'] + ['hi'+str(w) for w in range(10, 100, 10)]
header = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + quantile_columns
observations = list(csv.DictReader((root/'data/processed/DRC_numerical_data_daily.csv').open()))
observations = [r for r in observations if dt.date.fromisoformat(r['date']) <= cutoff]
anchor_date = max(dt.date.fromisoformat(r['date']) for r in observations
                  if r['national_cumulative_confirmed_cases'] or r['national_cumulative_confirmed_deaths'])
anchors = {}
for metric in ['cases', 'deaths']:
    col = 'national_cumulative_confirmed_'+metric
    eligible = [r for r in observations if r[col] and dt.date.fromisoformat(r['date']) <= anchor_date]
    anchors[metric] = int(max(eligible, key=lambda r:r['date'])[col])
first = forecast_date+dt.timedelta(days=1)
while first.weekday() != 6:
    first += dt.timedelta(days=1)
with path.open() as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == header, 'Header mismatch'
    rows = list(reader)
assert len(rows) == 16
expected = {(m, t, '+'+str(h)) for m in ['cases','deaths'] for t in ['new','cumulative'] for h in range(1,5)}
assert {(r['metric'],r['type'],r['horizon']) for r in rows} == expected
lookup = {(r['metric'],r['type'],r['horizon']): r for r in rows}
for r in rows:
    assert r['country'] == 'DRC'
    assert r['forecast_date'] == str(forecast_date)
    assert r['anchor_date'] == str(anchor_date)
    h = int(r['horizon'][1:])
    target = first+dt.timedelta(days=7*(h-1))
    assert r['horizon_date'] == str(target)
    assert int(r['days_from_anchor']) == (target-anchor_date).days
    q = []
    for col in quantile_columns:
        assert r[col].isdigit(), (r['metric'], r['horizon'], col, 'not a nonnegative integer')
        q.append(int(r[col]))
    assert q == sorted(q)
    if r['type'] == 'cumulative':
        assert min(q) >= anchors[r['metric']]
        if h == 1:
            new = lookup[(r['metric'],'new','+1')]
            assert all(int(r[c]) == anchors[r['metric']]+int(new[c]) for c in quantile_columns)
        else:
            previous = lookup[(r['metric'],'cumulative','+'+str(h-1))]
            assert all(int(r[c]) >= int(previous[c]) for c in quantile_columns)
print(json.dumps({'validated': str(path), 'rows': len(rows), 'anchor_date': str(anchor_date),
                  'anchors': anchors, 'horizons': [str(first+dt.timedelta(days=7*h)) for h in range(4)],
                  'interval_lengths': [(first-anchor_date).days,7,7,7], 'checks': 'all passed'}, indent=2))
