#!/usr/bin/env python3
"""Generate the complete DRC BDBV forecast set for the frozen 2026-11-03 frame.

Only standard-library Python is used.  The model is deliberately a transparent
scenario simulation: reported future increments are generated first, all
cumulative quantities are pathwise sums, and downstream probabilities reuse
those paths.
"""
import csv
import datetime as dt
import math
import os
import random
from pathlib import Path

FORECAST_DATE = dt.date(2026, 11, 3)
CUTOFF = "2026-11-03T00:50:55Z"
SEED = 20261103
N = 100_000
ROOT = Path("/work")
DATA = ROOT / "data"
OUT = ROOT / "forecasts" / "all"
REASONING = ROOT / "reasoning"

NUM_HEADER = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date","lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
TURN_HEADER = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
SPREAD_HEADER = ["forecast_date","anchor_date","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
UNDER_HEADER = ["forecast_date","anchor_date","country","metric","quantity","lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
LATE_HEADER = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending","lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]

NEIGHBOURS = ["Angola","Burundi","Central African Republic","Republic of the Congo","Rwanda","South Sudan","Tanzania","Uganda","Zambia"]
MOVE_WEIGHT = {"Angola":0.42,"Burundi":1.00,"Central African Republic":1.10,"Republic of the Congo":0.58,"Rwanda":1.00,"South Sudan":1.35,"Tanzania":0.80,"Uganda":1.40,"Zambia":0.35}
LOCAL_SHARE = {"Angola":0.10,"Burundi":0.25,"Central African Republic":0.24,"Republic of the Congo":0.15,"Rwanda":0.23,"South Sudan":0.29,"Tanzania":0.19,"Uganda":0.30,"Zambia":0.10}

def parse_drc():
    rows = []
    with (DATA / "processed" / "DRC_numerical_data_daily.csv").open(newline="") as f:
        for r in csv.DictReader(f):
            rows.append((dt.date.fromisoformat(r["date"]),
                         int(r["national_cumulative_confirmed_cases"]) if r["national_cumulative_confirmed_cases"] else None,
                         int(r["national_cumulative_confirmed_deaths"]) if r["national_cumulative_confirmed_deaths"] else None))
    eligible = [r for r in rows if r[0] <= FORECAST_DATE and (r[1] is not None or r[2] is not None)]
    anchor_date = max(r[0] for r in eligible)
    on_anchor = [r for r in rows if r[0] == anchor_date][0]
    cases = on_anchor[1]
    deaths = on_anchor[2]
    if cases is None or deaths is None:
        # Each metric has a last value on/before the shared anchor; fill from its
        # own latest eligible date only if a metric is missing on anchor_date.
        for d, c, x in reversed(eligible):
            if cases is None and c is not None: cases = c
            if deaths is None and x is not None: deaths = x
            if cases is not None and deaths is not None: break
    dense = {d: (c, x) for d, c, x in rows}
    def last_value(day, col):
        for k in sorted((d for d in dense if d <= day), reverse=True):
            v = dense[k][col]
            if v is not None: return v
        return None
    # Report-date weekly increments, carrying the last observed cumulative value
    # through the two blank dates only for a broad recent-rate diagnostic.
    def inc(end, length=7, col=0):
        a = last_value(end, col)
        b = last_value(end - dt.timedelta(days=length), col)
        return max(0, a-b)
    latest_week = (inc(anchor_date, 7, 0), inc(anchor_date, 7, 1))
    prior_week = (inc(anchor_date - dt.timedelta(days=7), 7, 0), inc(anchor_date - dt.timedelta(days=7), 7, 1))
    return anchor_date, cases, deaths, latest_week, prior_week, rows

def first_sundays_after(day):
    out=[]
    d=day + dt.timedelta(days=1)
    while len(out)<4:
        if d.weekday()==6: out.append(d)
        d += dt.timedelta(days=1)
    return out

def percentile(vals, q):
    xs=sorted(vals)
    pos=(len(xs)-1)*q
    lo=int(math.floor(pos)); hi=int(math.ceil(pos))
    if lo==hi: return xs[lo]
    return xs[lo] + (xs[hi]-xs[lo])*(pos-lo)

def quantile_row(vals, digits=0):
    # Ordered lo90 ... median ... hi90. Quantiles are taken from the same paths.
    qs=[0.05,0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50,0.55,0.60,0.65,0.70,0.75,0.80,0.85,0.90,0.95]
    if digits==0:
        return [int(round(percentile(vals,q))) for q in qs]
    return [round(percentile(vals,q), digits) for q in qs]

def fmt(x, digits):
    return f"{x:.{digits}f}"

def beta_draw(rng, mean, sd):
    v=sd*sd
    ab=mean*(1-mean)/v - 1
    return rng.betavariate(mean*ab,(1-mean)*ab)

def dirichlet(rng, means, concentration):
    gs=[rng.gammavariate(m*concentration,1.0) for m in means]
    s=sum(gs)
    return [g/s for g in gs]

def count_draw(rng, mean, dispersion=0.055):
    # Gamma-Poisson-like overdispersion represented by a normal approximation;
    # at these counts the approximation is integer-valued and non-negative.
    variance=max(1.0, mean + (dispersion*mean)**2)
    return max(0, int(round(rng.gauss(mean, math.sqrt(variance)))))

def choose_output_dir():
    name=FORECAST_DATE.isoformat()+"_full.csv"
    dirs={}
    for sub in ["numbers","turning_points","spread","underreporting","future_underreporting"]:
        d=OUT/sub; d.mkdir(parents=True,exist_ok=True)
        candidate=d/name
        if candidate.exists():
            v=2
            while (d/(FORECAST_DATE.isoformat()+f"_full_v{v}.csv")).exists(): v+=1
            name=FORECAST_DATE.isoformat()+f"_full_v{v}.csv"
        dirs[sub]=d/name
    return dirs

def write_csv(path, header, rows):
    with path.open("w",newline="") as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)

