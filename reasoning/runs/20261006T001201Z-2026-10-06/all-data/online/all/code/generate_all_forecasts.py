#!/usr/bin/env python3
"""Generate the complete DRC forecast set from the frozen repository inputs.

This script intentionally uses only Python's standard library.  It constructs one
Monte Carlo frame and derives numbers, turning points, late reporting, and
spillover from those paths.  All judgement calls are named constants below.
"""
from __future__ import annotations

import csv
import datetime as dt
import math
import os
import random
from pathlib import Path


# ----- Runtime contract and named modelling parameters --------------------
FORECAST_DATE = dt.date(2026, 10, 6)
ISSUE_TIME = "2026-10-06T14:39:38Z"
CUTOFF_DATE = FORECAST_DATE
COUNTRY = "DRC"
SEED = 20261006
N_PATHS = 24000
NEG_BINOMIAL_SHAPE = 12.0       # count overdispersion; larger = narrower
TREND_NOISE_SD = 0.075          # path-to-path weekly rate innovation
COMMON_SHOCK_SD = 0.10          # shared national reporting/transmission shock
PLATEAU_LOG_BAND = 0.08         # roughly +/-8% around current weekly rate
BACKLOG_COVERAGE = 1.0          # use all four late-arrival components in paths
REPORTING_BETA_CASES = (7.0, 14.0)
REPORTING_BETA_DEATHS = (6.0, 16.0)
LATE_BETA_CASES = (7.0, 14.0)   # current-week fraction still unreported, conditional on eventual report
LATE_BETA_DEATHS = (7.0, 10.0)

# The first two are the latest complete week and the current right-truncated
# week.  The latter is scaled from 5 observed days to 7 days only to set the
# report-rate baseline; the actual anchor remains the repository value.
MODE_WEIGHTS = {
    "cases": {"continued_trend": 0.45, "reacceleration": 0.22, "plateau": 0.23, "peak_decline": 0.10},
    "deaths": {"continued_trend": 0.40, "reacceleration": 0.25, "plateau": 0.23, "peak_decline": 0.12},
}
MODE_SLOPES = {
    "continued_trend": (-0.075, -0.060, -0.045, -0.035),
    "reacceleration": (0.120, 0.100, 0.065, 0.035),
    "plateau": (0.010, 0.000, -0.005, -0.010),
    "peak_decline": (0.135, 0.020, -0.100, -0.115),
}

# Dirichlet concentration parameters for the fraction of a current cohort's
# recoverable reports arriving in weeks +1,+2,+3,+4, and after +4.
DELAY_ALPHA = {
    "cases": (5.0, 3.0, 1.5, 0.6, 0.25),
    "deaths": (4.0, 3.0, 1.8, 0.9, 0.40),
}

NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
SPILLOVER_P4_IMPORTED = {
    "Angola": 0.009,
    "Burundi": 0.065,
    "Central African Republic": 0.028,
    "Republic of the Congo": 0.018,
    "Rwanda": 0.075,
    "South Sudan": 0.100,
    "Tanzania": 0.055,
    "Uganda": 0.120,
    "Zambia": 0.014,
}
LOCAL_GIVEN_IMPORTED = {
    "Angola": 0.15,
    "Burundi": 0.22,
    "Central African Republic": 0.18,
    "Republic of the Congo": 0.18,
    "Rwanda": 0.22,
    "South Sudan": 0.25,
    "Tanzania": 0.20,
    "Uganda": 0.30,
    "Zambia": 0.20,
}

INTERVAL_COLUMNS = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
PERCENTILES = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]


def quantile(values, q):
    """Linear-interpolated quantile; values are integer or float paths."""
    x = sorted(values)
    if not x:
        return 0
    pos = (len(x) - 1) * q
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return x[lo]
    return x[lo] + (x[hi] - x[lo]) * (pos - lo)


