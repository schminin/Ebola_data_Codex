"""Generate the 2026-10-06 DRC turning-point probability CSV.

The model is deliberately a transparent scenario mixture for reported-count
curve shape, not a forecast of case or death totals.  It uses only the local
processed DRC series for current-outbreak numbers.
"""

from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUT_DIR = ROOT / "forecasts/turning_points"
FORECAST_DATE = date(2026, 10, 6)
CUTOFF = date(2026, 10, 6)
COUNTRY = "DRC"

METRIC_COLUMNS = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}
EVENTS = [
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
]

# Judgment parameters.  These are dimensionless scores used by the scenario
# mixture below; they are intentionally documented here and in the reasoning
# memo rather than hidden in typed output values.
PARAMETERS = {
    # Recent reporting rebound contributes to reacceleration risk, but the
    # medium-term decline in weekly increments contributes to turn risk.
    "recent_reacceleration_weight": 1.35,
    "medium_deceleration_weight": 1.10,
    "long_deceleration_weight": 0.55,
    # Qualitative, population-level context: heterogeneous provincial curves,
    # geographic spread, incomplete access and reporting reconciliation.
    "geographic_heterogeneity": 0.75,
    "case_reporting_uncertainty": 0.42,
    "death_reporting_uncertainty": 0.62,
    # Scores for regime separation.  These are calibration judgments, not
    # clinical or biological parameters.
    "continued_baseline": 0.58,
    "plateau_baseline": -0.18,
    "peak_baseline": -0.34,
    "reacceleration_baseline": -0.28,
    "death_peak_uncertainty_bonus": 0.12,
    # Point-in-time endpoint adjustments.  Non-monotone values are allowed by
    # design because each horizon is an endpoint snapshot, not an emergence
    # probability.  Positive values increase the corresponding score.
    "continued_endpoint": (0.10, 0.02, -0.03, 0.04),
    "plateau_endpoint": (0.00, 0.10, 0.16, 0.08),
    "peak_endpoint": (-0.02, 0.08, 0.18, 0.20),
    "reacceleration_endpoint": (0.16, 0.08, 0.02, 0.06),
    # Deaths are a separate reported series.  A modest qualitative delay
    # reduces the earliest visible turn score, without imposing a numerical
    # onset-to-death lag that the repository data do not contain.
    "death_endpoint_turn_adjustment": (-0.12, -0.06, 0.00, 0.04),
}


