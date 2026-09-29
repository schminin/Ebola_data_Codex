#!/usr/bin/env python3
"""Generate the DRC turning-point probability artifact for 2026-09-29.

The model is an explicit, transparent scenario mixture.  It uses only the
repository's DRC cumulative confirmed-case and confirmed-death series for
current numerical inputs.  It converts recent seven-day deceleration and
documented public-health context into a probability mass for endpoint regimes;
it does not forecast count levels.
"""

from __future__ import annotations

import csv
import math
from datetime import date, datetime, timedelta
from pathlib import Path


# Pipeline runtime contract.  These are deliberately explicit parameters.
FORECAST_DATE = date(2026, 9, 29)
ISSUE_TIME = datetime.fromisoformat("2026-09-29T08:48:40+00:00")
COUNTRY = "DRC"
DATA_PATH = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/turning_points")

# Named judgment parameters.  Each is on a 0--1 scale unless noted.
# trend_turn_signal reflects the local-series deceleration plus the WHO
# 25-Sep summary that the national seven-day average declined after an early-
# September resurgence.  It is context, not a substitute for the counts.
PARAMETERS = {
    "trend_turn_signal": {"cases": 0.70, "deaths": 0.65},
    # Ongoing geographic expansion, heterogeneous provincial trajectories,
    # and renewed activity in some areas preserve a rebound possibility.
    "reacceleration_signal": {"cases": 0.45, "deaths": 0.40},
    "geographic_expansion_signal": 0.80,
    # Reporting reconciliation, delayed entry, access and community-death
    # ascertainment can create either apparent turns or rebounds.  Deaths get
    # more uncertainty because a recent death date is missing and backfill is
    # explicitly documented in local summaries.
    "reporting_uncertainty": {"cases": 0.35, "deaths": 0.50},
    # Death endpoint probabilities are shifted later because deaths are a
    # separate reported series and may lag case-curve changes.
    "death_lag_effect": {"+1": -0.18, "+2": -0.10, "+3": -0.04, "+4": 0.00},
    # Endpoint snapshots are not cumulative hazards.  This non-monotone
    # adjustment permits a temporary turn to revert at a later snapshot.
    "endpoint_effect": {"+1": 0.00, "+2": 0.15, "+3": 0.06, "+4": 0.18},
    "change_intercept": -0.65,
    "change_deceleration_weight": 0.80,
    "change_turn_weight": 0.60,
    "change_reporting_weight": 0.50,
    # Mixture logits within the substantial-change mass.
    "plateau_intercept": 0.40,
    "plateau_deceleration_weight": 1.20,
    "plateau_reporting_weight": 0.20,
    "peak_intercept": -0.25,
    "peak_deceleration_weight": 1.00,
    "peak_turn_weight": 0.80,
    "peak_horizon_weight": 0.15,
    "reaccel_intercept": -0.75,
    "reaccel_signal_weight": 1.00,
    "reaccel_reporting_weight": 0.40,
    "reaccel_geography_weight": 0.10,
}


