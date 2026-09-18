import csv
import math
from pathlib import Path

DATE = "2026-08-03"
ANCHOR = "2026-08-01"
HORIZONS = [("+1", "2026-08-09", 8), ("+2", "2026-08-16", 15),
            ("+3", "2026-08-23", 22), ("+4", "2026-08-30", 29)]
ROOT = Path("/work")

for name in ("numbers", "turning_points", "spread", "underreporting", "future_underreporting"):
    (ROOT / "forecasts" / "all" / name).mkdir(parents=True, exist_ok=True)

def write(name, header, rows):
    path = ROOT / "forecasts" / "all" / name / f"{DATE}_full.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path

# Quantiles are [median, lo50, hi50, lo90, hi90].  Cumulative rows are
# constructed as anchor plus the running sums of these same weekly scenarios.
numbers = {
  "DRC": {
    "cases": (3748, [[390,300,500,210,650], [360,250,490,140,690], [330,200,500,90,750], [300,150,500,50,800]]),
    "deaths": (1657, [[170,130,220,90,280], [158,108,220,60,300], [145,85,225,40,330], [132,65,225,25,350]]),
  },
  "Uganda": {
    "cases": (20, [[0,0,2,0,5], [0,0,2,0,6], [0,0,3,0,8], [0,0,3,0,11]]),
    "deaths": (2, [[0,0,1,0,2], [0,0,1,0,3], [0,0,1,0,5], [0,0,2,0,8]]),
  },
}
num_rows=[]
for country, metrics in numbers.items():
  for metric,(anchor,weekly) in metrics.items():
    sums=[0]*5
    for (h,hd,days),q in zip(HORIZONS, weekly):
      num_rows.append([DATE,ANCHOR,days,country,metric,"new",h,hd,*q])
      sums=[a+b for a,b in zip(sums,q)]
      num_rows.append([DATE,ANCHOR,days,country,metric,"cumulative",h,hd,*[anchor+x for x in sums]])
