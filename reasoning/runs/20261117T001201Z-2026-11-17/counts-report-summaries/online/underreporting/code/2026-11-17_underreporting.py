#!/usr/bin/env python3
"""Generate the 2026-11-17 DRC permanent-underreporting nowcast.

Only standard-library modules are used. Judgment calls are explicit in PARAMETERS;
all CSV cells are calculated from the resulting beta reporting-rate distributions.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
from datetime import date, datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PRIOR_CSV_PATH = ROOT / "prior_forecasts/underreporting/2026-11-10_full.csv"
FORECAST_DATE = date.fromisoformat("2026-11-17")
CUTOFF = datetime.fromisoformat("2026-11-17T00:37:04+00:00")

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]

# Each signal adjustment is an absolute change in the mean eventual reporting
# rate from the mounted 2026-11-10 distribution. Concentration k controls width
# and is not treated as an effective sample size.
PARAMETERS = {
    "cases": {
        "prior_mean": 0.41,
        "prior_concentration": 8.0,
        "signal_mean_changes": {
            "cfr_and_outcome_timing": 0.000,
            "partial_contact_followup_recovery": 0.005,
            "missing_provincial_reporting_and_active_finding_constraints": -0.005,
            "insecurity_access_and_trust_barriers": -0.005,
            "local_service_restoration_and_engagement": 0.005,
        },
        "concentration_change": 0.0,
    },
    "deaths": {
        "prior_mean": 0.51,
        "prior_concentration": 7.0,
        "signal_mean_changes": {
            "cfr_and_outcome_timing": 0.000,
            "higher_community_death_share_and_multisite_burial_failures": -0.015,
            "local_service_restoration_and_burial_support": 0.005,
        },
        "concentration_change": -0.5,
    },
}

# Column quantiles for the displayed central intervals.
COLUMN_PROBABILITIES = {
    **{f"lo{width}": 0.5 - width / 200 for width in range(90, 0, -10)},
    "median": 0.5,
    **{f"hi{width}": 0.5 + width / 200 for width in range(10, 100, 10)},
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_anchor() -> tuple[date, dict[str, int], dict[str, str]]:
    eligible = []
    with DATA_PATH.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            row_date = date.fromisoformat(row["date"])
            if row_date <= CUTOFF.date() and (
                row["national_cumulative_confirmed_cases"]
                or row["national_cumulative_confirmed_deaths"]
            ):
                eligible.append((row_date, row))
    if not eligible:
        raise RuntimeError("No eligible anchor row")
    anchor_date, anchor_row = max(eligible, key=lambda item: item[0])

    field_by_metric = {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }
    anchors = {}
    for metric, field in field_by_metric.items():
        candidates = [
            (row_date, row[field]) for row_date, row in eligible
            if row_date <= anchor_date and row[field]
        ]
        anchors[metric] = int(max(candidates, key=lambda item: item[0])[1])
    return anchor_date, anchors, anchor_row


def beta_continued_fraction(a: float, b: float, x: float) -> float:
    """Continued fraction for the incomplete beta (Numerical Recipes form)."""
    max_iterations = 300
    epsilon = 3e-14
    fpmin = 1e-300
    qab = a + b
    qap = a + 1.0
    qam = a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    result = d
    for m in range(1, max_iterations + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        result *= d * c

        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < fpmin:
            d = fpmin
        c = 1.0 + aa / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        result *= delta
        if abs(delta - 1.0) < epsilon:
            return result
    raise RuntimeError("Incomplete-beta continued fraction did not converge")


def regularized_beta(x: float, a: float, b: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    front = math.exp(
        math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
        + a * math.log(x) + b * math.log1p(-x)
    )
    if x < (a + 1.0) / (a + b + 2.0):
        return front * beta_continued_fraction(a, b, x) / a
    return 1.0 - front * beta_continued_fraction(b, a, 1.0 - x) / b


def beta_quantile(probability: float, a: float, b: float) -> float:
    low, high = 0.0, 1.0
    for _ in range(160):
        middle = (low + high) / 2.0
        if regularized_beta(middle, a, b) < probability:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


def model_parameters(metric: str) -> dict[str, float]:
    spec = PARAMETERS[metric]
    mean = spec["prior_mean"] + sum(spec["signal_mean_changes"].values())
    concentration = spec["prior_concentration"] + spec["concentration_change"]
    if not 0.0 < mean < 1.0 or concentration <= 0.0:
        raise ValueError(f"Invalid model parameters for {metric}")
    return {
        "mean": mean,
        "concentration": concentration,
        "alpha": mean * concentration,
        "beta": (1.0 - mean) * concentration,
    }


def transformed_quantile(quantity: str, p: float, a: float, b: float) -> float:
    if quantity == "reporting_rate":
        return beta_quantile(p, a, b)
    reporting_complement_quantile = beta_quantile(1.0 - p, a, b)
    if quantity == "underreporting_rate":
        return 1.0 - reporting_complement_quantile
    if quantity == "underreporting_factor":
        return 1.0 / reporting_complement_quantile
    raise ValueError(quantity)


def next_output_paths() -> tuple[Path, Path]:
    output_dir = ROOT / "forecasts/underreporting"
    audit_dir = ROOT / "reasoning/code"
    for version in range(1, 100):
        suffix = "" if version == 1 else f"_v{version}"
        csv_path = output_dir / f"{FORECAST_DATE.isoformat()}_full{suffix}.csv"
        audit_path = audit_dir / f"{FORECAST_DATE.isoformat()}_underreporting-audit{suffix}.json"
        if not csv_path.exists() and not audit_path.exists():
            return csv_path, audit_path
    raise RuntimeError("No free version suffix")


def main() -> None:
    anchor_date, anchors, anchor_row = read_anchor()
    csv_path, audit_path = next_output_paths()
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    audit_path.parent.mkdir(parents=True, exist_ok=True)

    quantities = ("reporting_rate", "underreporting_rate", "underreporting_factor")
    rows = []
    audit_rows = []
    models = {}
    for metric in ("cases", "deaths"):
        model = model_parameters(metric)
        models[metric] = model
        base_quantiles = {
            f"p{int(p * 100):02d}": beta_quantile(p, model["alpha"], model["beta"])
            for p in (i / 100 for i in range(5, 100, 5))
        }
        model["reporting_rate_quantiles"] = base_quantiles
        for quantity in quantities:
            full_precision = {
                column: transformed_quantile(
                    quantity, probability, model["alpha"], model["beta"]
                )
                for column, probability in COLUMN_PROBABILITIES.items()
            }
            decimals = 2 if quantity == "underreporting_factor" else 3
            formatted = {key: f"{value:.{decimals}f}" for key, value in full_precision.items()}
            row = {
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "country": "DRC",
                "metric": metric,
                "quantity": quantity,
                **formatted,
            }
            rows.append(row)
            audit_rows.append({
                "metric": metric,
                "quantity": quantity,
                "full_precision": full_precision,
                "formatted": formatted,
            })

    with csv_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    implied_totals = {}
    for metric in ("cases", "deaths"):
        model = models[metric]
        q05 = beta_quantile(0.05, model["alpha"], model["beta"])
        q50 = beta_quantile(0.50, model["alpha"], model["beta"])
        q95 = beta_quantile(0.95, model["alpha"], model["beta"])
        implied_totals[metric] = {
            "median": anchors[metric] / q50,
            "lo90": anchors[metric] / q95,
            "hi90": anchors[metric] / q05,
            "late_completion_multiplier": 1.0,
        }

    prior_hash = sha256(PRIOR_CSV_PATH) if PRIOR_CSV_PATH.exists() else None
    audit = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "cutoff": CUTOFF.astimezone(timezone.utc).isoformat().replace("+00:00", "Z"),
        "anchor_date": anchor_date.isoformat(),
        "anchors": anchors,
        "anchor_row": anchor_row,
        "input_files": {
            str(DATA_PATH.relative_to(ROOT)): sha256(DATA_PATH),
            str(PRIOR_CSV_PATH.relative_to(ROOT)): prior_hash,
        },
        "parameters": PARAMETERS,
        "models": models,
        "column_probabilities": COLUMN_PROBABILITIES,
        "observed_arithmetic": {
            "confirmed_cfr": anchors["deaths"] / anchors["cases"],
            "unresolved_confirmed_cases": (
                anchors["cases"] - anchors["deaths"]
                - int(anchor_row["national_cumulative_recovered_cases"])
            ),
            "unresolved_share": (
                anchors["cases"] - anchors["deaths"]
                - int(anchor_row["national_cumulative_recovered_cases"])
            ) / anchors["cases"],
        },
        "implied_corrected_totals_context_only": implied_totals,
        "rows": audit_rows,
        "csv_path": str(csv_path.relative_to(ROOT)),
    }
    with audit_path.open("w", encoding="utf-8") as stream:
        json.dump(audit, stream, indent=2, sort_keys=True)
        stream.write("\n")

    print(csv_path.relative_to(ROOT))
    print(audit_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
