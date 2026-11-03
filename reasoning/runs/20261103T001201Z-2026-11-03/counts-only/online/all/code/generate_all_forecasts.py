"""Generate the five reconciled DRC forecast CSVs for 2026-11-03.

Only the repository's reported cumulative series supplies current-outbreak
numbers. The model is population-level and uses a reproducible standard-
library Monte Carlo implementation so it runs in the isolated workspace.
"""
import csv
import datetime as dt
import math
import random
import statistics
from pathlib import Path

FORECAST_DATE = dt.date(2026, 11, 3)
ISSUE_TIME = "2026-11-03T00:50:55Z"
N = 30000
SEED = 20261103
ROOT = Path(__file__).resolve().parents[2]
DRC_FILE = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUT_ROOT = ROOT / "forecasts/all"
QLEVELS = [i / 20 for i in range(1, 20)]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30",
         "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40",
         "hi50", "hi60", "hi70", "hi80", "hi90"]


def read_drc():
    out = []
    with DRC_FILE.open(newline="") as f:
        for r in csv.DictReader(f):
            out.append({"date": dt.date.fromisoformat(r["date"]),
                        "cases": int(r["national_cumulative_confirmed_cases"]) if r["national_cumulative_confirmed_cases"] else None,
                        "deaths": int(r["national_cumulative_confirmed_deaths"]) if r["national_cumulative_confirmed_deaths"] else None})
    return out


def snapshot(rows, metric, day):
    vals = [(r["date"], r[metric]) for r in rows if r["date"] <= day and r[metric] is not None]
    return vals[-1] if vals else None


def weekly_values(rows, metric, ends):
    vals = []
    for end in ends:
        a = snapshot(rows, metric, end)
        b = snapshot(rows, metric, end - dt.timedelta(days=7))
        if a and b:
            vals.append(a[1] - b[1])
    return vals


def quantile(values, q):
    a = sorted(values)
    pos = (len(a) - 1) * q
    lo = int(math.floor(pos)); hi = int(math.ceil(pos))
    if lo == hi: return a[lo]
    return a[lo] + (a[hi] - a[lo]) * (pos - lo)


def qvector(values, integer=False, decimals=3):
    ans = []
    for q in QLEVELS:
        x = quantile(values, q)
        ans.append(int(math.floor(x + 0.5)) if integer else round(x, decimals))
    return ans


def mean_poisson_approx(lam, rng):
    # At these rates a continuity-corrected normal approximation is adequate
    # for the integer report-count distribution and is faster than a repeated
    # Knuth loop in this standard-library-only runtime.
    return max(0, int(math.floor(rng.gauss(lam, math.sqrt(max(lam, 1.0))) + 0.5)))


def make_paths(rows, anchor_date):
    rng = random.Random(SEED)
    horizon_dates = [dt.date(2026, 11, 8) + dt.timedelta(days=7 * i) for i in range(4)]
    period_days = [8, 7, 7, 7]
    # Four complete Sunday-ending report weeks immediately before the anchor
    # week; do not let the older 383-case week dominate the current slope.
    prior_ends = [dt.date(2026, 10, 4) + dt.timedelta(days=7 * i) for i in range(4)]
    shared = [math.exp(rng.gauss(0, 0.07)) for _ in range(N)]
    increments = {}; current_week = {}; trends = {}; diagnostics = {}
    for metric, sigma in [("cases", 0.16), ("deaths", 0.22)]:
        hist = weekly_values(rows, metric, prior_ends)
        current = weekly_values(rows, metric, [anchor_date])[-1]
        prior_median = statistics.median(hist)
        base = 0.65 * prior_median + 0.35 * current
        slope = statistics.linear_regression(range(len(hist)), hist).slope
        current_week[metric] = current; trends[metric] = slope
        diagnostics[metric] = {"hist": hist, "current": current,
                               "prior_median": prior_median, "base": base,
                               "slope": slope}
        ar = [[0.0] * 4 for _ in range(N)]
        for i in range(N):
            for k in range(4):
                innovation = rng.gauss(0, sigma)
                ar[i][k] = innovation if k == 0 else 0.45 * ar[i][k-1] + innovation * math.sqrt(1 - 0.45 ** 2)
        paths = []
        for i in range(N):
            row = []
            for k in range(4):
                mean_week = base * math.exp(0.15 * (slope / max(prior_median, 1)) * (k + 1))
                lam = mean_week * shared[i] * math.exp(ar[i][k] - 0.5 * sigma ** 2) * period_days[k] / 7
                row.append(mean_poisson_approx(lam, rng))
            paths.append(row)
        increments[metric] = paths
    return horizon_dates, increments, current_week, trends, diagnostics


