#!/usr/bin/env python3
"""Generate the 2026-10-06 DRC permanent-underreporting nowcast.

The model is intentionally small and auditable.  Each metric's probability of
eventual confirmation is represented by an elicited Beta distribution.  The
script reads the anchor from the frozen processed series, evaluates all needed
quantiles with standard-library numerical routines, applies the requested
monotone transforms, writes the CSV, and validates its structure and values.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


FORECAST_DATE = "2026-10-06"
ISSUE_TIME = "2026-10-06T14:39:38Z"
COUNTRY = "DRC"
INPUT_CSV = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/underreporting")

# Judgment parameters.  These are evidence-weighted uncertainty distributions,
# not pseudo-counts.  The mean sets the center; concentration controls spread.
# Relative to the 2026-09-29 prior, each mean is 0.01 lower because newer
# repository evidence shows weaker contact monitoring / community alerting and
# continued death-ascertainment refusals.  Concentrations are unchanged because
# there is still no national capture denominator.
MODEL = {
    "cases": {"mean_reporting_rate": 0.42, "concentration": 9.0},
    "deaths": {"mean_reporting_rate": 0.52, "concentration": 8.0},
}

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
    "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
    "hi70", "hi80", "hi90",
]

# Output columns correspond to p05, p10, ..., p45, p50, p55, ..., p95.
PROBABILITIES = [i / 100 for i in range(5, 100, 5)]


def beta_continued_fraction(a: float, b: float, x: float) -> float:
    """Continued fraction used by the regularized incomplete beta function."""
    max_iterations = 300
    epsilon = 3.0e-14
    tiny = 1.0e-300
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < tiny:
        d = tiny
    d = 1.0 / d
    h = d
    for m in range(1, max_iterations + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < tiny:
            d = tiny
        c = 1.0 + aa / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < epsilon:
            return h
    raise RuntimeError("incomplete-beta continued fraction did not converge")


def regularized_incomplete_beta(x: float, a: float, b: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    log_front = (
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log1p(-x)
    )
    front = math.exp(log_front)
    if x < (a + 1.0) / (a + b + 2.0):
        return front * beta_continued_fraction(a, b, x) / a
    return 1.0 - front * beta_continued_fraction(b, a, 1.0 - x) / b


def beta_ppf(probability: float, alpha: float, beta: float) -> float:
    """Invert a Beta CDF by bisection to substantially beyond export precision."""
    low, high = 0.0, 1.0
    for _ in range(100):
        midpoint = (low + high) / 2.0
        if regularized_incomplete_beta(midpoint, alpha, beta) < probability:
            low = midpoint
        else:
            high = midpoint
    return (low + high) / 2.0


def read_anchor() -> tuple[str, dict[str, int], dict[str, str]]:
    cutoff_date = ISSUE_TIME[:10]
    with INPUT_CSV.open(newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["date"] <= cutoff_date]
    eligible = [
        row for row in rows
        if row["national_cumulative_confirmed_cases"]
        or row["national_cumulative_confirmed_deaths"]
    ]
    if not eligible:
        raise ValueError("No eligible anchor row at or before the issue time")
    anchor_date = max(row["date"] for row in eligible)
    columns = {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }
    anchors: dict[str, int] = {}
    source_dates: dict[str, str] = {}
    for metric, column in columns.items():
        candidates = [row for row in rows if row["date"] <= anchor_date and row[column]]
        latest = max(candidates, key=lambda row: row["date"])
        anchors[metric] = int(float(latest[column]))
        source_dates[metric] = latest["date"]
    return anchor_date, anchors, source_dates


def next_output_path() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    base = OUTPUT_DIR / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while (OUTPUT_DIR / f"{FORECAST_DATE}_full_v{version}.csv").exists():
        version += 1
    return OUTPUT_DIR / f"{FORECAST_DATE}_full_v{version}.csv"


def format_values(quantity: str, values: list[float]) -> list[str]:
    digits = 2 if quantity == "underreporting_factor" else 3
    return [f"{value:.{digits}f}" for value in values]


def build_rows(anchor_date: str) -> tuple[list[dict[str, str]], dict[str, dict[str, object]]]:
    rows: list[dict[str, str]] = []
    diagnostics: dict[str, dict[str, object]] = {}
    value_columns = HEADER[5:]
    for metric, parameters in MODEL.items():
        mean = parameters["mean_reporting_rate"]
        concentration = parameters["concentration"]
        alpha = mean * concentration
        beta = (1.0 - mean) * concentration
        reporting = [beta_ppf(p, alpha, beta) for p in PROBABILITIES]
        underreporting = [1.0 - beta_ppf(1.0 - p, alpha, beta) for p in PROBABILITIES]
        factor = [1.0 / beta_ppf(1.0 - p, alpha, beta) for p in PROBABILITIES]
        quantities = {
            "reporting_rate": reporting,
            "underreporting_rate": underreporting,
            "underreporting_factor": factor,
        }
        diagnostics[metric] = {
            "mean": mean, "concentration": concentration,
            "alpha": alpha, "beta": beta, "quantities": quantities,
        }
        for quantity, values in quantities.items():
            formatted = format_values(quantity, values)
            row = {
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date,
                "country": COUNTRY,
                "metric": metric,
                "quantity": quantity,
            }
            row.update(dict(zip(value_columns, formatted)))
            rows.append(row)
    return rows, diagnostics


def validate(rows: list[dict[str, str]], diagnostics: dict[str, dict[str, object]]) -> None:
    assert len(rows) == 6
    assert list(rows[0]) == HEADER
    value_columns = HEADER[5:]
    for row in rows:
        values = [float(row[column]) for column in value_columns]
        assert all(left <= right for left, right in zip(values, values[1:])), row
        if row["quantity"] == "reporting_rate":
            assert all(0.0 < value <= 1.0 for value in values)
        elif row["quantity"] == "underreporting_rate":
            assert all(0.0 <= value < 1.0 for value in values)
        else:
            assert all(value >= 1.0 for value in values)

    # Verify exact transforms before rounding at every percentile.
    for metric in MODEL:
        quantities = diagnostics[metric]["quantities"]
        reporting = quantities["reporting_rate"]
        underreporting = quantities["underreporting_rate"]
        factor = quantities["underreporting_factor"]
        for index in range(len(PROBABILITIES)):
            reverse = len(PROBABILITIES) - 1 - index
            assert abs(underreporting[index] - (1.0 - reporting[reverse])) < 1e-12
            assert abs(factor[index] - (1.0 / reporting[reverse])) < 1e-12

    # Verify exported transforms within the maximum possible combined rounding.
    lookup = {(row["metric"], row["quantity"]): row for row in rows}
    for metric in MODEL:
        rr = lookup[(metric, "reporting_rate")]
        ur = lookup[(metric, "underreporting_rate")]
        uf = lookup[(metric, "underreporting_factor")]
        for index, column in enumerate(value_columns):
            reverse_column = value_columns[len(value_columns) - 1 - index]
            assert abs(float(ur[column]) - (1.0 - float(rr[reverse_column]))) <= 0.0011
            rounded_reporting = float(rr[reverse_column])
            # Factor has 0.005 export error; using a three-decimal exported rate
            # adds at most approximately 0.0005/r^2 under reciprocation.
            reciprocal_tolerance = 0.0051 + 0.00051 / (rounded_reporting ** 2)
            assert abs(float(uf[column]) - (1.0 / rounded_reporting)) <= reciprocal_tolerance


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="Explicit output path (for validation/reproduction)")
    args = parser.parse_args()
    anchor_date, anchors, source_dates = read_anchor()
    rows, diagnostics = build_rows(anchor_date)
    validate(rows, diagnostics)
    output = args.output or next_output_path()
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"output={output}")
    print(f"anchor_date={anchor_date}; anchors={anchors}; source_dates={source_dates}")
    for metric, diagnostic in diagnostics.items():
        q = diagnostic["quantities"]
        print(
            f"{metric}: alpha={diagnostic['alpha']:.6f}, beta={diagnostic['beta']:.6f}; "
            f"reporting p05/p50/p95={q['reporting_rate'][0]:.6f}/"
            f"{q['reporting_rate'][9]:.6f}/{q['reporting_rate'][18]:.6f}; "
            f"factor p05/p50/p95={q['underreporting_factor'][0]:.6f}/"
            f"{q['underreporting_factor'][9]:.6f}/{q['underreporting_factor'][18]:.6f}"
        )


if __name__ == "__main__":
    main()