def read_series() -> list[dict]:
    with DATA.open(newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["_date"] = date.fromisoformat(row["date"])
        for col in METRIC_COLUMNS.values():
            raw = row[col].strip()
            row[col] = int(raw) if raw else None
    return [r for r in rows if r["nom"] == COUNTRY and r["_date"] <= CUTOFF]


def sunday_horizons() -> list[date]:
    d = FORECAST_DATE + timedelta(days=1)
    while d.weekday() != 6:  # Sunday
        d += timedelta(days=1)
    return [d + timedelta(days=7 * i) for i in range(4)]


def logistic(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def softmax(scores: dict[str, float]) -> dict[str, float]:
    m = max(scores.values())
    e = {k: math.exp(v - m) for k, v in scores.items()}
    z = sum(e.values())
    return {k: e[k] / z for k in scores}


def diagnostics(rows: list[dict], metric: str, anchor_date: date) -> dict:
    col = METRIC_COLUMNS[metric]
    by_date = {r["_date"]: r[col] for r in rows}

    def value(d: date) -> int:
        v = by_date[d]
        if v is None:
            raise ValueError(f"missing {metric} value on {d}")
        return v

    def increment(days: int, end: date) -> int:
        return value(end) - value(end - timedelta(days=days))

    latest7 = increment(7, anchor_date)
    previous7 = increment(7, anchor_date - timedelta(days=7))
    latest14 = increment(14, anchor_date)
    previous14 = increment(14, anchor_date - timedelta(days=14))
    latest28 = increment(28, anchor_date)
    previous28 = increment(28, anchor_date - timedelta(days=28))
    q7 = latest7 / previous7
    q14 = latest14 / previous14
    q28 = latest28 / previous28

    def log_rate(days: int) -> float:
        return math.log(value(anchor_date) / value(anchor_date - timedelta(days=days))) / days

    lr14 = log_rate(14)
    lr28 = log_rate(28)

    recent_dates = [anchor_date - timedelta(days=i) for i in range(0, 36)]
    missing_recent = sum(by_date.get(d) is None for d in recent_dates)
    daily_increments = [value(d) - value(d - timedelta(days=1)) for d in recent_dates[:-1]]
    return {
        "metric": metric,
        "anchor_value": value(anchor_date),
        "latest7": latest7,
        "previous7": previous7,
        "q7": q7,
        "latest14": latest14,
        "previous14": previous14,
        "q14": q14,
        "latest28": latest28,
        "previous28": previous28,
        "q28": q28,
        "log_rate14": lr14,
        "doubling_days14": math.log(2) / lr14,
        "log_rate28": lr28,
        "doubling_days28": math.log(2) / lr28,
        "missing_recent_35d": missing_recent,
        "min_daily_increment_recent": min(daily_increments),
        "max_daily_increment_recent": max(daily_increments),
        "recent_deceleration_14": max(0.0, 1.0 - q14),
        "recent_deceleration_28": max(0.0, 1.0 - q28),
        "recent_reacceleration_7": max(0.0, q7 - 1.0),
    }


def raw_regime_probabilities(metric: str, diag: dict, horizon_index: int) -> dict[str, float]:
    p = PARAMETERS
    uncertainty = (
        p["death_reporting_uncertainty"]
        if metric == "deaths"
        else p["case_reporting_uncertainty"]
    )
    recent_up = diag["recent_reacceleration_7"]
    medium_down = diag["recent_deceleration_14"]
    long_down = diag["recent_deceleration_28"]

    # Four mutually exclusive latent endpoint regimes.  The softmax makes
    # the three substantial-change regimes sum to the complement of the
    # continued-trend regime after rounding.
    scores = {
        "continued_trend": (
            p["continued_baseline"]
            + 0.55 * recent_up
            + 0.25 * (1.0 - medium_down)
            - 0.20 * uncertainty
            + p["continued_endpoint"][horizon_index]
        ),
        "plateau": (
            p["plateau_baseline"]
            + p["medium_deceleration_weight"] * medium_down
            + p["long_deceleration_weight"] * long_down
            + 0.40 * uncertainty
            + p["plateau_endpoint"][horizon_index]
        ),
        "peak_decline": (
            p["peak_baseline"]
            + 0.85 * medium_down
            + 0.45 * long_down
            + 0.30 * medium_down * (1.0 - recent_up)
            + (p["death_peak_uncertainty_bonus"] if metric == "deaths" else 0.0)
            + p["peak_endpoint"][horizon_index]
        ),
        "reacceleration": (
            p["reacceleration_baseline"]
            + p["recent_reacceleration_weight"] * recent_up
            + p["geographic_heterogeneity"]
            + 0.55 * uncertainty
            + p["reacceleration_endpoint"][horizon_index]
        ),
    }
    if metric == "deaths":
        # This applies to the three turn regimes collectively by raising the
        # continued score indirectly through the score separation; it is a
        # qualitative visibility adjustment, not a numeric lag assumption.
        turn_adjustment = p["death_endpoint_turn_adjustment"][horizon_index]
        scores["plateau"] += turn_adjustment
        scores["peak_decline"] += turn_adjustment
        scores["reacceleration"] += turn_adjustment
    return softmax(scores)


def output_path() -> Path:
    base = OUT_DIR / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    i = 2
    while True:
        candidate = OUT_DIR / f"{FORECAST_DATE.isoformat()}_full_v{i}.csv"
        if not candidate.exists():
            return candidate
        i += 1


def main() -> None:
    rows = read_series()
    if not rows:
        raise RuntimeError("no DRC rows found")
    anchor_date = max(
        r["_date"]
        for r in rows
        if any(r[METRIC_COLUMNS[m]] is not None for m in METRIC_COLUMNS)
    )
    horizons = sunday_horizons()
    all_diags = {
        m: diagnostics(rows, m, anchor_date) for m in METRIC_COLUMNS
    }
    out = output_path()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "forecast_date", "anchor_date", "days_from_anchor", "country",
        "metric", "event", "horizon", "horizon_date", "probability",
    ]
    with out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for metric, diag in all_diags.items():
            for i, horizon_date in enumerate(horizons):
                probs = raw_regime_probabilities(metric, diag, i)
                # Quantize the three component regimes first, then derive the
                # two aggregate events so coherence survives two-decimal IO.
                components = {
                    k: round(probs[k], 2)
                    for k in ("plateau", "peak_decline", "reacceleration")
                }
                any_change = round(sum(components.values()), 2)
                continued = round(1.0 - any_change, 2)
                final = {
                    "continued_trend": continued,
                    "any_substantial_change": any_change,
                    **components,
                }
                if abs(final["continued_trend"] + final["any_substantial_change"] - 1.0) > 1e-9:
                    raise AssertionError("aggregate probabilities do not sum to one")
                if abs(final["any_substantial_change"] - sum(components.values())) > 1e-9:
                    raise AssertionError("component probabilities do not sum to aggregate")
                for event in EVENTS:
                    writer.writerow({
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": (horizon_date - anchor_date).days,
                        "country": COUNTRY,
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{final[event]:.2f}",
                    })

    with out.open(newline="") as f:
        written = list(csv.DictReader(f))
    assert len(written) == 40
    with out.open() as f:
        assert f.readline().rstrip("\n") == ",".join(fieldnames)
    assert written[0].keys() == set(fieldnames)  # dict key equality is order-insensitive
    assert all(0.0 <= float(r["probability"]) <= 1.0 for r in written)
    for metric in METRIC_COLUMNS:
        for horizon in {r["horizon"] for r in written if r["metric"] == metric}:
            q = {r["event"]: float(r["probability"]) for r in written if r["metric"] == metric and r["horizon"] == horizon}
            assert abs(q["continued_trend"] + q["any_substantial_change"] - 1.0) <= 0.01
            assert abs(q["any_substantial_change"] - sum(q[e] for e in ("plateau", "peak_decline", "reacceleration"))) <= 0.01

    print(f"output={out}")
    print(f"anchor_date={anchor_date} horizons={[d.isoformat() for d in horizons]}")
    for metric, d in all_diags.items():
        print(
            metric,
            f"anchor={d['anchor_value']}",
            f"7d={d['latest7']}/{d['previous7']} q7={d['q7']:.6f}",
            f"14d={d['latest14']}/{d['previous14']} q14={d['q14']:.6f}",
            f"28d={d['latest28']}/{d['previous28']} q28={d['q28']:.6f}",
            f"r14={d['log_rate14']:.6f} doubling14={d['doubling_days14']:.2f}",
            f"r28={d['log_rate28']:.6f} doubling28={d['doubling_days28']:.2f}",
            f"missing35={d['missing_recent_35d']}",
        )


if __name__ == "__main__":
    main()
