#!/usr/bin/env python3
"""Generate the five reconciled, population-level DRC forecast CSVs.

The only current-outbreak numeric inputs are the repository DRC series and the
repository Uganda series.  All future count, regime, delay, and spillover
values are generated from the joint Monte Carlo frame below.
"""

from __future__ import annotations

import csv
import datetime as dt
import math
import random
from pathlib import Path


FORECAST_DATE = dt.date(2026, 10, 27)
ISSUE_TIME = "2026-10-27T00:39:54Z"
CUTOFF_DATE = dt.date(2026, 10, 27)
COUNTRY = "DRC"
N_PATHS = 100_000
SEED = 20261027
ROOT = Path(__file__).resolve().parents[2]
DRC_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
UGANDA_PATH = ROOT / "data/processed/uganda/numerical_data_uganda_cases.csv"
OUT_ROOT = ROOT / "forecasts/all"

INTERVAL_LABELS = (
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
)
PERCENTILES = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]


def read_drc():
    rows = []
    with DRC_PATH.open(newline="") as f:
        for r in csv.DictReader(f):
            d = dt.date.fromisoformat(r["date"])
            vals = {}
            for metric, col in (("cases", "national_cumulative_confirmed_cases"),
                                ("deaths", "national_cumulative_confirmed_deaths")):
                vals[metric] = int(r[col]) if r[col].strip() else None
            rows.append((d, vals))
    rows.sort()
    return rows


def read_uganda():
    rows = []
    with UGANDA_PATH.open(newline="") as f:
        for r in csv.DictReader(f):
            rows.append((dt.date.fromisoformat(r["date"]), int(r["new_confirmed_cases"]), int(r["cumulative_confirmed_cases"])))
    return rows


def shared_frame(drc_rows):
    eligible = [(d, v) for d, v in drc_rows if d <= CUTOFF_DATE and any(x is not None for x in v.values())]
    anchor_date = eligible[-1][0]
    lookup = {d: v for d, v in drc_rows}
    anchor = {}
    for metric in ("cases", "deaths"):
        prior = [v[metric] for d, v in eligible if v[metric] is not None]
        anchor[metric] = prior[-1]
    horizons = []
    d = FORECAST_DATE + dt.timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 or 7)
    for k in range(1, 5):
        h = d + dt.timedelta(days=7 * (k - 1))
        horizons.append((k, h, (h - anchor_date).days))
    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() - 6) % 7)
    if current_week_ending > FORECAST_DATE:
        current_week_ending -= dt.timedelta(days=7)
    return anchor_date, anchor, horizons, current_week_ending, lookup


def weekly_increment(lookup, end, metric):
    a = lookup.get(end, {}).get(metric)
    b = lookup.get(end - dt.timedelta(days=7), {}).get(metric)
    if a is None or b is None:
        raise ValueError(f"Missing {metric} value for weekly increment ending {end}")
    return a - b


def quantiles(values):
    values = sorted(values)
    n = len(values)
    out = []
    for p in PERCENTILES:
        x = (n - 1) * p / 100.0
        lo = int(math.floor(x))
        hi = min(lo + 1, n - 1)
        out.append(values[lo] + (values[hi] - values[lo]) * (x - lo))
    return out


def qdict(x, integer=False, decimals=3):
    qs = quantiles(x)
    if integer:
        qs = [int(math.floor(v + 0.5)) for v in qs]
    else:
        qs = [round(v, decimals) for v in qs]
    return dict(zip(INTERVAL_LABELS, qs))


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def choose_suffix():
    base = "2026-10-27_full.csv"
    if not any((OUT_ROOT / sub / base).exists() for sub in ("numbers", "turning_points", "spread", "underreporting", "future_underreporting")):
        return ""
    n = 2
    while any((OUT_ROOT / sub / f"2026-10-27_full_v{n}.csv").exists() for sub in ("numbers", "turning_points", "spread", "underreporting", "future_underreporting")):
        n += 1
    return f"_v{n}"


