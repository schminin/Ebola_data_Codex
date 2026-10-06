"""Contract checks for the 2026-10-06 linked forecast CSVs."""
import csv, os, sys
from collections import defaultdict

D="2026-10-06"; root="forecasts/all"
qcols=["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
files={"numbers":(f"{root}/numbers/{D}_full.csv",16),"turning":(f"{root}/turning_points/{D}_full.csv",40),"spread":(f"{root}/spread/{D}_full.csv",80),"under":(f"{root}/underreporting/{D}_full.csv",6),"late":(f"{root}/future_underreporting/{D}_full.csv",18)}
headers={
"numbers":["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"]+qcols,
"turning":["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"],
"spread":["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"],
"under":["forecast_date","anchor_date","country","metric","quantity"]+qcols,
"late":["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"]+qcols}
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def fail(s): print("FAIL:",s);sys.exit(1)
for n,(p,c) in files.items():
    r=read(p)
    if len(r)!=c:fail(f"{n} rows {len(r)}")
    if list(r[0].keys())!=headers[n]:fail(f"{n} header")
    if any(x["forecast_date"]!=D for x in r):fail(f"{n} date")
for x in read(files["numbers"][0]):
    v=[int(x[k]) for k in qcols]
    if v!=sorted(v):fail("numbers interval")
nr=read(files["numbers"][0]); by={(x["metric"],x["type"],x["horizon"]):x for x in nr}
for name in ["turning","spread"]:
    for x in read(files[name][0]):
        if x["anchor_date"]!="2026-10-04":fail("shared anchor")
        if x["horizon_date"] not in ["2026-10-11","2026-10-18","2026-10-25","2026-11-01"]:fail("shared horizons")
for metric in ["cases","deaths"]:
    last=[0]*len(qcols)
    for k in range(1,5):
        n=by[metric,"new",f"+{k}"]; c=by[metric,"cumulative",f"+{k}"]
        if k==1 and any(int(c[q])-int(n[q]) != (8603 if metric=="cases" else 4148) for q in qcols):fail("+1 translation")
        if min(int(c[q]) for q in qcols)<(8603 if metric=="cases" else 4148):fail("cum below anchor")
        now=[int(c[q]) for q in qcols]
        if any(a<b for a,b in zip(now,last)):fail("cum quantile monotonicity")
        last=now
tr=read(files["turning"][0]); g=defaultdict(dict)
for x in tr:g[x["metric"],x["horizon"]][x["event"]]=float(x["probability"])
for z,v in g.items():
    if round(v["continued_trend"]+v["any_substantial_change"],2)!=1:fail("turn complement")
    if round(v["plateau"]+v["peak_decline"]+v["reacceleration"],2)!=v["any_substantial_change"]:fail("turn components")
sr=read(files["spread"][0]); sg=defaultdict(dict)
for x in sr:sg[x["neighbour_country"],x["event"]][x["horizon"]]=float(x["probability"])
for z,v in sg.items():
    a=[v[f"+{k}"] for k in range(1,5)]
    if a!=sorted(a):fail("spill monotone")
for c in [x for x in sg if x[0]!="ANY_NEIGHBOUR"]:
    for k in range(1,5):
        if sg[c[0],"local_transmission"][f"+{k}"]>sg[c[0],"imported_case"][f"+{k}"]+1e-9:fail("local")
for event in ["imported_case","local_transmission"]:
    for k in range(1,5):
        ps=[sg[c,event][f"+{k}"] for c in [z[0] for z in sg if z[0]!="ANY_NEIGHBOUR" and z[1]==event]]
        anyp=sg["ANY_NEIGHBOUR",event][f"+{k}"]
        if anyp+1e-9 < max(ps) or anyp > min(1,sum(ps))+.002:fail("ANY bounds")
ur=read(files["under"][0]); ug=defaultdict(dict)
for x in ur:ug[x["metric"]][x["quantity"]]=x
for m,v in ug.items():
    for q in qcols:
        rr=float(v["reporting_rate"][q]); uu=float(v["underreporting_rate"][q])
        if not 0<=rr<=1 or not 0<=uu<=1:fail("rate")
    # Check the displayed middle value; outer transforms are additionally scenario-level in generator.
    if abs(float(v["reporting_rate"]["median"])+float(v["underreporting_rate"]["median"])-1)>.002:fail("under transform")
lr=read(files["late"][0]); lg=defaultdict(dict)
for x in lr:
    vals=[float(x[q]) for q in qcols]
    if vals!=sorted(vals) or min(vals)<0 or max(vals)>1:fail("late intervals")
    lg[x["metric"],x["quantity"],x["horizon"]]=x
for m in ["cases","deaths"]:
    base=[float(lg[m,"unreported_this_week","0"][q]) for q in qcols]
    old=[1.0]*len(qcols)
    for k in range(1,5):
        x=lg[m,"still_unreported_fraction",f"+{k}"]
        now=[float(x[q]) for q in qcols]
        if any(a>b+.002 for a,b in zip(now,old)) or any(a>b+.002 for a,b in zip(now,base)):fail("late still")
        old=now
print("PASS: headers/rows, interval order, shared dates, count translation, turning identities, spillover, transforms, and delay monotonicity")