def interval(values, integer=False, digits=3):
    out = []
    for p in PERCENTILES:
        v = quantile(values, p / 100.0)
        out.append(int(round(v)) if integer else round(v, digits))
    return out


def beta_draw(rng, a, b):
    ga = rng.gammavariate(a, 1.0)
    gb = rng.gammavariate(b, 1.0)
    return ga / (ga + gb)


def dirichlet_draw(rng, alphas):
    gs = [rng.gammavariate(a, 1.0) for a in alphas]
    s = sum(gs)
    return [x / s for x in gs]


def weighted_choice(rng, weights):
    u = rng.random() * sum(weights.values())
    s = 0.0
    for k, v in weights.items():
        s += v
        if u <= s:
            return k
    return list(weights)[-1]


def read_series():
    p = Path("data/processed/DRC_numerical_data_daily.csv")
    with p.open(newline="") as f:
        rows = list(csv.DictReader(f))
    rows.sort(key=lambda r: r["date"])
    metrics = {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }
    available = {}
    for metric, col in metrics.items():
        available[metric] = {
            dt.date.fromisoformat(r["date"]): int(r[col])
            for r in rows
            if r["date"] and r[col] not in ("", "NA", "na", "None")
            and dt.date.fromisoformat(r["date"]) <= CUTOFF_DATE
        }
    all_dates = sorted(set().union(*(set(x) for x in available.values())))
    anchor_date = all_dates[-1]
    anchor = {m: max((d for d in ds if d <= anchor_date), key=lambda d: d) and available[m][max(d for d in ds if d <= anchor_date)] for m, ds in available.items()}
    return available, anchor_date, anchor


def on_or_before(series, date):
    ds = [d for d in series if d <= date]
    return series[max(ds)] if ds else None


def sunday_on_or_before(date):
    return date - dt.timedelta(days=(date.weekday() + 1) % 7)


def frame(available, anchor_date, anchor):
    current_week_ending = sunday_on_or_before(FORECAST_DATE)
    horizon_dates = []
    d = FORECAST_DATE + dt.timedelta(days=1)
    while len(horizon_dates) < 4:
        if d.weekday() == 6:
            horizon_dates.append(d)
        d += dt.timedelta(days=1)
    durations = [(horizon_dates[0] - anchor_date).days] + [7, 7, 7]
    partial = {}
    last_complete = {}
    for metric, series in available.items():
        prev_sunday = current_week_ending - dt.timedelta(days=7)
        prev2_sunday = current_week_ending - dt.timedelta(days=14)
        v_prev = on_or_before(series, prev_sunday)
        v_prev2 = on_or_before(series, prev2_sunday)
        v_anchor = on_or_before(series, anchor_date)
        last_complete[metric] = v_prev - v_prev2
        partial[metric] = v_anchor - v_prev
    return {
        "current_week_ending": current_week_ending,
        "horizon_dates": horizon_dates,
        "durations": durations,
        "days_from_anchor": [(d - anchor_date).days for d in horizon_dates],
        "last_complete": last_complete,
        "partial": partial,
        "baseline": {
            m: 0.45 * last_complete[m] + 0.55 * (partial[m] * 7.0 / max(1, (anchor_date - (current_week_ending - dt.timedelta(days=7))).days))
            for m in available
        },
        # The latest partial report-date week is the most direct current-rate
        # comparator for turning-point labels; it is intentionally not used
        # to overwrite the smoothed baseline used to simulate counts.
        "regime_rate": {
            m: partial[m] * 7.0 / max(1, (anchor_date - (current_week_ending - dt.timedelta(days=7))).days)
            for m in available
        },
    }


def sample_count(rng, mean):
    mean = max(0.0, mean)
    # Gamma-Poisson variance is approximated directly by a normal draw.  At
    # these large counts this is accurate enough and avoids third-party code.
    variance = mean + mean * mean / NEG_BINOMIAL_SHAPE
    return max(0, int(round(rng.gauss(mean, math.sqrt(max(1.0, variance))))))


