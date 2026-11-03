#!/usr/bin/env python3
"""Contract checks for the five generated CSV artifacts."""
import csv, glob, os, sys

DATE = "2026-11-03"
stem = sys.argv[1] if len(sys.argv) > 1 else DATE + "_full_v2"
root = "forecasts/all"
paths = {k: f"{root}/{k}/{stem}.csv" for k in
         ("numbers", "turning_points", "spread", "underreporting", "future_underreporting")}
headers = {
 "numbers": "forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
 "turning_points": "forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability",
 "spread": "forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability",
 "underreporting": "forecast_date,anchor_date,country,metric,quantity,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
 "future_underreporting": "forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90",
}
qcols = ["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]

def load(k):
    with open(paths[k], newline="") as f:
        r = csv.DictReader(f)
        assert ",".join(r.fieldnames) == headers[k], (k, r.fieldnames)
        rows = list(r)
    return rows

def q(row): return [float(row[c]) for c in qcols]

def main():
    data = {k: load(k) for k in paths}
    assert [len(data[k]) for k in paths] == [16,40,80,6,18]
    for k, rows in data.items():
        assert all(r["forecast_date"] == DATE for r in rows)
    frames = {(r["forecast_date"], r["anchor_date"], r.get("days_from_anchor"), r.get("horizon_date"))
              for r in data["numbers"]}
    assert len(frames) == 4
    for k in ("turning_points", "spread"):
        assert {(r["forecast_date"], r["anchor_date"], r["days_from_anchor"], r["horizon_date"]) for r in data[k]} == frames
    assert {r["anchor_date"] for r in data["underreporting"]} == {"2026-10-31"}
    assert {r["anchor_date"] for r in data["future_underreporting"]} == {"2026-10-31"}
    # Every interval is ascending and all values lie in the documented range.
    for k, rows in data.items():
        if k == "turning_points" or k == "spread":
            assert all(0 <= float(r["probability"]) <= 1 for r in rows)
        else:
            for r in rows:
                v=q(r); assert all(v[i] <= v[i+1] + 1e-12 for i in range(18)), (k,r)
                if k == "future_underreporting": assert all(0 <= x <= 1 for x in v)
                if k == "underreporting": assert all(x > 0 for x in v)
    # Numbers: count, nonnegative new, cumulative identities and monotonicity.
    nrows = data["numbers"]
    for metric in ("cases","deaths"):
        sub = [r for r in nrows if r["metric"]==metric]
        anchor = 10467 if metric=="cases" else 5103
        new = {r["horizon"]: q(r) for r in sub if r["type"]=="new"}
        cum = {r["horizon"]: q(r) for r in sub if r["type"]=="cumulative"}
        assert all(all(x >= 0 for x in v) for v in new.values())
        assert all(cum["+1"][i] == anchor + new["+1"][i] for i in range(19))
        for i in range(19):
            assert all(cum[f"+{h}"][i] >= (anchor if h==1 else cum[f"+{h-1}"][i]) for h in range(1,5))
    # Turning-point partitions, using published two-decimal probabilities.
    for r in data["turning_points"]:
        if r["event"] == "continued_trend":
            anyr = next(x for x in data["turning_points"] if x["metric"]==r["metric"] and x["horizon"]==r["horizon"] and x["event"]=="any_substantial_change")
            assert abs(float(r["probability"])+float(anyr["probability"])-1) <= .011
        if r["event"] == "any_substantial_change":
            parts=[next(x for x in data["turning_points"] if x["metric"]==r["metric"] and x["horizon"]==r["horizon"] and x["event"]==e) for e in ("plateau","peak_decline","reacceleration")]
            assert abs(float(r["probability"])-sum(float(x["probability"]) for x in parts)) <= .011
    # Spillover monotonicity, local <= imported, and ANY bounds after rounding.
    srows=data["spread"]
    for n in ["Angola","Burundi","Central African Republic","Republic of the Congo","Rwanda","South Sudan","Tanzania","Uganda","Zambia","ANY_NEIGHBOUR"]:
        for e in ("imported_case","local_transmission"):
            z=[float(r["probability"]) for r in srows if r["neighbour_country"]==n and r["event"]==e]
            assert all(z[i] <= z[i+1] + 1e-12 for i in range(3))
    for h in ("+1","+2","+3","+4"):
        imp={r["neighbour_country"]:float(r["probability"]) for r in srows if r["horizon"]==h and r["event"]=="imported_case"}
        loc={r["neighbour_country"]:float(r["probability"]) for r in srows if r["horizon"]==h and r["event"]=="local_transmission"}
        assert all(loc[n] <= imp[n] for n in imp)
        for d in (imp,loc):
            anyv=d["ANY_NEIGHBOUR"]; vals=[v for n,v in d.items() if n!="ANY_NEIGHBOUR"]
            assert max(vals)-.001 <= anyv <= min(1,sum(vals))+.001
    # Late reporting: published still-unreported marginals are monotone and <= u.
    lrows=data["future_underreporting"]
    for m in ("cases","deaths"):
        u=q(next(r for r in lrows if r["metric"]==m and r["quantity"]=="unreported_this_week"))
        still=[]
        for h in range(1,5):
            r=next(r for r in lrows if r["metric"]==m and r["quantity"]=="still_unreported_fraction" and r["horizon"]==str(h))
            v=q(r); still.append(v); assert all(v[i] <= u[i]+1e-12 for i in range(19))
        for h in range(3): assert all(still[h][i] >= still[h+1][i]-1e-12 for i in range(19))
    print("PASS", stem, "row_counts", [len(data[k]) for k in paths])

if __name__ == "__main__": main()
