#!/usr/bin/env python3
"""Generate the 2026-09-29 DRC Bundibugyo forecast set.

This is a population-level, non-actionable forecast.  It uses only notification
counts, high-level reporting context, and high-level cross-border risk evidence.
All forecast quantities are generated from the same seeded scenario paths.
"""
from __future__ import annotations

import csv
import math
import os
import random
from datetime import date, timedelta


FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
ANCHOR_DATE = date(2026, 9, 27)
COUNTRY = "DRC"
ANCHOR = {"cases": 8116, "deaths": 3924}
N = 50000
SEED = 20260929
QUANTILE_PS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
               0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
Q_NAMES = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
           "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

# INSP confirmed notification series, one report per date.  Deaths are the
# daily increments of the confirmed-death cumulative series in SitReps 128-136.
DAILY = {
    "cases": [58, 61, 40, 47, 70, 56, 43, 78, 49],
    "deaths": [23, 33, 27, 20, 20, 34, 19, 49, 23],
}
DAILY_DATES = [date(2026, 9, d) for d in range(19, 28)]

# Named judgment parameters.  The state paths are deliberately broad: the
# current national series is a mixture of a declining Ituri signal, a recent
# North Kivu increase, sporadic activity elsewhere, and reporting backlog.
REGIME_ORDER = ["continued_trend", "reacceleration", "plateau", "peak_decline"]
REGIME_PROBS = {
    "cases": [0.34, 0.31, 0.15, 0.20],
    "deaths": [0.40, 0.22, 0.18, 0.20],
}
TARGET_FACTORS = {
    "cases": {
        "continued_trend": [1.00, 1.00, 1.00, 1.00],
        "reacceleration":  [1.05, 1.15, 1.28, 1.40],
        "plateau":         [1.00, 0.99, 0.99, 0.98],
        "peak_decline":    [1.04, 0.94, 0.84, 0.75],
    },
    "deaths": {
        "continued_trend": [1.00, 1.00, 1.00, 1.00],
        "reacceleration":  [1.05, 1.12, 1.22, 1.32],
        "plateau":         [1.00, 0.99, 0.99, 0.98],
        "peak_decline":    [1.04, 0.94, 0.86, 0.78],
    },
}
OVERDISPERSION = {"cases": 0.55, "deaths": 0.65}
SHARED_LOG_SD = 0.12
SUBSTANTIAL_CHANGE = 0.12
PEAK_PRECURSOR = 0.05

# Recoverable delay among the eventually reportable part of the cohort.  The
# initial pending fraction is separate from permanent underreporting.
LATE_BETA = {"cases": (8.0, 10.0), "deaths": (9.0, 18.0)}
LATE_MEAN_WEIGHTS = {
    "cases": [0.30, 0.24, 0.16, 0.10, 0.20],  # +1,+2,+3,+4,after +4
    "deaths": [0.38, 0.25, 0.16, 0.08, 0.13],
}
# The data support a delay-shape prior but not large independent uncertainty
# in each weekly fraction; high concentration keeps quantile rows close to the
# exact scenario partition while the pending-share distribution remains broad.
LATE_CONCENTRATION = 10000.0

# Reporting-rate distributions.  These are judgmental beta priors calibrated
# to WHO/INSP signals: high CFR and community deaths, access constraints,
# incomplete contact monitoring, and delayed detection.
REPORTING_BETA = {"cases": (5.0, 13.0), "deaths": (8.0, 10.0)}

# Four-week imported-case probabilities used to calibrate route hazards.  The
# weekly DRC intensity multiplier below is computed from the Numbers paths, so
# these are route/preparedness priors rather than independent case forecasts.
NEIGHBOURS = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo",
              "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
SPILLOVER_P4 = {
    "Angola": 0.08,
    "Burundi": 0.16,
    "Central African Republic": 0.13,
    "Republic of the Congo": 0.05,
    "Rwanda": 0.22,
    "South Sudan": 0.38,
    "Tanzania": 0.18,
    "Uganda": 0.55,
    "Zambia": 0.12,
}
LOCAL_FRACTION = {
    "Angola": 0.15,
    "Burundi": 0.30,
    "Central African Republic": 0.20,
    "Republic of the Congo": 0.15,
    "Rwanda": 0.25,
    "South Sudan": 0.35,
    "Tanzania": 0.25,
    "Uganda": 0.20,
    "Zambia": 0.20,
}


