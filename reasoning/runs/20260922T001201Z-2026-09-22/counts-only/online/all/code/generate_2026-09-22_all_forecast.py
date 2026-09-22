"""Generate the 2026-09-22 counts-only full forecast set from frozen inputs."""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ISSUE = date(2026, 9, 22)
HORIZONS = [date(2026, 9, 27) + timedelta(days=7*i) for i in range(4)]
COUNTRIES = ["DRC", "Uganda"]
ANCHORS = {"DRC": (date(2026, 9, 19), 7672, 3699), "Uganda": (date(2026, 7, 28), 20, 2)}
NEIGHBOURS = ["Republic of the Congo", "Central African Republic", "South Sudan", "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]

def sdate(d): return d.isoformat()
def days(country, horizon): return (horizon - ANCHORS[country][0]).days
def make_path(folder):
    base = ROOT / "forecasts" / "all" / folder / "2026-09-22_full.csv"
    if not base.exists(): return base
    n = 2
    while base.with_name(f"2026-09-22_full_v{n}.csv").exists(): n += 1
    return base.with_name(f"2026-09-22_full_v{n}.csv")
def write(path, header, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader(); w.writerows(rows)

# Verify the hard-coded anchors against the frozen repository source, avoiding
# accidental use of a future current-outbreak web figure.
with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open() as f:
    drc = list(csv.DictReader(f))
r = [x for x in drc if x["date"] == "2026-09-19"][0]
assert (int(r["national_cumulative_confirmed_cases"]), int(r["national_cumulative_confirmed_deaths"])) == (7672, 3699)
with (ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv").open() as f:
    ug = list(csv.DictReader(f))[-1]
assert (ug["date"], int(ug["cumulative_confirmed_cases"]), int(ug["cumulative_deaths"])) == ("2026-07-28", 20, 2)

# Values are (median, lo50, hi50, lo90, hi90).  Cumulative quantiles are
# constructed by adding weekly increment quantiles to their country anchor.
weekly = {
 "DRC": {"cases": [(460,360,560,180,780),(430,320,550,140,820),(400,280,530,110,860),(370,240,520,80,900)],
         "deaths": [(230,175,290,90,430),(215,155,280,70,450),(200,135,270,55,470),(185,115,260,40,490)]},
 "Uganda": {"cases": [(0,0,1,0,2),(0,0,1,0,3),(0,0,2,0,4),(0,0,2,0,5)],
            "deaths": [(0,0,0,0,1),(0,0,1,0,1),(0,0,1,0,2),(0,0,1,0,2)]}
}
numbers_rows = []
for country in COUNTRIES:
  for metric in ["cases", "deaths"]:
    running = [0]*5
    anchor = ANCHORS[country][1 if metric == "cases" else 2]
    for i, vals in enumerate(weekly[country][metric]):
      h, hd = f"+{i+1}", HORIZONS[i]
      base = {"forecast_date":sdate(ISSUE),"anchor_date":sdate(ANCHORS[country][0]),"days_from_anchor":days(country,hd),"country":country,"metric":metric,"horizon":h,"horizon_date":sdate(hd)}
      numbers_rows.append(base | {"type":"new", **dict(zip(["median","lo50","hi50","lo90","hi90"], vals))})
      running = [a+b for a,b in zip(running, vals)]
      numbers_rows.append(base | {"type":"cumulative", **dict(zip(["median","lo50","hi50","lo90","hi90"], [anchor+x for x in running]))})
numbers_path = make_path("numbers")
write(numbers_path, ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date","median","lo50","hi50","lo90","hi90"], numbers_rows)

# Each tuple is (continued, plateau, peak_decline, reacceleration); the emitted
# substantial-change event is the sum of the latter three mutually exclusive regimes.
regimes = {
 "DRC": {"cases": [(0.43,0.20,0.20,0.17),(0.40,0.21,0.23,0.16),(0.42,0.20,0.24,0.14),(0.45,0.18,0.24,0.13)],
         "deaths": [(0.48,0.19,0.19,0.14),(0.44,0.21,0.21,0.14),(0.45,0.20,0.22,0.13),(0.48,0.18,0.22,0.12)]},
 "Uganda": {"cases": [(0.58,0.18,0.08,0.16),(0.53,0.19,0.10,0.18),(0.50,0.19,0.11,0.20),(0.49,0.18,0.12,0.21)],
            "deaths": [(0.68,0.12,0.03,0.17),(0.63,0.14,0.04,0.19),(0.60,0.15,0.05,0.20),(0.59,0.15,0.05,0.21)]}
}
turn_rows=[]
for country in COUNTRIES:
  for metric in ["cases","deaths"]:
    for i,(cont,plat,peak,reacc) in enumerate(regimes[country][metric]):
      hd=HORIZONS[i]; base={"forecast_date":sdate(ISSUE),"anchor_date":sdate(ANCHORS[country][0]),"days_from_anchor":days(country,hd),"country":country,"metric":metric,"horizon":f"+{i+1}","horizon_date":sdate(hd)}
      for event,p in [("continued_trend",cont),("any_substantial_change",plat+peak+reacc),("plateau",plat),("peak_decline",peak),("reacceleration",reacc)]:
        turn_rows.append(base | {"event":event,"probability":f"{p:.2f}"})
turn_path=make_path("turning_points")
write(turn_path,["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"],turn_rows)

imports={
 "Republic of the Congo":[.010,.018,.027,.037], "Central African Republic":[.015,.027,.040,.055], "South Sudan":[.035,.065,.095,.125],
 "Rwanda":[.030,.055,.080,.110], "Burundi":[.025,.046,.066,.090], "Tanzania":[.028,.052,.075,.100],
 "Zambia":[.010,.018,.027,.037], "Angola":[.012,.022,.033,.045], "Kenya":[.022,.040,.058,.080]}
spread_rows=[]
for event, multiplier in [("imported_case",1.0),("local_transmission",0.4)]:
  vals={n:[round(multiplier*x,3) for x in imports[n]] for n in NEIGHBOURS}
  vals["ANY_NEIGHBOUR"]=[round(1.0-__import__('math').prod(1-vals[n][i] for n in NEIGHBOURS),3) for i in range(4)]
  for n in NEIGHBOURS+["ANY_NEIGHBOUR"]:
    for i,p in enumerate(vals[n]):
      hd=HORIZONS[i]
      spread_rows.append({"forecast_date":sdate(ISSUE),"anchor_date":sdate(ANCHORS["DRC"][0]),"days_from_anchor":days("DRC",hd),"source_countries":"DRC;Uganda","neighbour_country":n,"event":event,"horizon":f"+{i+1}","horizon_date":sdate(hd),"probability":f"{p:.3f}"})
spread_path=make_path("spread")
write(spread_path,["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"],spread_rows)

# Reporting-rate quantiles; inverse-transform rows deliberately reverse the
# corresponding reporting-rate endpoints.
rates={"DRC":{"cases":(.50,.34,.66,.17,.83),"deaths":(.65,.50,.78,.30,.91)},"Uganda":{"cases":(.80,.62,.91,.40,.98),"deaths":(.88,.72,.96,.50,.995)}}
under_rows=[]
for country in COUNTRIES:
  for metric, q in rates[country].items():
    m,l50,h50,l90,h90=q
    base={"forecast_date":sdate(ISSUE),"anchor_date":sdate(ANCHORS[country][0]),"country":country,"metric":metric}
    allrows=[("reporting_rate",q),("underreporting_rate",(1-m,1-h50,1-l50,1-h90,1-l90)),("underreporting_factor",(1/m,1/h50,1/l50,1/h90,1/l90))]
    for quantity,vs in allrows:
      row=base|{"quantity":quantity}
      for key,v in zip(["median","lo50","hi50","lo90","hi90"],vs): row[key]=f"{v:.2f}" if quantity=="underreporting_factor" else f"{v:.3f}"
      under_rows.append(row)
under_path=make_path("underreporting")
write(under_path,["forecast_date","anchor_date","country","metric","quantity","median","lo50","hi50","lo90","hi90"],under_rows)

# A row's five quantiles are carried componentwise: this makes each displayed
# residual identity exact while retaining ordered, deliberately broad bands.
delays={
 "DRC":{"cases":{"initial":(.650,.520,.750,.340,.880),"late":[(.060,.045,.080,.025,.110),(.045,.030,.065,.015,.090),(.025,.015,.040,.008,.060),(.020,.010,.030,.005,.045)]},
        "deaths":{"initial":(.580,.460,.680,.270,.810),"late":[(.060,.045,.075,.025,.100),(.045,.030,.060,.015,.085),(.025,.015,.035,.008,.055),(.020,.010,.030,.005,.040)]}},
 "Uganda":{"cases":{"initial":(.390,.300,.490,.160,.650),"late":[(.070,.050,.100,.025,.150),(.050,.035,.070,.015,.100),(.035,.020,.055,.008,.080),(.025,.010,.040,.005,.060)]},
           "deaths":{"initial":(.300,.220,.390,.100,.550),"late":[(.060,.045,.085,.020,.130),(.040,.030,.060,.012,.090),(.025,.015,.040,.006,.060),(.020,.010,.030,.004,.040)]}}}
current_week={"DRC":date(2026,9,20),"Uganda":date(2026,7,26)}
late_rows=[]
for country in COUNTRIES:
  for metric,d in delays[country].items():
    base={"forecast_date":sdate(ISSUE),"anchor_date":sdate(ANCHORS[country][0]),"current_week_ending":sdate(current_week[country]),"country":country,"metric":metric}
    def row(quantity,horizon,week,v):
      z=base|{"quantity":quantity,"horizon":horizon,"horizon_week_ending":sdate(week)}
      for k,x in zip(["median","lo50","hi50","lo90","hi90"],v): z[k]=f"{x:.3f}"
      late_rows.append(z)
    row("unreported_this_week","0",current_week[country],d["initial"])
    rem=list(d["initial"])
    for i,inc in enumerate(d["late"]):
      hd=current_week[country]+timedelta(days=7*(i+1))
      row("late_report_fraction",f"+{i+1}",hd,inc)
      rem=[round(a-b,3) for a,b in zip(rem,inc)]
      row("still_unreported_fraction",f"+{i+1}",hd,rem)
late_path=make_path("future_underreporting")
write(late_path,["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending","median","lo50","hi50","lo90","hi90"],late_rows)

print("\n".join(map(str,[numbers_path,turn_path,spread_path,under_path,late_path])))