def main():
    drc_rows = read_drc()
    uganda_rows = read_uganda()  # loaded once as the repository importation precedent
    anchor_date, anchor, horizons, current_week_ending, lookup = shared_frame(drc_rows)
    if anchor_date != dt.date(2026, 10, 24) or anchor != {"cases": 9964, "deaths": 4841}:
        raise ValueError(f"Unexpected repository anchor: {anchor_date} {anchor}")

    base_week = {m: weekly_increment(lookup, anchor_date, m) for m in ("cases", "deaths")}
    prev_week = {m: weekly_increment(lookup, anchor_date - dt.timedelta(days=7), m) for m in ("cases", "deaths")}
    # The two-week comparison informs the scenario mixture but is not itself a
    # deterministic forecast.  The recent death increase is treated cautiously
    # because the repository also documents incomplete and revised surveillance.
    growth = {m: base_week[m] / max(prev_week[m], 1) - 1 for m in ("cases", "deaths")}

    rng = random.Random(SEED)
    scenario_weights = [0.38, 0.22, 0.25, 0.15]
    scenario_cdf = []
    acc = 0.0
    for w in scenario_weights:
        acc += w
        scenario_cdf.append(acc)
    scenarios = []
    for _ in range(N_PATHS):
        u = rng.random()
        scenarios.append(next(i for i, bound in enumerate(scenario_cdf) if u <= bound))
    shared_shock = [rng.gauss(0, 0.075) for _ in range(N_PATHS)]
    metric_shock = {
        "cases": [rng.gauss(0, 0.065) for _ in range(N_PATHS)],
        "deaths": [rng.gauss(0, 0.070) for _ in range(N_PATHS)],
    }
    # Report-date counts include a modest catch-up multiplier; it decays as the
    # simulated weeks move away from the right-truncated anchor.
    backlog = [[rng.gauss(0, 0.035) for _ in range(4)] for _ in range(N_PATHS)]
    new_paths = {}
    cumulative_paths = {}
    current_rates = {}
    # Slopes are net changes in log weekly reported rate.  They are deliberately
    # broad: this is a short-run surveillance forecast, not a biological model.
    slopes = {
        "cases": [0.010, 0.075, 0.000, 0.050],
        "deaths": [-0.015, 0.070, 0.000, 0.045],
    }
    for metric in ("cases", "deaths"):
        current_rates[metric] = base_week[metric] / 7.0
        step_rates = [[0.0] * 4 for _ in range(N_PATHS)]
        for k in range(4):
            for i in range(N_PATHS):
                if scenarios[i] == 0:
                    scenario_term = slopes[metric][0] * (k + 1)
                elif scenarios[i] == 1:
                    scenario_term = slopes[metric][1] * (k + 1)
                elif scenarios[i] == 2:
                    scenario_term = 0.0
                else:
                    # A path that peaks early and then declines; the k=0
                    # increase lets the endpoint rule classify +2 onward as
                    # peak_decline when valid.
                    scenario_term = slopes[metric][3] - 0.125 * k
                random_walk = rng.gauss(0, 0.045 if metric == "cases" else 0.050) * math.sqrt(k + 1)
                catchup = [0.060, 0.035, 0.015, 0.000][k]
                log_mean = (math.log(base_week[metric] * (8 if k == 0 else 7) / 7.0)
                            + shared_shock[i] + metric_shock[metric][i] + scenario_term + random_walk
                            + catchup + backlog[i][k])
                mean = math.exp(log_mean)
                shape = 58.0 if metric == "cases" else 62.0
                latent = rng.gammavariate(shape, mean / shape)
                # Normal approximation is accurate in this high-count range;
                # clipping preserves the required non-negative integer paths.
                count = max(0, int(math.floor(rng.gauss(latent, math.sqrt(max(latent, 1.0))) + 0.5)))
                step_rates[i][k] = count
        counts = step_rates
        new_paths[metric] = counts
        cumulative_paths[metric] = []
        for row in counts:
            running = anchor[metric]
            cumrow = []
            for v in row:
                running += v
                cumrow.append(running)
            cumulative_paths[metric].append(cumrow)

    suffix = choose_suffix()
    tag = f"2026-10-27_full{suffix}.csv"

    numbers_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + list(INTERVAL_LABELS)
    numbers_rows = []
    for metric in ("cases", "deaths"):
        for typ, paths in (("new", new_paths[metric]), ("cumulative", cumulative_paths[metric])):
            for k, hdate, days in horizons:
                q = qdict([row[k - 1] for row in paths], integer=True)
                numbers_rows.append([FORECAST_DATE, anchor_date, days, COUNTRY, metric, typ, f"+{k}", hdate] + [q[x] for x in INTERVAL_LABELS])
    write_csv(OUT_ROOT / "numbers" / tag, numbers_header, numbers_rows)

    # Turning points are classified per simulated new-count path, using a
    # seven-day-normalized endpoint so the +1 bridge has the same definition.
    tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    tp_rows = []
    regimes_by_metric = {}
    for metric in ("cases", "deaths"):
        rates = [[row[k] * 7.0 / (8 if k == 0 else 7) for k in range(4)] for row in new_paths[metric]]
        base = float(base_week[metric])
        regimes = [[0] * 4 for _ in range(N_PATHS)]
        for k in range(4):
            for i in range(N_PATHS):
                endpoint = rates[i][k]
                reaccel = endpoint > 1.10 * base
                plateau = (endpoint >= 0.90 * base) and (endpoint <= 1.10 * base)
                prior_peak = max([base] + rates[i][:k])
                declining = endpoint < prior_peak
                peak = (endpoint < 0.90 * base) and (prior_peak > 1.10 * base) and declining
                # Codes: continued, reacceleration, plateau, peak_decline.
                regimes[i][k] = 1 if reaccel else 2 if plateau else 3 if peak else 0
        regimes_by_metric[metric] = regimes
        event_code = {"continued_trend": 0, "reacceleration": 1, "plateau": 2, "peak_decline": 3}
        for k, hdate, days in horizons:
            idx = k - 1
            raw = {ev: sum(regimes[i][idx] == code for i in range(N_PATHS)) / N_PATHS for ev, code in event_code.items()}
            # Round the three component regimes first, then define any and
            # continued from those displayed components to preserve both CSV
            # identities at two decimal places.
            components = {ev: round(raw[ev], 2) for ev in ("plateau", "peak_decline", "reacceleration")}
            any_p = round(sum(components.values()), 2)
            cont_p = round(1.0 - any_p, 2)
            probs = {"continued_trend": cont_p, "any_substantial_change": any_p, **components}
            for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                tp_rows.append([FORECAST_DATE, anchor_date, days, COUNTRY, metric, event, f"+{k}", hdate, f"{probs[event]:.2f}"])
    write_csv(OUT_ROOT / "turning_points" / tag, tp_header, tp_rows)

    # Spillover is conditional-independent across destinations given each shared
    # DRC source path.  This retains source-path dependence while allowing
    # destination-specific residual variation; it gives ANY bounds by construction.
    movement_weight = {
        "Angola": 0.42, "Burundi": 1.00, "Central African Republic": 1.10,
        "Republic of the Congo": 0.58, "Rwanda": 1.00, "South Sudan": 1.35,
        "Tanzania": 0.80, "Uganda": 1.40, "Zambia": 0.35,
    }
    local_share = {
        "Angola": 0.11, "Burundi": 0.25, "Central African Republic": 0.24,
        "Republic of the Congo": 0.15, "Rwanda": 0.23, "South Sudan": 0.29,
        "Tanzania": 0.19, "Uganda": 0.30, "Zambia": 0.10,
    }
    spread_header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    imported_by_h = {}
    local_by_h = {}
    for k, hdate, days in horizons:
        source = [sum(new_paths["cases"][i][:k]) for i in range(N_PATHS)]
        imp = {n: [1.0 - math.exp(-0.000105 * movement_weight[n] * source[i]) for i in range(N_PATHS)] for n in NEIGHBOURS}
        loc = {n: [imp[n][i] * local_share[n] for i in range(N_PATHS)] for n in NEIGHBOURS}
        imported_by_h[k] = imp
        local_by_h[k] = loc
        for n in NEIGHBOURS:
            for event, vals in (("imported_case", imp[n]), ("local_transmission", loc[n])):
                p = sum(vals) / N_PATHS
                spread_rows.append([FORECAST_DATE, anchor_date, days, "DRC", n, event, f"+{k}", hdate, f"{p:.3f}"])
        any_imp = []
        any_loc = []
        for i in range(N_PATHS):
            any_imp.append(1.0 - math.prod(1.0 - imp[n][i] for n in NEIGHBOURS))
            any_loc.append(1.0 - math.prod(1.0 - loc[n][i] for n in NEIGHBOURS))
        spread_rows.append([FORECAST_DATE, anchor_date, days, "DRC", "ANY_NEIGHBOUR", "imported_case", f"+{k}", hdate, f"{sum(any_imp) / N_PATHS:.3f}"])
        spread_rows.append([FORECAST_DATE, anchor_date, days, "DRC", "ANY_NEIGHBOUR", "local_transmission", f"+{k}", hdate, f"{sum(any_loc) / N_PATHS:.3f}"])
    write_csv(OUT_ROOT / "spread" / tag, spread_header, spread_rows)

    # One latent reporting-rate distribution per metric; all three quantities
    # are exact monotone transforms of that same draw distribution.
    ur_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + list(INTERVAL_LABELS)
    ur_rows = []
    report_draws = {}
    for metric, mean, sd in (("cases", 0.44, 0.11), ("deaths", 0.54, 0.10)):
        var = sd ** 2
        concentration = mean * (1 - mean) / var - 1
        report = [rng.betavariate(mean * concentration, (1 - mean) * concentration) for _ in range(N_PATHS)]
        report_draws[metric] = report
        q_report = quantiles(report)
        reverse_q = list(reversed(q_report))
        q_under = [1.0 - x for x in reverse_q]
        q_factor = [1.0 / x for x in reverse_q]
        for quantity, vals, dec in (("reporting_rate", q_report, 3), ("underreporting_rate", q_under, 3), ("underreporting_factor", q_factor, 2)):
            vals = [round(x, dec) for x in vals]
            ur_rows.append([FORECAST_DATE, anchor_date, COUNTRY, metric, quantity] + vals)
    write_csv(OUT_ROOT / "underreporting" / tag, ur_header, ur_rows)

    # Recoverable delay among reports that will eventually arrive.  The fifth
    # Dirichlet component is the residual after four weeks, so every path obeys
    # the requested identities exactly before quantiles are taken.
    fr_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + list(INTERVAL_LABELS)
    fr_rows = []
    late_draws = {}
    for metric, mean, sd, allocation in (
        ("cases", 0.58, 0.10, [0.24, 0.16, 0.10, 0.07, 0.43]),
        ("deaths", 0.62, 0.10, [0.18, 0.14, 0.10, 0.08, 0.50]),
    ):
        var = sd ** 2
        concentration = mean * (1 - mean) / var - 1
        unreported = [rng.betavariate(mean * concentration, (1 - mean) * concentration) for _ in range(N_PATHS)]
        alloc = []
        for _ in range(N_PATHS):
            gs = [rng.gammavariate(a * 35.0, 1.0) for a in allocation]
            total = sum(gs)
            alloc.append([g / total for g in gs])
        late = [[unreported[i] * alloc[i][k] for k in range(4)] for i in range(N_PATHS)]
        still = [[unreported[i] - sum(late[i][:k]) for k in range(1, 5)] for i in range(N_PATHS)]
        late_draws[metric] = (unreported, late, still)
        q = qdict(unreported, integer=False, decimals=3)
        end0 = current_week_ending
        fr_rows.append([FORECAST_DATE, anchor_date, current_week_ending, COUNTRY, metric, "unreported_this_week", 0, end0] + [q[x] for x in INTERVAL_LABELS])
        for k, hdate, days in horizons:
            week_end = current_week_ending + dt.timedelta(days=7 * k)
            q_late = qdict([row[k - 1] for row in late], integer=False, decimals=3)
            q_still = qdict([row[k - 1] for row in still], integer=False, decimals=3)
            fr_rows.append([FORECAST_DATE, anchor_date, current_week_ending, COUNTRY, metric, "late_report_fraction", f"+{k}", week_end] + [q_late[x] for x in INTERVAL_LABELS])
            fr_rows.append([FORECAST_DATE, anchor_date, current_week_ending, COUNTRY, metric, "still_unreported_fraction", f"+{k}", week_end] + [q_still[x] for x in INTERVAL_LABELS])
    write_csv(OUT_ROOT / "future_underreporting" / tag, fr_header, fr_rows)

    print(f"forecast_date={FORECAST_DATE} anchor_date={anchor_date} anchor={anchor} current_week_ending={current_week_ending}")
    print(f"base_week={base_week} prev_week={prev_week} growth={growth} Uganda_rows={len(uganda_rows)}")
    print(f"wrote {tag} to {OUT_ROOT}")


if __name__ == "__main__":
    main()
