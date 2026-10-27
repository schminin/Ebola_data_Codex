#!/usr/bin/env python3
"""Reproducible, population-level BDBV forecast issued 2026-10-27.

All tunable judgements are named constants below.  The script deliberately
models official *reported confirmed* counts, rather than infections.
"""
import csv, math, os, random
from datetime import date

SEED = 20261027
N_PATHS = 30000
FORECAST_DATE = date(2026, 10, 27)
ANCHOR_DATE = date(2026, 10, 21)  # INSP SitRep 160, published 24 Oct
CURRENT_WEEK_ENDING = date(2026, 10, 25)
ANCHORS = {"cases": 9765, "deaths": 4727}
HORIZON_DATES = [date(2026, 11, 1), date(2026, 11, 8), date(2026, 11, 15), date(2026, 11, 22)]
QLEVELS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

# Recent weekly national reporting: cases 463 (week ending 11 Oct) then 486
# (ending 18 Oct); deaths 221 then 221.  Daily reports through 21 Oct are used
# as a high-reporting signal.  These parameters are forecast judgements, not
# biological parameters.
BASE_WEEKLY = {"cases": 495.0, "deaths": 250.0}
MODE_NAMES = ["continued", "plateau", "decline", "reacceleration"]
MODE_WEIGHTS = [0.29, 0.27, 0.24, 0.20]
WEEKLY_GROWTH_CENTRE = [1.055, 1.000, 0.790, 1.275]
GROWTH_LOG_SD = [0.075, 0.060, 0.100, 0.115]
OBS_LOG_SD = {"cases": 0.115, "deaths": 0.145}
OBS_SD_SLOPE = 0.012
# Classification is relative to the recent weekly baseline.  0.94--1.04 is
# materially near-zero; mild residual movement is the current continued trend.
DECLINE_CUTOFF, PLATEAU_LO, PLATEAU_HI, REACCEL_CUTOFF = 0.84, 0.94, 1.04, 1.18

# Ever-confirmed ascertainment: low known-contact share, community deaths and
# follow-up gaps justify lower case than death ascertainment; no direct complete
# onset-to-report denominator was available.  Values are medians and logit SDs.
REPORTING_MEDIAN = {"cases": 0.53, "deaths": 0.68}
REPORTING_LOGIT_SD = {"cases": 0.60, "deaths": 0.53}
# Recoverable right-truncation only, among events eventually confirmed.
DELAY_BETA = {"cases": (34, 42), "deaths": (31, 50)}
DELAY_DIRICHLET = {
    "cases": [0.50*65, 0.24*65, 0.12*65, 0.07*65, 0.07*65],
    "deaths": [0.52*70, 0.24*70, 0.11*70, 0.06*70, 0.07*70],
}

# Weekly official-import hazards.  They combine border-side geographic activity,
# movement/corridor judgement, historical importation and preparedness evidence.
# local_given_import is an event probability conditional on an imported report.
IMPORT_HAZARD = {
    "Angola": 0.007, "Burundi": 0.030, "Central African Republic": 0.067,
    "Republic of the Congo": 0.006, "Rwanda": 0.036, "South Sudan": 0.075,
    "Tanzania": 0.030, "Uganda": 0.100, "Zambia": 0.012,
}
LOCAL_GIVEN_IMPORT = {
    "Angola": 0.16, "Burundi": 0.19, "Central African Republic": 0.25,
    "Republic of the Congo": 0.16, "Rwanda": 0.18, "South Sudan": 0.27,
    "Tanzania": 0.18, "Uganda": 0.16, "Zambia": 0.17,
}
ANY_DEPENDENCE_SHARE = 0.60
NEIGHBOURS = list(IMPORT_HAZARD)

ROOT = "/work"
OUT = os.path.join(ROOT, "forecasts", "all")

def ensure_dirs():
    for d in ["numbers", "turning_points", "spread", "underreporting", "future_underreporting"]:
        os.makedirs(os.path.join(OUT, d), exist_ok=True)

