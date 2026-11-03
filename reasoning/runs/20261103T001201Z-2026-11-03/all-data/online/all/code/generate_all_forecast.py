#!/usr/bin/env python3
"""Generate the five population-level forecast artifacts for the frozen run.

Only standard-library modules are used.  The same Monte Carlo paths generate
reported-count forecasts, turning-point probabilities, and spillover risks;
late-report paths are coupled into the reported-count increments as a
recoverable backlog.  This is intentionally a public-health forecasting
model, not an operational or clinical model.
"""
from __future__ import annotations

import csv
import datetime as dt
import glob
import math
import os
import random
from collections import defaultdict

FORECAST_DATE = dt.date(2026, 11, 3)
ISSUE_TIME = "2026-11-03T00:50:55Z"
COUNTRY = "DRC"
DATA_FILE = "data/processed/DRC_numerical_data_daily.csv"
N_PATHS = 40000
SEED = 20261103
NEIGHBOURS = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo",
              "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]

NUM_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
              "horizon", "horizon_date", "lo90", "lo80", "lo70", "lo60", "lo50", "lo40",
              "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50",
              "hi60", "hi70", "hi80", "hi90"]
TP_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event",
             "horizon", "horizon_date", "probability"]
SPREAD_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
                 "neighbour_country", "event", "horizon", "horizon_date", "probability"]
UNDER_HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity", "lo90", "lo80",
                "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10",
                "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
LATE_HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
               "quantity", "horizon", "horizon_week_ending", "lo90", "lo80", "lo70", "lo60",
               "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30",
               "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

Q_LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
            0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def read_series():
    rows = []
    with open(DATA_FILE, newline="") as f:
        for r in csv.DictReader(f):
            r["date"] = dt.date.fromisoformat(r["date"])
            for c in ("national_cumulative_confirmed_cases", "national_cumulative_confirmed_deaths"):
                r[c] = int(r[c]) if r[c] else None
            rows.append(r)
    anchor_date = max(r["date"] for r in rows if r["national_cumulative_confirmed_cases"] is not None
                      or r["national_cumulative_confirmed_deaths"] is not None)
    anchors = {}
    series = {}
    for metric, col in (("cases", "national_cumulative_confirmed_cases"),
                        ("deaths", "national_cumulative_confirmed_deaths")):
        s = [(r["date"], r[col]) for r in rows if r["date"] <= anchor_date and r[col] is not None]
        anchors[metric] = s[-1][1]
        series[metric] = s
    return rows, anchor_date, anchors, series


def weekly_change(s, end):
    """Cumulative change from the latest observation on/before end-7 to end."""
    end_obs = [(d, v) for d, v in s if d <= end]
    prior_obs = [(d, v) for d, v in s if d <= end - dt.timedelta(days=7)]
    if not end_obs or not prior_obs:
        return 0
    return end_obs[-1][1] - prior_obs[-1][1]


def quantiles(values, integer=False):
    x = sorted(values)
    out = []
    n = len(x)
    for q in Q_LEVELS:
        pos = q * (n - 1)
        lo = int(math.floor(pos))
        hi = int(math.ceil(pos))
        v = x[lo] if lo == hi else x[lo] + (x[hi] - x[lo]) * (pos - lo)
        out.append(int(math.floor(v + 0.5)) if integer else v)
    return out


def fmt(v, decimals):
    return f"{v:.{decimals}f}"


def beta_draw(rng, mean, concentration):
    a = mean * concentration
    b = (1 - mean) * concentration
    return rng.gammavariate(a, 1.0) / (rng.gammavariate(a, 1.0) + rng.gammavariate(b, 1.0))


def dirichlet_draw(rng, weights, concentration):
    draws = [rng.gammavariate(max(w * concentration, 0.01), 1.0) for w in weights]
    z = sum(draws)
    return [v / z for v in draws]


def poisson_approx(rng, lam):
    # All forecast means are well above 20; a normal approximation avoids
    # slow inter-arrival simulation while preserving non-negative integer paths.
    return max(0, int(math.floor(rng.gauss(lam, math.sqrt(max(lam, 1.0))) + 0.5)))


