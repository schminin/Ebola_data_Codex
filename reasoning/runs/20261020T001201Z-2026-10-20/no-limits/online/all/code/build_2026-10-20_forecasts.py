"""Reproducible population-level forecast artefacts for DRC BDBV, issued 2026-10-20.

Uses only the dated aggregate surveillance inputs and explicit assumptions below.
The standard library-only pseudo-random simulation is deliberately seeded, making this
file the runtime contract for every value in the five CSV artefacts.
"""
import csv
import math
import os
import random
from datetime import date, timedelta

SEED = 20261020
N = 80000
FORECAST_DATE = date(2026, 10, 20)
ANCHOR_DATE = date(2026, 10, 17)
ANCHORS = {"cases": 9455, "deaths": 4561}
HORIZON_DATES = [date(2026, 10, 25) + timedelta(days=7*i) for i in range(4)]
PCTS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
OUT = "forecasts/all"

# Named judgement parameters, calibrated against 40/41 weekly incidence (487/463
# confirmed cases) and the latest 13--17 October daily reports.  The mixture allows
# persistent transmission, near-plateau, decline, and renewed expansion.  It applies
# to reported counts (not latent infections); hence it includes ordinary backlog noise.
BASE_WEEKLY = {"cases": 470.0, "deaths": 225.0}
REGIME_WEIGHTS = (0.31, 0.27, 0.23, 0.19)  # continued, plateau, decline, reacceleration
REGIME_LOG_GROWTH = (math.log(1.07), math.log(1.00), math.log(0.76), math.log(1.31))
GROWTH_SD = 0.105
OBS_LOG_SD = {"cases": 0.145, "deaths": 0.175}
# Ascertainment distributions: logit-normal, cases lower than deaths due to the
# community-death and low-known-contact signals.  These are *ever-confirmed* rates.
ASCERTAINMENT = {"cases": (0.55, 0.58), "deaths": (0.70, 0.52)}
# Recent-cohort reporting delay: beta total (mean) and five-part eventual-report delay
# allocation: weeks 1--4, then after four weeks.  Death reports are a little faster.
DELAY = {
    "cases": (9.0, 13.0, [0.49, 0.25, 0.13, 0.07, 0.06], 85.0),
    "deaths": (10.0, 21.0, [0.52, 0.25, 0.12, 0.06, 0.05], 95.0),
}
# Weekly imported-event hazards after 20 Oct.  They reflect active border-side
# transmission/mobility, importation precedent and stated preparedness; these are
# probabilities of official confirmation, not biological export probabilities.
IMPORT_HAZARD = {
    "Angola": 0.006, "Burundi": 0.020, "Central African Republic": 0.047,
    "Republic of the Congo": 0.005, "Rwanda": 0.026, "South Sudan": 0.052,
    "Tanzania": 0.021, "Uganda": 0.070, "Zambia": 0.010,
}
LOCAL_GIVEN_IMPORT = {
    "Angola": .16, "Burundi": .22, "Central African Republic": .25,
    "Republic of the Congo": .16, "Rwanda": .20, "South Sudan": .27,
    "Tanzania": .18, "Uganda": .24, "Zambia": .16,
}
ANY_ROUTE_DIVERSITY = 0.64  # correlated common-source risks: union interpolation


def quantiles(x, digits=None):
    """Nearest-rank deterministic empirical percentiles, in the required column order."""
    x = sorted(x)
    ans = []
    for p in PCTS:
        v = x[round((len(x)-1)*p/100)]
        ans.append(round(v, digits) if digits is not None else int(round(v)))
    return ans


def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))


def choice(rng):
    u = rng.random(); s = 0
    for i, w in enumerate(REGIME_WEIGHTS):
        s += w
        if u <= s:
            return i
    return 3


def build_incidence():
    """Return joint count paths and the same paths' endpoint rate classifications."""
    rng = random.Random(SEED)
    paths = {m: [] for m in ANCHORS}
    rate_paths = {m: [] for m in ANCHORS}
    for _ in range(N):
        regime = choice(rng)
        # A common epidemic state couples cases/deaths, while metric noise preserves
        # separate reported death dynamics.
        g = rng.gauss(REGIME_LOG_GROWTH[regime], GROWTH_SD)
        for metric in ANCHORS:
            metric_g = g + rng.gauss(0, 0.045 if metric == "cases" else 0.065)
            weekly_rates = []
            counts = []
            for k in range(4):
                # +1 is an eight-day bridge. Later values are seven-day increments.
                exponent = (k + 0.55)
                rate = BASE_WEEKLY[metric] * math.exp(metric_g * exponent)
                weekly_rates.append(rate)
                days = 8 if k == 0 else 7
                observed = rate * days / 7.0 * math.exp(rng.gauss(0, OBS_LOG_SD[metric] + .018*k))
                counts.append(max(0, int(round(observed))))
            paths[metric].append(counts)
            rate_paths[metric].append(weekly_rates)
    return paths, rate_paths


