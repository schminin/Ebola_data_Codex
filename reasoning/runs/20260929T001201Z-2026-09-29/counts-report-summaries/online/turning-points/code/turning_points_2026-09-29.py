#!/usr/bin/env python3
"""Create and validate the 2026-09-29 DRC reported-curve turning-point forecast.

This is deliberately a *regime-probability* formatter.  It does not forecast
case or death counts.  All substantive judgement calls are named in PARAMS and
are applied to the observed most-recent completed seven-day increments.
"""

from __future__ import annotations

import csv
import math
from datetime import date, datetime, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
COUNTRY = "DRC"
INPUT = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/turning_points")

# These judgement parameters encode the qualitative assessment in the note.
# "response" shifts mass to a soft inflection/decline because high-level
# surveillance and response activity is continuing.  "reacceleration_base"
# retains mass because recent confirmations remain geographically dispersed and
# access/reporting gaps can create a genuine or observed upward change.
PARAMS = {
    "cases": {
        "plateau_base": 0.110,
        "plateau_deceleration_weight": 0.550,
        "plateau_response_bonus": 0.040,
        "plateau_early_horizon_increment": 0.010,
        "peak_base": 0.050,
        "peak_deceleration_weight": 0.550,
        "peak_response_bonus": 0.020,
        "peak_horizon_increment": 0.030,
        "reacceleration_base": 0.160,
        "reacceleration_deceleration_penalty": 0.120,
        "reacceleration_horizon_increment": -0.010,
    },
    "deaths": {
        "plateau_base": 0.100,
        "plateau_deceleration_weight": 0.500,
        "plateau_response_bonus": 0.030,
        "plateau_early_horizon_increment": 0.020,
        "peak_base": 0.040,
        "peak_deceleration_weight": 0.400,
        "peak_response_bonus": 0.010,
        "peak_first_week_increment": 0.060,
        "peak_later_horizon_increment": 0.030,
        "reacceleration_base": 0.110,
        "reacceleration_deceleration_penalty": 0.100,
        "reacceleration_horizon_increment": -0.010,
    },
}