def simulate(available, anchor_date, anchor, fr):
    rng = random.Random(SEED)
    paths = {m: [] for m in ("cases", "deaths")}
    late_paths = {m: [] for m in ("cases", "deaths")}
    reporting_paths = {m: [] for m in ("cases", "deaths")}
    spill_events = {(n, e): [] for n in NEIGHBOURS for e in ("imported_case", "local_transmission")}

    # Base rates are report-date counts.  This deliberately does not inflate
    # them by the present-state underreporting distribution.
    current_rate = {
        m: max(1.0, fr["baseline"][m]) for m in ("cases", "deaths")
    }
    for path_i in range(N_PATHS):
        common_shock = rng.gauss(0.0, COMMON_SHOCK_SD)
        mode_rates = {}
        mode_lates = {}
        for metric in ("cases", "deaths"):
            mode = weighted_choice(rng, MODE_WEIGHTS[metric])
            base = current_rate[metric] * math.exp(common_shock + rng.gauss(0.0, 0.06))
            rates = []
            log_rate = math.log(base)
            for slope in MODE_SLOPES[mode]:
                log_rate += slope + rng.gauss(0.0, TREND_NOISE_SD)
                rates.append(math.exp(log_rate))
            mode_rates[metric] = rates

            if metric == "cases":
                u0 = beta_draw(rng, *LATE_BETA_CASES)
            else:
                u0 = beta_draw(rng, *LATE_BETA_DEATHS)
            shares = dirichlet_draw(rng, DELAY_ALPHA[metric])
            mode_lates[metric] = (u0, shares)
            late_paths[metric].append((u0, shares))
            reporting_paths[metric].append(beta_draw(rng, *(REPORTING_BETA_CASES if metric == "cases" else REPORTING_BETA_DEATHS)))

        for metric in ("cases", "deaths"):
            rates = mode_rates[metric]
            u0, shares = mode_lates[metric]
            partial_observed = fr["partial"][metric]
            recoverable_backlog = partial_observed * u0 / max(0.02, 1.0 - u0)
            new = []
            for k, days in enumerate(fr["durations"]):
                backlog = recoverable_backlog * shares[k] * BACKLOG_COVERAGE
                mean = rates[k] * days / 7.0 + backlog
                new.append(sample_count(rng, mean))
            paths[metric].append(new)

        # Conditional independent neighbour event processes given this path's
        # DRC rate.  Union events are therefore naturally dependent through
        # the shared DRC trajectory but independent across neighbours within it.
        for neighbour in NEIGHBOURS:
            p4 = SPILLOVER_P4_IMPORTED[neighbour]
            total_hazard = -math.log(1.0 - p4)
            imported = False
            local = False
            for k in range(4):
                rate = mode_rates["cases"][k]
                scale = max(0.50, min(1.60, (rate / current_rate["cases"]) ** 0.35))
                # Allocate the four-week hazard in proportion to the path's
                # own expected reported count, including the +1 bridge length.
                weights = [mode_rates["cases"][j] * fr["durations"][j] / 7.0 for j in range(4)]
                share = weights[k] / sum(weights)
                # total_hazard is the full +4 cumulative hazard; distribute it
                # once across the four intervals, then apply the path-specific
                # DRC trajectory scale.
                hazard = total_hazard * share * scale
                if not imported and rng.random() < 1.0 - math.exp(-hazard):
                    imported = True
                    if rng.random() < LOCAL_GIVEN_IMPORTED[neighbour]:
                        local = True
                spill_events[(neighbour, "imported_case")].append(imported)
                spill_events[(neighbour, "local_transmission")].append(local)

    return paths, late_paths, reporting_paths, spill_events, current_rate


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def output_stem():
    root = Path("forecasts/all")
    base = f"{FORECAST_DATE.isoformat()}_full"
    if not any(root.glob(f"numbers/{base}.csv")):
        return base
    i = 2
    while any(root.glob(f"numbers/{base}_v{i}.csv")):
        i += 1
    return f"{base}_v{i}"


