"""Generate the DRC-only 2026-09-29 complete forecast set.

This is deliberately a small, dependency-free simulation contract.  It reads
the repository surveillance series, simulates joint reported-count paths, and
derives all exported quantiles and turning-point probabilities from those
paths.  The model is population-level and contains no operational biological
or clinical detail.
"""

from __future__ import annotations

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 9, 29)
CUTOFF = "2026-09-29T08:48:40Z"
N = 24000
SEED = 20260929
COUNTRY = "DRC"

PERCENTILE_LEVELS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
INTERVAL_COLUMNS = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
QUANTILE_TO_COLUMN = dict(zip(PERCENTILE_LEVELS, INTERVAL_COLUMNS))


def iso(d: date) -> str:
    return d.isoformat()


def read_drc():
    rows = []
    p = ROOT / "data/processed/DRC_numerical_data_daily.csv"
    with p.open(newline="") as f:
        for row in csv.DictReader(f):
            row["date"] = date.fromisoformat(row["date"])
            for c in ("national_cumulative_confirmed_cases", "national_cumulative_confirmed_deaths"):
                row[c] = int(row[c]) if row[c] else None
            rows.append(row)
    rows.sort(key=lambda x: x["date"])
    return rows


def latest_nonmissing(rows, column, cutoff):
    usable = [r for r in rows if r["date"] <= cutoff and r[column] is not None]
    return usable[-1]


def value_on_or_before(rows, column, d):
    vals = [r[column] for r in rows if r["date"] <= d and r[column] is not None]
    return vals[-1] if vals else None


def date_range(start, end):
    while start <= end:
        yield start
        start += timedelta(days=1)


def increment(rows, column, start, end):
    before = value_on_or_before(rows, column, start - timedelta(days=1))
    at_end = value_on_or_before(rows, column, end)
    if before is None or at_end is None:
        raise ValueError(f"Cannot calculate increment for {column} {start}..{end}")
    return at_end - before


def quantile(values, pct):
    vals = sorted(values)
    if not vals:
        raise ValueError("empty quantile input")
    pos = (len(vals) - 1) * pct / 100.0
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return vals[lo]
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def quantile_row(values, digits=0, integer=False):
    out = {}
    for pct, col in QUANTILE_TO_COLUMN.items():
        v = quantile(values, pct)
        if integer:
            v = max(0, int(math.floor(v + 0.5)))
        else:
            v = round(max(0.0, v), digits)
        out[col] = v
    return out


def poisson_approx(rng, mean):
    """Fast Poisson draw; exact Knuth draw for small means, normal tail draw otherwise."""
    mean = max(0.0, float(mean))
    if mean < 45:
        limit = math.exp(-mean)
        product = 1.0
        k = 0
        while product > limit:
            k += 1
            product *= rng.random()
        return k - 1
    return max(0, int(math.floor(rng.gauss(mean, math.sqrt(mean)) + 0.5)))


def gamma_multiplier(rng, cv):
    shape = 1.0 / (cv * cv)
    return rng.gammavariate(shape, 1.0 / shape)


def choose_output(directory, stem):
    directory.mkdir(parents=True, exist_ok=True)
    p = directory / f"{stem}.csv"
    if not p.exists():
        return p
    v = 2
    while True:
        p = directory / f"{stem}_v{v}.csv"
        if not p.exists():
            return p
        v += 1