def latest_output_path() -> Path:
    """Use the specified name, adding _vN only if a same-date rerun exists."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stem = f"{FORECAST_DATE.isoformat()}_full"
    candidate = OUTPUT_DIR / f"{stem}.csv"
    version = 2
    while candidate.exists():
        candidate = OUTPUT_DIR / f"{stem}_v{version}.csv"
        version += 1
    return candidate


def load_series() -> dict[str, list[tuple[date, int]]]:
    columns = {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }
    output = {metric: [] for metric in columns}
    with INPUT.open(newline="") as handle:
        for row in csv.DictReader(handle):
            observation_date = date.fromisoformat(row["date"])
            if observation_date > datetime.fromisoformat(ISSUE_TIME.replace("Z", "+00:00")).date():
                continue
            for metric, column in columns.items():
                if row[column].strip():
                    output[metric].append((observation_date, int(row[column])))
    return output


def value_on_or_before(series: list[tuple[date, int]], when: date) -> int:
    return max(value for observation_date, value in series if observation_date <= when)


def anchor_date(series_by_metric: dict[str, list[tuple[date, int]]]) -> date:
    return max(observation_date for series in series_by_metric.values() for observation_date, _ in series)


def recent_dynamics(series: list[tuple[date, int]], anchor: date) -> dict[str, float | list[int]]:
    """Use same-weekday cumulative differences to avoid weekday cadence effects."""
    anchor_value = value_on_or_before(series, anchor)
    weekly_values = [value_on_or_before(series, anchor - timedelta(days=7 * weeks))
                     for weeks in range(4, -1, -1)]
    weekly_increments = [weekly_values[index] - weekly_values[index - 1]
                         for index in range(1, len(weekly_values))]
    latest_increment = weekly_increments[-1]
    preceding_increment = weekly_increments[-2]
    deceleration = max(0.0, 1.0 - latest_increment / preceding_increment)
    growth_rate_7 = math.log(anchor_value / weekly_values[-2]) / 7
    growth_rate_14 = math.log(anchor_value / weekly_values[-3]) / 14
    return {
        "anchor": anchor_value,
        "weekly_values": weekly_values,
        "weekly_increments": weekly_increments,
        "latest_increment": latest_increment,
        "preceding_increment": preceding_increment,
        "weekly_ratio": latest_increment / preceding_increment,
        "deceleration": deceleration,
        "growth_rate_7": growth_rate_7,
        "growth_rate_14": growth_rate_14,
        "doubling_days_7": math.log(2) / growth_rate_7,
    }


def regime_probabilities(metric: str, deceleration: float, horizon_index: int) -> dict[str, float]:
    p = PARAMS[metric]
    # Soft plateau effect can emerge, then be overtaken by peak/decline at later
    # endpoints.  This intentionally does not impose monotonicity.
    if metric == "cases":
        # Cases: a soft inflection is most plausible at intermediate endpoints;
        # by week four, any sustained improvement is more likely classed as a
        # peak followed by decline.
        plateau_time = p["plateau_early_horizon_increment"] * (1 if horizon_index in (2, 3) else 0)
    else:
        # Death reports are assessed separately and may turn later than cases.
        plateau_time = p["plateau_early_horizon_increment"] * (horizon_index - 1)
    plateau = (p["plateau_base"] + p["plateau_deceleration_weight"] * deceleration
               + p["plateau_response_bonus"] + plateau_time)
    if metric == "cases":
        peak_time = p["peak_horizon_increment"] * horizon_index
    else:
        peak_time = (p["peak_first_week_increment"]
                     + p["peak_later_horizon_increment"] * (horizon_index - 1))
    peak_decline = (p["peak_base"] + p["peak_deceleration_weight"] * deceleration
                    + p["peak_response_bonus"] + peak_time)
    reacceleration = (p["reacceleration_base"]
                      - p["reacceleration_deceleration_penalty"] * deceleration
                      + p["reacceleration_horizon_increment"] * (horizon_index - 1))
    # Round components first, then derive aggregates, so the published CSV
    # satisfies identities at two-decimal precision exactly.
    plateau, peak_decline, reacceleration = [round(x, 2) for x in
                                              (plateau, peak_decline, reacceleration)]
    any_change = round(plateau + peak_decline + reacceleration, 2)
    continued = round(1.0 - any_change, 2)
    return {
        "continued_trend": continued,
        "any_substantial_change": any_change,
        "plateau": plateau,
        "peak_decline": peak_decline,
        "reacceleration": reacceleration,
    }


def validate(rows: list[dict[str, str]]) -> None:
    expected_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
                       "event", "horizon", "horizon_date", "probability"]
    assert list(rows[0]) == expected_header
    assert len(rows) == 40
    for metric in ("cases", "deaths"):
        for horizon in ("+1", "+2", "+3", "+4"):
            subset = {row["event"]: float(row["probability"]) for row in rows
                      if row["metric"] == metric and row["horizon"] == horizon}
            assert set(subset) == {"continued_trend", "any_substantial_change", "plateau",
                                   "peak_decline", "reacceleration"}
            assert all(0 <= value <= 1 for value in subset.values())
            assert abs(subset["continued_trend"] + subset["any_substantial_change"] - 1) <= 0.01
            assert abs(subset["any_substantial_change"] - subset["plateau"]
                       - subset["peak_decline"] - subset["reacceleration"]) <= 0.01


def main() -> None:
    series_by_metric = load_series()
    shared_anchor_date = anchor_date(series_by_metric)
    dynamics = {metric: recent_dynamics(series, shared_anchor_date)
                for metric, series in series_by_metric.items()}
    rows: list[dict[str, str]] = []
    events = ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration")
    first_sunday = FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7)
    if first_sunday <= FORECAST_DATE:
        first_sunday += timedelta(days=7)
    for metric in ("cases", "deaths"):
        for horizon_index in range(1, 5):
            horizon_date = first_sunday + timedelta(days=7 * (horizon_index - 1))
            probabilities = regime_probabilities(metric, float(dynamics[metric]["deceleration"]), horizon_index)
            for event in events:
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": shared_anchor_date.isoformat(),
                    "days_from_anchor": str((horizon_date - shared_anchor_date).days),
                    "country": COUNTRY,
                    "metric": metric,
                    "event": event,
                    "horizon": f"+{horizon_index}",
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{probabilities[event]:.2f}",
                })
    validate(rows)
    output = latest_output_path()
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for metric, values in dynamics.items():
        print(metric, values)
    print(f"validated {len(rows)} rows: {output}")


if __name__ == "__main__":
    main()