def regime_from_rate(rate, base):
    """Endpoint classification.  15--20% bands make 'near zero' explicit."""
    ratio = rate / base
    if ratio >= 1.20:
        return "reacceleration"
    if ratio <= .82:
        return "peak_decline"
    if .86 <= ratio <= 1.14:
        return "plateau"
    return "continued_trend"


def write_numbers_and_turning(paths, rate_paths):
    os.makedirs(f"{OUT}/numbers", exist_ok=True); os.makedirs(f"{OUT}/turning_points", exist_ok=True)
    nh = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    th = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    with open(f"{OUT}/numbers/2026-10-20_full.csv", "w", newline="") as nf, open(f"{OUT}/turning_points/2026-10-20_full.csv", "w", newline="") as tf:
        nw, tw = csv.writer(nf), csv.writer(tf); nw.writerow(nh); tw.writerow(th)
        for metric in ("cases", "deaths"):
            cum_paths = [[ANCHORS[metric] + sum(p[:k+1]) for k in range(4)] for p in paths[metric]]
            for k, hd in enumerate(HORIZON_DATES):
                meta = [str(FORECAST_DATE),str(ANCHOR_DATE),(hd-ANCHOR_DATE).days,"DRC",metric]
                newq = quantiles([p[k] for p in paths[metric]])
                cumq = quantiles([p[k] for p in cum_paths])
                # Exact +1 marginal shift, including after integer rounding.
                if k == 0: cumq = [ANCHORS[metric] + q for q in newq]
                nw.writerow(meta + ["new",f"+{k+1}",str(hd)] + newq)
                nw.writerow(meta + ["cumulative",f"+{k+1}",str(hd)] + cumq)
                counts = {e: 0 for e in ("continued_trend","plateau","peak_decline","reacceleration")}
                for r in rate_paths[metric]: counts[regime_from_rate(r[k], BASE_WEEKLY[metric])] += 1
                probs = {e: counts[e]/N for e in counts}
                any_change = probs["plateau"] + probs["peak_decline"] + probs["reacceleration"]
                for event in ("continued_trend","any_substantial_change","plateau","peak_decline","reacceleration"):
                    val = any_change if event == "any_substantial_change" else probs[event]
                    tw.writerow(meta + [event,f"+{k+1}",str(hd),f"{val:.2f}"])


def write_underreporting_and_late():
    os.makedirs(f"{OUT}/underreporting", exist_ok=True); os.makedirs(f"{OUT}/future_underreporting", exist_ok=True)
    uh = ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS
    lh = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"] + QCOLS
    rng = random.Random(SEED + 1)
    current_week = date(2026, 10, 18)
    with open(f"{OUT}/underreporting/2026-10-20_full.csv", "w", newline="") as uf, open(f"{OUT}/future_underreporting/2026-10-20_full.csv", "w", newline="") as lf:
        uw, lw = csv.writer(uf), csv.writer(lf); uw.writerow(uh); lw.writerow(lh)
        for metric in ("cases", "deaths"):
            median, sd = ASCERTAINMENT[metric]
            mu = math.log(median/(1-median))
            rates = [sigmoid(rng.gauss(mu, sd)) for _ in range(N)]
            for name, vals, digits in (
                ("reporting_rate", rates, 3),
                ("underreporting_rate", [1-x for x in rates], 3),
                ("underreporting_factor", [1/x for x in rates], 2),
            ):
                uw.writerow([str(FORECAST_DATE),str(ANCHOR_DATE),"DRC",metric,name] + [f"{x:.{digits}f}" for x in quantiles(vals, digits)])
            a,b,shape,conc = DELAY[metric]
            unreported, late, still = [], [[],[],[],[]], [[],[],[],[]]
            for _ in range(N):
                u = rng.betavariate(a,b)
                draws = [rng.gammavariate(conc*x, 1) for x in shape]
                sm = sum(draws); alloc = [u*x/sm for x in draws]
                unreported.append(u)
                rem = u
                for k in range(4):
                    late[k].append(alloc[k]); rem -= alloc[k]; still[k].append(max(0.0, rem))
            base = [str(FORECAST_DATE),str(ANCHOR_DATE),str(current_week),"DRC",metric]
            lw.writerow(base + ["unreported_this_week","0",str(current_week)] + [f"{x:.3f}" for x in quantiles(unreported,3)])
            for k in range(4):
                wd = current_week + timedelta(days=7*(k+1))
                lw.writerow(base + ["late_report_fraction",f"+{k+1}",str(wd)] + [f"{x:.3f}" for x in quantiles(late[k],3)])
                lw.writerow(base + ["still_unreported_fraction",f"+{k+1}",str(wd)] + [f"{x:.3f}" for x in quantiles(still[k],3)])


