#!/usr/bin/env python3
"""Generate and validate the 2026-10-06 DRC permanent-underreporting nowcast."""

from __future__ import annotations

import csv
import math
from datetime import date, datetime, timezone
from pathlib import Path


FORECAST_DATE = date(2026, 10, 6)
ISSUE_TIME = datetime(2026, 10, 6, 14, 39, 38, tzinfo=timezone.utc)
COUNTRY = "DRC"

ROOT = Path(__file__).resolve().parents[2]
SERIES_PATH = ROOT / "data" / "processed" / "DRC_numerical_data_daily.csv"
OUTPUT_DIR = ROOT / "forecasts" / "underreporting"

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]

# Requested columns are central intervals, hence these are their lower/median/upper
# quantile probabilities in output order.
OUTPUT_PROBABILITIES = [i / 100 for i in range(5, 100, 5)]
OUTPUT_LABELS = HEADER[5:]

# Case centre: WHO's 12-August multi-source estimate was a 3--4-fold true-to-
# reported ratio. New post-prior evidence of worsening follow-up and continuing
# community-reporting gaps sets the median at the low-capture (4-fold) endpoint.
WHO_CASE_FACTOR_LOW = 3.0
WHO_CASE_FACTOR_HIGH = 4.0
CASE_CURRENT_GAP_POSITION = 1.0  # 0 = 3-fold endpoint; 1 = 4-fold endpoint
CASE_MEDIAN_FACTOR = WHO_CASE_FACTOR_LOW + CASE_CURRENT_GAP_POSITION * (
    WHO_CASE_FACTOR_HIGH - WHO_CASE_FACTOR_LOW
)
CASE_MEDIAN_REPORTING_RATE = 1.0 / CASE_MEDIAN_FACTOR

# Death centre: begin with a judgemental 0.55 relative-visibility baseline, then
# apply one combined (not multiplicative) penalty for community deaths, incomplete
# mortality-surveillance coverage, burial refusals, access, and reconciliation.
DEATH_RELATIVE_VISIBILITY_BASE_RATE = 0.550
DEATH_CURRENT_GAP_PENALTY = 0.160
DEATH_MEDIAN_REPORTING_RATE = DEATH_RELATIVE_VISIBILITY_BASE_RATE - DEATH_CURRENT_GAP_PENALTY

# Uncertainty is elicited as distances from each median to four inverse-CDF knots.
# The tails are deliberately broad because no probability sample, linked outcome
# audit, or capture-recapture overlap table is available.
RATE_KNOT_OFFSETS = {
    "cases": {
        0.05: -0.145,
        0.25: -0.075,
        0.50: 0.000,
        0.75: 0.080,
        0.95: 0.180,
    },
    "deaths": {
        0.05: -0.240,
        0.25: -0.135,
        0.50: 0.000,
        0.75: 0.135,
        0.95: 0.275,
    },
}


def latest_anchor() -> tuple[date, dict[str, int]]:
    """Return the latest eligible row with either cumulative metric reported."""
    eligible: list[tuple[date, dict[str, str]]] = []
    with SERIES_PATH.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            row_date = date.fromisoformat(row["date"])
            has_metric = bool(row["national_cumulative_confirmed_cases"] or row["national_cumulative_confirmed_deaths"])
            if row_date <= ISSUE_TIME.date() and has_metric:
                eligible.append((row_date, row))
    if not eligible:
        raise RuntimeError("No eligible DRC anchor row")
    anchor_date, row = max(eligible, key=lambda item: item[0])
    anchors = {
        "cases": int(row["national_cumulative_confirmed_cases"]),
        "deaths": int(row["national_cumulative_confirmed_deaths"]),
    }
    return anchor_date, anchors


def reporting_knots(metric: str) -> dict[float, float]:
    median = {
        "cases": CASE_MEDIAN_REPORTING_RATE,
        "deaths": DEATH_MEDIAN_REPORTING_RATE,
    }[metric]
    knots = {p: median + offset for p, offset in RATE_KNOT_OFFSETS[metric].items()}
    assert list(knots) == sorted(knots)
    assert all(0.0 < value <= 1.0 for value in knots.values())
    assert list(knots.values()) == sorted(knots.values())
    return knots


