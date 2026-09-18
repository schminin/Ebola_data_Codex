"""Build the 2026-07-28 reported-count forecast (standard library only).

The DRC component is a correlated Monte Carlo reporting-scale model.  The
same latent Normal draw affects each weekly increment so that a quantile path
is internally coherent and percentile-level cumulative values can be summed.
Uganda is an explicit zero/limited/resurgence scenario mixture.
"""

from __future__ import annotations

import csv
import math
import random
from datetime import date as Date
from pathlib import Path


ISSUE = "2026-07-28"
OUT = Path("forecasts/numbers/2026-07-28_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
HORIZONS = [("+1", "2026-08-02"), ("+2", "2026-08-09"),
            ("+3", "2026-08-16"), ("+4", "2026-08-23")]
QS = [(0.05, "lo90"), (0.25, "lo50"), (0.50, "median"),
      (0.75, "hi50"), (0.95, "hi90")]


def quantiles(draws: list[int]) -> dict[str, int]:
    """Nearest-rank empirical quantiles, deterministic after the fixed seed."""
    s = sorted(draws)
    return {label: s[math.ceil(p * len(s)) - 1] for p, label in QS}


def make_drc() -> dict[str, list[dict[str, int]]]:
    # Backlog-adjusted weekly reported case centres, from the recent underlying
    # weekly pace rather than treating the 22 July 369-case revision as incidence.
    case_centres = [600, 700, 850, 1050]
    case_sigmas = [0.46, 0.56, 0.66, 0.76]
    n = 100_001
    rng = random.Random(20260728)
    z = [rng.gauss(0.0, 1.0) for _ in range(n)]
    cases = [[round(m * math.exp(s * x)) for x in z]
             for m, s in zip(case_centres, case_sigmas)]

    # Death reports are one weekly reporting interval behind case reports.  The
    # first interval uses the observed 18--25 July case increment (856); later
    # intervals use the preceding modelled case centre.  The smooth 45--55%
    # CFR draw spans the anchor/recent reported ratios without claiming a fixed
    # biological CFR.  It shares Z with cases, preserving joint coherence.
    lagged_case_centres = [856, 600, 700, 850]
    # The already observed 18--25 July cohort is less uncertain than future
    # cohorts, so its reporting-scale standard deviation is smaller.  This
    # also avoids treating a completed count as an equally uncertain forecast.
    lagged_case_sigmas = [0.25, 0.46, 0.56, 0.66]
    deaths = [
        [round(m * math.exp(s * x) * (0.50 + 0.05 * math.tanh(x))) for x in z]
        for m, s in zip(lagged_case_centres, lagged_case_sigmas)
    ]
    return {
        "cases": [quantiles(x) for x in cases],
        "deaths": [quantiles(x) for x in deaths],
    }


def make_uganda() -> dict[str, list[dict[str, int]]]:
    # 72% no further reports, 22% limited linked reports, 6% recurrence/resurgence.
    # The fixed grid is a 100,000-draw Monte Carlo representation of that mixture.
    scenarios = [
        (72_000, [0, 0, 0, 0], [0, 0, 0, 0]),
        (22_000, [1, 1, 2, 3], [0, 0, 0, 1]),
        (6_000, [3, 5, 8, 12], [1, 2, 3, 5]),
    ]
    case_draws = [[] for _ in range(4)]
    death_draws = [[] for _ in range(4)]
    for weight, case_path, death_path in scenarios:
        for h in range(4):
            case_draws[h].extend([case_path[h]] * weight)
            death_draws[h].extend([death_path[h]] * weight)
    return {
        "cases": [quantiles(x) for x in case_draws],
        "deaths": [quantiles(x) for x in death_draws],
    }


def rows_for_country(country: str, anchor_date: str, anchors: dict[str, int],
                     forecast: dict[str, list[dict[str, int]]]) -> list[dict[str, object]]:
    result = []
    for metric in ("cases", "deaths"):
        cumulative = {label: anchors[metric] for _, label in QS}
        new_rows, cumulative_rows = [], []
        for h, ((horizon, date), values) in enumerate(zip(HORIZONS, forecast[metric])):
            days = (Date.fromisoformat(date) - Date.fromisoformat(anchor_date)).days
            base = {
                "forecast_date": ISSUE, "anchor_date": anchor_date,
                "days_from_anchor": days, "country": country, "metric": metric,
                "horizon": horizon, "horizon_date": date,
            }
            new_rows.append({**base, "type": "new", **values})
            for _, label in QS:
                cumulative[label] += values[label]
            cumulative_rows.append({**base, "type": "cumulative", **cumulative})
        # Required ordering: one country x metric x type x horizon block.
        result.extend(new_rows)
        result.extend(cumulative_rows)
    return result


def validate(rows: list[dict[str, object]]) -> None:
    assert len(rows) == 32
    assert set(rows[0]) == set(FIELDS)
    for row in rows:
        values = [int(row[x]) for x in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert min(values) >= 0 and values == sorted(values), row
    for country, anchor_cases, anchor_deaths in (("DRC", 3200, 1405), ("Uganda", 20, 2)):
        for metric, anchor in (("cases", anchor_cases), ("deaths", anchor_deaths)):
            new = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
            cum = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
            assert len(new) == len(cum) == 4
            running = {label: anchor for _, label in QS}
            prior_width = -1
            for nr, cr in zip(new, cum):
                for _, label in QS:
                    running[label] += int(nr[label])
                    assert int(cr[label]) == running[label] >= anchor
                width = int(cr["hi90"]) - int(cr["lo90"])
                assert width >= prior_width
                prior_width = width
            new_widths = [int(r["hi90"]) - int(r["lo90"]) for r in new]
            assert new_widths == sorted(new_widths)
            assert [r["horizon_date"] for r in cum] == [x[1] for x in HORIZONS]


def main() -> None:
    rows = []
    rows += rows_for_country("DRC", "2026-07-25", {"cases": 3200, "deaths": 1405}, make_drc())
    rows += rows_for_country("Uganda", "2026-07-21", {"cases": 20, "deaths": 2}, make_uganda())
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