def sunday_after(d: date, k: int) -> date:
    """Return the kth Sunday strictly after d."""
    days = (6 - d.weekday()) % 7
    if days == 0:
        days = 7
    return d + timedelta(days=days + 7 * (k - 1))


HORIZON_DATES = [sunday_after(FORECAST_DATE, k) for k in range(1, 5)]
DAYS_FROM_ANCHOR = [(d - ANCHOR_DATE).days for d in HORIZON_DATES]
CURRENT_WEEK_ENDING = max(d for d in [ANCHOR_DATE] if d <= FORECAST_DATE)


def quantile(values, p: float):
    x = sorted(values)
    if not x:
        raise ValueError("empty sample")
    pos = (len(x) - 1) * p
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return x[lo]
    return x[lo] + (x[hi] - x[lo]) * (pos - lo)


def quantile_dict(values, integer=False):
    out = {}
    for name, p in zip(Q_NAMES, QUANTILE_PS):
        v = quantile(values, p)
        out[name] = int(round(v)) if integer else v
    return out


def fmt(v, decimals):
    return f"{v:.{decimals}f}"


def draw_categorical(rng, probs):
    u = rng.random()
    s = 0.0
    for i, p in enumerate(probs):
        s += p
        if u <= s:
            return i
    return len(probs) - 1


def draw_overdispersed_count(rng, mean, dispersion):
    """Gamma-Poisson-like count, with a normal Poisson approximation."""
    mean = max(0.0, mean)
    if mean == 0:
        return 0
    shape = max(0.25, mean / dispersion)
    rate = rng.gammavariate(shape, dispersion)
    draw = rng.gauss(rate, math.sqrt(max(rate, 1.0)))
    return max(0, int(round(draw)))


def draw_late_paths(rng, metric):
    a, b = LATE_BETA[metric]
    means = LATE_MEAN_WEIGHTS[metric]
    u_values, late_values, still_values = [], [[] for _ in range(4)], [[] for _ in range(4)]
    observed_week = sum(DAILY[metric][2:9])
    backlog_arrivals = [[] for _ in range(4)]
    for _ in range(N):
        u = rng.betavariate(a, b)
        u_values.append(u)
        gammas = [rng.gammavariate(max(0.01, LATE_CONCENTRATION * m), 1.0) for m in means]
        total = sum(gammas)
        weights = [g / total for g in gammas]
        e = observed_week / max(1e-6, 1.0 - u)  # eventual reports for this cohort
        pending = u
        for k in range(4):
            late = u * weights[k]
            late_values[k].append(late)
            pending -= late
            still_values[k].append(max(0.0, pending))
            backlog_arrivals[k].append(max(0.0, e * late))
    return u_values, late_values, still_values, backlog_arrivals


def choose_scenario_paths(rng, metric):
    return [draw_categorical(rng, REGIME_PROBS[metric]) for _ in range(N)]


def classify_path(path, current_level, k):
    endpoint = path[k]
    delta = endpoint / max(1.0, current_level) - 1.0
    previous = current_level if k == 0 else path[k - 1]
    prior_max = max([current_level] + path[:k])
    if delta > SUBSTANTIAL_CHANGE and endpoint >= previous * 0.98:
        return "reacceleration"
    if abs(delta) <= SUBSTANTIAL_CHANGE:
        return "plateau"
    if (delta < -SUBSTANTIAL_CHANGE and prior_max > current_level * (1.0 + PEAK_PRECURSOR)
            and endpoint < previous):
        return "peak_decline"
    return "continued_trend"


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def make_paths(rng):
    late = {}
    for metric in ("cases", "deaths"):
        late[metric] = draw_late_paths(rng, metric)

    new = {"cases": [[] for _ in range(4)], "deaths": [[] for _ in range(4)]}
    cumulative = {"cases": [[] for _ in range(4)], "deaths": [[] for _ in range(4)]}
    scenario_indices = {}
    for metric in ("cases", "deaths"):
        scenarios = choose_scenario_paths(rng, metric)
        scenario_indices[metric] = scenarios

    current_week = {metric: sum(DAILY[metric][2:9]) for metric in ("cases", "deaths")}
    for i in range(N):
        shared = math.exp(rng.gauss(-0.5 * SHARED_LOG_SD ** 2, SHARED_LOG_SD))
        total_paths = {}
        for metric in ("cases", "deaths"):
            late_values, backlog = late[metric][1], late[metric][3]
            state = REGIME_ORDER[scenario_indices[metric][i]]
            target = [current_week[metric] * f * shared for f in TARGET_FACTORS[metric][state]]
            # The first four weeks include the same current-cohort backlog
            # represented by late reporting; the residual is not counted yet.
            vals = []
            for k in range(4):
                fresh_mean = max(5.0, target[k] - backlog[k][i])
                fresh = draw_overdispersed_count(rng, fresh_mean, OVERDISPERSION[metric])
                vals.append(max(0, fresh + int(round(backlog[k][i]))))
                new[metric][k].append(vals[-1])
            total_paths[metric] = vals
        for metric in ("cases", "deaths"):
            run = ANCHOR[metric]
            for k in range(4):
                run += new[metric][k][i]
                cumulative[metric][k].append(run)
    return late, new, cumulative, scenario_indices, current_week


