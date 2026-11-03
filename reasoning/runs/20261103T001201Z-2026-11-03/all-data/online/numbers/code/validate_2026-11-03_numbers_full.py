"""Independent artifact validation; run with a generated CSV path."""
import csv
import sys
from datetime import date,timedelta
from pathlib import Path

p=Path(sys.argv[1])
qnames=[f'lo{x}' for x in range(90,0,-10)]+['median']+[f'hi{x}' for x in range(10,100,10)]
expected='forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,'+','.join(qnames)
assert p.read_text().splitlines()[0]==expected
rows=list(csv.DictReader(p.open()));assert len(rows)==16
series=list(csv.DictReader(open('data/processed/DRC_numerical_data_daily.csv')))
anchors={m:int(next(r for r in reversed(series) if r['date']<='2026-11-03' and r['national_cumulative_confirmed_'+m])['national_cumulative_confirmed_'+m]) for m in ('cases','deaths')}
assert len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
for m in ('cases','deaths'):
    for k in range(1,5):
        inc=next(r for r in rows if (r['metric'],r['type'],r['horizon'])==(m,'new',f'+{k}'))
        cum=next(r for r in rows if (r['metric'],r['type'],r['horizon'])==(m,'cumulative',f'+{k}'))
        for r in (inc,cum):
            assert r['forecast_date']=='2026-11-03' and r['anchor_date']=='2026-10-31' and r['country']=='DRC'
            t=date(2026,11,8)+timedelta(days=7*(k-1))
            assert r['horizon_date']==str(t) and int(r['days_from_anchor'])==8+7*(k-1)
            qs=[int(r[q]) for q in qnames]
            assert all(str(int(r[q]))==r[q] for q in qnames)
            assert min(qs)>=0 and qs==sorted(qs)
        for q in qnames:
            assert int(cum[q])>=anchors[m]
            if k==1:assert int(cum[q])==anchors[m]+int(inc[q])
            else:
                prev=next(r for r in rows if (r['metric'],r['type'],r['horizon'])==(m,'cumulative',f'+{k-1}'))
                assert int(cum[q])>=int(prev[q])
print('PASS: header, 16 rows, targets/bridge, integer order, anchor floors, cumulative monotonicity and +1 identities')