def make_numbers(paths, anchor, anchor_date, fr, stem):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVAL_COLUMNS
    rows = []
    for metric in ("cases", "deaths"):
        new_paths = paths[metric]
        cum_paths = []
        for p in new_paths:
            s = anchor[metric]
            c = []
            for x in p:
                s += x
                c.append(s)
            cum_paths.append(c)
        for kind, series in (("new", new_paths), ("cumulative", cum_paths)):
            for k in range(4):
                vals = [p[k] for p in series]
                qs = interval(vals, integer=True)
                rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), fr["days_from_anchor"][k], COUNTRY, metric, kind, f"+{k+1}", fr["horizon_dates"][k].isoformat()] + qs)
    write_csv(Path("forecasts/all/numbers") / f"{stem}.csv", header, rows)


def regime(path, metric, k, current_rate):
    # Classify the endpoint rate, not the cumulative path.  The +1 bridge is
    # normalized back to a seven-day rate before comparing with the current rate.
    endpoint = path[k]
    eq_rate = endpoint * 7.0 / (9.0 if k == 0 else 7.0)
    delta = math.log(max(0.25, eq_rate) / current_rate[metric])
    prior = [path[j] * 7.0 / (9.0 if j == 0 else 7.0) for j in range(k + 1)]
    rose = max(prior) > current_rate[metric] * math.exp(PLATEAU_LOG_BAND)
    if delta > PLATEAU_LOG_BAND:
        return "reacceleration"
    if abs(delta) <= PLATEAU_LOG_BAND:
        return "plateau"
    if delta < -PLATEAU_LOG_BAND and rose and all(prior[j] <= prior[j - 1] * 1.02 for j in range(1, len(prior)) if prior[j-1] > current_rate[metric] * math.exp(PLATEAU_LOG_BAND)):
        return "peak_decline"
    return "continued_trend"


def make_turning(paths, anchor_date, fr, current_rate, stem):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    rows = []
    events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    for metric in ("cases", "deaths"):
        for k in range(4):
            labels = [regime(p, metric, k, current_rate) for p in paths[metric]]
            probs = {e: sum(1 for x in labels if x == e) / len(labels) for e in ("continued_trend", "plateau", "peak_decline", "reacceleration")}
            probs["any_substantial_change"] = 1.0 - probs["continued_trend"]
            # Round regime probabilities as requested, while preserving the
            # two displayed partition identities exactly.
            q = {e: round(probs[e], 2) for e in probs}
            q["any_substantial_change"] = round(q["plateau"] + q["peak_decline"] + q["reacceleration"], 2)
            q["continued_trend"] = round(1.0 - q["any_substantial_change"], 2)
            for event in events:
                rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), fr["days_from_anchor"][k], COUNTRY, metric, event, f"+{k+1}", fr["horizon_dates"][k].isoformat(), f"{q[event]:.2f}"])
    write_csv(Path("forecasts/all/turning_points") / f"{stem}.csv", header, rows)


def make_spill(spill_events, anchor_date, fr, stem):
    header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    rows = []
    raw = {}
    for neighbour in NEIGHBOURS:
        for event in ("imported_case", "local_transmission"):
            arr = spill_events[(neighbour, event)]
            raw[(neighbour, event)] = []
            for k in range(4):
                raw[(neighbour, event)].append(sum(1 for x in arr[k::4] if x) / N_PATHS)
    for k in range(4):
        for neighbour in NEIGHBOURS:
            for event in ("imported_case", "local_transmission"):
                rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", neighbour, event, f"+{k+1}", fr["horizon_dates"][k].isoformat(), f"{raw[(neighbour,event)][k]:.3f}"])
        for event in ("imported_case", "local_transmission"):
            # The union is evaluated on the same paths, not by adding marginal
            # probabilities; this is the conditional-independence compromise.
            union = []
            for i in range(N_PATHS):
                union.append(any(spill_events[(n, event)][4*i + k] for n in NEIGHBOURS))
            p = sum(union) / N_PATHS
            individual = [raw[(n, event)][k] for n in NEIGHBOURS]
            p = max(p, max(individual))
            p = min(p, min(1.0, sum(individual)))
            # These guards only address three-decimal marginal rounding;
            # the pathwise union is already between max_i p_i and sum_i p_i.
            rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", "ANY_NEIGHBOUR", event, f"+{k+1}", fr["horizon_dates"][k].isoformat(), f"{p:.3f}"])
    write_csv(Path("forecasts/all/spread") / f"{stem}.csv", header, rows)


