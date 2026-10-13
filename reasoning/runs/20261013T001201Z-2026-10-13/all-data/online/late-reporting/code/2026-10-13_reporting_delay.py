"""DRC occurrence-cohort reporting-delay scenarios, standard library only.

Run from repository root: python reasoning/code/2026-10-13_reporting_delay.py
The CSV and audit are versioned rather than overwritten. No outbreak figures
are fetched. Clinical/biological procedures are neither inputs nor modeled.
This is a judgment distribution, not a fitted posterior: no reporting triangle
is available. Parameter rationales are in the companion reasoning Markdown.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import random
import re
import sys

FORECAST_DATE = dt.date(2026, 10, 13)
ISSUE_TIME = "2026-10-13T00:38:29Z"
WEEK_DAYS = 7
HORIZONS = 4
N_SCENARIOS = 100_000
SEED = 20261013
WEIGHT_CONGESTION_LOGIT_LOADING = 0.65
WEIGHT_INDEPENDENT_LOGIT_SD = 0.45
OCCURRENCE_WEEK_LOG_GROWTH_MEAN = 0.0
OCCURRENCE_WEEK_LOG_GROWTH_SD = 0.35
MEDIAN_BALANCE_TOLERANCE = 0.05
PATH_TOLERANCE = 1e-12
SENSITIVITY_SPEED_FACTORS = (0.5, 1.0, 2.0)
CONTEXT_SCALE_ASSUMPTION = "partial-week report throughput is quasi-stationary"

# Prior parameters are explicitly separated from this week's judgment update.
PRIOR = {
    "cases": dict(routine_mean_days=5.5, slow_mean_days=23.0, slow_weight=0.32,
                  duration_log_sd=0.60, slow_excess_log_sd=0.42),
    "deaths": dict(routine_mean_days=9.0, slow_mean_days=32.0, slow_weight=0.43,
                   duration_log_sd=0.65, slow_excess_log_sd=0.47),
}
UPDATES = {
    "cases": dict(slow_mean_days_increment=1.0, slow_weight_increment=0.02),
    "deaths": dict(slow_mean_days_increment=2.0, slow_weight_increment=0.03),
}
PARAMETERS = {
    m: {**p,
        "slow_mean_days": p["slow_mean_days"] + UPDATES[m]["slow_mean_days_increment"],
        "slow_weight": p["slow_weight"] + UPDATES[m]["slow_weight_increment"]}
    for m, p in PRIOR.items()
}
PARAMETER_RATIONALES = {
    "routine_mean_days": "Retain prior routine speed: sustained report throughput and strong reported-alert processing, but no linked delay data.",
    "slow_mean_days": "Persistent access/reconciliation stream; modest increases for missing Ituri updates and geographic extension, with extra death delay for explicitly delayed community-death alerts.",
    "slow_weight": "Modest +0.02/+0.03 judgment increments; surveillance completeness percentages are NOT converted into national confirmation probabilities.",
    "duration_log_sd": "Retain broad prior multiplicative uncertainty because aggregate totals cannot identify reporting speed.",
    "slow_excess_log_sd": "Retain independent uncertainty about the duration of persistent reporting disruption.",
    "weight_loadings": "Positive congestion-speed association plus independent uncertainty; unmeasured and retained from prior.",
    "occurrence_growth": "Flat central occurrence week, uncertain within-week slope; do not equate report-date trend with occurrence trend.",
    "exponential_mixture": "Transparent two-stream continuous survival model; long tail has finite mean and no never-reported mass.",
    "within_week_age": "Continuous occurrence time over the seven-day week, exponentially tilted by uncertain weekly log growth.",
    "context_scale": "Illustration only: full-week equivalents from the observed cumulative increase over six calendar days; not cohort identification.",
}

QUANTILE_COLUMNS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
QUANTILE_PROBS = [i / 20 for i in range(1, 20)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
          "quantity", "horizon", "horizon_week_ending"] + QUANTILE_COLUMNS
SERIES = Path("data/processed/DRC_numerical_data_daily.csv")
COLS = {m: f"national_cumulative_confirmed_{m}" for m in PARAMETERS}


def quantiles(values, probs=QUANTILE_PROBS):
    """Empirical quantiles with linear interpolation (R/NumPy type 7)."""
    s = sorted(values)
    out = []
    for p in probs:
        x = (len(s) - 1) * p
        i = int(x)
        j = min(i + 1, len(s) - 1)
        out.append(s[i] + (x - i) * (s[j] - s[i]))
    return out


def J(x):
    return -math.expm1(-x) / x if abs(x) > 1e-8 else 1 - x / 2 + x*x / 6


def survival(fast, slow, weight, growth):
    """Average P(delay > age + 7*k), age density proportional to exp(-g*age/7)."""
    norm = J(growth)
    a = (1 - weight) * J(WEEK_DAYS / fast + growth) / norm
    b = weight * J(WEEK_DAYS / slow + growth) / norm
    return [a * math.exp(-WEEK_DAYS*k/fast) + b * math.exp(-WEEK_DAYS*k/slow)
            for k in range(HORIZONS + 1)]


def central(p, speed=1):
    s = survival(p["routine_mean_days"] * speed, p["slow_mean_days"] * speed,
                 p["slow_weight"], OCCURRENCE_WEEK_LOG_GROWTH_MEAN)
    late = [s[k-1] - s[k] for k in range(1, HORIZONS+1)]
    return dict(survival=s, late=late, pmf=[1-s[0]] + late + [s[-1]])


def simulate(p, seed):
    rng = random.Random(seed)
    samples = {("unreported_this_week", 0): []}
    for k in range(1, HORIZONS+1):
        samples[("late_report_fraction", k)] = []
        samples[("still_unreported_fraction", k)] = []
    recovered = {k: [] for k in (1, 2, 4)}
    max_error = 0.0
    for _ in range(N_SCENARIOS):
        z, zt, zw, zg = (rng.gauss(0, 1) for _ in range(4))
        congestion = math.exp(p["duration_log_sd"] * z)
        fast = p["routine_mean_days"] * congestion
        slow = fast + (p["slow_mean_days"] - p["routine_mean_days"]) * congestion * math.exp(p["slow_excess_log_sd"] * zt)
        logit = math.log(p["slow_weight"] / (1-p["slow_weight"]))
        weight = 1 / (1 + math.exp(-(logit + WEIGHT_CONGESTION_LOGIT_LOADING*z + WEIGHT_INDEPENDENT_LOGIT_SD*zw)))
        growth = OCCURRENCE_WEEK_LOG_GROWTH_MEAN + OCCURRENCE_WEEK_LOG_GROWTH_SD*zg
        s = survival(fast, slow, weight, growth)
        late = [s[k-1] - s[k] for k in range(1, HORIZONS+1)]
        assert all(0 <= x <= 1 for x in s + late)
        assert all(s[k] <= s[k-1] for k in range(1, HORIZONS+1))
        for k in range(1, HORIZONS+1):
            error = abs(s[k] - (s[0] - sum(late[:k])))
            max_error = max(max_error, error)
            assert error <= PATH_TOLERANCE
            samples[("late_report_fraction", k)].append(late[k-1])
            samples[("still_unreported_fraction", k)].append(s[k])
        assert abs(s[0] - sum(late) - s[4]) <= PATH_TOLERANCE
        samples[("unreported_this_week", 0)].append(s[0])
        for k in recovered:
            recovered[k].append((s[0] - s[k]) / s[0])
    q = {key: quantiles(value) for key, value in samples.items()}
    gaps = [q[("unreported_this_week", 0)][9] - sum(q[("late_report_fraction", j)][9] for j in range(1, k+1)) - q[("still_unreported_fraction", k)][9] for k in range(1, HORIZONS+1)]
    assert max(abs(x) for x in gaps) <= MEDIAN_BALANCE_TOLERANCE
    return q, dict(max_path_identity_error=max_error, median_identity_errors=gaps,
                   initially_missing_recovered_quantiles={str(k): quantiles(v, [0.05, 0.5, 0.95]) for k, v in recovered.items()})


def validate_csv(path):
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert len(rows) == 18
    keys = {(r["metric"], r["quantity"], int(r["horizon"])) for r in rows}
    expected = {(m, "unreported_this_week", 0) for m in PARAMETERS}
    expected |= {(m, q, k) for m in PARAMETERS for q in ("late_report_fraction", "still_unreported_fraction") for k in range(1, 5)}
    assert keys == expected
    for r in rows:
        assert r["forecast_date"] == str(FORECAST_DATE) and r["country"] == "DRC"
        assert r["anchor_date"] == str(anchor_date) and r["current_week_ending"] == str(week_end)
        k = int(r["horizon"])
        assert r["horizon"] == ("0" if k == 0 else f"+{k}")
        assert r["horizon_week_ending"] == str(week_end + dt.timedelta(days=7*k))
        assert all(re.fullmatch(r"[01]\.\d{3}", r[c]) for c in QUANTILE_COLUMNS)
        q = [float(r[c]) for c in QUANTILE_COLUMNS]
        assert all(0 <= x <= 1 for x in q) and q == sorted(q)
    rounded_gaps = {}
    for m in PARAMETERS:
        indexed = {(r["quantity"], int(r["horizon"])): r for r in rows if r["metric"] == m}
        u = indexed[("unreported_this_week", 0)]
        for c in QUANTILE_COLUMNS:
            s = [float(u[c])] + [float(indexed[("still_unreported_fraction", k)][c]) for k in range(1, 5)]
            assert s == sorted(s, reverse=True)
        rounded_gaps[m] = [float(u["median"]) - sum(float(indexed[("late_report_fraction", j)]["median"]) for j in range(1, k+1)) - float(indexed[("still_unreported_fraction", k)]["median"]) for k in range(1, 5)]
        assert max(abs(x) for x in rounded_gaps[m]) <= MEDIAN_BALANCE_TOLERANCE
    return dict(rows=18, exact_header=True, quantile_bounds_order_and_survival=True,
                three_decimal_fractions=True, rounded_median_identity_errors=rounded_gaps)


if __name__ == "__main__":
    with SERIES.open(newline="") as f:
        raw = [r for r in csv.DictReader(f) if r["nom"] == "DRC" and r["date"] <= ISSUE_TIME[:10]]
    by_date = {r["date"]: r for r in raw}
    anchor_date = dt.date.fromisoformat(max(r["date"] for r in raw if any(r[c] for c in COLS.values())))
    week_end = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday()+1) % 7)
    previous_sunday = week_end - dt.timedelta(days=7)
    elapsed_days = (anchor_date - previous_sunday).days
    anchors = {m: int(next(r[COLS[m]] for r in reversed(raw) if r[COLS[m]] and r["date"] <= str(anchor_date))) for m in PARAMETERS}
    partial = {m: anchors[m] - int(by_date[str(previous_sunday)][COLS[m]]) for m in PARAMETERS}
    scales = {m: partial[m] * WEEK_DAYS / elapsed_days for m in PARAMETERS}
    for directory in (Path("forecasts/future_underreporting"), Path("reasoning")):
        directory.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = "" if version == 1 else f"_v{version}"
        output = Path(f"forecasts/future_underreporting/{FORECAST_DATE}_full{suffix}.csv")
        audit_path = Path(f"reasoning/{FORECAST_DATE}_reporting-delay-audit{suffix}.json")
        reason_path = Path(f"reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md")
        if not any(p.exists() for p in (output, audit_path, reason_path)):
            break
        version += 1
    audit = dict(forecast_date=str(FORECAST_DATE), issue_time=ISSUE_TIME,
                 current_week_ending=str(week_end), cohort_start=str(previous_sunday+dt.timedelta(days=1)),
                 anchor_date=str(anchor_date), anchors=anchors, partial_week_increments=partial,
                 observed_calendar_days=elapsed_days, illustrative_scales=scales,
                 parameters=PARAMETERS, prior_parameters=PRIOR, parameter_updates=UPDATES,
                 rationales=PARAMETER_RATIONALES,
                 constants=dict(n_scenarios=N_SCENARIOS, seed=SEED,
                   weight_congestion_logit_loading=WEIGHT_CONGESTION_LOGIT_LOADING,
                   weight_independent_logit_sd=WEIGHT_INDEPENDENT_LOGIT_SD,
                   occurrence_week_log_growth_mean=OCCURRENCE_WEEK_LOG_GROWTH_MEAN,
                   occurrence_week_log_growth_sd=OCCURRENCE_WEEK_LOG_GROWTH_SD,
                   median_balance_tolerance=MEDIAN_BALANCE_TOLERANCE,
                   sensitivity_speed_factors=SENSITIVITY_SPEED_FACTORS,
                   context_scale_assumption=CONTEXT_SCALE_ASSUMPTION), metrics={})
    rows = []
    for offset, (metric, p) in enumerate(PARAMETERS.items()):
        q, validation = simulate(p, SEED + offset)
        c = central(p)
        audit["metrics"][metric] = dict(validation=validation, central=c,
            illustrative_counts=dict(initially_missing=scales[metric]*c["survival"][0],
                late=[scales[metric]*x for x in c["late"]], after_four_weeks=scales[metric]*c["survival"][4]),
            sensitivity={str(speed): central(p, speed) for speed in SENSITIVITY_SPEED_FACTORS},
            prior_central=central(PRIOR[metric]),
            quantiles={f"{quantity}:{k}": dict(zip(QUANTILE_COLUMNS, values)) for (quantity,k),values in q.items()})
        for (quantity, k), values in q.items():
            rows.append(dict(forecast_date=str(FORECAST_DATE), anchor_date=str(anchor_date),
                current_week_ending=str(week_end), country="DRC", metric=metric, quantity=quantity,
                horizon="0" if k == 0 else f"+{k}", horizon_week_ending=str(week_end+dt.timedelta(days=7*k)),
                **{name: f"{value:.3f}" for name,value in zip(QUANTILE_COLUMNS,values)}))
    with output.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    audit["csv_validation"] = validate_csv(output)
    inputs = [SERIES, Path("data/processed/DRC_numerical_data_daily_metadata.json"),
              Path("reasoning/2026-10-06_future-underreporting-full_v2.md")]
    inputs += sorted(Path("prior_forecasts/future_underreporting").glob("*.csv"))
    inputs += sorted(Path("data").glob("*-summaries/*summary.json"))
    inputs += sorted(Path("data/web_research").glob("*summary.json"))
    inputs += [Path("data/processed/README_bdbv2026_mobility_data.md")]
    inputs += sorted(Path("data/raw/bdbv2026_mobility_data").glob("data/*/processed/*.csv"))
    audit["input_sha256"] = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}
    audit["code_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    audit["csv_sha256"] = hashlib.sha256(output.read_bytes()).hexdigest()
    audit["python_version"] = sys.version
    audit_path.write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(dict(csv=str(output), audit=str(audit_path), reasoning_target=str(reason_path),
        anchor=anchors, summary={m: {"headline": audit["metrics"][m]["quantiles"]["unreported_this_week:0"],
            "late_medians": [audit["metrics"][m]["quantiles"][f"late_report_fraction:{k}"]["median"] for k in range(1,5)],
            "still_medians": [audit["metrics"][m]["quantiles"][f"still_unreported_fraction:{k}"]["median"] for k in range(1,5)],
            "central": audit["metrics"][m]["central"],
            "counts": audit["metrics"][m]["illustrative_counts"],
            "checks": audit["metrics"][m]["validation"]} for m in PARAMETERS},
        validation=audit["csv_validation"]), indent=2))
