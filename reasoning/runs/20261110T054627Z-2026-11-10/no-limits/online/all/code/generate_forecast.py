#!/usr/bin/env python3
"""Reproducible population-level forecast artifacts for the 2026 DRC BDBV outbreak."""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path

import numpy as np


FORECAST_DATE = date(2026, 11, 10)
ISSUE_TIME = "2026-11-10T06:09:12Z"
ANCHOR_DATE = date(2026, 11, 7)
ANCHOR = {"cases": 10920, "deaths": 5323}
CURRENT_WEEK_ENDING = date(2026, 11, 8)
N = 200_000
SEED = 20261110
OUT = Path("/work")

QUANTILE_LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
                   0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90,
                   0.95]
QUANTILE_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30",
                   "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40",
                   "hi50", "hi60", "hi70", "hi80", "hi90"]
HORIZONS = [1, 2, 3, 4]
HORIZON_DATES = {k: FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 + 1 + 7 * (k - 1))
                 for k in HORIZONS}
# The expression above is Sunday strictly after the forecast date.  Make it explicit for auditability.
HORIZON_DATES = {1: date(2026, 11, 15), 2: date(2026, 11, 22),
                 3: date(2026, 11, 29), 4: date(2026, 12, 6)}
DAYS_FROM_ANCHOR = {k: (HORIZON_DATES[k] - ANCHOR_DATE).days for k in HORIZONS}


def iso(d: date) -> str:
    return d.isoformat()


def next_free(path: Path) -> Path:
    if not path.exists():
        return path
    stem, suffix = path.stem, path.suffix
    i = 2
    while path.with_name(f"{stem}_v{i}{suffix}").exists():
        i += 1
    return path.with_name(f"{stem}_v{i}{suffix}")


def qdict(values: np.ndarray, integer: bool = False) -> dict[str, float | int]:
    q = np.quantile(values, QUANTILE_LEVELS, axis=0, method="linear")
    if q.ndim > 1:
        raise ValueError("qdict expects a one-dimensional sample")
    if integer:
        q = np.rint(q).astype(int)
    return dict(zip(QUANTILE_LABELS, q.tolist()))


def row_with_quantiles(prefix: dict, values: np.ndarray, integer: bool = False,
                       decimals: int | None = None) -> dict:
    out = dict(prefix)
    vals = qdict(values, integer=integer)
    for label in QUANTILE_LABELS:
        v = vals[label]
        out[label] = v if decimals is None else f"{float(v):.{decimals}f}"
    return out


