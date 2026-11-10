#!/usr/bin/env python3
"""Generate one coherent, population-level forecast set from repository data."""

from __future__ import annotations

import csv
import datetime as dt
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = dt.date(2026, 11, 10)
CUTOFF = "2026-11-10T06:09:12Z"
SEED = 20261110
N_PATHS = 40000
INTERVAL_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
QUANTILES = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def parse_series():
    rows = []
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open(newline="") as f:
        for r in csv.DictReader(f):
            if r["date"] <= FORECAST_DATE.isoformat() and r["national_cumulative_confirmed_cases"].strip() and r["national_cumulative_confirmed_deaths"].strip():
                rows.append({"date": dt.date.fromisoformat(r["date"]), "cases": int(r["national_cumulative_confirmed_cases"]), "deaths": int(r["national_cumulative_confirmed_deaths"])})
    rows.sort(key=lambda x: x["date"])
    anchor = rows[-1]

    def latest_on_or_before(day):
        return max((r for r in rows if r["date"] <= day), key=lambda x: x["date"])

    r7 = latest_on_or_before(anchor["date"] - dt.timedelta(days=7))
    r14 = latest_on_or_before(anchor["date"] - dt.timedelta(days=14))
    recent = {m: anchor[m] - r7[m] for m in ("cases", "deaths")}
    prior = {m: r7[m] - r14[m] for m in ("cases", "deaths")}
    return rows, anchor, r7, r14, recent, prior


def sunday_on_or_before(day):
    return day - dt.timedelta(days=(day.weekday() + 1) % 7)


def quantile(values, p):
    x = sorted(values)
    pos = (len(x) - 1) * p
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    return x[lo] + (x[hi] - x[lo]) * (pos - lo)


def interval_fields(values, integer=False, decimals=3):
    out = {}
    for name, p in zip(INTERVAL_LABELS, QUANTILES):
        value = quantile(values, p)
        out[name] = str(max(0, int(round(value)))) if integer else f"{value:.{decimals}f}"
    return out


def median(values):
    return quantile(values, 0.5)


def poisson_approx(rng, lam):
    # All means are >30; this is a fast Poisson mean/variance approximation.
    return max(0, int(round(rng.gauss(lam, math.sqrt(max(lam, 1e-9))))))


def ensure_header(path, header):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise RuntimeError(f"Refusing to overwrite existing output: {path}")
    return path


