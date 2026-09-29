#!/usr/bin/env python3
"""Generate the 2026-09-29 DRC permanent-underreporting nowcast.

The only current-outbreak counts are read from the repository's processed DRC
series.  Per metric, the reporting rate is modeled as a beta distribution.
All other quantities are monotone transforms of that same distribution.

This script uses only the Python standard library so the archived method does
not depend on a particular scientific-Python environment.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path


FORECAST_DATE = "2026-09-29"
ISSUE_TIME = "2026-09-29T08:48:40Z"
DATA_PATH = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/underreporting")

# Evidence-weighted judgment parameters.  mean is the expected permanent
# reporting rate.  concentration = alpha + beta acts like an elicited evidence
# strength: smaller values make a wider distribution.  The choices and their
# evidence are documented in reasoning/2026-09-29_underreporting-full.md.
MODEL = {
    "cases": {
        "mean_reporting_rate": 0.43,
        "concentration": 9.0,
    },
    "deaths": {
        "mean_reporting_rate": 0.53,
        "concentration": 8.0,
    },
}

HEADER = [
    "forecast_date",
    "anchor_date",
    "country",
    "metric",
    "quantity",
    "lo90",
    "lo80",
    "lo70",
    "lo60",
    "lo50",
    "lo40",
    "lo30",
    "lo20",
    "lo10",
    "median",
    "hi10",
    "hi20",
    "hi30",
    "hi40",
    "hi50",
    "hi60",
    "hi70",
    "hi80",
    "hi90",
]

# Column order and the corresponding percentile of the named quantity.
QUANTILE_COLUMNS = [
    ("lo90", 0.05),
    ("lo80", 0.10),
    ("lo70", 0.15),
    ("lo60", 0.20),
    ("lo50", 0.25),
    ("lo40", 0.30),
    ("lo30", 0.35),
    ("lo20", 0.40),
    ("lo10", 0.45),
    ("median", 0.50),
    ("hi10", 0.55),
    ("hi20", 0.60),
    ("hi30", 0.65),
    ("hi40", 0.70),
    ("hi50", 0.75),
    ("hi60", 0.80),
    ("hi70", 0.85),
    ("hi80", 0.90),
    ("hi90", 0.95),
]


def beta_continued_fraction(a: float, b: float, x: float) -> float:
    """Continued fraction used by the regularized incomplete beta function."""
    max_iterations = 300
    epsilon = 3.0e-14
    floor = 1.0e-300
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < floor:
        d = floor
    d = 1.0 / d
    h = d
    for m in range(1, max_iterations + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < floor:
            d = floor
        c = 1.0 + aa / c
        if abs(c) < floor:
            c = floor
        d = 1.0 / d
        h *= d * c

        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < floor:
            d = floor
        c = 1.0 + aa / c
        if abs(c) < floor:
            c = floor
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < epsilon:
            return h
    raise RuntimeError("incomplete-beta continued fraction did not converge")


def beta_cdf(x: float, alpha: float, beta: float) -> float:
    """Regularized incomplete beta I_x(alpha, beta)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    log_term = (
        math.lgamma(alpha + beta)
        - math.lgamma(alpha)
        - math.lgamma(beta)
        + alpha * math.log(x)
        + beta * math.log1p(-x)
    )
    term = math.exp(log_term)
    if x < (alpha + 1.0) / (alpha + beta + 2.0):
        return term * beta_continued_fraction(alpha, beta, x) / alpha
    return 1.0 - term * beta_continued_fraction(beta, alpha, 1.0 - x) / beta


def beta_ppf(probability: float, alpha: float, beta: float) -> float:
    """Invert the beta CDF by deterministic bisection."""
    if not 0.0 < probability < 1.0:
        raise ValueError("probability must be strictly between zero and one")
    lower, upper = 0.0, 1.0
    for _ in range(100):
        midpoint = (lower + upper) / 2.0
        if beta_cdf(midpoint, alpha, beta) < probability:
            lower = midpoint
        else:
            upper = midpoint
    return (lower + upper) / 2.0


def load_anchor() -> tuple[str, dict[str, int]]:
    """Apply the runtime-contract anchor rule to the processed DRC series."""
    with DATA_PATH.open(newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["date"] <= FORECAST_DATE]
    eligible = [
        row
        for row in rows
        if row["national_cumulative_confirmed_cases"]
        or row["national_cumulative_confirmed_deaths"]
    ]
    if not eligible:
        raise RuntimeError("no eligible DRC anchor row")
    anchor_date = max(row["date"] for row in eligible)
    values = {}
    for metric, column in {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }.items():
        candidates = [row for row in rows if row["date"] <= anchor_date and row[column]]
        latest = max(candidates, key=lambda row: row["date"])
        values[metric] = int(latest[column])
    return anchor_date, values