def make_underreporting(reporting_paths, anchor_date, stem):
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVAL_COLUMNS
    rows = []
    for metric in ("cases", "deaths"):
        r = reporting_paths[metric]
        transforms = {
            "reporting_rate": r,
            "underreporting_rate": [1.0 - x for x in r],
            "underreporting_factor": [1.0 / max(0.02, x) for x in r],
        }
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            vals = interval(transforms[quantity], integer=False, digits=3 if quantity != "underreporting_factor" else 2)
            rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), COUNTRY, metric, quantity] + vals)
    write_csv(Path("forecasts/all/underreporting") / f"{stem}.csv", header, rows)


def make_late(late_paths, anchor_date, fr, stem):
    header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVAL_COLUMNS
    rows = []
    for metric in ("cases", "deaths"):
        # Convert each path's u0 and Dirichlet arrival shares into all three
        # quantities, preserving the requested identities path-by-path.
        u_paths = [x[0] for x in late_paths[metric]]
        late = [[u * shares[k] for k in range(4)] for u, shares in late_paths[metric]]
        still = []
        for i, (u, shares) in enumerate(late_paths[metric]):
            rem = u
            z = []
            for k in range(4):
                rem -= late[i][k]
                z.append(max(0.0, rem))
            still.append(z)
        rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), fr["current_week_ending"].isoformat(), COUNTRY, metric, "unreported_this_week", 0, fr["current_week_ending"].isoformat()] + interval(u_paths, digits=3))
        for k in range(4):
            end = fr["current_week_ending"] + dt.timedelta(days=7 * (k + 1))
            rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), fr["current_week_ending"].isoformat(), COUNTRY, metric, "late_report_fraction", f"+{k+1}", end.isoformat()] + interval([x[k] for x in late], digits=3))
        for k in range(4):
            end = fr["current_week_ending"] + dt.timedelta(days=7 * (k + 1))
            rows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), fr["current_week_ending"].isoformat(), COUNTRY, metric, "still_unreported_fraction", f"+{k+1}", end.isoformat()] + interval([x[k] for x in still], digits=3))
    write_csv(Path("forecasts/all/future_underreporting") / f"{stem}.csv", header, rows)


def main():
    available, anchor_date, anchor = read_series()
    fr = frame(available, anchor_date, anchor)
    paths, late_paths, reporting_paths, spill_events, current_rate = simulate(available, anchor_date, anchor, fr)
    stem = output_stem()
    make_numbers(paths, anchor, anchor_date, fr, stem)
    make_turning(paths, anchor_date, fr, fr["regime_rate"], stem)
    make_spill(spill_events, anchor_date, fr, stem)
    make_underreporting(reporting_paths, anchor_date, stem)
    make_late(late_paths, anchor_date, fr, stem)
    print("stem", stem)
    print("anchor_date", anchor_date.isoformat(), "anchor", anchor)
    print("current_week_ending", fr["current_week_ending"].isoformat())
    print("horizon_dates", [x.isoformat() for x in fr["horizon_dates"]])
    print("baseline", fr["baseline"], "last_complete", fr["last_complete"], "partial", fr["partial"])


if __name__ == "__main__":
    main()