def main():
    _, anchor, r7, r14, recent, prior = parse_series()
    forecast_date = FORECAST_DATE.isoformat()
    anchor_date = anchor["date"].isoformat()
    current_week_ending = sunday_on_or_before(FORECAST_DATE)
    horizon_dates = [current_week_ending + dt.timedelta(days=7 * k) for k in range(1, 5)]
    days_from_anchor = [(d - anchor["date"]).days for d in horizon_dates]
    durations = [days_from_anchor[0], 7, 7, 7]
    recent_rate = {m: recent[m] / 7.0 for m in ("cases", "deaths")}
    log_week_ratio = {m: math.log(max(recent[m], 1) / max(prior[m], 1)) for m in ("cases", "deaths")}
    rng = random.Random(SEED)

    # Shared high-level state mixture: stable, decline, growth, reacceleration.
    state = [rng.choices(range(4), weights=[0.36, 0.20, 0.26, 0.18])[0] for _ in range(N_PATHS)]
    state_shift = [0.0, -0.035, 0.035, 0.085]
    common = [rng.gauss(0.0, 0.055) for _ in range(N_PATHS)]

    # The fifth delay bucket is after +4, so the cohort identities are exact.
    delay_weights = {"cases": [0.45, 0.27, 0.15, 0.08, 0.05], "deaths": [0.38, 0.29, 0.20, 0.08, 0.05]}
    unreported = {"cases": [rng.betavariate(8.0, 36.0) for _ in range(N_PATHS)], "deaths": [rng.betavariate(9.0, 31.0) for _ in range(N_PATHS)]}
    late, still = {"cases": [], "deaths": []}, {"cases": [], "deaths": []}
    for metric in ("cases", "deaths"):
        for i in range(N_PATHS):
            g = [rng.gammavariate(w * 70.0, 1.0) for w in delay_weights[metric]]
            total = sum(g)
            alloc = [x / total for x in g]
            l = [unreported[metric][i] * alloc[k] for k in range(4)]
            late[metric].append(l)
            still[metric].append([unreported[metric][i] - sum(l[:k + 1]) for k in range(4)])

    new_paths, cumulative_paths, tp_probs = {}, {}, {}
    for metric, noise_sd in (("cases", 0.050), ("deaths", 0.070)):
        increments = [[] for _ in range(4)]
        for i in range(N_PATHS):
            metric_noise = rng.gauss(0.0, noise_sd)
            base_rate = recent_rate[metric] * math.exp(0.08 * common[i] + metric_noise - 0.5 * (0.08 ** 2 + noise_sd ** 2))
            drift = 0.62 * log_week_ratio[metric] + state_shift[state[i]] + rng.gauss(0.0, noise_sd)
            for k, duration in enumerate(durations):
                midpoint_weeks = (sum(durations[:k]) + duration / 2.0) / 7.0
                expected_stream = base_rate * duration * math.exp(drift * midpoint_weeks)
                expected = expected_stream + recent[metric] * late[metric][i][k]
                increments[k].append(poisson_approx(rng, max(expected, 0.0)))
        new_paths[metric] = increments
        cumulative_paths[metric] = [[] for _ in range(4)]
        for i in range(N_PATHS):
            running = anchor[metric]
            for k in range(4):
                running += increments[k][i]
                cumulative_paths[metric][k].append(running)

    out_root = ROOT / "forecasts/all"
    base = forecast_date + "_full"
    suffix, n = "", 2
    while any((out_root / d / f"{base}{suffix}.csv").exists() for d in ("numbers", "turning_points", "spread", "underreporting", "future_underreporting")):
        suffix, n = f"_v{n}", n + 1
    stem = base + suffix

    numbers_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVAL_LABELS
    number_path = ensure_header(out_root / "numbers" / f"{stem}.csv", numbers_header)
    with number_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=numbers_header); w.writeheader()
        for metric in ("cases", "deaths"):
            for typ, arrays in (("new", new_paths[metric]), ("cumulative", cumulative_paths[metric])):
                for k, hdate in enumerate(horizon_dates):
                    row = {"forecast_date": forecast_date, "anchor_date": anchor_date, "days_from_anchor": str(days_from_anchor[k]), "country": "DRC", "metric": metric, "type": typ, "horizon": f"+{k+1}", "horizon_date": hdate.isoformat()}
                    row.update(interval_fields(arrays[k], integer=True)); w.writerow(row)

    tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    tp_path = ensure_header(out_root / "turning_points" / f"{stem}.csv", tp_header)
    with tp_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=tp_header); w.writeheader()
        for metric in ("cases", "deaths"):
            current = float(recent[metric]); tp_probs[metric] = []
            norm = [[new_paths[metric][k][i] / durations[k] * 7.0 for k in range(4)] for i in range(N_PATHS)]
            for k in range(4):
                regimes = {e: [] for e in ("continued_trend", "plateau", "peak_decline", "reacceleration")}
                for i in range(N_PATHS):
                    endpoint, prior_peak = norm[i][k], max(norm[i][:k], default=0.0)
                    reacc = endpoint >= 1.15 * current
                    peak_decline = endpoint <= 0.90 * current and prior_peak >= 1.05 * current
                    plateau = 0.90 * current <= endpoint <= 1.10 * current and not peak_decline
                    continued = not (reacc or peak_decline or plateau)
                    regimes["continued_trend"].append(continued); regimes["plateau"].append(plateau); regimes["peak_decline"].append(peak_decline); regimes["reacceleration"].append(reacc)
                probs = {e: sum(v) / N_PATHS for e, v in regimes.items()}; probs["any_substantial_change"] = probs["plateau"] + probs["peak_decline"] + probs["reacceleration"]; tp_probs[metric].append(probs)
                for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                    w.writerow({"forecast_date": forecast_date, "anchor_date": anchor_date, "days_from_anchor": str(days_from_anchor[k]), "country": "DRC", "metric": metric, "event": event, "horizon": f"+{k+1}", "horizon_date": horizon_dates[k].isoformat(), "probability": f"{probs[event]:.2f}"})

    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    import_targets = {"Angola": 0.025, "Burundi": 0.075, "Central African Republic": 0.035, "Republic of the Congo": 0.018, "Rwanda": 0.065, "South Sudan": 0.055, "Tanzania": 0.045, "Uganda": 0.135, "Zambia": 0.018}
    local_targets = {"Angola": 0.008, "Burundi": 0.028, "Central African Republic": 0.012, "Republic of the Congo": 0.006, "Rwanda": 0.016, "South Sudan": 0.018, "Tanzania": 0.014, "Uganda": 0.042, "Zambia": 0.006}
    central_flow = median([sum(new_paths["cases"][k][i] for k in range(4)) for i in range(N_PATHS)])
    spread_probs = {"imported_case": {}, "local_transmission": {}}
    for event, targets in (("imported_case", import_targets), ("local_transmission", local_targets)):
        for country in neighbours:
            lam4 = -math.log1p(-targets[country]); paths = [[] for _ in range(4)]
            for i in range(N_PATHS):
                running = 0
                for k in range(4):
                    running += new_paths["cases"][k][i]; paths[k].append(1.0 - math.exp(-lam4 * running / max(central_flow, 1.0)))
            spread_probs[event][country] = paths
    any_paths = {"imported_case": [[] for _ in range(4)], "local_transmission": [[] for _ in range(4)]}
    for event in any_paths:
        for k in range(4):
            for i in range(N_PATHS):
                no_event = 1.0
                for country in neighbours: no_event *= 1.0 - spread_probs[event][country][k][i]
                any_paths[event][k].append(1.0 - no_event)
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_path = ensure_header(out_root / "spread" / f"{stem}.csv", spread_header)
    with spread_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=spread_header); w.writeheader()
        for country in neighbours + ["ANY_NEIGHBOUR"]:
            for event in ("imported_case", "local_transmission"):
                for k in range(4):
                    value = median(any_paths[event][k]) if country == "ANY_NEIGHBOUR" else median(spread_probs[event][country][k])
                    w.writerow({"forecast_date": forecast_date, "anchor_date": anchor_date, "source_countries": "DRC", "neighbour_country": country, "event": event, "horizon": f"+{k+1}", "horizon_date": horizon_dates[k].isoformat(), "probability": f"{value:.3f}"})

    reporting = {"cases": [1.0 / (1.0 + math.exp(-(math.log(0.34 / 0.66) + rng.gauss(0.0, 0.62)))) for _ in range(N_PATHS)], "deaths": [1.0 / (1.0 + math.exp(-(math.log(0.28 / 0.72) + rng.gauss(0.0, 0.72)))) for _ in range(N_PATHS)]}
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVAL_LABELS
    under_path = ensure_header(out_root / "underreporting" / f"{stem}.csv", under_header)
    with under_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=under_header); w.writeheader()
        for metric in ("cases", "deaths"):
            for quantity, values in (("reporting_rate", reporting[metric]), ("underreporting_rate", [1.0 - x for x in reporting[metric]]), ("underreporting_factor", [1.0 / x for x in reporting[metric]])):
                row = {"forecast_date": forecast_date, "anchor_date": anchor_date, "country": "DRC", "metric": metric, "quantity": quantity}; row.update(interval_fields(values, decimals=2 if quantity == "underreporting_factor" else 3)); w.writerow(row)

    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVAL_LABELS
    late_path = ensure_header(out_root / "future_underreporting" / f"{stem}.csv", late_header)
    with late_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=late_header); w.writeheader()
        for metric in ("cases", "deaths"):
            rows_to_write = [("unreported_this_week", "0", current_week_ending, unreported[metric])]
            for k in range(4):
                rows_to_write.extend([("late_report_fraction", f"+{k+1}", horizon_dates[k], [late[metric][i][k] for i in range(N_PATHS)]), ("still_unreported_fraction", f"+{k+1}", horizon_dates[k], [still[metric][i][k] for i in range(N_PATHS)])])
            for quantity, horizon, end_date, values in rows_to_write:
                row = {"forecast_date": forecast_date, "anchor_date": anchor_date, "current_week_ending": current_week_ending.isoformat(), "country": "DRC", "metric": metric, "quantity": quantity, "horizon": horizon, "horizon_week_ending": end_date.isoformat()}; row.update(interval_fields(values)); w.writerow(row)

    print(f"stem={stem}")
    print(f"cutoff={CUTOFF} forecast_date={forecast_date} anchor_date={anchor_date} anchor_cases={anchor['cases']} anchor_deaths={anchor['deaths']}")
    print(f"current_week_ending={current_week_ending.isoformat()} horizons={','.join(d.isoformat() for d in horizon_dates)} days={days_from_anchor}")
    print(f"recent_week cases={recent['cases']} deaths={recent['deaths']} prior_week cases={prior['cases']} deaths={prior['deaths']} ratios cases={recent['cases']/prior['cases']:.4f} deaths={recent['deaths']/prior['deaths']:.4f}")
    for m in ("cases", "deaths"):
        print(m, "new_medians", [int(round(median(new_paths[m][k]))) for k in range(4)], "cum_medians", [int(round(median(cumulative_paths[m][k]))) for k in range(4)])
        print(m, "tp", [{e: round(tp_probs[m][k][e], 4) for e in ("continued_trend", "plateau", "peak_decline", "reacceleration")} for k in range(4)])
    print("late_medians", {m: {"u": round(median(unreported[m]), 3), "late": [round(median([late[m][i][k] for i in range(N_PATHS)]), 3) for k in range(4)], "still4": round(median([still[m][i][3] for i in range(N_PATHS)]), 3)} for m in ("cases", "deaths")})
    print("reporting_medians", {m: round(median(reporting[m]), 3) for m in reporting})
    print("spread_any_imported", [round(median(any_paths["imported_case"][k]), 3) for k in range(4)])


if __name__ == "__main__":
    main()