def transformed_quantile(
    quantity: str, probability: float, alpha: float, beta: float
) -> float:
    """Quantile of reporting rate or a decreasing monotone transform of it."""
    if quantity == "reporting_rate":
        return beta_ppf(probability, alpha, beta)
    rate = beta_ppf(1.0 - probability, alpha, beta)
    if quantity == "underreporting_rate":
        return 1.0 - rate
    if quantity == "underreporting_factor":
        return 1.0 / rate
    raise ValueError(f"unknown quantity: {quantity}")


def next_output_path() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    base = OUTPUT_DIR / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def build_rows(anchor_date: str) -> tuple[list[dict[str, str]], dict]:
    rows: list[dict[str, str]] = []
    raw: dict = {}
    for metric in ("cases", "deaths"):
        mean = MODEL[metric]["mean_reporting_rate"]
        concentration = MODEL[metric]["concentration"]
        alpha = mean * concentration
        beta = (1.0 - mean) * concentration
        raw[metric] = {"alpha": alpha, "beta": beta, "quantities": {}}
        for quantity in (
            "reporting_rate",
            "underreporting_rate",
            "underreporting_factor",
        ):
            values = {
                column: transformed_quantile(quantity, probability, alpha, beta)
                for column, probability in QUANTILE_COLUMNS
            }
            raw[metric]["quantities"][quantity] = values
            decimals = 2 if quantity == "underreporting_factor" else 3
            row = {
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date,
                "country": "DRC",
                "metric": metric,
                "quantity": quantity,
            }
            row.update({column: f"{values[column]:.{decimals}f}" for column, _ in QUANTILE_COLUMNS})
            rows.append(row)
    return rows, raw


def validate(rows: list[dict[str, str]], raw: dict) -> None:
    if len(rows) != 6:
        raise AssertionError("expected exactly six rows")
    ordered_columns = [column for column, _ in QUANTILE_COLUMNS]
    for row in rows:
        values = [float(row[column]) for column in ordered_columns]
        if values != sorted(values):
            raise AssertionError(f"quantile ordering failed for {row['metric']} {row['quantity']}")
        if row["quantity"] == "reporting_rate" and not all(0.0 < x <= 1.0 for x in values):
            raise AssertionError("reporting rate outside (0,1]")
        if row["quantity"] == "underreporting_rate" and not all(0.0 <= x < 1.0 for x in values):
            raise AssertionError("underreporting rate outside [0,1)")
        if row["quantity"] == "underreporting_factor" and not all(x >= 1.0 for x in values):
            raise AssertionError("underreporting factor below one")

    by_key = {(row["metric"], row["quantity"]): row for row in rows}
    reverse_columns = list(reversed(ordered_columns))
    for metric in ("cases", "deaths"):
        reporting = by_key[(metric, "reporting_rate")]
        under_rate = by_key[(metric, "underreporting_rate")]
        factor = by_key[(metric, "underreporting_factor")]
        for column, reverse_column in zip(ordered_columns, reverse_columns):
            r = float(reporting[reverse_column])
            u = float(under_rate[column])
            f = float(factor[column])
            if abs(u - (1.0 - r)) > 0.0011:
                raise AssertionError("rounded underreporting-rate transform failed")
            if abs(f - (1.0 / r)) > 0.016:
                raise AssertionError("rounded underreporting-factor transform failed")

        # Confirm stored raw values are also exact transforms of one beta law.
        raw_q = raw[metric]["quantities"]
        for column, reverse_column in zip(ordered_columns, reverse_columns):
            r = raw_q["reporting_rate"][reverse_column]
            if abs(raw_q["underreporting_rate"][column] - (1.0 - r)) > 1.0e-12:
                raise AssertionError("raw underreporting-rate transform failed")
            if abs(raw_q["underreporting_factor"][column] - (1.0 / r)) > 1.0e-12:
                raise AssertionError("raw underreporting-factor transform failed")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="exact output path; must not already exist")
    args = parser.parse_args()

    anchor_date, anchors = load_anchor()
    rows, raw = build_rows(anchor_date)
    validate(rows, raw)

    output_path = args.output if args.output else next_output_path()
    if output_path.exists():
        raise FileExistsError(f"refusing to overwrite {output_path}")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    medians = {
        metric: raw[metric]["quantities"]["reporting_rate"]["median"]
        for metric in ("cases", "deaths")
    }
    summary = {
        "forecast_date": FORECAST_DATE,
        "issue_time": ISSUE_TIME,
        "anchor_date": anchor_date,
        "anchor": anchors,
        "model": MODEL,
        "beta_shapes": {
            metric: {
                "alpha": raw[metric]["alpha"],
                "beta": raw[metric]["beta"],
            }
            for metric in ("cases", "deaths")
        },
        "median_reporting_rate": medians,
        "implied_true_totals_at_median": {
            metric: anchors[metric] / medians[metric]
            for metric in ("cases", "deaths")
        },
        "median_implied_cfr": (anchors["deaths"] / medians["deaths"])
        / (anchors["cases"] / medians["cases"]),
        "output": str(output_path),
        "validation": "passed",
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