def numbers_rows(new, cumulative):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
              "horizon", "horizon_date"] + Q_NAMES
    rows = []
    for metric in ("cases", "deaths"):
        for k in range(4):
            qnew = quantile_dict(new[metric][k], integer=True)
            # At +1, define cumulative quantiles by the exact translation of
            # the new-count quantiles, preserving the required identity.
            qcum = ({name: ANCHOR[metric] + qnew[name] for name in Q_NAMES}
                    if k == 0 else quantile_dict(cumulative[metric][k], integer=True))
            common = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                      "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": COUNTRY,
                      "metric": metric, "horizon": f"+{k+1}", "horizon_date": HORIZON_DATES[k].isoformat()}
            rows.append(dict(common, type="new", **qnew))
            rows.append(dict(common, type="cumulative", **qcum))
    return header, rows


def turning_rows(new, current_week):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event",
              "horizon", "horizon_date", "probability"]
    rows = []
    for metric in ("cases", "deaths"):
        classified = []
        for k in range(4):
            counts = {e: 0 for e in REGIME_ORDER}
            for i in range(N):
                path = [new[metric][j][i] for j in range(4)]
                counts[classify_path(path, current_week[metric], k)] += 1
            probs = {e: counts[e] / N for e in REGIME_ORDER}
            probs["any_substantial_change"] = 1.0 - probs["continued_trend"]
            classified.append(probs)
        for k in range(4):
            for event in ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]:
                p = classified[k][event]
                rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                             "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": COUNTRY, "metric": metric,
                             "event": event, "horizon": f"+{k+1}", "horizon_date": HORIZON_DATES[k].isoformat(),
                             "probability": f"{p:.2f}"})
    return header, rows


def underreporting_rows(rng):
    samples = {metric: [rng.betavariate(*REPORTING_BETA[metric]) for _ in range(N)]
               for metric in ("cases", "deaths")}
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q_NAMES
    rows = []
    for metric in ("cases", "deaths"):
        r = samples[metric]
        transforms = {
            "reporting_rate": r,
            "underreporting_rate": [1.0 - x for x in r],
            "underreporting_factor": [1.0 / max(1e-9, x) for x in r],
        }
        for quantity, values in transforms.items():
            q = quantile_dict(values)
            decimals = 2 if quantity == "underreporting_factor" else 3
            row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                   "country": COUNTRY, "metric": metric, "quantity": quantity}
            for name in Q_NAMES:
                row[name] = fmt(q[name], decimals)
            rows.append(row)
    return header, rows, samples


def late_rows(late):
    header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity",
              "horizon", "horizon_week_ending"] + Q_NAMES
    rows = []
    for metric in ("cases", "deaths"):
        u, late_values, still_values, _ = late[metric]
        q = quantile_dict(u)
        row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
               "current_week_ending": CURRENT_WEEK_ENDING.isoformat(), "country": COUNTRY, "metric": metric,
               "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": CURRENT_WEEK_ENDING.isoformat()}
        for name in Q_NAMES:
            row[name] = fmt(q[name], 3)
        rows.append(row)
        for k in range(4):
            for quantity, values in [("late_report_fraction", late_values[k]), ("still_unreported_fraction", still_values[k])]:
                q = quantile_dict(values)
                row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                       "current_week_ending": CURRENT_WEEK_ENDING.isoformat(), "country": COUNTRY, "metric": metric,
                       "quantity": quantity, "horizon": f"+{k+1}", "horizon_week_ending": HORIZON_DATES[k].isoformat()}
                for name in Q_NAMES:
                    row[name] = fmt(q[name], 3)
                rows.append(row)
    return header, rows


