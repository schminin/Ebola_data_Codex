"""Independent calendar/schema/quantile validation; standard library only."""
import csv, sys
from datetime import date,timedelta

qcols=[f'lo{w}' for w in range(90,0,-10)]+['median']+[f'hi{w}' for w in range(10,100,10)]
header=['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date']+qcols
with open(sys.argv[1]) as fp:
    reader=csv.DictReader(fp);assert reader.fieldnames==header;rows=list(reader)
fd=date(2026,11,10)
data=list(csv.DictReader(open('data/processed/DRC_numerical_data_daily.csv')))
data=[r for r in data if r['date']<='2026-11-10']
cols={m:'national_cumulative_confirmed_'+m for m in ['cases','deaths']}
anchor=max(r['date'] for r in data if any(r[c] for c in cols.values()))
anchors={m:int(max((r for r in data if r['date']<=anchor and r[c]),key=lambda r:r['date'])[c]) for m,c in cols.items()}
sundays=[fd+timedelta(days=i) for i in range(1,29) if (fd+timedelta(days=i)).weekday()==6]
expected={(m,t,f'+{h}') for m in cols for t in ['new','cumulative'] for h in range(1,5)}
assert len(rows)==16 and {(r['metric'],r['type'],r['horizon']) for r in rows}==expected
lookup={(r['metric'],r['type'],r['horizon']):r for r in rows}
for r in rows:
    h=int(r['horizon'][1:])-1
    assert r['forecast_date']==str(fd) and r['anchor_date']==anchor and r['country']=='DRC'
    assert r['horizon_date']==str(sundays[h])
    assert int(r['days_from_anchor'])==(sundays[h]-date.fromisoformat(anchor)).days
    assert all(r[c].isdigit() for c in qcols)
    q=[int(r[c]) for c in qcols];assert q==sorted(q)
    if r['type']=='cumulative':
        assert min(q)>=anchors[r['metric']]
        if h==0:
            nr=lookup[r['metric'],'new','+1']
            assert all(int(r[c])==anchors[r['metric']]+int(nr[c]) for c in qcols)
        else:
            prev=lookup[r['metric'],'cumulative',f'+{h}']
            assert all(int(r[c])>=int(prev[c]) for c in qcols)
assert (sundays[0]-date.fromisoformat(anchor)).days==8
assert all((sundays[h]-sundays[h-1]).days==7 for h in range(1,4))
print('PASS: exact schema; 16 rows; dates and 8/7/7/7 exposures; quantiles; anchors; cumulative coherence.')
