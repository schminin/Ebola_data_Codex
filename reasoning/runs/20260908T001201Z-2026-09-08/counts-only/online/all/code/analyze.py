import csv, datetime as dt, math
from collections import defaultdict

def read(path):
    with open(path, newline='') as f: return list(csv.DictReader(f))

drc=read('data/processed/DRC_numerical_data_daily.csv')
uga=read('data/processed/uganda/numerical_data_uganda_cases.csv')
print('DRC rows',len(drc),'first',drc[0]['date'],'last',drc[-1]['date'])
print('UGA rows',len(uga),'first',uga[0]['date'],'last',uga[-1]['date'])

def nums(rows, datekey='date', casekey='national_cumulative_confirmed_cases', deathkey='national_cumulative_confirmed_deaths'):
    out=[]
    for r in rows:
        out.append((dt.date.fromisoformat(r[datekey]),int(float(r[casekey])),int(float(r[deathkey])) if r.get(deathkey) else None))
    return out

dd=nums(drc)
print('\nDRC latest',dd[-1])
for n in [7,14,21,28,35,42]:
    cut=dd[-1][0]-dt.timedelta(days=n)
    prev=max((x for x in dd if x[0]<=cut), default=None)
    if prev:
        print('DRC',n,'d',prev[0], 'case delta',dd[-1][1]-prev[1],'death delta',dd[-1][2]-prev[2], 'case/day',(dd[-1][1]-prev[1])/n)
print('DRC weekly Sunday endpoint deltas')
for end in [dt.date(2026,7,26),dt.date(2026,8,2),dt.date(2026,8,9),dt.date(2026,8,16),dt.date(2026,8,23),dt.date(2026,8,30),dt.date(2026,9,6)]:
    before=[x for x in dd if x[0]<=end]
    if not before: continue
    e=before[-1]
    start=end-dt.timedelta(days=7)
    b=[x for x in dd if x[0]<=start]
    if b:
        s=b[-1]
        print(end,'using',s[0],e[0],'case',e[1]-s[1],'death',e[2]-s[2])

ug=[]
for r in uga:
    ug.append((dt.date.fromisoformat(r['date']),int(r['new_confirmed_cases']),int(r['cumulative_confirmed_cases'])))
print('\nUGA latest',ug[-1])
for n in [7,14,21,28,35,42]:
    cut=ug[-1][0]-dt.timedelta(days=n)
    prev=max((x for x in ug if x[0]<=cut), default=None)
    if prev: print('UGA',n,'d',prev[0],'case delta',ug[-1][2]-prev[2],'case/day',(ug[-1][2]-prev[2])/n)
for end in [dt.date(2026,7,5),dt.date(2026,7,12),dt.date(2026,7,19),dt.date(2026,7,26)]:
    start=end-dt.timedelta(days=7)
    s=max((x for x in ug if x[0]<=start), default=None); e=max((x for x in ug if x[0]<=end), default=None)
    if s and e: print('UGA Sunday',end,'case',e[2]-s[2], 'enddate',e[0])

# DRC CFRs by trailing windows and weekly
for w in [14,28,42,999]:
    cut=dd[-1][0]-dt.timedelta(days=w)
    p=max((x for x in dd if x[0]<=cut),default=dd[0])
    print('DRC CFR increment',w,(dd[-1][2]-p[2])/(dd[-1][1]-p[1]),'cum',dd[-1][2]/dd[-1][1])
print('UGA cumulative CFR 2/20',2/20)