write("numbers", ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date","median","lo50","hi50","lo90","hi90"], num_rows)

# Each tuple is continued, plateau, peak_decline, reacceleration. any is derived.
turn = {
  "DRC": {
    "cases": [[.52,.25,.14,.09],[.44,.29,.17,.10],[.42,.30,.18,.10],[.40,.30,.20,.10]],
    "deaths":[[.59,.25,.11,.05],[.53,.27,.14,.06],[.50,.27,.16,.07],[.48,.27,.18,.07]],
  },
  "Uganda": {
    "cases": [[.72,.18,.03,.07],[.65,.21,.04,.10],[.62,.20,.05,.13],[.60,.19,.06,.15]],
    "deaths":[[.80,.15,.02,.03],[.74,.18,.03,.05],[.70,.19,.04,.07],[.68,.19,.05,.08]],
  },
}
turn_rows=[]
for country,metrics in turn.items():
  for metric,qs in metrics.items():
    for (h,hd,days),(cont,plat,peak,reacc) in zip(HORIZONS,qs):
      anychange=round(plat+peak+reacc,2)
      for event,p in [("continued_trend",cont),("any_substantial_change",anychange),("plateau",plat),("peak_decline",peak),("reacceleration",reacc)]:
        turn_rows.append([DATE,ANCHOR,days,country,metric,event,h,hd,f"{p:.2f}"])
write("turning_points", ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"], turn_rows)

spill = {
 "Republic of the Congo": ([.010,.018,.027,.038],[.003,.006,.009,.013]),
 "Central African Republic": ([.020,.035,.052,.072],[.006,.011,.017,.024]),
 "South Sudan": ([.065,.115,.165,.220],[.020,.038,.057,.080]),
 "Rwanda": ([.035,.060,.090,.125],[.011,.020,.030,.042]),
 "Burundi": ([.025,.045,.067,.092],[.008,.015,.023,.032]),
 "Tanzania": ([.040,.070,.105,.145],[.013,.024,.036,.050]),
 "Zambia": ([.020,.035,.052,.072],[.006,.011,.017,.024]),
 "Angola": ([.012,.021,.032,.045],[.004,.007,.011,.016]),
 "Kenya": ([.075,.130,.185,.245],[.024,.044,.066,.092]),
}
spread_rows=[]
for neighbour,(imp,local) in spill.items():
  for event,values in [("imported_case",imp),("local_transmission",local)]:
    for (h,hd,days),p in zip(HORIZONS,values):
      spread_rows.append([DATE,ANCHOR,days,"DRC;Uganda",neighbour,event,h,hd,f"{p:.3f}"])
for event,index in [("imported_case",0),("local_transmission",1)]:
  for j,(h,hd,days) in enumerate(HORIZONS):
    p=1-math.prod(1-spill[n][index][j] for n in spill)
    spread_rows.append([DATE,ANCHOR,days,"DRC;Uganda","ANY_NEIGHBOUR",event,h,hd,f"{p:.3f}"])
write("spread", ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"], spread_rows)

# reporting rate quantiles; companion quantities are inverse transforms at the
# corresponding probability points (therefore order reverses before output).
reporting = {
 "DRC": {"cases":[.660,.550,.760,.400,.880], "deaths":[.720,.620,.800,.480,.900]},
 "Uganda": {"cases":[.900,.820,.960,.700,.990], "deaths":[.930,.870,.970,.780,.995]},
}
under_rows=[]
for country,metrics in reporting.items():
  for metric,q in metrics.items():
    med,l50,h50,l90,h90=q
    under=[1-med,1-h50,1-l50,1-h90,1-l90]
    factor=[1/med,1/h50,1/l50,1/h90,1/l90]
    def ratefmt(x): return f"{x:.3f}"
    def facfmt(x): return f"{x:.2f}"
    under_rows.append([DATE,ANCHOR,country,metric,"reporting_rate",*[ratefmt(x) for x in q]])
    under_rows.append([DATE,ANCHOR,country,metric,"underreporting_rate",*[ratefmt(x) for x in under]])
    under_rows.append([DATE,ANCHOR,country,metric,"underreporting_factor",*[facfmt(x) for x in factor]])
write("underreporting", ["forecast_date","anchor_date","country","metric","quantity","median","lo50","hi50","lo90","hi90"], under_rows)

# Each series is [median, lo50, hi50, lo90, hi90].  The residual is calculated
# componentwise from the horizon-0 unreported share less incremental backfill.
late = {
 "DRC": {
   "cases": [[.580,.505,.685,.360,.880], [.120,.090,.160,.050,.230], [.060,.040,.090,.020,.140], [.035,.020,.055,.010,.090], [.025,.015,.040,.005,.070]],
   "deaths":[[.480,.380,.600,.250,.750], [.100,.070,.140,.030,.200], [.050,.030,.080,.015,.120], [.030,.020,.050,.010,.080], [.020,.010,.030,.005,.050]],
 },
 "Uganda": {
   "cases": [[.200,.120,.300,.050,.480], [.060,.030,.100,.010,.170], [.020,.010,.040,.005,.070], [.010,.005,.020,.002,.035], [.010,.005,.020,.002,.035]],
   "deaths":[[.150,.080,.250,.030,.400], [.040,.020,.070,.005,.120], [.020,.010,.035,.003,.060], [.010,.005,.020,.002,.035], [.010,.005,.020,.002,.035]],
 },
}
late_rows=[]
for country,metrics in late.items():
  for metric,series in metrics.items():
    initial=series[0]
    late_rows.append([DATE,ANCHOR,"2026-08-02",country,metric,"unreported_this_week",0,"2026-08-02",*[f"{x:.3f}" for x in initial]])
    spent=[0]*5
    for (h,hd,_),increment in zip(HORIZONS,series[1:]):
      spent=[a+b for a,b in zip(spent,increment)]
      residual=[a-b for a,b in zip(initial,spent)]
      late_rows.append([DATE,ANCHOR,"2026-08-02",country,metric,"late_report_fraction",h,hd,*[f"{x:.3f}" for x in increment]])
      late_rows.append([DATE,ANCHOR,"2026-08-02",country,metric,"still_unreported_fraction",h,hd,*[f"{x:.3f}" for x in residual]])
write("future_underreporting", ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending","median","lo50","hi50","lo90","hi90"], late_rows)

# Structural validations required by the task.
assert len(num_rows)==32 and len(turn_rows)==80 and len(spread_rows)==80 and len(under_rows)==12 and len(late_rows)==36
for row in num_rows:
  q=list(map(float,row[-5:])); assert q[3] <= q[1] <= q[0] <= q[2] <= q[4]
for row in under_rows:
  q=list(map(float,row[-5:])); assert q[3] <= q[1] <= q[0] <= q[2] <= q[4]
for row in late_rows:
  q=list(map(float,row[-5:])); assert q[3] <= q[1] <= q[0] <= q[2] <= q[4]
for country in turn:
  for metric in turn[country]:
    for cont,plat,peak,reacc in turn[country][metric]:
      assert round(cont+plat+peak+reacc,8)==1
for n,(imp,loc) in spill.items():
  assert all(a<=b for a,b in zip(imp,imp[1:])) and all(a<=b for a,b in zip(loc,loc[1:]))
  assert all(a<=b for a,b in zip(loc,imp))
print("wrote and validated", len(num_rows), len(turn_rows), len(spread_rows), len(under_rows), len(late_rows))
