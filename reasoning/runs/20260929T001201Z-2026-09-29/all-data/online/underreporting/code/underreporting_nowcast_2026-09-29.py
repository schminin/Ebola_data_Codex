"""Generate the 2026-09-29 DRC permanent-underreporting nowcast.

This is deliberately an ascertainment model, not a reporting-delay nowcast.
The judgemental distributions below describe the eventual probability that an
event on or before the anchor will ever appear as confirmed.  They are stored
as elicited inverse-CDF knots so the published uncertainty intervals are
reproducible and monotone without pretending the operational indicators are
independent measurements.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path


FORECAST_DATE = "2026-09-29"
INPUT = Path("data/processed/DRC_numerical_data_daily.csv")
OUTDIR = Path("forecasts/underreporting")

# Named evidence-to-prior judgments.  WHO's 12-August all-source estimate was
# 3--4 times reported infections; its geometric midpoint is 1/sqrt(12).
CASE_WHO_FACTOR_LOW = 3.0
CASE_WHO_FACTOR_HIGH = 4.0
CASE_WHO_RATE_MIDPOINT = 1 / math.sqrt(CASE_WHO_FACTOR_LOW * CASE_WHO_FACTOR_HIGH)
# Incomplete contact lists/follow-up, access insecurity and weak community
# reporting are correlated signals.  Apply one net adjustment, not a product.
CASE_CURRENT_GAP_ADJUSTMENT = 0.260 - CASE_WHO_RATE_MIDPOINT

# Fatal events are relatively more visible than non-fatal cases.  Recent
# community-death assessment gaps prevent treating that advantage as complete.
DEATH_VISIBILITY_BASE_RATE = 0.550
DEATH_ASSESSMENT_GAP_ADJUSTMENT = -0.140

# (CDF probability, reporting rate).  The p05/p25/p50/p75/p95 knots are the
# elicited combined distributions.  Endpoints only define the extreme tails.
REPORTING_KNOTS = {
    "cases": [
        (0.00, 0.080), (0.05, 0.115), (0.25, 0.185),
        (0.50, CASE_WHO_RATE_MIDPOINT + CASE_CURRENT_GAP_ADJUSTMENT),
        (0.75, 0.335), (0.95, 0.440), (1.00, 0.540),
    ],
    "deaths": [
        (0.00, 0.120), (0.05, 0.170), (0.25, 0.275),
        (0.50, DEATH_VISIBILITY_BASE_RATE + DEATH_ASSESSMENT_GAP_ADJUSTMENT),
        (0.75, 0.545), (0.95, 0.680), (1.00, 0.800),
    ],
}

# Required central-interval endpoints in increasing percentile order.
PERCENTILES = [
    0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
    0.50,
    0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95,
]
HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median",
    "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]


def inverse_cdf(knots: list[tuple[float, float]], p: float) -> float:
    """Piecewise-linear elicited inverse CDF."""
    for (p0, x0), (p1, x1) in zip(knots, knots[1:]):
        if p0 <= p <= p1:
            return x0 + (p - p0) * (x1 - x0) / (p1 - p0)
    raise ValueError(f"percentile outside knots: {p}")


def latest_anchor() -> tuple[str, dict[str, int]]:
    """Return latest dated row with either reported cumulative value."""
    latest: dict[str, str] | None = None
    with INPUT.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["nom"] != "DRC":
                continue
            if row["national_cumulative_confirmed_cases"] or row["national_cumulative_confirmed_deaths"]:
                if latest is None or row["date"] > latest["date"]:
                    latest = row
    if latest is None:
        raise RuntimeError("No DRC cumulative case/death anchor in input series")
    values = {}
    for metric, column in {
        "cases": "national_cumulative_confirmed_cases",
        "deaths": "national_cumulative_confirmed_deaths",
    }.items():
        if not latest[column]:
            raise RuntimeError(f"Anchor has no {metric} value")
        values[metric] = int(latest[column])
    return latest["date"], values


def next_output_path() -> Path:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    plain = OUTDIR / f"{FORECAST_DATE}_full.csv"
    if not plain.exists():
        return plain
    version = 2
    while (OUTDIR / f"{FORECAST_DATE}_full_v{version}.csv").exists():
        version += 1
    return OUTDIR / f"{FORECAST_DATE}_full_v{version}.csv"


def ordered(values: list[float]) -> bool:
    return all(a <= b for a, b in zip(values, values[1:]))


def main() -> None:
    anchor_date, anchors = latest_anchor()
    rows: list[dict[str, str]] = []
    unrounded: dict[str, dict[str, list[float]]] = {}

    for metric, knots in REPORTING_KNOTS.items():
        rate = [inverse_cdf(knots, p) for p in PERCENTILES]
        under = [1 - inverse_cdf(knots, 1 - p) for p in PERCENTILES]
        factor = [1 / inverse_cdf(knots, 1 - p) for p in PERCENTILES]
        assert ordered(rate) and ordered(under) and ordered(factor)
        assert all(0 < value <= 1 for value in rate)
        assert all(0 <= value < 1 for value in under)
        assert all(value >= 1 for value in factor)
        for r, u, f in zip(rate, reversed(under), reversed(factor)):
            assert abs(u - (1 - r)) < 1e-12
            assert abs(f - 1 / r) < 1e-12
        unrounded[metric] = {"reporting_rate": rate, "underreporting_rate": under,
                             "underreporting_factor": factor}

        for quantity, values in unrounded[metric].items():
            decimals = 2 if quantity == "underreporting_factor" else 3
            formatted = [f"{value:.{decimals}f}" for value in values]
            row = dict(zip(HEADER[5:], formatted))
            row.update({
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date,
                "country": "DRC",
                "metric": metric,
                "quantity": quantity,
            })
            rows.append(row)

    output = next_output_path()
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    assert len(rows) == 6
    print(f"output={output}")
    print(f"anchor_date={anchor_date}; cases={anchors['cases']}; deaths={anchors['deaths']}")
    print(f"observed_confirmed_cfr={anchors['deaths'] / anchors['cases']:.6f}")
    for metric in ("cases", "deaths"):
        rate = unrounded[metric]["reporting_rate"]
        print(f"{metric}: r_p05={rate[0]:.6f}; r_p50={rate[9]:.6f}; r_p95={rate[-1]:.6f}; "
              f"corrected_median={anchors[metric] / rate[9]:.2f}")


if __name__ == "__main__":
    main()