def open_output(kind):
    d = OUT_ROOT / kind; d.mkdir(parents=True, exist_ok=True)
    base = d / (FORECAST_DATE.isoformat() + "_full.csv")
    if not base.exists(): return base.open("w", newline="")
    i = 2
    while (d / (FORECAST_DATE.isoformat() + "_full_v" + str(i) + ".csv")).exists(): i += 1
    return (d / (FORECAST_DATE.isoformat() + "_full_v" + str(i) + ".csv")).open("w", newline="")


def numbers_csv(anchor_date, anchor, horizon_dates, increments):
    cols = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + QCOLS
    with open_output("numbers") as f:
        w = csv.writer(f); w.writerow(cols)
        for metric in ["cases", "deaths"]:
            paths = increments[metric]
            cumul = [[anchor[metric] + sum(row[:k+1]) for k in range(4)] for row in paths]
            prev_cum = None
            for k in range(4):
                newq = qvector([row[k] for row in paths], integer=True)
                cumq = qvector([row[k] for row in cumul], integer=True)
                if k == 0: cumq = [anchor[metric] + x for x in newq]
                if prev_cum is not None: cumq = [max(a, b) for a, b in zip(cumq, prev_cum)]
                prev_cum = cumq
                common = [FORECAST_DATE.isoformat(), anchor_date.isoformat(), (horizon_dates[k]-anchor_date).days, "DRC", metric, None, f"+{k+1}", horizon_dates[k].isoformat()]
                w.writerow(common[:5] + ["new"] + common[6:] + newq)
                w.writerow(common[:5] + ["cumulative"] + common[6:] + cumq)


def classify_turning(increments, current_week, trends):
    labels = {}
    for metric in ["cases", "deaths"]:
        now = current_week[metric]; slope = trends[metric]
        substantial = 0.08 * max(now, 1); near_zero = substantial / 2
        lab = [[None] * 4 for _ in range(N)]
        for i in range(N):
            for k in range(4):
                endpoint = increments[metric][i][k] * (7 / 8 if k == 0 else 1)
                diff = endpoint - now
                if abs(diff) <= near_zero: event = "plateau"
                elif slope >= 0 and diff < -near_zero: event = "peak_decline"
                elif slope < 0 and diff > near_zero: event = "reacceleration"
                else:
                    limit = max(substantial, 2 * abs(slope) * (k + 1))
                    if slope >= 0:
                        event = "continued_trend" if diff <= limit else "reacceleration"
                    else:
                        event = "continued_trend" if -diff <= limit else "peak_decline"
                lab[i][k] = event
        labels[metric] = lab
    return labels


def turning_csv(anchor_date, horizon_dates, labels):
    cols = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    with open_output("turning_points") as f:
        w = csv.writer(f); w.writerow(cols)
        for metric in ["cases", "deaths"]:
            for k in range(4):
                labs = [row[k] for row in labels[metric]]
                p = {e: sum(x == e for x in labs) / N for e in ["continued_trend", "plateau", "peak_decline", "reacceleration"]}
                p["any_substantial_change"] = p["plateau"] + p["peak_decline"] + p["reacceleration"]
                for e in events:
                    w.writerow([FORECAST_DATE.isoformat(), anchor_date.isoformat(), (horizon_dates[k]-anchor_date).days, "DRC", metric, e, f"+{k+1}", horizon_dates[k].isoformat(), f"{p[e]:.2f}"])