def write_csv(path: Path, header: list[str], rows: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path = next_free(path)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return path


def rounded_regime_probs(counts: dict[str, int]) -> dict[str, float]:
    """Round three mutually exclusive regime shares to hundredths, preserving a sum of 1."""
    names = ["continued_trend", "plateau", "peak_decline", "reacceleration"]
    raw = np.array([counts[n] for n in names], dtype=float) / N * 100.0
    floors = np.floor(raw).astype(int)
    remainder = 100 - int(floors.sum())
    order = np.argsort(-(raw - floors))
    for i in order[:remainder]:
        floors[i] += 1
    return {name: floors[i] / 100.0 for i, name in enumerate(names)}


def generate_numbers(rng: np.random.Generator):
    # Official daily notifications from INSP cumulative bulletins.  These are reported,
    # not onset counts, and the latest day is retained because the anchor is 7 Nov.
    recent_cases = np.array([81, 77, 63, 53, 65, 71, 65, 73, 62, 76, 41], dtype=float)
    recent_deaths = np.array([32, 34, 32, 45, 23, 37, 35, 32, 37, 35, 21], dtype=float)
    baseline_cases = recent_cases[-7:].mean()
    baseline_deaths = recent_deaths[-7:].mean()

    # Named judgment parameters: regime prior reflects falling weekly averages but
    # persistent transmission and incomplete contact follow-up; drift is log/day.
    regime_names = ["continued_trend", "plateau", "peak_decline", "reacceleration"]
    regime_prior = np.array([0.46, 0.20, 0.19, 0.15])
    regime = rng.choice(4, size=N, p=regime_prior)
    drift = np.zeros((N, 29), dtype=float)
    drift[regime == 0, :] = -0.009
    drift[regime == 1, :] = -0.001
    peak = regime == 2
    drift[peak, :4] = 0.025
    drift[peak, 4:] = -0.045
    drift[regime == 3, :] = 0.011
    cumulative_drift = np.cumsum(drift, axis=1)

    # Path-level uncertainty and a shared death-to-case reporting relationship.
    case_start = rng.gamma(shape=12.0, scale=baseline_cases / 12.0, size=N)
    death_ratio = rng.lognormal(mean=math.log(0.50), sigma=0.10, size=N)
    death_start = case_start * death_ratio
    # Bookkeeping decomposition: reported counts include an estimated backlog
    # component, but the two components sum to the calibrated total intensity.
    backlog_share = {"cases": 0.16, "deaths": 0.12}
    dispersion = {"cases": 18.0, "deaths": 16.0}

    paths: dict[str, np.ndarray] = {}
    for metric, start in [("cases", case_start), ("deaths", death_start)]:
        share = backlog_share[metric]
        on_time = start * (1.0 - share)
        backlog = start * share
        mu = (on_time[:, None] + backlog[:, None]) * np.exp(cumulative_drift)
        # Gamma-Poisson observation model gives non-negative integers and allows
        # reporting-day overdispersion without changing the population target.
        gamma_mean = rng.gamma(shape=dispersion[metric],
                               scale=mu / dispersion[metric])
        paths[metric] = rng.poisson(gamma_mean).astype(int)

    rows = []
    for metric in ["cases", "deaths"]:
        daily = paths[metric]
        increments = np.column_stack([
            daily[:, :8].sum(axis=1),
            daily[:, 8:15].sum(axis=1),
            daily[:, 15:22].sum(axis=1),
            daily[:, 22:29].sum(axis=1),
        ])
        cumulative = ANCHOR[metric] + np.cumsum(increments, axis=1)
        for j, k in enumerate(HORIZONS):
            common = {
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": "DRC",
                "metric": metric, "horizon": f"+{k}",
                "horizon_date": iso(HORIZON_DATES[k]),
            }
            rows.append(row_with_quantiles({**common, "type": "new"},
                                           increments[:, j], integer=True))
            rows.append(row_with_quantiles({**common, "type": "cumulative"},
                                           cumulative[:, j], integer=True))
    return rows, paths, regime, baseline_cases, baseline_deaths


def generate_turning_points(paths, baseline_cases, baseline_deaths):
    rows = []
    baselines = {"cases": baseline_cases, "deaths": baseline_deaths}
    for metric in ["cases", "deaths"]:
        daily = paths[metric]
        base = baselines[metric]
        rolling = np.column_stack([daily[:, i:i + 3].mean(axis=1)
                                   for i in range(27)])
        for k in HORIZONS:
            end = DAYS_FROM_ANCHOR[k] - 1
            endpoint = rolling[:, end - 2]
            prior_peak = rolling[:, :max(1, end - 2)].max(axis=1)
            up = endpoint > 1.10 * base
            near = (endpoint >= 0.90 * base) & (endpoint <= 1.10 * base)
            down = endpoint < 0.90 * base
            peak_decline = down & (prior_peak > 1.10 * base)
            continued = down & ~peak_decline
            plateau = near
            reaccel = up
            masks = {
                "continued_trend": continued,
                "plateau": plateau,
                "peak_decline": peak_decline,
                "reacceleration": reaccel,
            }
            probs = rounded_regime_probs({name: int(mask.sum()) for name, mask in masks.items()})
            any_change = round(probs["plateau"] + probs["peak_decline"] + probs["reacceleration"], 2)
            probs["any_substantial_change"] = any_change
            for event in ["continued_trend", "any_substantial_change", "plateau",
                          "peak_decline", "reacceleration"]:
                rows.append({
                    "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                    "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": "DRC",
                    "metric": metric, "event": event, "horizon": f"+{k}",
                    "horizon_date": iso(HORIZON_DATES[k]),
                    "probability": f"{probs[event]:.2f}",
                })
    return rows


def generate_spillover(paths, baseline_cases):
    neighbors = ["Angola", "Burundi", "Central African Republic",
                 "Republic of the Congo", "Rwanda", "South Sudan",
                 "Tanzania", "Uganda", "Zambia"]
    # Named cross-border judgment: the first-week probabilities encode proximity,
    # documented movement corridors, prior importation, and preparedness. The
    # future incidence multiplier is sublinear because border controls and screening
    # reduce the conversion of DRC notifications into exported cases.
    first_week_imported = {
        "Angola": 0.008, "Burundi": 0.035, "Central African Republic": 0.110,
        "Republic of the Congo": 0.006, "Rwanda": 0.045, "South Sudan": 0.125,
        "Tanzania": 0.035, "Uganda": 0.150, "Zambia": 0.012,
    }
    local_given_import = {
        "Angola": 0.18, "Burundi": 0.28, "Central African Republic": 0.32,
        "Republic of the Congo": 0.18, "Rwanda": 0.30, "South Sudan": 0.35,
        "Tanzania": 0.28, "Uganda": 0.35, "Zambia": 0.20,
    }
    baseline_week = baseline_cases * 7.0
    mean_weekly = []
    daily = paths["cases"]
    for k in HORIZONS:
        a, b = (0, 8) if k == 1 else (8 + 7 * (k - 2), 15 + 7 * (k - 2))
        mean_weekly.append(float(daily[:, a:b].sum(axis=1).mean()))
    # Daily hazard is converted to cumulative probability, satisfying the bounds.
    probs = {n: [] for n in neighbors}
    for n in neighbors:
        daily_hazard = -math.log1p(-first_week_imported[n]) / 8.0
        cum_h = 0.0
        for k, total in zip(HORIZONS, mean_weekly):
            days = 8 if k == 1 else 7
            multiplier = max(0.35, (total / baseline_week) ** 0.60)
            cum_h += days * daily_hazard * multiplier
            probs[n].append(1.0 - math.exp(-cum_h))

    rows = []
    for n in neighbors + ["ANY_NEIGHBOUR"]:
        for event in ["imported_case", "local_transmission"]:
            for k, hdate in zip(HORIZONS, [HORIZON_DATES[x] for x in HORIZONS]):
                if n == "ANY_NEIGHBOUR":
                    if event == "imported_case":
                        p = 1.0 - math.prod(1.0 - probs[x][k - 1] for x in neighbors)
                    else:
                        p = 1.0 - math.prod(1.0 - probs[x][k - 1] * local_given_import[x]
                                            for x in neighbors)
                else:
                    p = probs[n][k - 1]
                    if event == "local_transmission":
                        p *= local_given_import[n]
                rows.append({
                    "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                    "source_countries": "DRC", "neighbour_country": n,
                    "event": event, "horizon": f"+{k}",
                    "horizon_date": iso(hdate), "probability": f"{p:.3f}",
                })
    return rows


def generate_underreporting(rng):
    # Reporting rate = ever confirmed / true by anchor. Beta priors encode the
    # CFR mismatch, community deaths, alert validation, and contact-follow-up gaps.
    rates = {
        "cases": rng.beta(6.0, 6.5, size=N),
        "deaths": rng.beta(11.0, 6.0, size=N),
    }
    rows = []
    for metric in ["cases", "deaths"]:
        r = rates[metric]
        transforms = {
            "reporting_rate": r,
            "underreporting_rate": 1.0 - r,
            "underreporting_factor": 1.0 / r,
        }
        for quantity, values in transforms.items():
            row = row_with_quantiles({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                "country": "DRC", "metric": metric, "quantity": quantity,
            }, values, decimals=2 if quantity == "underreporting_factor" else 3)
            rows.append(row)
    return rows, rates


def generate_late_reporting(rng):
    # U is the recoverable cohort share not yet reported at week end. The fifth
    # delay cell is the tail after week 4, so every simulated path closes exactly.
    u = {
        "cases": rng.beta(25.0, 30.0, size=N),
        "deaths": rng.beta(25.0, 45.0, size=N),
    }
    alphas = {
        "cases": np.array([20, 10, 6, 4, 3], dtype=float),
        "deaths": np.array([24, 12, 6, 4, 3], dtype=float),
    }
    rows = []
    late_all = {}
    still_all = {}
    for metric in ["cases", "deaths"]:
        shares = rng.dirichlet(alphas[metric], size=N)
        late = u[metric][:, None] * shares[:, :4]
        still = np.column_stack([u[metric] * shares[:, j:].sum(axis=1)
                                 for j in range(1, 5)])
        late_all[metric] = late
        still_all[metric] = still
        for quantity, horizon, values in [("unreported_this_week", 0, u[metric])]:
            rows.append(row_with_quantiles({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                "current_week_ending": iso(CURRENT_WEEK_ENDING), "country": "DRC",
                "metric": metric, "quantity": quantity, "horizon": horizon,
                "horizon_week_ending": iso(CURRENT_WEEK_ENDING),
            }, values, decimals=3))
        for j, k in enumerate(HORIZONS):
            week_end = CURRENT_WEEK_ENDING + timedelta(days=7 * k)
            rows.append(row_with_quantiles({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                "current_week_ending": iso(CURRENT_WEEK_ENDING), "country": "DRC",
                "metric": metric, "quantity": "late_report_fraction", "horizon": f"+{k}",
                "horizon_week_ending": iso(week_end),
            }, late[:, j], decimals=3))
            rows.append(row_with_quantiles({
                "forecast_date": iso(FORECAST_DATE), "anchor_date": iso(ANCHOR_DATE),
                "current_week_ending": iso(CURRENT_WEEK_ENDING), "country": "DRC",
                "metric": metric, "quantity": "still_unreported_fraction", "horizon": f"+{k}",
                "horizon_week_ending": iso(week_end),
            }, still[:, j], decimals=3))
    return rows, u, late_all, still_all


def main():
    rng = np.random.default_rng(SEED)
    numbers, paths, regime, baseline_cases, baseline_deaths = generate_numbers(rng)
    turning = generate_turning_points(paths, baseline_cases, baseline_deaths)
    spread = generate_spillover(paths, baseline_cases)
    under, rates = generate_underreporting(rng)
    late, u, late_s, still_s = generate_late_reporting(rng)

    number_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
                     "type", "horizon", "horizon_date"] + QUANTILE_LABELS
    turning_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
                      "event", "horizon", "horizon_date", "probability"]
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country",
                     "event", "horizon", "horizon_date", "probability"]
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QUANTILE_LABELS
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
                   "quantity", "horizon", "horizon_week_ending"] + QUANTILE_LABELS

    paths_out = {
        "numbers": write_csv(OUT / "forecasts/all/numbers/2026-11-10_full.csv", number_header, numbers),
        "turning_points": write_csv(OUT / "forecasts/all/turning_points/2026-11-10_full.csv", turning_header, turning),
        "spread": write_csv(OUT / "forecasts/all/spread/2026-11-10_full.csv", spread_header, spread),
        "underreporting": write_csv(OUT / "forecasts/all/underreporting/2026-11-10_full.csv", under_header, under),
        "future_underreporting": write_csv(OUT / "forecasts/all/future_underreporting/2026-11-10_full.csv", late_header, late),
    }

    # Fast model-level checks; the separate audit in the reasoning file checks the CSVs.
    assert len(numbers) == 16 and len(turning) == 40 and len(spread) == 80
    assert len(under) == 6 and len(late) == 18
    for metric in ["cases", "deaths"]:
        assert np.all(still_s[metric][:, 0] >= still_s[metric][:, 1])
        assert np.all(still_s[metric][:, 1] >= still_s[metric][:, 2])
        assert np.all(still_s[metric][:, 2] >= still_s[metric][:, 3])
        assert np.all(u[metric] >= still_s[metric][:, 0])
        assert np.allclose(u[metric], late_s[metric].sum(axis=1) + still_s[metric][:, 3])
    print(f"seed={SEED} N={N} issue_time={ISSUE_TIME}")
    print("baselines", round(baseline_cases, 2), round(baseline_deaths, 2))
    for key, value in paths_out.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
