"""Produce the DRC permanent-confirmation-gap nowcast for 2026-09-29.

The code intentionally models eventual reporting, not notification delay.  All
current-outbreak counts are read from the frozen repository series.  The two
absolute reporting-rate medians and their logit-scale uncertainty are named
elicitation parameters below; their rationale is documented in the companion
reasoning note.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path
from statistics import NormalDist


FORECAST_DATE = "2026-09-29"
ISSUE_TIME = "2026-09-29T08:48:40Z"
COUNTRY = "DRC"
SERIES = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT = Path("forecasts/underreporting/2026-09-29_full.csv")

# Historical Bundibugyo CFR comparator: 30--50%; its midpoint is used only
# to calibrate relative case/death capture (not as an infection-fatality rate).
HISTORICAL_CFR_LOW = 0.30
HISTORICAL_CFR_HIGH = 0.50
HISTORICAL_CFR_MIDPOINT = (HISTORICAL_CFR_LOW + HISTORICAL_CFR_HIGH) / 2

# Absolute coverage elicitation.  Death capture is centered above case capture
# because deaths are more likely to be noticed, but insecurity/access gaps and
# no community-death denominator preclude a high-certainty assumption.
DEATH_REPORTING_MEDIAN = 0.640
CASE_LOGIT_SD = 1.000
DEATH_LOGIT_SD = 1.050

PERCENTILES = [i / 100 for i in range(5, 100, 5)]
QUANTILE_COLUMNS = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median",
    "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity", *QUANTILE_COLUMNS]


def logistic(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def logit(p: float) -> float:
    return math.log(p / (1.0 - p))


def latest_anchor() -> tuple[str, int, int, int]:
    """Latest date with either count, carrying each metric to that date."""
    rows = []
    with SERIES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["nom"] == COUNTRY and row["date"] <= FORECAST_DATE:
                rows.append(row)
    if not rows:
        raise ValueError("No eligible DRC rows")
    anchor_row = max(
        (row for row in rows if row["national_cumulative_confirmed_cases"] or row["national_cumulative_confirmed_deaths"]),
        key=lambda row: row["date"],
    )
    anchor_date = anchor_row["date"]
    case = death = isolation = None
    for row in rows:
        if row["date"] <= anchor_date:
            if row["national_cumulative_confirmed_cases"]:
                case = int(row["national_cumulative_confirmed_cases"])
            if row["national_cumulative_confirmed_deaths"]:
                death = int(row["national_cumulative_confirmed_deaths"])
            if row["national_suspected_cases_in_isolation"]:
                isolation = int(row["national_suspected_cases_in_isolation"])
    if None in (case, death, isolation):
        raise ValueError("Anchor lacks a carried-forward count needed for the model")
    return anchor_date, case, death, isolation


def reporting_quantiles(median: float, logit_sd: float) -> list[float]:
    normal = NormalDist()
    return [logistic(logit(median) + logit_sd * normal.inv_cdf(p)) for p in PERCENTILES]


def formatted(values: list[float], decimals: int) -> list[str]:
    return [f"{value:.{decimals}f}" for value in values]


def run() -> None:
    anchor_date, cases, deaths, isolation = latest_anchor()
    observed_cfr = deaths / cases
    # Named arithmetic judgment: choose death median then impose the CFR-based
    # relative reporting ratio, r_case/r_death = comparator/observed CFR.
    relative_case_to_death_capture = HISTORICAL_CFR_MIDPOINT / observed_cfr
    case_median = DEATH_REPORTING_MEDIAN * relative_case_to_death_capture
    if not 0 < case_median <= 1:
        raise ValueError("Invalid CFR-calibrated case reporting median")

    model = {
        "cases": (case_median, CASE_LOGIT_SD),
        "deaths": (DEATH_REPORTING_MEDIAN, DEATH_LOGIT_SD),
    }
    rows = []
    for metric, (median, logit_sd) in model.items():
        reporting = reporting_quantiles(median, logit_sd)
        underreporting = [1.0 - reporting[-i - 1] for i in range(len(reporting))]
        factor = [1.0 / reporting[-i - 1] for i in range(len(reporting))]
        for quantity, values, decimals in (
            ("reporting_rate", reporting, 3),
            ("underreporting_rate", underreporting, 3),
            ("underreporting_factor", factor, 2),
        ):
            rows.append([FORECAST_DATE, anchor_date, COUNTRY, metric, quantity, *formatted(values, decimals)])

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        writer.writerows(rows)

    # Audit trace printed for the reasoning note / command log.
    print(f"anchor={anchor_date}; cases={cases}; deaths={deaths}; isolation={isolation}")
    print(f"observed_cfr={observed_cfr:.9f}; relative_capture={relative_case_to_death_capture:.9f}")
    print(f"case_median={case_median:.9f}; death_median={DEATH_REPORTING_MEDIAN:.9f}")
    print(f"corrected_cfr={observed_cfr * case_median / DEATH_REPORTING_MEDIAN:.9f}")
    print(f"case_corrected_total={cases / case_median:.3f}; death_corrected_total={deaths / DEATH_REPORTING_MEDIAN:.3f}")


if __name__ == "__main__":
    run()