def write_csv(path, header, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def rounded_regime_probabilities(counts):
    """Largest-remainder hundredths, preserving an exact sum of 1.00."""
    total = sum(counts.values())
    names = ["continued_trend", "reacceleration", "plateau", "peak_decline"]
    raw = [counts[n] / total * 100.0 for n in names]
    base = [int(math.floor(x)) for x in raw]
    remainder = 100 - sum(base)
    order = sorted(range(len(names)), key=lambda i: raw[i] - base[i], reverse=True)
    for i in order[:remainder]:
        base[i] += 1
    return dict(zip(names, [x / 100.0 for x in base]))


def classify_regime(rates, current_rate, k):
    """Classify endpoint against the latest complete-week reported rate."""
    endpoint = rates[k]
    rel = endpoint / max(1e-9, current_rate)
    if rel >= 1.10:
        return "reacceleration"
    if rel > 0.90:
        return "plateau"
    prior_peak = max(rates[: k + 1])
    if prior_peak >= current_rate * 1.10 and endpoint <= prior_peak * 0.95:
        return "peak_decline"
    return "continued_trend"


def dirichlet_from_weights(rng, weights):
    draws = [rng.gammavariate(max(0.01, w * 30.0), 1.0) for w in weights]
    s = sum(draws)
    return [x / s for x in draws]


def main():
    rng = random.Random(SEED)
    rows = read_drc()
    case_col = "national_cumulative_confirmed_cases"
    death_col = "national_cumulative_confirmed_deaths"
    case_anchor_row = latest_nonmissing(rows, case_col, FORECAST_DATE)
    death_anchor_row = latest_nonmissing(rows, death_col, FORECAST_DATE)
    anchor_date = max(case_anchor_row["date"], death_anchor_row["date"])
    anchor = {
        "cases": value_on_or_before(rows, case_col, anchor_date),
        "deaths": value_on_or_before(rows, death_col, anchor_date),
    }

    # First four Sundays strictly after forecast date.
    d = FORECAST_DATE + timedelta(days=1)
    while d.weekday() != 6:
        d += timedelta(days=1)
    horizon_dates = [d + timedelta(days=7 * k) for k in range(4)]
    durations = [
        (horizon_dates[0] - anchor_date).days,
        7, 7, 7,
    ]
    current_week_ending = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
    current_week_start = current_week_ending - timedelta(days=6)
    observed_end = anchor_date
    observed_days = (observed_end - current_week_start).days + 1
    current_partial = {
        "cases": increment(rows, case_col, current_week_start, observed_end),
        "deaths": increment(rows, death_col, current_week_start, observed_end),
    }
    latest_complete_end = current_week_ending - timedelta(days=7)
    latest_complete_start = latest_complete_end - timedelta(days=6)
    current_reference = {
        "cases": increment(rows, case_col, latest_complete_start, latest_complete_end),
        "deaths": increment(rows, death_col, latest_complete_start, latest_complete_end),
    }

    # Late-reporting distributions: beta is the recoverable missing share at the
    # current week boundary; Dirichlet weights split it over +1..+4 and residual.
    delay_params = {
        "cases": {"a": 6.0, "b": 12.0, "weights": [0.42, 0.29, 0.17, 0.08, 0.04]},
        "deaths": {"a": 7.0, "b": 10.0, "weights": [0.38, 0.29, 0.18, 0.10, 0.05]},
    }
    late = {m: {"u": [], "late": [[], [], [], []], "still": [[], [], [], []]} for m in ("cases", "deaths")}
    backfill = {m: [[] for _ in range(4)] for m in ("cases", "deaths")}

    # Reported-count paths.  A shared epidemic/reporting shock correlates case
    # and death paths; a metric-specific shock preserves distinct ascertainment.
    new = {m: [[] for _ in range(4)] for m in ("cases", "deaths")}
    cumulative = {m: [[] for _ in range(4)] for m in ("cases", "deaths")}
    ordinary_base = {
        "cases": [430.0, 420.0, 410.0, 405.0],
        "deaths": [195.0, 190.0, 185.0, 180.0],
    }
    # Current dynamics are a reported decline/plateau after a high plateau;
    # four qualitative paths allow reacceleration and peak-decline outcomes.
    path_profiles = [
        ([1.00, 0.96, 0.92, 0.89], 0.43),  # continued current decline
        ([1.02, 1.02, 1.02, 1.02], 0.25),  # plateau
        ([0.96, 1.04, 1.12, 1.20], 0.17),  # rebound/reacceleration
        ([1.10, 1.18, 1.05, 0.90], 0.15),  # peak then decline
    ]

    for _ in range(N):
        shared = gamma_multiplier(rng, 0.16)
        u_by_metric = {}
        fractions_by_metric = {}
        for metric in ("cases", "deaths"):
            prm = delay_params[metric]
            u = rng.betavariate(prm["a"], prm["b"])
            weights = dirichlet_from_weights(rng, prm["weights"])
            fractions = [u * x for x in weights]
            u_by_metric[metric] = u
            fractions_by_metric[metric] = fractions
            late[metric]["u"].append(u)
            for k in range(4):
                late[metric]["late"][k].append(fractions[k])
                late[metric]["still"][k].append(sum(fractions[k + 1:]))

            # The partial report count is a provisional view of a recoverable
            # cohort.  Infer its eventual reportable size and allocate the same
            # late fractions into the count forecast.
            cohort_estimate = current_partial[metric] / max(0.08, 1.0 - u)
            remaining = max(0, int(math.floor(cohort_estimate + 0.5)))
            allocations = []
            for k in range(4):
                amount = max(0, int(math.floor(remaining * fractions[k] + 0.5)))
                allocations.append(amount)
            for k in range(4):
                backfill[metric][k].append(allocations[k])

        profile_draw = rng.random()
        cumulative_weight = 0.0
        profile = path_profiles[-1][0]
        for candidate, weight in path_profiles:
            cumulative_weight += weight
            if profile_draw <= cumulative_weight:
                profile = candidate
                break
        trend_shock = gamma_multiplier(rng, 0.20)
        metric_shock = {m: gamma_multiplier(rng, 0.13) for m in ("cases", "deaths")}
        for metric in ("cases", "deaths"):
            total = 0
            ratio_adjust = 1.0 if metric == "cases" else 1.0
            for k in range(4):
                mean_ordinary = ordinary_base[metric][k] * profile[k] * trend_shock * shared * metric_shock[metric]
                ordinary = poisson_approx(rng, mean_ordinary * 1.0)
                path_new = max(0, ordinary + backfill[metric][k][-1])
                new[metric][k].append(path_new)
                total += path_new
                cumulative[metric][k].append(anchor[metric] + total)

    # Present-state underreporting distributions, as independent latent
    # reporting-rate draws informed by repository triangulation and the
    # bounded ECDC/WHO high-level size evidence.
    reporting = {
        "cases": [rng.betavariate(6.0, 14.0) for _ in range(N)],
        "deaths": [rng.betavariate(6.0, 16.0) for _ in range(N)],
    }
    under = {m: {
        "reporting_rate": reporting[m],
        "underreporting_rate": [1.0 - x for x in reporting[m]],
        "underreporting_factor": [1.0 / max(1e-9, x) for x in reporting[m]],
    } for m in ("cases", "deaths")}

    # Output paths.  Each deliverable receives the next free suffix on rerun.
    stem = FORECAST_DATE.isoformat() + "_full"
    numbers_path = choose_output(ROOT / "forecasts/all/numbers", stem)
    turning_path = choose_output(ROOT / "forecasts/all/turning_points", stem)
    spread_path = choose_output(ROOT / "forecasts/all/spread", stem)
    under_path = choose_output(ROOT / "forecasts/all/underreporting", stem)
    future_path = choose_output(ROOT / "forecasts/all/future_underreporting", stem)

    common_number_header = [
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
        "horizon", "horizon_date", *INTERVAL_COLUMNS,
    ]
    number_rows = []
    for metric in ("cases", "deaths"):
        for typ, source in (("new", new[metric]), ("cumulative", cumulative[metric])):
            for k in range(4):
                qr = quantile_row(source[k], integer=True)
                row = {
                    "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(anchor_date),
                    "days_from_anchor": durations[k], "country": COUNTRY, "metric": metric,
                    "type": typ, "horizon": f"+{k + 1}", "horizon_date": iso(horizon_dates[k]),
                }
                row.update(qr)
                number_rows.append(row)
    write_csv(numbers_path, common_number_header, number_rows)

    turning_header = [
        "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event",
        "horizon", "horizon_date", "probability",
    ]
    turning_rows = []
    for metric in ("cases", "deaths"):
        rate_paths = []
        for i in range(N):
            rate_paths.append([new[metric][k][i] * 7.0 / durations[k] for k in range(4)])
        for k in range(4):
            counts = {n: 0 for n in ("continued_trend", "reacceleration", "plateau", "peak_decline")}
            for rates in rate_paths:
                counts[classify_regime(rates, current_reference[metric], k)] += 1
            probs = rounded_regime_probabilities(counts)
            probs["any_substantial_change"] = round(1.0 - probs["continued_trend"], 2)
            for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                turning_rows.append({
                    "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(anchor_date),
                    "days_from_anchor": durations[k], "country": COUNTRY, "metric": metric,
                    "event": event, "horizon": f"+{k + 1}", "horizon_date": iso(horizon_dates[k]),
                    "probability": f"{probs[event]:.2f}",
                })
    write_csv(turning_path, turning_header, turning_rows)

    # Spillover is a cumulative discrete-hazard calculation.  The +4 endpoint
    # priors encode border proximity, realized DRC-Uganda precedent, movement
    # corridors, and preparedness/access differences.  Horizon hazard shares
    # are tied to the median DRC case trajectory from the numbers paths.
    neighbours = [
        "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
        "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
    ]
    imported_p4 = {
        "Angola": 0.010, "Burundi": 0.070, "Central African Republic": 0.030,
        "Republic of the Congo": 0.020, "Rwanda": 0.080, "South Sudan": 0.105,
        "Tanzania": 0.060, "Uganda": 0.120, "Zambia": 0.015,
    }
    local_fraction = {
        "Angola": 0.15, "Burundi": 0.22, "Central African Republic": 0.18,
        "Republic of the Congo": 0.18, "Rwanda": 0.22, "South Sudan": 0.25,
        "Tanzania": 0.20, "Uganda": 0.30, "Zambia": 0.20,
    }
    median_case_new = [quantile(new["cases"][k], 50) for k in range(4)]
    activity = [max(0.20, median_case_new[k] * 7.0 / durations[k] / current_reference["cases"]) for k in range(4)]
    activity_sum = sum(activity)
    cum_activity = []
    running = 0.0
    for x in activity:
        running += x / activity_sum
        cum_activity.append(running)
    spread_header = [
        "forecast_date", "anchor_date", "source_countries", "neighbour_country", "event",
        "horizon", "horizon_date", "probability",
    ]
    spread_rows = []
    imported_by_h = {n: [] for n in neighbours}
    local_by_h = {n: [] for n in neighbours}
    for n in neighbours:
        for k in range(4):
            p = 1.0 - (1.0 - imported_p4[n]) ** cum_activity[k]
            imported_by_h[n].append(p)
            local_by_h[n].append(p * local_fraction[n])
    for k in range(4):
        any_imported = 1.0
        any_local = 1.0
        for n in neighbours:
            any_imported *= 1.0 - imported_by_h[n][k]
            any_local *= 1.0 - local_by_h[n][k]
        for n in neighbours + ["ANY_NEIGHBOUR"]:
            vals = ([imported_by_h[n][k], local_by_h[n][k]] if n != "ANY_NEIGHBOUR" else [1.0 - any_imported, 1.0 - any_local])
            for event, p in zip(("imported_case", "local_transmission"), vals):
                spread_rows.append({
                    "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(anchor_date),
                    "source_countries": "DRC", "neighbour_country": n, "event": event,
                    "horizon": f"+{k + 1}", "horizon_date": iso(horizon_dates[k]),
                    "probability": f"{p:.3f}",
                })
    write_csv(spread_path, spread_header, spread_rows)

    under_header = [
        "forecast_date", "anchor_date", "country", "metric", "quantity", *INTERVAL_COLUMNS,
    ]
    under_rows = []
    for metric in ("cases", "deaths"):
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            qr = quantile_row(under[metric][quantity], digits=(2 if quantity == "underreporting_factor" else 3))
            under_rows.append({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(anchor_date),
                "country": COUNTRY, "metric": metric, "quantity": quantity, **qr,
            })
    write_csv(under_path, under_header, under_rows)

    future_header = [
        "forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity",
        "horizon", "horizon_week_ending", *INTERVAL_COLUMNS,
    ]
    future_rows = []
    for metric in ("cases", "deaths"):
        source = late[metric]
        quantities = [("unreported_this_week", 0, source["u"], current_week_ending)]
        for k in range(4):
            quantities.append(("late_report_fraction", k + 1, source["late"][k], horizon_dates[k]))
        for k in range(4):
            quantities.append(("still_unreported_fraction", k + 1, source["still"][k], horizon_dates[k]))
        for quantity, h, values, hdate in quantities:
            qr = quantile_row(values, digits=3)
            future_rows.append({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(anchor_date),
                "current_week_ending": iso(current_week_ending), "country": COUNTRY,
                "metric": metric, "quantity": quantity, "horizon": ("0" if h == 0 else f"+{h}"),
                "horizon_week_ending": iso(hdate), **qr,
            })
    write_csv(future_path, future_header, future_rows)

    print(f"CUTOFF={CUTOFF}")
    print(f"ANCHOR={iso(anchor_date)} cases={anchor['cases']} deaths={anchor['deaths']}")
    print(f"CURRENT_WEEK_ENDING={iso(current_week_ending)} observed_days={observed_days} partial_cases={current_partial['cases']} partial_deaths={current_partial['deaths']}")
    print(f"LATEST_COMPLETE_WEEK={iso(latest_complete_end)} cases={current_reference['cases']} deaths={current_reference['deaths']}")
    for p in (numbers_path, turning_path, spread_path, under_path, future_path):
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()
