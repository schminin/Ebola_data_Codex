"""Structural and coherence checks for the generated counts-only forecast CSVs."""
import csv, math
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"forecasts/all"
FILES={x:BASE/x/"2026-09-22_full.csv" for x in ["numbers","turning_points","spread","underreporting","future_underreporting"]}
for p in FILES.values(): assert p.exists(), p
def load(name):
    with FILES[name].open() as f: return list(csv.DictReader(f))
def f(x): return float(x)
def check_bands(row): assert f(row["lo90"]) <= f(row["lo50"]) <= f(row["median"]) <= f(row["hi50"]) <= f(row["hi90"]),row

n=load("numbers"); assert len(n)==32
for r in n:
    check_bands(r); assert int(r["median"])>=0 and r["median"]==str(int(r["median"]))
by=defaultdict(dict)
for r in n: by[(r["country"],r["metric"],r["horizon"])][r["type"]]=r
anchors={"DRC":{"cases":7672,"deaths":3699},"Uganda":{"cases":20,"deaths":2}}
for (c,m,h),rs in by.items():
    assert set(rs)=={"new","cumulative"}; assert int(rs["cumulative"]["lo90"])>=anchors[c][m]
for c in anchors:
 for m in anchors[c]:
  running=[0]*5
  for k in range(1,5):
   nr=by[c,m,f"+{k}"]["new"]; cr=by[c,m,f"+{k}"]["cumulative"]
   running=[a+int(nr[x]) for a,x in zip(running,["median","lo50","hi50","lo90","hi90"])]
   assert running==[int(cr[x])-anchors[c][m] for x in ["median","lo50","hi50","lo90","hi90"]]

t=load("turning_points"); assert len(t)==80
tb=defaultdict(dict)
for r in t: tb[r["country"],r["metric"],r["horizon"]][r["event"]]=f(r["probability"])
for k,x in tb.items():
 assert set(x)=={"continued_trend","any_substantial_change","plateau","peak_decline","reacceleration"}
 assert all(0 < v < 1 for v in x.values())
 assert round(x["continued_trend"]+x["any_substantial_change"],8)==1
 assert round(x["any_substantial_change"],8)==round(x["plateau"]+x["peak_decline"]+x["reacceleration"],8)
for c in anchors:
 for h in [f"+{i}" for i in range(1,5)]: assert tb[c,"deaths",h]["any_substantial_change"]<=tb[c,"cases",h]["any_substantial_change"]

s=load("spread"); assert len(s)==80
sb=defaultdict(dict)
for r in s: sb[r["event"],r["neighbour_country"]][r["horizon"]]=f(r["probability"])
for (e,nbr),x in sb.items():
 assert len(x)==4 and all(0<v<1 for v in x.values())
 assert [x[f"+{i}"] for i in range(1,5)]==sorted(x.values())
for nbr in [x for x in set(r["neighbour_country"] for r in s) if x!="ANY_NEIGHBOUR"]:
 for h in [f"+{i}" for i in range(1,5)]: assert sb["local_transmission",nbr][h]<=sb["imported_case",nbr][h]
for e in ["imported_case","local_transmission"]:
 for h in [f"+{i}" for i in range(1,5)]:
  ps=[x[h] for (event,nbr),x in sb.items() if event==e and nbr!="ANY_NEIGHBOUR"]
  a=sb[e,"ANY_NEIGHBOUR"][h]; assert max(ps)<=a<=sum(ps)+1e-9

u=load("underreporting"); assert len(u)==12
ub=defaultdict(dict)
for r in u: check_bands(r); ub[r["country"],r["metric"]][r["quantity"]]=r
for k,x in ub.items():
 rr=x["reporting_rate"]; ur=x["underreporting_rate"]; ff=x["underreporting_factor"]
 for q,opp in [("median","median"),("lo50","hi50"),("hi50","lo50"),("lo90","hi90"),("hi90","lo90")]:
  assert abs(f(ur[q])-(1-f(rr[opp])))<.001 and abs(f(ff[q])-1/f(rr[opp]))<.011
for m in ["cases","deaths"]: assert f(ub["Uganda",m]["underreporting_rate"]["median"])<=f(ub["DRC",m]["underreporting_rate"]["median"])

l=load("future_underreporting"); assert len(l)==36
lb=defaultdict(dict)
for r in l: check_bands(r); assert 0<=f(r["median"])<=1; lb[r["country"],r["metric"],r["quantity"],r["horizon"]]=r
for c in anchors:
 for m in anchors[c]:
  initial=lb[c,m,"unreported_this_week","0"]
  for q in ["median","lo50","hi50","lo90","hi90"]:
   total=sum(f(lb[c,m,"late_report_fraction",f"+{i}"][q]) for i in range(1,5))
   residual=f(lb[c,m,"still_unreported_fraction","+4"][q])
   assert abs(f(initial[q])-total-residual)<.0011
  residuals=[f(lb[c,m,"still_unreported_fraction",f"+{i}"]["median"]) for i in range(1,5)]
  assert residuals==sorted(residuals,reverse=True)

# Shared date/horizon fields agree among outputs carrying a country horizon.
for c in anchors:
 for i in range(1,5):
  h=f"+{i}"; nn=[r for r in n if r["country"]==c and r["horizon"]==h][0]; tt=[r for r in t if r["country"]==c and r["horizon"]==h][0]
  assert (nn["forecast_date"],nn["anchor_date"],nn["days_from_anchor"],nn["horizon_date"])==(tt["forecast_date"],tt["anchor_date"],tt["days_from_anchor"],tt["horizon_date"])
print("PASS: all five forecast artifacts satisfy structural, arithmetic, interval, and cross-file checks.")