def qvals(a, decimals=0):
    s = sorted(a)
    vals = []
    for p in QLEVELS:
        pos = (len(s)-1)*p/100
        lo, hi = int(pos), math.ceil(pos)
        vals.append(s[lo] + (s[hi]-s[lo])*(pos-lo))
    if decimals == 0:
        return [int(round(x)) for x in vals]
    return [round(float(x), decimals) for x in vals]

def days_for(i):
    return (HORIZON_DATES[i] - ANCHOR_DATE).days

def path_model(rng):
    """Return joint reported-count paths, and normalized weekly endpoint rates."""
    answer, endpoints = {}, {}
    # A shared regime produces correlated case/death trajectories; metric noise
    # remains separate to retain the observed reporting asymmetry.
    for metric in ["cases", "deaths"]:
        increments, ends = [], []
        for _ in range(N_PATHS):
            u, c = rng.random(), 0.0
            mode = 3
            for j, w in enumerate(MODE_WEIGHTS):
                c += w
                if u <= c:
                    mode = j; break
            current, one_inc, one_end = BASE_WEEKLY[metric], [], []
            for k in range(4):
                current *= math.exp(math.log(WEEKLY_GROWTH_CENTRE[mode]) + rng.gauss(0, GROWTH_LOG_SD[mode]))
                sd = OBS_LOG_SD[metric] + OBS_SD_SLOPE*k
                reported = current * math.exp(rng.gauss(0, sd)-sd*sd/2)
                one_inc.append(int(round(max(0, reported * (days_for(0)/7 if k == 0 else 1)))))
                one_end.append(reported / BASE_WEEKLY[metric])
            increments.append(one_inc); ends.append(one_end)
        answer[metric] = increments
        endpoints[metric] = ends
    return answer, endpoints

def classify(r):
    if r <= DECLINE_CUTOFF: return "peak_decline"
    if PLATEAU_LO <= r <= PLATEAU_HI: return "plateau"
    if r >= REACCEL_CUTOFF: return "reacceleration"
    return "continued"