def write_spread():
    os.makedirs(f"{OUT}/spread", exist_ok=True)
    h = ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    countries = list(IMPORT_HAZARD)
    with open(f"{OUT}/spread/2026-10-20_full.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(h)
        for event in ("imported_case","local_transmission"):
            byk = []
            for k in range(1,5):
                ps = {}
                for c in countries:
                    p = 1-math.exp(-IMPORT_HAZARD[c]*k)
                    if event == "local_transmission": p *= LOCAL_GIVEN_IMPORT[c]
                    ps[c] = p
                byk.append(ps)
            for c in countries:
                for k, hd in enumerate(HORIZON_DATES):
                    w.writerow([str(FORECAST_DATE),str(ANCHOR_DATE),(hd-ANCHOR_DATE).days,"DRC",c,event,f"+{k+1}",str(hd),f"{byk[k][c]:.3f}"])
            for k, hd in enumerate(HORIZON_DATES):
                values = list(byk[k].values()); m = max(values); s = sum(values)
                # Explicit positively dependent common-source approximation. It lies
                # between the largest marginal and the union-bound sum by construction.
                anyp = m + ANY_ROUTE_DIVERSITY*(s-m)
                w.writerow([str(FORECAST_DATE),str(ANCHOR_DATE),(hd-ANCHOR_DATE).days,"DRC","ANY_NEIGHBOUR",event,f"+{k+1}",str(hd),f"{min(1,anyp):.3f}"])


def validate():
    expected = {"numbers":16,"turning_points":40,"spread":80,"underreporting":6,"future_underreporting":18}
    for name, rows in expected.items():
        p = f"{OUT}/{name}/2026-10-20_full.csv"
        with open(p, newline="") as f: got = sum(1 for _ in csv.DictReader(f))
        assert got == rows, (name, got)
    # Numbers +1 exact bridge and monotone cumulative values.
    with open(f"{OUT}/numbers/2026-10-20_full.csv", newline="") as f: r=list(csv.DictReader(f))
    for metric, anchor in ANCHORS.items():
        rr=[x for x in r if x["metric"]==metric]
        for q in QCOLS:
            new=next(x for x in rr if x["type"]=="new" and x["horizon"]=="+1")
            cu=next(x for x in rr if x["type"]=="cumulative" and x["horizon"]=="+1")
            assert int(cu[q]) == anchor + int(new[q])
        for q in QCOLS:
            vals=[int(x[q]) for x in rr if x["type"]=="cumulative"]
            assert vals == sorted(vals) and vals[0] >= anchor
    with open(f"{OUT}/turning_points/2026-10-20_full.csv", newline="") as f: t=list(csv.DictReader(f))
    for metric in ANCHORS:
        for k in range(1,5):
            d={x["event"]:float(x["probability"]) for x in t if x["metric"]==metric and x["horizon"]==f"+{k}"}
            assert abs(d["continued_trend"]+d["any_substantial_change"]-1) <= .011
            assert abs(d["any_substantial_change"]-(d["plateau"]+d["peak_decline"]+d["reacceleration"])) <= .011
    # All displayed central intervals must be ascending (and each stated fraction
    # remains in [0,1]).
    for name in ("numbers", "underreporting", "future_underreporting"):
        with open(f"{OUT}/{name}/2026-10-20_full.csv", newline="") as f:
            for row in csv.DictReader(f):
                vals = [float(row[q]) for q in QCOLS]
                assert vals == sorted(vals), (name, row)
                if name == "future_underreporting": assert 0 <= vals[0] <= vals[-1] <= 1
    with open(f"{OUT}/spread/2026-10-20_full.csv", newline="") as f: s=list(csv.DictReader(f))
    for event in ("imported_case", "local_transmission"):
        for country in list(IMPORT_HAZARD)+["ANY_NEIGHBOUR"]:
            vals=[float(x["probability"]) for x in s if x["event"]==event and x["neighbour_country"]==country]
            assert vals == sorted(vals)
    for c in list(IMPORT_HAZARD)+["ANY_NEIGHBOUR"]:
        imp=[float(x["probability"]) for x in s if x["neighbour_country"]==c and x["event"]=="imported_case"]
        loc=[float(x["probability"]) for x in s if x["neighbour_country"]==c and x["event"]=="local_transmission"]
        assert all(a <= b for a,b in zip(loc,imp))
    for k in range(4):
        for event in ("imported_case","local_transmission"):
            vals=[float(x["probability"]) for x in s if x["event"]==event and x["horizon"]==f"+{k+1}" and x["neighbour_country"]!="ANY_NEIGHBOUR"]
            anyp=float(next(x["probability"] for x in s if x["event"]==event and x["horizon"]==f"+{k+1}" and x["neighbour_country"]=="ANY_NEIGHBOUR"))
            assert max(vals) <= anyp <= min(1,sum(vals))
    with open(f"{OUT}/future_underreporting/2026-10-20_full.csv", newline="") as f: l=list(csv.DictReader(f))
    for metric in ANCHORS:
        for q in QCOLS:
            still=[float(x[q]) for x in l if x["metric"]==metric and x["quantity"]=="still_unreported_fraction"]
            un=float(next(x[q] for x in l if x["metric"]==metric and x["quantity"]=="unreported_this_week"))
            assert still == sorted(still, reverse=True) and all(x <= un for x in still)


if __name__ == "__main__":
    p, rp = build_incidence()
    write_numbers_and_turning(p, rp)
    write_underreporting_and_late()
    write_spread()
    validate()
    print("validated 16/40/80/6/18 rows")
