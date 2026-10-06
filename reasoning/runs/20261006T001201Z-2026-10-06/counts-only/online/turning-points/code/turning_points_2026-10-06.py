#!/usr/bin/env python3
"""Reproducible DRC turning-point forecast for 2026-10-06.

This script reads only the frozen repository series for current-outbreak counts.
It simulates endpoint regimes in trailing-seven-day reported incidence; it does
not forecast or emit case/death counts.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
import statistics
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
FORECAST_DIR = ROOT / "forecasts/turning_points"
AUDIT_DIR = ROOT / "reasoning/code"

# Pipeline constants.
FORECAST_DATE = date(2026, 10, 6)
ISSUE_TIME = datetime(2026, 10, 6, 14, 39, 38, tzinfo=timezone.utc)

# Named judgment parameters. None is fitted to a desired probability matrix.
P = {
    "week_days": 7,
    "history_weeks": 8,
    # The newest complete matched-week log ratio defines the current trajectory.
    # Its measurement/state uncertainty is empirical_growth_sd/sqrt(2).
    "anchor_growth_uncertainty_divisor": math.sqrt(2),
    "growth_innovation_sd_floor_per_sqrt_week": 0.12,
    "growth_mean_reversion_half_life_days": 28.0,
    "long_run_weekly_log_growth": 0.0,
    "daily_variability_window_days": 28,
    "report_log_sd_floor": {"cases": 0.08, "deaths": 0.12},
    "report_noise_half_life_days": 3.5,
    # Raised from 0.10/0.15 in the prior run because a 2026-10-02 public report
    # documented surveillance-worker wage protests/strikes and service disruption.
    "report_pulse_probability_per_week": {"cases": 0.18, "deaths": 0.22},
    "report_pulse_factor": 1.35,
    "report_pulse_positive_probability": 0.50,
    "report_pulse_half_life_days": 7.0,
    "substantial_factor": 1.15,
    "sustained_endpoint_factor": 1.05,
    "sensitivity_substantial_factors": [1.10, 1.20],
    "intervention_drift_per_week": 0.0,
    "cross_metric_lag_days": None,
    "simulation_paths_per_metric": 160_000,
    "seed": {"cases": 20261006, "deaths": 20261007},
}

COL = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}
REGIMES = ["continued_trend", "plateau", "peak_decline", "reacceleration"]
EVENT_ORDER = [
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
]


def next_free(base: Path) -> Path:
    if not base.exists():
        return base
    stem, suffix = base.stem, base.suffix
    version = 2
    while True:
        candidate = base.with_name(f"{stem}_v{version}{suffix}")
        if not candidate.exists():
            return candidate
        version += 1


def read_series() -> tuple[list[dict[str, str]], dict[date, dict[str, str]]]:
    with INPUT.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    by_date = {date.fromisoformat(row["date"]): row for row in rows}
    return rows, by_date


def sundays_after(day: date, count: int = 4) -> list[date]:
    out = []
    cursor = day + timedelta(days=1)
    while len(out) < count:
        if cursor.weekday() == 6:
            out.append(cursor)
        cursor += timedelta(days=1)
    return out


def matched_week_totals(
    by_date: dict[date, dict[str, str]], anchor_date: date, column: str
) -> tuple[list[int], list[dict[str, object]]]:
    values = []
    intervals = []
    for offset in range(P["history_weeks"] - 1, -1, -1):
        end = anchor_date - timedelta(days=7 * offset)
        start = end - timedelta(days=7)
        if start not in by_date or end not in by_date:
            raise ValueError(f"Missing matched boundary {start} or {end}")
        if not by_date[start][column] or not by_date[end][column]:
            raise ValueError(f"Missing matched value for {column}: {start} or {end}")
        start_value = int(by_date[start][column])
        end_value = int(by_date[end][column])
        increment = end_value - start_value
        if increment <= 0:
            raise ValueError(f"Nonpositive matched increment for {column}: {start}->{end}")
        values.append(increment)
        intervals.append(
            {
                "start_exclusive": start.isoformat(),
                "end_inclusive": end.isoformat(),
                "start_value": start_value,
                "end_value": end_value,
                "new_reports": increment,
            }
        )
    return values, intervals


def report_variability(
    rows: list[dict[str, str]], anchor_date: date, column: str
) -> dict[str, float | int | list[int]]:
    increments = []
    window_start = anchor_date - timedelta(days=P["daily_variability_window_days"])
    for previous, current in zip(rows, rows[1:]):
        d0 = date.fromisoformat(previous["date"])
        d1 = date.fromisoformat(current["date"])
        if not (window_start < d1 <= anchor_date):
            continue
        if (d1 - d0).days != 1 or not previous[column] or not current[column]:
            continue
        increments.append(int(current[column]) - int(previous[column]))
    mean = statistics.mean(increments)
    sd = statistics.stdev(increments)
    cv = sd / mean
    return {
        "increments": increments,
        "n": len(increments),
        "mean": mean,
        "sd": sd,
        "cv": cv,
        "weekly_scale_log_sd": cv / math.sqrt(7),
    }


def classify(
    level_log_ratio: float,
    prior_level_log_ratio: float,
    anchor_growth: float,
    days: int,
    substantial_factor: float,
) -> str:
    """Assign one mutually exclusive endpoint regime.

    Plateau is the endpoint-level anchor band and takes precedence, including a
    rise/fall path that returns to the anchor level. Upward/downward changes
    require a net level move, a substantial change in average weekly growth,
    and persistence in the final week.
    """
    boundary = math.log(substantial_factor)
    terminal_boundary = math.log(P["sustained_endpoint_factor"])
    average_weekly_growth = 7.0 * level_log_ratio / days
    terminal_week_change = level_log_ratio - prior_level_log_ratio

    if abs(level_log_ratio) <= boundary:
        return "plateau"
    if (
        level_log_ratio > boundary
        and average_weekly_growth - anchor_growth > boundary
        and terminal_week_change > terminal_boundary
    ):
        return "reacceleration"
    if (
        level_log_ratio < -boundary
        and average_weekly_growth - anchor_growth < -boundary
        and terminal_week_change < -terminal_boundary
    ):
        return "peak_decline"
    return "continued_trend"


def round_exclusive(raw: dict[str, float]) -> dict[str, Decimal]:
    """Largest-remainder rounding to four probabilities summing to 1.00."""
    scaled = {key: raw[key] * 100 for key in REGIMES}
    units = {key: math.floor(scaled[key]) for key in REGIMES}
    remaining = 100 - sum(units.values())
    rank = sorted(REGIMES, key=lambda k: (-(scaled[k] - units[k]), REGIMES.index(k)))
    for key in rank[:remaining]:
        units[key] += 1
    return {key: Decimal(units[key]) / Decimal(100) for key in REGIMES}


def simulate_metric(
    metric: str,
    weekly_totals: list[int],
    report_log_sd: float,
    horizon_days: list[int],
) -> dict[str, object]:
    log_growths = [
        math.log(weekly_totals[i] / weekly_totals[i - 1])
        for i in range(1, len(weekly_totals))
    ]
    growth_sd = max(
        statistics.stdev(log_growths),
        P["growth_innovation_sd_floor_per_sqrt_week"],
    )
    g0 = log_growths[-1]
    initial_growth_sd = growth_sd / P["anchor_growth_uncertainty_divisor"]

    phi = 2 ** (-1 / P["growth_mean_reversion_half_life_days"])
    rho = 2 ** (-1 / P["report_noise_half_life_days"])
    pulse_decay = 2 ** (-1 / P["report_pulse_half_life_days"])
    pulse_daily_probability = 1 - (
        1 - P["report_pulse_probability_per_week"][metric]
    ) ** (1 / 7)
    pulse_amplitude = math.log(P["report_pulse_factor"])
    max_day = max(horizon_days)
    n = P["simulation_paths_per_metric"]
    rng = random.Random(P["seed"][metric])

    thresholds = [P["substantial_factor"], *P["sensitivity_substantial_factors"]]
    counts = {
        str(factor): {day: defaultdict(int) for day in horizon_days}
        for factor in thresholds
    }
    no_report_counts = {day: defaultdict(int) for day in horizon_days}

    for _ in range(n):
        anchor_growth = rng.gauss(g0, initial_growth_sd)
        growth = anchor_growth
        latent_level = 0.0
        report_error = rng.gauss(0.0, report_log_sd)
        anchor_report_error = report_error
        pulse = 0.0
        observed_history = [0.0]
        latent_history = [0.0]

        for day in range(1, max_day + 1):
            growth = (
                P["long_run_weekly_log_growth"]
                + phi * (growth - P["long_run_weekly_log_growth"])
                + rng.gauss(0.0, growth_sd / math.sqrt(7))
                + P["intervention_drift_per_week"] / 7
            )
            latent_level += growth / 7
            report_error = rho * report_error + rng.gauss(
                0.0, report_log_sd * math.sqrt(1 - rho**2)
            )
            pulse *= pulse_decay
            if rng.random() < pulse_daily_probability:
                direction = (
                    1.0
                    if rng.random() < P["report_pulse_positive_probability"]
                    else -1.0
                )
                pulse += direction * pulse_amplitude
            observed_level = latent_level + report_error - anchor_report_error + pulse
            observed_history.append(observed_level)
            latent_history.append(latent_level)

            if day in horizon_days:
                for factor in thresholds:
                    label = classify(
                        observed_level,
                        observed_history[day - 7],
                        anchor_growth,
                        day,
                        factor,
                    )
                    counts[str(factor)][day][label] += 1
                latent_label = classify(
                    latent_level,
                    latent_history[day - 7],
                    anchor_growth,
                    day,
                    P["substantial_factor"],
                )
                no_report_counts[day][latent_label] += 1

    main_raw = {
        day: {regime: counts[str(P["substantial_factor"])][day][regime] / n for regime in REGIMES}
        for day in horizon_days
    }
    rounded = {day: round_exclusive(main_raw[day]) for day in horizon_days}
    sensitivity = {}
    for factor in thresholds:
        sensitivity[str(factor)] = {
            str(day): {
                "any_substantial_change": sum(
                    counts[str(factor)][day][regime]
                    for regime in ("plateau", "peak_decline", "reacceleration")
                )
                / n,
                "counts": dict(counts[str(factor)][day]),
            }
            for day in horizon_days
        }
    sensitivity["no_future_reporting_variation"] = {
        str(day): {
            "any_substantial_change": sum(
                no_report_counts[day][regime]
                for regime in ("plateau", "peak_decline", "reacceleration")
            )
            / n,
            "counts": dict(no_report_counts[day]),
        }
        for day in horizon_days
    }
    return {
        "weekly_totals": weekly_totals,
        "weekly_log_growths": log_growths,
        "g0_per_week": g0,
        "g0_factor_per_week": math.exp(g0),
        "empirical_growth_sd": statistics.stdev(log_growths),
        "process_growth_sd": growth_sd,
        "initial_growth_sd": initial_growth_sd,
        "report_log_sd": report_log_sd,
        "raw_probabilities": main_raw,
        "rounded_probabilities": rounded,
        "sensitivity": sensitivity,
    }


def decimal_text(value: Decimal) -> str:
    return f"{value:.2f}"


def main() -> None:
    rows, by_date = read_series()
    cutoff_date = ISSUE_TIME.date()
    eligible = [
        d
        for d, row in by_date.items()
        if d <= cutoff_date and any(row[COL[m]] for m in ("cases", "deaths"))
    ]
    anchor_date = max(eligible)
    anchors = {metric: int(by_date[anchor_date][column]) for metric, column in COL.items()}
    horizons = sundays_after(FORECAST_DATE)
    horizon_days = [(h - anchor_date).days for h in horizons]

    fits = {}
    weekly_intervals = {}
    variability = {}
    for metric, column in COL.items():
        weekly_totals, intervals = matched_week_totals(by_date, anchor_date, column)
        weekly_intervals[metric] = intervals
        variability[metric] = report_variability(rows, anchor_date, column)
        report_log_sd = max(
            variability[metric]["weekly_scale_log_sd"],
            P["report_log_sd_floor"][metric],
        )
        fits[metric] = simulate_metric(metric, weekly_totals, report_log_sd, horizon_days)

    FORECAST_DIR.mkdir(parents=True, exist_ok=True)
    output = next_free(FORECAST_DIR / f"{FORECAST_DATE.isoformat()}_full.csv")
    fieldnames = [
        "forecast_date",
        "anchor_date",
        "days_from_anchor",
        "country",
        "metric",
        "event",
        "horizon",
        "horizon_date",
        "probability",
    ]
    output_rows = []
    for metric in ("cases", "deaths"):
        for index, (horizon_date, days) in enumerate(zip(horizons, horizon_days), start=1):
            exclusive = fits[metric]["rounded_probabilities"][days]
            any_change = sum(
                exclusive[regime]
                for regime in ("plateau", "peak_decline", "reacceleration")
            )
            probability = {**exclusive, "any_substantial_change": any_change}
            for event in EVENT_ORDER:
                output_rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": days,
                        "country": "DRC",
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{index}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": decimal_text(probability[event]),
                    }
                )
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)

    audit = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "issue_time": ISSUE_TIME.isoformat().replace("+00:00", "Z"),
        "input": str(INPUT.relative_to(ROOT)),
        "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
        "output": str(output.relative_to(ROOT)),
        "anchor_date": anchor_date.isoformat(),
        "anchors": anchors,
        "horizons": [
            {
                "horizon": f"+{i}",
                "horizon_date": h.isoformat(),
                "days_from_anchor": d,
            }
            for i, (h, d) in enumerate(zip(horizons, horizon_days), start=1)
        ],
        "parameters": P,
        "weekly_intervals": weekly_intervals,
        "daily_variability": variability,
        "fits": fits,
        "csv_rows": output_rows,
    }

    # Convert Decimals embedded in rounded probabilities for JSON.
    def json_default(obj: object) -> object:
        if isinstance(obj, Decimal):
            return float(obj)
        raise TypeError(type(obj).__name__)

    audit_path = next_free(AUDIT_DIR / f"{FORECAST_DATE.isoformat()}_turning-point-audit.json")
    audit_path.write_text(
        json.dumps(audit, indent=2, sort_keys=True, default=json_default) + "\n",
        encoding="utf-8",
    )
    print(output.relative_to(ROOT))
    print(audit_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
