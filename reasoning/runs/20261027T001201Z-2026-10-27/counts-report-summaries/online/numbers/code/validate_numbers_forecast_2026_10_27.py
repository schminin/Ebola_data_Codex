"""Independent structural checks for the required forecast CSV."""
import csv, datetime as dt, sys
from pathlib import Path

p=Path(sys.argv[1] if len(sys.argv)>1 else "forecasts/numbers/2026-10-27_full.csv")
rows=list(csv.DictReader(p.open(newline="")))
source=Path("data/processed/DRC_numerical_data_daily.csv")
header="forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90".split(",")
assert list(rows[0])==header and len(rows)==16
seen=set()
for r in rows:
    assert r["country"]=="DRC" and r["metric"] in {"cases","deaths"} and r["type"] in {"new","cumulative"}
    assert r["horizon"] in {"+1","+2","+3","+4"}; assert tuple(r[k] for k in ("metric","type","horizon")) not in seen
    seen.add(tuple(r[k] for k in ("metric","type","horizon")))
    vals=[int(r[c]) for c in header[8:]]; assert vals==sorted(vals) and min(vals)>=0
    ad=dt.date.fromisoformat(r["anchor_date"]); hd=dt.date.fromisoformat(r["horizon_date"])
    assert (hd-ad).days==int(r["days_from_anchor"]) and hd.weekday()==6
for metric in ("cases","deaths"):
    new=sorted((r for r in rows if r["metric"]==metric and r["type"]=="new"),key=lambda r:r["horizon"])
    cum=sorted((r for r in rows if r["metric"]==metric and r["type"]=="cumulative"),key=lambda r:r["horizon"])
    col="national_cumulative_confirmed_"+metric
    anchor_date=cum[0]["anchor_date"]
    with source.open(newline="") as f:
        matching=[r for r in csv.DictReader(f) if r["date"]==anchor_date]
    assert len(matching)==1 and matching[0][col]
    anchor=int(matching[0][col])
    for a,b in zip(new[0:1],cum[0:1]):
        assert [int(b[c]) for c in header[8:]]==[anchor+int(a[c]) for c in header[8:]]
    for col in header[8:]:
        assert [int(r[col]) for r in cum]==sorted(int(r[col]) for r in cum)
    assert [int(r["days_from_anchor"]) for r in new]==[8,15,22,29]
print("validated",p,"16 rows")
