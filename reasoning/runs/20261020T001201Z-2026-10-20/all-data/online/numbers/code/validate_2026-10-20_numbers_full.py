"""Independent checks of saved forecast artifacts; no external dependencies."""
import csv
import hashlib
import json
from datetime import date, timedelta
from pathlib import Path

d = json.loads(Path('reasoning/2026-10-20_numbers-diagnostics.json').read_text())
qc = ['lo'+str(i) for i in range(90,0,-10)] + ['median'] + ['hi'+str(i) for i in range(10,100,10)]
header = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date']+qc
with Path(d['csv_path']).open() as f:
    reader=csv.DictReader(f)
    assert reader.fieldnames==header
    rows=list(reader)
assert len(rows)==16
keys={(r['metric'],r['type'],r['horizon']) for r in rows}
assert keys=={(m,t,f'+{k}') for m in ['cases','deaths'] for t in ['new','cumulative'] for k in range(1,5)}
anchor=date.fromisoformat(d['anchor_date'])
issue=date.fromisoformat(d['parameters']['forecast_date'])
reference=list(csv.DictReader(Path(d['source']).open()))
for m in ['cases','deaths']:
    col='national_cumulative_confirmed_'+m
    valid=[r for r in reference if r[col] and r['date']<=str(issue)]
    assert int(valid[-1][col])==d['anchors'][m]
    last=[d['anchors'][m]]*19
    for k in range(1,5):
        new=next(r for r in rows if (r['metric'],r['type'],r['horizon'])==(m,'new',f'+{k}'))
        cum=next(r for r in rows if (r['metric'],r['type'],r['horizon'])==(m,'cumulative',f'+{k}'))
        target=date.fromisoformat(new['horizon_date'])
        assert target.weekday()==6 and target>issue
        assert target==date(2026,10,25)+timedelta(days=7*(k-1))
        assert int(new['days_from_anchor'])==(target-anchor).days==7*k
        for r in [new,cum]:
            assert r['country']=='DRC' and r['forecast_date']==str(issue) and r['anchor_date']==str(anchor)
            vals=[int(r[q]) for q in qc]
            assert all(r[q].isdigit() for q in qc) and vals==sorted(vals)
            saved=next(x for x in d['rows'] if (x['metric'],x['type'],x['horizon'])==(m,r['type'],f'+{k}'))
            assert all(str(saved[c])==r[c] for c in header)
        cv=[int(cum[q]) for q in qc]
        assert all(c>=p for c,p in zip(cv,last))
        if k==1:
            assert all(int(cum[q])==d['anchors'][m]+int(new[q]) for q in qc)
        last=cv
assert hashlib.sha256(Path(d['source']).read_bytes()).hexdigest()==d['source_sha256']
assert hashlib.sha256(Path('reasoning/code/forecast_2026-10-20_numbers_full.py').read_bytes()).hexdigest()==d['script_sha256']
assert Path(d['reasoning_path']).is_file()
print('PASS: schema, 16 rows, Sunday dates, bridge, integer ordering, anchors, monotone cumulative quantiles, +1 identities, diagnostics and source/code hashes.')