def main():
    anchor_date, anchor_cases, anchor_deaths, latest_week, prior_week, raw_rows = parse_drc()
    horizon_dates=first_sundays_after(FORECAST_DATE)
    days_from_anchor=[(d-anchor_date).days for d in horizon_dates]
    current_week_ending=FORECAST_DATE-dt.timedelta(days=(FORECAST_DATE.weekday()+1)%7)
    rng=random.Random(SEED)
    # Current report-date rates are 503 cases and 262 deaths in the latest
    # seven-day bridge; preceding bridges are 509 and 280.  The mixture below
    # is a named judgement: continued mild decline, plateau, rebound, or an
    # early peak followed by decline.
    bases={"cases":latest_week[0],"deaths":latest_week[1]}
    scenario_probs={"cases":[0.20,0.36,0.25,0.19],"deaths":[0.25,0.36,0.21,0.18]}
    mults={
        "continued_trend":[0.88,0.85,0.82,0.80],
        "plateau":[1.00,1.00,1.00,1.00],
        "reacceleration":[1.18,1.20,1.16,1.14],
        "peak_decline":[1.18,0.84,0.78,0.72],
    }
    scenario_names=list(mults)
    new={"cases":[[] for _ in range(4)],"deaths":[[] for _ in range(4)]}
    cum={"cases":[[] for _ in range(4)],"deaths":[[] for _ in range(4)]}
    scenario_path={"cases":[],"deaths":[]}
    for i in range(N):
        common=math.exp(rng.gauss(0,0.11))
        for metric in ["cases","deaths"]:
            u=rng.random(); acc=0.0; sidx=0
            for j,p in enumerate(scenario_probs[metric]):
                acc+=p
                if u<=acc: sidx=j; break
            scenario_path[metric].append(scenario_names[sidx])
            # +1 is an 8-day bridge, then seven-day intervals. A small decaying
            # catch-up component reflects arrival of the pre-anchor backlog.
            vals=[]; total=0
            for k in range(4):
                # Only +1 bridges from 2026-10-31 to 2026-11-08 (8 days).
                # Later rows are the distinct seven-day intervals ending at
                # each horizon, per the output contract.
                interval_days=days_from_anchor[0] if k==0 else 7
                scale=interval_days/7.0
                catch=[1.07,1.035,1.015,1.0][k]
                mean=bases[metric]*mults[scenario_names[sidx]][k]*scale*catch*common
                # Deaths have somewhat lower dispersion but share the broad shock.
                v=count_draw(rng,mean,0.050 if metric=="deaths" else 0.060)
                vals.append(v); total+=v
                new[metric][k].append(v)
                cum[metric][k].append((anchor_cases if metric=="cases" else anchor_deaths)+total)
    paths={"cases":new["cases"],"deaths":new["deaths"]}
    dirs=choose_output_dir()
    # Numbers.
    num_rows=[]
    for metric,anchor in [("cases",anchor_cases),("deaths",anchor_deaths)]:
        for typ,arr in [("new",new[metric]),("cumulative",cum[metric])]:
            for k in range(4):
                vals=arr[k]
                qs=quantile_row(vals,0)
                num_rows.append([FORECAST_DATE.isoformat(),anchor_date.isoformat(),days_from_anchor[k],"DRC",metric,typ,f"+{k+1}",horizon_dates[k].isoformat()]+qs)
    write_csv(dirs["numbers"],NUM_HEADER,num_rows)
    # Turning points, classified from every simulated new-count path at each
    # endpoint.  The current comparison rate is latest_week; +1 is normalized
    # back to seven days so the 8-day bridge is comparable.
    turn_rows=[]
    events=["continued_trend","any_substantial_change","plateau","peak_decline","reacceleration"]
    for metric in ["cases","deaths"]:
        base=bases[metric]
        for k in range(4):
            counts={e:0 for e in ["continued_trend","plateau","peak_decline","reacceleration"]}
            for i in range(N):
                interval_days=days_from_anchor[0] if k==0 else 7
                endpoint=paths[metric][k][i]/(interval_days/7.0)
                previous=[paths[metric][j][i]/((days_from_anchor[0] if j==0 else 7)/7.0) for j in range(k)]
                if endpoint>1.10*base:
                    e="reacceleration"
                elif endpoint>=0.90*base:
                    e="plateau"
                elif any(x>1.10*base for x in previous) and endpoint<max(previous):
                    e="peak_decline"
                else:
                    e="continued_trend"
                counts[e]+=1
            # Round the four mutually exclusive regimes as a single 100-point
            # allocation, so the published two-decimal values still sum to
            # exactly one.  any_substantial_change is then their displayed
            # component sum, not an independently rounded probability.
            raw={e:counts[e]/N for e in counts}
            floors={e:int(math.floor(raw[e]*100)) for e in counts}
            remainder=100-sum(floors.values())
            order=sorted(counts,key=lambda e:(raw[e]*100-floors[e],e),reverse=True)
            for e in order[:remainder]: floors[e]+=1
            probs={e:floors[e]/100 for e in counts}
            probs["any_substantial_change"]=sum(probs[e] for e in ["plateau","peak_decline","reacceleration"])
            for e in events:
                turn_rows.append([FORECAST_DATE.isoformat(),anchor_date.isoformat(),days_from_anchor[k],"DRC",metric,e,f"+{k+1}",horizon_dates[k].isoformat(),fmt(probs[e],2)])
    write_csv(dirs["turning_points"],TURN_HEADER,turn_rows)
    # Spillover uses the same case paths. Conditional destination events are
    # independent given the common DRC path, retaining shared-source dependence.
    spill_rows=[]
    for neighbour in NEIGHBOURS+["ANY_NEIGHBOUR"]:
        for event in ["imported_case","local_transmission"]:
            for k in range(4):
                probs=[]
                for i in range(N):
                    future=max(0,cum["cases"][k][i]-anchor_cases)
                    if neighbour=="ANY_NEIGHBOUR":
                        ps=[1-math.exp(-0.000105*MOVE_WEIGHT[n]*future) for n in NEIGHBOURS]
                        p=1.0
                        for x in ps: p*=1-x
                        p=1-p
                        if event=="local_transmission":
                            # Pathwise all-neighbour local probability under
                            # residual independence, with local shares applied.
                            p=1.0
                            for n in NEIGHBOURS:
                                pi=(1-math.exp(-0.000105*MOVE_WEIGHT[n]*future))*LOCAL_SHARE[n]
                                p*=1-pi
                            p=1-p
                    else:
                        p=1-math.exp(-0.000105*MOVE_WEIGHT[neighbour]*future)
                        if event=="local_transmission": p*=LOCAL_SHARE[neighbour]
                    probs.append(p)
                spill_rows.append([FORECAST_DATE.isoformat(),anchor_date.isoformat(),"DRC",neighbour,event,f"+{k+1}",horizon_dates[k].isoformat(),fmt(sum(probs)/N,3)])
    write_csv(dirs["spread"],SPREAD_HEADER,spill_rows)
    # Present-state reporting rates. Beta draws are the common latent variable
    # for reporting_rate, underreporting_rate, and factor, so transformations
    # remain coherent at every path before quantiles are taken.
    under_rows=[]
    for metric,mean,sd in [("cases",0.44,0.11),("deaths",0.54,0.10)]:
        rr=[beta_draw(rng,mean,sd) for _ in range(N)]
        series={"reporting_rate":rr,"underreporting_rate":[1-x for x in rr],"underreporting_factor":[1/x for x in rr]}
        for q,vals in series.items():
            under_rows.append([FORECAST_DATE.isoformat(),anchor_date.isoformat(),"DRC",metric,q]+[fmt(x,3 if q!="underreporting_factor" else 2) for x in quantile_row(vals,3 if q!="underreporting_factor" else 2)])
    write_csv(dirs["underreporting"],UNDER_HEADER,under_rows)
    # Recoverable delays for the cohort ending on the latest Sunday.  A beta
    # draw supplies the currently unreported share among eventual reports; a
    # Dirichlet draw allocates that share across +1..+4 and after +4.
    late_rows=[]
    for metric,mean,sd,delay_means in [
        ("cases",0.58,0.10,[0.24,0.16,0.10,0.07,0.43]),
        ("deaths",0.62,0.10,[0.18,0.14,0.10,0.08,0.50]),
    ]:
        scenarios=[]
        for _ in range(N):
            u=beta_draw(rng,mean,sd)
            sh=dirichlet(rng,delay_means,20.0)
            late=[u*x for x in sh[:4]]
            still=[]; rem=u
            for x in late:
                rem-=x; still.append(max(0.0,rem))
            scenarios.append((u,late,still))
        def vals_for(quantity,k):
            if quantity=="unreported_this_week": return [x[0] for x in scenarios]
            if quantity=="late_report_fraction": return [x[1][k-1] for x in scenarios]
            return [x[2][k-1] for x in scenarios]
        for quantity,horizon in [("unreported_this_week",0),("late_report_fraction",1),("late_report_fraction",2),("late_report_fraction",3),("late_report_fraction",4),("still_unreported_fraction",1),("still_unreported_fraction",2),("still_unreported_fraction",3),("still_unreported_fraction",4)]:
            vals=vals_for(quantity,horizon)
            week_end=current_week_ending+dt.timedelta(days=7*horizon)
            horizon_label = 0 if horizon==0 else f"+{horizon}"
            late_rows.append([FORECAST_DATE.isoformat(),anchor_date.isoformat(),current_week_ending.isoformat(),"DRC",metric,quantity,horizon_label,week_end.isoformat()]+[fmt(x,3) for x in quantile_row(vals,3)])
    write_csv(dirs["future_underreporting"],LATE_HEADER,late_rows)
    # Compact machine-readable values used while writing the human reasoning.
    tmp=ROOT/"tmp"; tmp.mkdir(exist_ok=True)
    with (tmp/"forecast_2026-11-03_summary.txt").open("w") as f:
        f.write(f"anchor_date={anchor_date.isoformat()}\nanchor_cases={anchor_cases}\nanchor_deaths={anchor_deaths}\nlatest_week_cases={latest_week[0]}\nlatest_week_deaths={latest_week[1]}\nprior_week_cases={prior_week[0]}\nprior_week_deaths={prior_week[1]}\ncurrent_week_ending={current_week_ending.isoformat()}\n")
        for sub,path in dirs.items(): f.write(f"{sub}={path}\n")
    print("\n".join(f"{k}={v}" for k,v in dirs.items()))

if __name__ == "__main__": main()
