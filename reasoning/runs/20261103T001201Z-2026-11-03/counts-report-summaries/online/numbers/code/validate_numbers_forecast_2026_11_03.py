"""Independent standard-library checks of the saved forecast and source anchor."""
import csv
import datetime as dt
from pathlib import Path
import sys

path = Path(sys.argv[1])
quantiles = [f'lo{i}' for i in range(90,0,-10)] + ['median'] + [f'hi{i}' for i in range(10,100,10)]
header = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + quantiles
with path.open(newline='') as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == header
    rows = list(reader)
assert len(rows) == 16
issue_date = dt.date(2026,11,3)
source = list(csv.DictReader(open('data/processed/DRC_numerical_data_daily.csv')))
source = [r for r in source if r['nom']=='DRC' and dt.date.fromisoformat(r['date']) <= issue_date]
anchor_date = max(r['date'] for r in source if r['national_cumulative_confirmed_cases'] or r['national_cumulative_confirmed_deaths'])
anchors = {m: int(max((r for r in source if r['date']<=anchor_date and r['national_cumulative_confirmed_'+m]), key=lambda r:r['date'])['national_cumulative_confirmed_'+m]) for m in ['cases','deaths']}
expected_targets = [dt.date(2026,11,8)+dt.timedelta(days=7*h) for h in range(4)]
keys = set()
for row in rows:
    key = (row['metric'],row['type'],row['horizon'])
    assert key not in keys
    keys.add(key)
    assert row['country']=='DRC' and row['forecast_date']==str(issue_date)
    assert row['anchor_date']==anchor_date
    assert row['metric'] in anchors and row['type'] in ['new','cumulative']
    assert row['horizon'] in ['+1','+2','+3','+4']
    h = int(row['horizon'][1:])-1
    target = dt.date.fromisoformat(row['horizon_date'])
    assert target == expected_targets[h] and target.weekday()==6 and target>issue_date
    assert int(row['days_from_anchor'])==(target-dt.date.fromisoformat(anchor_date)).days
    assert all(row[q].isdigit() for q in quantiles)
    values = [int(row[q]) for q in quantiles]
    assert values == sorted(values)
for metric in anchors:
    cumulative = sorted([r for r in rows if r['metric']==metric and r['type']=='cumulative'], key=lambda r:r['horizon'])
    new = sorted([r for r in rows if r['metric']==metric and r['type']=='new'], key=lambda r:r['horizon'])
    assert [int(r['days_from_anchor']) for r in new] == [8,15,22,29]
    for q in quantiles:
        c = [int(r[q]) for r in cumulative]
        assert min(c)>=anchors[metric] and c==sorted(c)
        assert c[0]==anchors[metric]+int(new[0][q])
print(f'PASS: {path}; 16 rows; exact schema; Sundays; 8/7/7/7 intervals; integer ordered quantiles; anchor and cumulative coherence.')