def out_stem():
    base = f"{FORECAST_DATE.isoformat()}_full"
    candidates = glob.glob(f"forecasts/all/numbers/{base}*.csv")
    if not candidates:
        return base
    v = 2
    while glob.glob(f"forecasts/all/numbers/{FORECAST_DATE.isoformat()}_full_v{v}.csv"):
        v += 1
    return f"{FORECAST_DATE.isoformat()}_full_v{v}"


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    _, anchor_date, anchors, series = read_series()
    horizons = [1, 2, 3, 4]
    horizon_dates = [FORECAST_DATE + dt.timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 + 7 * k)
                     for k in range(4)]
    # In Python weekday(), Sunday=6.  The expression above gives the next Sunday.
    if horizon_dates[0] <= FORECAST_DATE:
        horizon_dates = [d + dt.timedelta(days=7) for d in horizon_dates]
    days_from_anchor = [(d - anchor_date).days for d in horizon_dates]
    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
    current_week_endings = [current_week_ending + dt.timedelta(days=7 * k) for k in horizons]

    recent = {m: weekly_change(series[m], anchor_date) for m in ("cases", "deaths")}
    prior_end = anchor_date - dt.timedelta(days=7)
    prior = {m: weekly_change(series[m], prior_end) for m in ("cases", "deaths")}

    rng = random.Random(SEED)
    late = {m: {"u": [], "late": [[] for _ in horizons], "still": [[] for _ in horizons]}
            for m in ("cases", "deaths")}
    new_paths = {m: [[] for _ in horizons] for m in ("cases", "deaths")}
    cum_paths = {m: [[] for _ in horizons] for m in ("cases", "deaths")}
    trajectory_labels = []

    delay_weights = {"cases": [0.46, 0.27, 0.15, 0.08, 0.04],
                     "deaths": [0.38, 0.29, 0.20, 0.09, 0.04]}
    late_means = {"cases": 0.18, "deaths": 0.22}
    for _ in range(N_PATHS):
        # The delay draw is a cohort-level uncertainty draw.  The final
        # component is the after-four-weeks tail.
        for m in ("cases", "deaths"):
            u = beta_draw(rng, late_means[m], 75.0)
            shares = dirichlet_draw(rng, delay_weights[m], 120.0)
            lates = [u * shares[k] for k in range(4)]
            stills = [u * sum(shares[k:]) for k in range(1, 5)]
            late[m]["u"].append(u)
            for k in range(4):
                late[m]["late"][k].append(lates[k])
                late[m]["still"][k].append(stills[k])

        # Shared trend-state draw creates realistic correlation across metrics,
        # while independent rate noise retains metric-specific uncertainty.
        state_u = rng.random()
        if state_u < 0.45:
            state = "stable"
        elif state_u < 0.70:
            state = "decline"
        elif state_u < 0.90:
            state = "growth"
        else:
            state = "reacceleration"
        trajectory_labels.append(state)
        shifts = {"stable": 0.0, "decline": -0.025, "growth": 0.035, "reacceleration": 0.090}
        for m in ("cases", "deaths"):
            base = recent[m]
            prior_w = max(prior[m], 1)
            observed_slope = math.log(max(base, 1) / prior_w)
            # Stable ascertainment is central.  Backfill is added to the
            # reported stream, not used to inflate the anchor into a true count.
            g = 0.60 * observed_slope + shifts[state] + rng.gauss(0, 0.035 if m == "cases" else 0.045)
            rate = base / 7.0 * math.exp(rng.gauss(0, 0.10 if m == "cases" else 0.13))
            running = 0
            for k, days in enumerate(days_from_anchor):
                # k=0 is an 8-day bridge; later horizons are 7-day increments.
                interval_days = days if k == 0 else 7
                t = (k + 1) - 0.5
                mean = rate * interval_days * math.exp(g * t)
                mean *= math.exp(rng.gauss(0, 0.055 if m == "cases" else 0.07))
                baseline_reported = poisson_approx(rng, mean)
                backlog = recent[m] * late[m]["late"][k][-1]
                inc = max(0, int(math.floor(baseline_reported + backlog + 0.5)))
                new_paths[m][k].append(inc)
                running += inc
                cum_paths[m][k].append(anchors[m] + running)

    # Numbers.
    stem = out_stem()
    number_rows = []
    for m in ("cases", "deaths"):
        for kind, paths in (("new", new_paths[m]), ("cumulative", cum_paths[m])):
            for k, h in enumerate(horizons):
                qs = quantiles(paths[k], integer=True)
                row = [FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[k], COUNTRY,
                       m, kind, f"+{h}", horizon_dates[k].isoformat()]
                row += qs
                number_rows.append(row)
    num_path = f"forecasts/all/numbers/{stem}.csv"
    write_csv(num_path, NUM_HEADER, number_rows)

    # Turning points use the same new-count paths.  The operational definition
    # is endpoint-based: normalize each horizon to a 7-day rate, then classify
    # the endpoint versus the current seven-day rate.  Reacceleration wins first,
    # then peak-decline (a >10% fall after an earlier >5% peak), then plateau
    # (within 10%), with the remainder as continued_trend.
    tp_rows = []
    tp_probs = defaultdict(dict)
    event_names = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    for m in ("cases", "deaths"):
        baseline = recent[m]
        classified = [[None] * N_PATHS for _ in horizons]
        for k in range(4):
            for i in range(N_PATHS):
                vals = [(new_paths[m][j][i] / (days_from_anchor[j] if j == 0 else 7) * 7)
                        for j in range(k + 1)]
                endpoint = vals[-1]
                prev_peak = max(vals[:-1], default=baseline)
                if endpoint >= baseline * 1.15 or (endpoint >= baseline * 1.05 and endpoint >= prev_peak * 1.02):
                    event = "reacceleration"
                elif endpoint <= baseline * 0.90 and prev_peak >= baseline * 1.05:
                    event = "peak_decline"
                elif baseline * 0.90 <= endpoint <= baseline * 1.10:
                    event = "plateau"
                else:
                    event = "continued_trend"
                classified[k][i] = event
            counts = {e: sum(1 for x in classified[k] if x == e) / N_PATHS for e in
                      ("continued_trend", "plateau", "peak_decline", "reacceleration")}
            counts["any_substantial_change"] = counts["plateau"] + counts["peak_decline"] + counts["reacceleration"]
            for e in event_names:
                tp_probs[(m, k)][e] = counts[e]
                tp_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[k], COUNTRY,
                                m, e, f"+{horizons[k]}", horizon_dates[k].isoformat(), f"{counts[e]:.2f}"])
    tp_path = f"forecasts/all/turning_points/{stem}.csv"
    write_csv(tp_path, TP_HEADER, tp_rows)

    # Spillover uses the same case paths.  Conditional neighbour events are
    # independent given a DRC path; shared case trajectories induce marginal
    # positive dependence.  Base hazards are population-level scenario priors,
    # not biological parameters.
    imported_p4 = {"Angola": 0.025, "Burundi": 0.071, "Central African Republic": 0.035,
                   "Republic of the Congo": 0.018, "Rwanda": 0.061, "South Sudan": 0.052,
                   "Tanzania": 0.045, "Uganda": 0.126, "Zambia": 0.018}
    local_p4 = {"Angola": 0.008, "Burundi": 0.028, "Central African Republic": 0.012,
                "Republic of the Congo": 0.006, "Rwanda": 0.015, "South Sudan": 0.017,
                "Tanzania": 0.014, "Uganda": 0.040, "Zambia": 0.006}
    spread_rows = []
    for k, h in enumerate(horizons):
        denom = max(recent["cases"] * 4.0, 1.0)
        p_imp_paths = {n: [] for n in NEIGHBOURS}
        p_loc_paths = {n: [] for n in NEIGHBOURS}
        for i in range(N_PATHS):
            scale = sum(new_paths["cases"][j][i] for j in range(k + 1)) / denom
            for n in NEIGHBOURS:
                li = -math.log(1 - imported_p4[n]) * scale
                ll = -math.log(1 - local_p4[n]) * scale
                p_imp_paths[n].append(1 - math.exp(-li))
                p_loc_paths[n].append(1 - math.exp(-ll))
        imp_means = {n: sum(p_imp_paths[n]) / N_PATHS for n in NEIGHBOURS}
        loc_means = {n: sum(p_loc_paths[n]) / N_PATHS for n in NEIGHBOURS}
        any_imp = sum(1 - math.prod(1 - p_imp_paths[n][i] for n in NEIGHBOURS) for i in range(N_PATHS)) / N_PATHS
        any_loc = sum(1 - math.prod(1 - p_loc_paths[n][i] for n in NEIGHBOURS) for i in range(N_PATHS)) / N_PATHS
        published_imp = {n: round(imp_means[n] + 1e-12, 3) for n in NEIGHBOURS}
        published_loc = {n: min(published_imp[n], round(loc_means[n] + 1e-12, 3)) for n in NEIGHBOURS}
        for event, vals in (("imported_case", published_imp), ("local_transmission", published_loc)):
            for n in NEIGHBOURS:
                spread_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[k], "DRC", n,
                                    event, f"+{h}", horizon_dates[k].isoformat(), f"{vals[n]:.3f}"])
            raw_any = any_imp if event == "imported_case" else any_loc
            lower = max(vals.values())
            upper = min(1.0, sum(vals.values()))
            any_pub = min(upper, max(lower, round(raw_any + 1e-12, 3)))
            spread_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[k], "DRC",
                                "ANY_NEIGHBOUR", event, f"+{h}", horizon_dates[k].isoformat(), f"{any_pub:.3f}"])
    spread_path = f"forecasts/all/spread/{stem}.csv"
    write_csv(spread_path, SPREAD_HEADER, spread_rows)

    # Present-state reporting distributions are pathwise transforms.  Centers
    # reflect the repository's high CFR, community-death and detection-gap
    # signals; deaths get a wider distribution because their ascertainment is
    # more vulnerable to community-death and access gaps.
    under_rows = []
    for m, mean, sd in (("cases", 0.34, 0.62), ("deaths", 0.28, 0.72)):
        rates = []
        for _ in range(N_PATHS):
            # logistic-normal with fixed median on the probability scale
            logit = math.log(mean / (1 - mean)) + rng.gauss(0, sd)
            rates.append(1 / (1 + math.exp(-logit)))
        transforms = {
            "reporting_rate": rates,
            "underreporting_rate": [1 - x for x in rates],
            "underreporting_factor": [1 / x for x in rates],
        }
        for q, vals in transforms.items():
            qs = quantiles(vals, integer=False)
            decimals = 2 if q == "underreporting_factor" else 3
            under_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), COUNTRY, m, q] +
                              [fmt(v, decimals) for v in qs])
    under_path = f"forecasts/all/underreporting/{stem}.csv"
    write_csv(under_path, UNDER_HEADER, under_rows)

    # Late-reporting paths are written from the exact same cohort partitions
    # used in the count model.  Quantiles of derived quantities are calculated
    # after deriving them pathwise, so path identities hold before marginal
    # quantiling.
    late_rows = []
    for m in ("cases", "deaths"):
        quantities = [("unreported_this_week", 0, [current_week_ending], late[m]["u"])]
        for k, h in enumerate(horizons):
            quantities.append(("late_report_fraction", h, [current_week_endings[k]], late[m]["late"][k]))
            quantities.append(("still_unreported_fraction", h, [current_week_endings[k]], late[m]["still"][k]))
        for q, h, dates, vals in quantities:
            qs = quantiles(vals, integer=False)
            late_rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), current_week_ending.isoformat(),
                              COUNTRY, m, q, h, dates[0].isoformat()] + [fmt(v, 3) for v in qs])
    late_path = f"forecasts/all/future_underreporting/{stem}.csv"
    write_csv(late_path, LATE_HEADER, late_rows)

    # Persist a compact machine-readable manifest for the reasoning note.
    print("STEM", stem)
    print("ANCHOR", anchor_date.isoformat(), anchors)
    print("HORIZONS", [(h, d.isoformat(), days_from_anchor[i]) for i, (h, d) in enumerate(zip(horizons, horizon_dates))])
    print("CURRENT_WEEK_ENDING", current_week_ending.isoformat())
    print("RECENT", recent, "PRIOR", prior)
    print("PATHS", N_PATHS, "SEED", SEED)
    for p in (num_path, tp_path, spread_path, under_path, late_path):
        print(p)


if __name__ == "__main__":
    main()
