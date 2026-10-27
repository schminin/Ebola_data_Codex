"""Independent written-artifact checks. Usage: python <this file> <forecast CSV>."""
import csv
import hashlib
import json
import sys
from datetime import date, timedelta
from pathlib import Path

root=Path(__file__).resolve().parents[2]
path=root/sys.argv[1]
suffix=path.stem.removeprefix('2026-10-27_full')
diag=json.loads((root/f'reasoning/2026-10-27_numbers-diagnostics{suffix}.json').read_text())
qcols=[f'lo{x}' for x in range(90,0,-10)]+['median']+[f'hi{x}' for x in range(10,100,10)]
header='forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date'.split(',')+qcols
with path.open() as f:
    reader=csv.DictReader(f)
    assert reader.fieldnames==header
    rows=list(reader)
assert len(rows)==16
anchor=date.fromisoformat(diag['anchor_date'])
issue=date.fromisoformat(diag['runtime']['forecast_date'])
first=issue+timedelta(days=1)
while first.weekday()!=6:first+=timedelta(days=1)
seen=set()
for r,expected in zip(rows,diag['rows']):
    assert r=={k:str(v) for k,v in expected.items()}
    key=(r['metric'],r['type'],r['horizon']);assert key not in seen;seen.add(key)
    assert r['metric'] in ['cases','deaths'] and r['type'] in ['new','cumulative']
    assert r['country']=='DRC' and r['forecast_date']==str(issue) and r['anchor_date']==str(anchor)
    k=int(r['horizon'][1:])-1;assert k in range(4)
    target=first+timedelta(days=7*k)
    assert r['horizon_date']==str(target) and int(r['days_from_anchor'])==(target-anchor).days
    assert all(r[c].isdigit() for c in qcols)
    vals=[int(r[c]) for c in qcols];assert vals==sorted(vals)
for m in ['cases','deaths']:
    rr={t:sorted([r for r in rows if r['metric']==m and r['type']==t],key=lambda r:r['horizon']) for t in ['new','cumulative']}
    for c in qcols:
        vals=[int(r[c]) for r in rr['cumulative']]
        assert vals==sorted(vals) and vals[0]>=diag['anchors'][m]
        assert vals[0]==diag['anchors'][m]+int(rr['new'][0][c])
for p,h in diag['source_hashes'].items():assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h,p
# Confirm every retrospective uncertainty fit excludes as-yet-unobserved outcomes.
for fit in diag['backtest_fits']:
    for a in fit['scale_audit']:
        eligible=[r for r in diag['backtest_residuals'] if r['metric']==a['metric'] and r['horizon_index']==a['horizon_index'] and r['origin']<fit['origin'] and r['target_date']<=fit['origin']]
        assert len(eligible)==a['n']
assert (root/diag['output_paths'][1]).is_file()
print('PASS: exact schema; 16 rows; 304 ordered integer quantiles; interval dates and lengths; coherent cumulative quantiles; diagnostics and source hashes; retrospective uncertainty timing.')