def clamp(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def softmax(scores: dict[str, float]) -> dict[str, float]:
    m = max(scores.values())
    exps = {k: math.exp(v - m) for k, v in scores.items()}
    total = sum(exps.values())
    return {k: v / total for k, v in exps.items()}


def read_series() -> list[dict]:
    with DATA_PATH.open(newline="") as f:
        rows = []
        for row in csv.DictReader(f):
            d = date.fromisoformat(row["date"])
            if d <= FORECAST_DATE:
                rows.append(
                    {
                        "date": d,
                        "cases": int(row["national_cumulative_confirmed_cases"])
                        if row["national_cumulative_confirmed_cases"]
                        else None,
                        "deaths": int(row["national_cumulative_confirmed_deaths"])
                        if row["national_cumulative_confirmed_deaths"]
                        else None,
                    }
                )
    if not rows:
        raise RuntimeError("No DRC rows before forecast date")
    return sorted(rows, key=lambda r: r["date"])


def latest_anchor(rows: list[dict]) -> date:
    eligible = [r["date"] for r in rows if r["cases"] is not None or r["deaths"] is not None]
    return max(eligible)


def lookup(rows: list[dict], metric: str) -> dict[date, int]:
    return {r["date"]: r[metric] for r in rows if r[metric] is not None}


def diagnostics(values: dict[date, int], anchor: date) -> dict[str, float | int | date]:
    def val(d: date) -> int:
        if d not in values:
            raise RuntimeError(f"Missing {d} in reference series")
        return values[d]

    recent = val(anchor) - val(anchor - timedelta(days=7))
    previous = val(anchor - timedelta(days=7)) - val(anchor - timedelta(days=14))
    recent14 = val(anchor) - val(anchor - timedelta(days=14))
    previous14 = val(anchor - timedelta(days=14)) - val(anchor - timedelta(days=28))
    ratio = recent / previous if previous else float("inf")
    ratio14 = recent14 / previous14 if previous14 else float("inf")
    r14 = math.log(val(anchor) / val(anchor - timedelta(days=14))) / 14.0
    r28 = math.log(val(anchor) / val(anchor - timedelta(days=28))) / 28.0
    return {
        "anchor": anchor,
        "anchor_value": val(anchor),
        "recent7": recent,
        "previous7": previous,
        "wow_ratio": ratio,
        "recent14": recent14,
        "previous14": previous14,
        "ratio14": ratio14,
        "r14": r14,
        "r28": r28,
        "doubling14": math.log(2) / r14 if r14 > 0 else float("inf"),
        "doubling28": math.log(2) / r28 if r28 > 0 else float("inf"),
        "deceleration": clamp(1.0 - ratio),
    }


def probabilities(metric: str, diag: dict, horizon: str) -> dict[str, float]:
    p = PARAMETERS
    h_index = int(horizon[1:])
    logit_change = (
        p["change_intercept"]
        + p["change_deceleration_weight"] * diag["deceleration"]
        + p["change_turn_weight"] * p["trend_turn_signal"][metric]
        + p["change_reporting_weight"] * p["reporting_uncertainty"][metric]
        + p["endpoint_effect"][horizon]
        + (p["death_lag_effect"][horizon] if metric == "deaths" else 0.0)
    )
    any_change = sigmoid(logit_change)

    scores = {
        "plateau": (
            p["plateau_intercept"]
            + p["plateau_deceleration_weight"] * diag["deceleration"]
            + p["plateau_reporting_weight"] * p["reporting_uncertainty"][metric]
        ),
        "peak_decline": (
            p["peak_intercept"]
            + p["peak_deceleration_weight"] * diag["deceleration"]
            + p["peak_turn_weight"] * p["trend_turn_signal"][metric]
            + p["peak_horizon_weight"] * (h_index - 1) / 3.0
        ),
        "reacceleration": (
            p["reaccel_intercept"]
            + p["reaccel_signal_weight"] * p["reacceleration_signal"][metric]
            + p["reaccel_reporting_weight"] * p["reporting_uncertainty"][metric]
            + p["reaccel_geography_weight"] * p["geographic_expansion_signal"]
        ),
    }
    shares = softmax(scores)
    raw = {
        "plateau": any_change * shares["plateau"],
        "peak_decline": any_change * shares["peak_decline"],
        "reacceleration": any_change * shares["reacceleration"],
    }

    # Quantize while retaining exact two-decimal coherence in the artifact.
    rounded = {k: round(v, 2) for k, v in raw.items()}
    rounded["any_substantial_change"] = round(sum(rounded.values()), 2)
    rounded["continued_trend"] = round(1.0 - rounded["any_substantial_change"], 2)
    return rounded


def next_sundays(start: date, n: int = 4) -> list[date]:
    d = start + timedelta(days=1)
    out = []
    while len(out) < n:
        if d.weekday() == 6:
            out.append(d)
        d += timedelta(days=1)
    return out


def choose_output_path() -> Path:
    base = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def write_csv(rows: list[dict]) -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = choose_output_path()
    fields = [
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
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return out


def main() -> None:
    rows = read_series()
    anchor = latest_anchor(rows)
    horizons = next_sundays(FORECAST_DATE)
    diagnostics_by_metric = {
        metric: diagnostics(lookup(rows, metric), anchor)
        for metric in ("cases", "deaths")
    }

    out_rows = []
    events = [
        "continued_trend",
        "any_substantial_change",
        "plateau",
        "peak_decline",
        "reacceleration",
    ]
    for metric in ("cases", "deaths"):
        diag = diagnostics_by_metric[metric]
        for i, horizon_date in enumerate(horizons, 1):
            horizon = f"+{i}"
            probs = probabilities(metric, diag, horizon)
            for event in events:
                out_rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor.isoformat(),
                        "days_from_anchor": (horizon_date - anchor).days,
                        "country": COUNTRY,
                        "metric": metric,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{probs[event]:.2f}",
                    }
                )

    if len(out_rows) != 40:
        raise AssertionError(f"Expected 40 rows, got {len(out_rows)}")
    for metric in ("cases", "deaths"):
        for horizon in ("+1", "+2", "+3", "+4"):
            sub = [r for r in out_rows if r["metric"] == metric and r["horizon"] == horizon]
            p = {r["event"]: float(r["probability"]) for r in sub}
            if not all(0 <= x <= 1 for x in p.values()):
                raise AssertionError("Probability out of bounds")
            if abs(p["continued_trend"] + p["any_substantial_change"] - 1) > 0.01:
                raise AssertionError("continued + any incoherent")
            if abs(
                p["any_substantial_change"]
                - p["plateau"]
                - p["peak_decline"]
                - p["reacceleration"]
            ) > 0.01:
                raise AssertionError("any != component sum")

    out = write_csv(out_rows)
    print(f"output={out}")
    print(f"anchor={anchor.isoformat()}")
    for metric, diag in diagnostics_by_metric.items():
        print(
            metric,
            f"value={diag['anchor_value']}",
            f"recent7={diag['recent7']}",
            f"previous7={diag['previous7']}",
            f"wow={diag['wow_ratio']:.6f}",
            f"recent14={diag['recent14']}",
            f"previous14={diag['previous14']}",
            f"r14={diag['r14']:.6f}",
            f"r28={diag['r28']:.6f}",
            f"doubling14={diag['doubling14']:.2f}",
            f"doubling28={diag['doubling28']:.2f}",
            f"deceleration={diag['deceleration']:.6f}",
        )


if __name__ == "__main__":
    main()