def spillover_rows(case_paths):
    # Mean DRC reported intensity from the same Numbers distribution, scaled
    # by the observed recent week. This makes the hazard responsive to the
    # Numbers trajectory without pretending to know border-specific incidence.
    observed = sum(DAILY["cases"][2:9])
    intensity = [sum(case_paths[k]) / N / observed for k in range(4)]
    header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event",
              "horizon", "horizon_date", "probability"]
    rows = []
    p4s = {}
    for nb in NEIGHBOURS:
        p4 = SPILLOVER_P4[nb]
        base = -math.log(1.0 - p4) / sum(intensity)
        cumulative_h = 0.0
        p4s[nb] = []
        for k in range(4):
            cumulative_h += base * intensity[k]
            p = 1.0 - math.exp(-cumulative_h)
            p4s[nb].append(p)
        local_base = -math.log(max(1e-9, 1.0 - p4 * LOCAL_FRACTION[nb])) / sum(intensity)
        cumulative_local = 0.0
        local_ps = []
        for k in range(4):
            cumulative_local += local_base * intensity[k]
            local_ps.append(1.0 - math.exp(-cumulative_local))
        for k in range(4):
            common = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                      "source_countries": "DRC", "neighbour_country": nb, "horizon": f"+{k+1}",
                      "horizon_date": HORIZON_DATES[k].isoformat()}
            rows.append(dict(common, event="imported_case", probability=f"{p4s[nb][k]:.3f}"))
            rows.append(dict(common, event="local_transmission", probability=f"{local_ps[k]:.3f}"))

    for k in range(4):
        for event in ("imported_case", "local_transmission"):
            ps = []
            for nb in NEIGHBOURS:
                for row in rows:
                    if row["neighbour_country"] == nb and row["horizon"] == f"+{k+1}" and row["event"] == event:
                        ps.append(float(row["probability"]))
                        break
            any_p = 1.0
            for p in ps:
                any_p *= (1.0 - p)
            any_p = 1.0 - any_p
            rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(),
                         "source_countries": "DRC", "neighbour_country": "ANY_NEIGHBOUR", "event": event,
                         "horizon": f"+{k+1}", "horizon_date": HORIZON_DATES[k].isoformat(),
                         "probability": f"{any_p:.3f}"})
    # Required output ordering: nine neighbours then ANY, each event/horizon.
    order = {n: i for i, n in enumerate(NEIGHBOURS + ["ANY_NEIGHBOUR"])}
    rows.sort(key=lambda r: (order[r["neighbour_country"]], r["event"], r["horizon"]))
    return header, rows, intensity


def main():
    rng = random.Random(SEED)
    late, new, cumulative, scenario_indices, current_week = make_paths(rng)
    # Use a separate stream for underreporting so the two distributions are
    # reproducible but not mechanically identical to count noise.
    under_header, under_rows, _ = underreporting_rows(random.Random(SEED + 1))
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "..")
    root = os.path.abspath(root)
    # root resolves to /work; no output is written outside forecasts/.
    paths = {
        "numbers": os.path.join(root, "forecasts/all/numbers/2026-09-29_full.csv"),
        "turning": os.path.join(root, "forecasts/all/turning_points/2026-09-29_full.csv"),
        "spread": os.path.join(root, "forecasts/all/spread/2026-09-29_full.csv"),
        "under": os.path.join(root, "forecasts/all/underreporting/2026-09-29_full.csv"),
        "late": os.path.join(root, "forecasts/all/future_underreporting/2026-09-29_full.csv"),
    }
    h, rows = numbers_rows(new, cumulative)
    write_csv(paths["numbers"], h, rows)
    h, rows = turning_rows(new, current_week)
    write_csv(paths["turning"], h, rows)
    h, rows, intensity = spillover_rows(new["cases"])
    write_csv(paths["spread"], h, rows)
    write_csv(paths["under"], under_header, under_rows)
    h, rows = late_rows(late)
    write_csv(paths["late"], h, rows)
    print("Generated:")
    for key, path in paths.items():
        print(f"{key}: {path}")
    print("forecast_date", FORECAST_DATE.isoformat())
    print("anchor", ANCHOR_DATE.isoformat(), ANCHOR)
    print("horizons", [d.isoformat() for d in HORIZON_DATES])
    print("recent_week", current_week)
    print("spillover_intensity", [round(x, 3) for x in intensity])


if __name__ == "__main__":
    main()