def interpolate_quantile(knots: dict[float, float], probability: float) -> float:
    """Linearly interpolate an elicited inverse CDF between adjacent knots."""
    probabilities = sorted(knots)
    if probability in knots:
        return knots[probability]
    for lower, upper in zip(probabilities, probabilities[1:]):
        if lower < probability < upper:
            weight = (probability - lower) / (upper - lower)
            return knots[lower] + weight * (knots[upper] - knots[lower])
    raise ValueError(f"Probability {probability} is outside elicited knots")


def distribution_values(metric: str) -> dict[str, list[float]]:
    knots = reporting_knots(metric)
    reporting = [interpolate_quantile(knots, p) for p in OUTPUT_PROBABILITIES]
    # Both transforms are decreasing, so their qth quantile uses reporting at 1-q.
    reversed_reporting = list(reversed(reporting))
    underreporting = [1.0 - value for value in reversed_reporting]
    factors = [1.0 / value for value in reversed_reporting]
    return {
        "reporting_rate": reporting,
        "underreporting_rate": underreporting,
        "underreporting_factor": factors,
    }


def format_values(quantity: str, values: list[float]) -> list[str]:
    decimals = 2 if quantity == "underreporting_factor" else 3
    return [f"{value:.{decimals}f}" for value in values]


def choose_output_path() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def validate_unrounded(all_values: dict[str, dict[str, list[float]]]) -> None:
    for metric, quantities in all_values.items():
        reporting = quantities["reporting_rate"]
        underreporting = quantities["underreporting_rate"]
        factors = quantities["underreporting_factor"]
        assert len(reporting) == len(OUTPUT_LABELS) == 19
        assert reporting == sorted(reporting)
        assert underreporting == sorted(underreporting)
        assert factors == sorted(factors)
        assert all(0.0 < value <= 1.0 for value in reporting)
        assert all(0.0 <= value < 1.0 for value in underreporting)
        assert all(value >= 1.0 for value in factors)
        for index in range(19):
            reverse_index = 18 - index
            assert math.isclose(underreporting[index], 1.0 - reporting[reverse_index], abs_tol=1e-12)
            assert math.isclose(factors[index], 1.0 / reporting[reverse_index], abs_tol=1e-12)


def validate_written(path: Path) -> None:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        rows = list(reader)
    assert rows[0] == HEADER
    assert len(rows) == 7
    assert all(len(row) == len(HEADER) for row in rows)
    for row in rows[1:]:
        quantity = row[4]
        values = [float(value) for value in row[5:]]
        assert values == sorted(values)
        if quantity == "reporting_rate":
            assert all(0.0 < value <= 1.0 for value in values)
        elif quantity == "underreporting_rate":
            assert all(0.0 <= value < 1.0 for value in values)
        else:
            assert quantity == "underreporting_factor"
            assert all(value >= 1.0 for value in values)


def main() -> None:
    anchor_date, anchors = latest_anchor()
    all_values = {metric: distribution_values(metric) for metric in ("cases", "deaths")}
    validate_unrounded(all_values)

    output_path = choose_output_path()
    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(HEADER)
        for metric in ("cases", "deaths"):
            for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
                writer.writerow([
                    FORECAST_DATE.isoformat(),
                    anchor_date.isoformat(),
                    COUNTRY,
                    metric,
                    quantity,
                    *format_values(quantity, all_values[metric][quantity]),
                ])
    validate_written(output_path)

    apparent_cfr = anchors["deaths"] / anchors["cases"]
    corrected_cases = anchors["cases"] / CASE_MEDIAN_REPORTING_RATE
    corrected_deaths = anchors["deaths"] / DEATH_MEDIAN_REPORTING_RATE
    implied_true_cfr = corrected_deaths / corrected_cases
    print(f"output={output_path.relative_to(ROOT)}")
    print(f"anchor_date={anchor_date} cases={anchors['cases']} deaths={anchors['deaths']}")
    print(f"apparent_cfr={apparent_cfr:.8f}")
    print(f"median_corrected_cases={corrected_cases:.2f}")
    print(f"median_corrected_deaths={corrected_deaths:.2f}")
    print(f"median_implied_true_cfr={implied_true_cfr:.8f}")


if __name__ == "__main__":
    main()