def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def build_numbers_and_turning(rng):
    inc, endpoints = path_model(rng)
    hnums = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    numrows, turnrows = [], []
    for metric in ["cases", "deaths"]:
        cum = [[ANCHORS[metric] + sum(path[:k+1]) for k in range(4)] for path in inc[metric]]
        for k in range(4):
            prefix = [FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), days_for(k), "DRC", metric]
            numrows.append(prefix + ["new", f"+{k+1}", HORIZON_DATES[k].isoformat()] + qvals([p[k] for p in inc[metric]]))
            numrows.append(prefix + ["cumulative", f"+{k+1}", HORIZON_DATES[k].isoformat()] + qvals([p[k] for p in cum]))
            c = [classify(p[k]) for p in endpoints[metric]]
            probs = {x: c.count(x)/N_PATHS for x in ["continued", "plateau", "peak_decline", "reacceleration"]}
            # Round components first and obtain any as their displayed sum, which
            # preserves both requested displayed identities exactly.
            pplat, pdecl, preacc = (round(probs[x], 2) for x in ["plateau", "peak_decline", "reacceleration"])
            pany = round(pplat + pdecl + preacc, 2)
            pcont = round(1 - pany, 2)
            for event, p in [("continued_trend",pcont),("any_substantial_change",pany),
                             ("plateau",pplat),("peak_decline",pdecl),("reacceleration",preacc)]:
                turnrows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), days_for(k), "DRC", metric,
                                 event, f"+{k+1}", HORIZON_DATES[k].isoformat(), f"{p:.2f}"])
    write_csv(os.path.join(OUT,"numbers","2026-10-27_full.csv"), hnums, numrows)
    write_csv(os.path.join(OUT,"turning_points","2026-10-27_full.csv"),
              ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"], turnrows)
    return inc

def build_spread():
    rows = []
    for event in ["imported_case", "local_transmission"]:
        for country in NEIGHBOURS:
            for k in range(4):
                p = 1 - math.exp(-IMPORT_HAZARD[country] * days_for(k) / 7.0)
                if event == "local_transmission": p *= LOCAL_GIVEN_IMPORT[country]
                rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), days_for(k), "DRC", country, event,
                             f"+{k+1}", HORIZON_DATES[k].isoformat(), f"{p:.3f}"])
        for k in range(4):
            ps = [1-math.exp(-IMPORT_HAZARD[c]*days_for(k)/7.0) for c in NEIGHBOURS]
            if event == "local_transmission": ps = [p*LOCAL_GIVEN_IMPORT[c] for p,c in zip(ps,NEIGHBOURS)]
            mx, total = max(ps), sum(ps)
            p_any = min(1.0, mx + ANY_DEPENDENCE_SHARE * (total-mx))
            rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), days_for(k), "DRC", "ANY_NEIGHBOUR", event,
                         f"+{k+1}", HORIZON_DATES[k].isoformat(), f"{p_any:.3f}"])
    write_csv(os.path.join(OUT,"spread","2026-10-27_full.csv"),
              ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"], rows)

def expit(x): return 1/(1+math.exp(-x))
def logit(x): return math.log(x/(1-x))

def build_reporting(rng):
    under_rows, late_rows = [], []
    for metric in ["cases", "deaths"]:
        rate = [expit(logit(REPORTING_MEDIAN[metric]) + rng.gauss(0, REPORTING_LOGIT_SD[metric])) for _ in range(N_PATHS)]
        under = [1-x for x in rate]
        factor = [1/x for x in rate]
        for quantity, vals, digits in [("reporting_rate",rate,3),("underreporting_rate",under,3),("underreporting_factor",factor,2)]:
            formatted = [f"{x:.{digits}f}" for x in qvals(vals, digits)]
            under_rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), "DRC", metric, quantity] + formatted)
        # Each path partitions a currently unreported but eventually confirmed
        # cohort into 4 weekly arrivals plus an after-four-weeks remainder.
        u = [rng.betavariate(*DELAY_BETA[metric]) for _ in range(N_PATHS)]
        late = [[] for _ in range(4)]
        still = [[] for _ in range(4)]
        for this_u in u:
            draws = [rng.gammavariate(a, 1) for a in DELAY_DIRICHLET[metric]]
            total = sum(draws)
            alloc = [x/total for x in draws]
            arrivals = [this_u*x for x in alloc[:4]]
            remain = this_u
            for k in range(4):
                late[k].append(arrivals[k])
                remain -= arrivals[k]
                still[k].append(remain)
        formatted = [f"{x:.3f}" for x in qvals(u, 3)]
        late_rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), CURRENT_WEEK_ENDING.isoformat(), "DRC", metric,
                          "unreported_this_week", 0, CURRENT_WEEK_ENDING.isoformat()] + formatted)
        for k in range(4):
            week_end = HORIZON_DATES[k]
            for quantity, vals in [("late_report_fraction", late[k]), ("still_unreported_fraction", still[k])]:
                formatted = [f"{x:.3f}" for x in qvals(vals, 3)]
                late_rows.append([FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), CURRENT_WEEK_ENDING.isoformat(), "DRC", metric,
                                  quantity, f"+{k+1}", week_end.isoformat()] + formatted)
    write_csv(os.path.join(OUT,"underreporting","2026-10-27_full.csv"),
              ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS, under_rows)
    write_csv(os.path.join(OUT,"future_underreporting","2026-10-27_full.csv"),
              ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"] + QCOLS, late_rows)

def read_rows(path):
    with open(path) as f: return list(csv.DictReader(f))

def check():
    files = {
      "numbers": os.path.join(OUT,"numbers","2026-10-27_full.csv"),
      "turn": os.path.join(OUT,"turning_points","2026-10-27_full.csv"),
      "spread": os.path.join(OUT,"spread","2026-10-27_full.csv"),
      "under": os.path.join(OUT,"underreporting","2026-10-27_full.csv"),
      "late": os.path.join(OUT,"future_underreporting","2026-10-27_full.csv")}
    rows = {k:read_rows(v) for k,v in files.items()}
    assert [len(rows[x]) for x in ["numbers","turn","spread","under","late"]] == [16,40,80,6,18]
    def ordered(r):
        a=[float(r[x]) for x in QCOLS]; return all(a[i] <= a[i+1] for i in range(len(a)-1))
    assert all(ordered(r) for x in ["numbers","under","late"] for r in rows[x])
    # Transform coherence is checked after output rounding (rates tolerate 0.001,
    # factors 0.02).  Quantile order reverses under 1-rate and 1/rate.
    for metric in ["cases", "deaths"]:
        rr = next(r for r in rows["under"] if r["metric"] == metric and r["quantity"] == "reporting_rate")
        ur = next(r for r in rows["under"] if r["metric"] == metric and r["quantity"] == "underreporting_rate")
        uf = next(r for r in rows["under"] if r["metric"] == metric and r["quantity"] == "underreporting_factor")
        for i, q in enumerate(QCOLS):
            opposite = float(rr[QCOLS[-1-i]])
            assert abs(float(ur[q]) - (1-opposite)) <= 0.0011
            assert abs(float(uf[q]) - (1/opposite)) <= 0.021
    for metric, anchor in ANCHORS.items():
        n = [r for r in rows["numbers"] if r["metric"]==metric]
        for k in range(4):
            new=next(r for r in n if r["type"]=="new" and r["horizon"]==f"+{k+1}")
            cum=next(r for r in n if r["type"]=="cumulative" and r["horizon"]==f"+{k+1}")
            assert all(int(float(cum[q])) >= anchor for q in QCOLS)
            if k==0: assert all(int(float(cum[q])) == anchor+int(float(new[q])) for q in QCOLS)
        for q in QCOLS:
            vals=[int(float(next(r for r in n if r["type"]=="cumulative" and r["horizon"]==f"+{k+1}")[q])) for k in range(4)]
            assert vals == sorted(vals)
    for metric in ["cases","deaths"]:
        for k in range(1,5):
            d={r["event"]:float(r["probability"]) for r in rows["turn"] if r["metric"]==metric and r["horizon"]==f"+{k}"}
            assert round(d["continued_trend"]+d["any_substantial_change"],2)==1
            assert round(d["plateau"]+d["peak_decline"]+d["reacceleration"],2)==d["any_substantial_change"]
    for event in ["imported_case","local_transmission"]:
        for c in NEIGHBOURS:
            vals=[float(next(r for r in rows["spread"] if r["event"]==event and r["neighbour_country"]==c and r["horizon"]==f"+{k}")["probability"]) for k in range(1,5)]
            assert vals==sorted(vals)
        for k in range(1,5):
            ps=[float(next(r for r in rows["spread"] if r["event"]==event and r["neighbour_country"]==c and r["horizon"]==f"+{k}")["probability"]) for c in NEIGHBOURS]
            anyp=float(next(r for r in rows["spread"] if r["event"]==event and r["neighbour_country"]=="ANY_NEIGHBOUR" and r["horizon"]==f"+{k}")["probability"])
            assert max(ps)<=anyp<=min(1,sum(ps))+0.00001
            for c in NEIGHBOURS:
                im=float(next(r for r in rows["spread"] if r["event"]=="imported_case" and r["neighbour_country"]==c and r["horizon"]==f"+{k}")["probability"])
                loc=float(next(r for r in rows["spread"] if r["event"]=="local_transmission" and r["neighbour_country"]==c and r["horizon"]==f"+{k}")["probability"])
                assert loc<=im
    for metric in ["cases","deaths"]:
        u=next(r for r in rows["late"] if r["metric"]==metric and r["quantity"]=="unreported_this_week")
        for q in QCOLS:
            still=[float(next(r for r in rows["late"] if r["metric"]==metric and r["quantity"]=="still_unreported_fraction" and r["horizon"]==f"+{k}")[q]) for k in range(1,5)]
            assert all(x<=float(u[q]) for x in still) and still==sorted(still,reverse=True)
    print("PASS: structural checks completed", {k:len(v) for k,v in rows.items()})

def main():
    ensure_dirs(); rng=random.Random(SEED)
    build_numbers_and_turning(rng); build_spread(); build_reporting(rng); check()
if __name__ == "__main__": main()