def underreporting_csv(anchor_date, anchor):
    rng = random.Random(SEED + 1)
    r_cases = [min(1.0, max(0.08, rng.lognormvariate(math.log(0.45), 0.30))) for _ in range(N)]
    cfr = [min(0.65, max(0.12, rng.lognormvariate(math.log(0.328), 0.18))) for _ in range(N)]
    observed_ratio = anchor["deaths"] / anchor["cases"]
    r_deaths = [min(1.0, max(0.08, observed_ratio * r / c)) for r, c in zip(r_cases, cfr)]
    cols = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QCOLS
    with open_output("underreporting") as f:
        w = csv.writer(f); w.writerow(cols)
        for metric, values in [("cases", r_cases), ("deaths", r_deaths)]:
            rq = [quantile(values, q) for q in QLEVELS]
            transforms = {"reporting_rate": rq, "underreporting_rate": [1-x for x in reversed(rq)], "underreporting_factor": [1/x for x in reversed(rq)]}
            for quantity in ["reporting_rate", "underreporting_rate", "underreporting_factor"]:
                decimals = 2 if quantity == "underreporting_factor" else 3
                w.writerow([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", metric, quantity] + [f"{x:.{decimals}f}" for x in transforms[quantity]])


def late_reporting_csv(anchor_date, current_week_ending):
    rng = random.Random(SEED + 2)
    settings = {"cases": (0.58, 0.25, [0.48, 0.26, 0.14, 0.07, 0.05]), "deaths": (0.52, 0.22, [0.42, 0.28, 0.15, 0.08, 0.07])}
    all_scenarios = {}
    for metric, (med, sig, shape) in settings.items():
        u0 = [min(.98, max(.02, rng.lognormvariate(math.log(med), sig))) for _ in range(N)]
        late = []; still = []
        for u in u0:
            gam = [rng.gammavariate(x * 70, 1) for x in shape]; total = sum(gam); arr = [x/total for x in gam]
            late.append([u * arr[k] for k in range(4)]); still.append([u * (1-sum(arr[:k+1])) for k in range(4)])
        all_scenarios[metric] = (u0, late, still)
    cols = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + QCOLS
    with open_output("future_underreporting") as f:
        w = csv.writer(f); w.writerow(cols)
        for metric in ["cases", "deaths"]:
            u0, late, still = all_scenarios[metric]
            w.writerow([FORECAST_DATE.isoformat(), anchor_date.isoformat(), current_week_ending.isoformat(), "DRC", metric, "unreported_this_week", "0", current_week_ending.isoformat()] + [f"{x:.3f}" for x in qvector(u0)])
            for k in range(4):
                end = current_week_ending + dt.timedelta(days=7*(k+1))
                for quantity, vals in [("late_report_fraction", [x[k] for x in late]), ("still_unreported_fraction", [x[k] for x in still])]:
                    w.writerow([FORECAST_DATE.isoformat(), anchor_date.isoformat(), current_week_ending.isoformat(), "DRC", metric, quantity, f"+{k+1}", end.isoformat()] + [f"{x:.3f}" for x in qvector(vals)])


def spread_csv(anchor_date, horizon_dates, case_paths):
    rng = random.Random(SEED + 3)
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    p7 = {"Angola": .016, "Burundi": .035, "Central African Republic": .024, "Republic of the Congo": .020, "Rwanda": .039, "South Sudan": .046, "Tanzania": .031, "Uganda": .091, "Zambia": .012}
    local_share = {"Angola": .20, "Burundi": .29, "Central African Republic": .25, "Republic of the Congo": .20, "Rwanda": .31, "South Sudan": .33, "Tanzania": .26, "Uganda": .34, "Zambia": .17}
    common = [math.exp(rng.gauss(0, .16)) for _ in range(N)]; imported = {}; local = {}
    for c in neighbours:
        ei = [-math.log(rng.random()) for _ in range(N)]; el = [-math.log(rng.random()) for _ in range(N)]
        im = [[False]*4 for _ in range(N)]; lo = [[False]*4 for _ in range(N)]; h = [0]*N; lh = [0]*N; lam = -math.log(1-p7[c]); local_lam = -math.log(1-local_share[c])
        for k in range(4):
            weeks = 8/7 if k == 0 else 1
            for i in range(N):
                activity = min(1.8, max(.45, .65 + .35 * case_paths[i][k]/500))
                h[i] += lam * weeks * activity * common[i]; lh[i] += local_lam * weeks * activity
                im[i][k] = ei[i] <= h[i]; lo[i][k] = im[i][k] and el[i] <= lh[i]
        imported[c] = im; local[c] = lo
    cols = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    with open_output("spread") as f:
        w = csv.writer(f); w.writerow(cols)
        for c in neighbours + ["ANY_NEIGHBOUR"]:
            for event, data in [("imported_case", imported), ("local_transmission", local)]:
                for k in range(4):
                    arr = [any(data[x][i][k] for x in neighbours) for i in range(N)] if c == "ANY_NEIGHBOUR" else [data[c][i][k] for i in range(N)]
                    prob = round(sum(arr)/N, 3)
                    if c == "ANY_NEIGHBOUR":
                        ps = [round(sum(data[x][i][k] for i in range(N))/N, 3) for x in neighbours]
                        prob = max(max(ps), min(min(1, sum(ps)), prob))
                    w.writerow([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", c, event, f"+{k+1}", horizon_dates[k].isoformat(), f"{prob:.3f}"])


def main():
    rows = read_drc()
    anchor_date = max(r["date"] for r in rows if r["date"] <= FORECAST_DATE and (r["cases"] is not None or r["deaths"] is not None))
    anchor = {m: snapshot(rows, m, anchor_date)[1] for m in ["cases", "deaths"]}
    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday()+1) % 7)
    horizon_dates, increments, current_week, trends, diagnostics = make_paths(rows, anchor_date)
    numbers_csv(anchor_date, anchor, horizon_dates, increments)
    turning_csv(anchor_date, horizon_dates, classify_turning(increments, current_week, trends))
    underreporting_csv(anchor_date, anchor)
    late_reporting_csv(anchor_date, current_week_ending)
    spread_csv(anchor_date, horizon_dates, increments["cases"])
    print({"issue_time": ISSUE_TIME, "anchor_date": anchor_date.isoformat(), "anchor": anchor, "current_week_ending": current_week_ending.isoformat(), "horizons": [x.isoformat() for x in horizon_dates], "diagnostics": diagnostics})


if __name__ == "__main__": main()
