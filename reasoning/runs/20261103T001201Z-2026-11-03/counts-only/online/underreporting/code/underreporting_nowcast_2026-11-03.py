#!/usr/bin/env python3
"""Generate and validate the 2026-11-03 DRC underreporting nowcast.

The model is an analytically integrated mixture.  It treats the reporting rate
for deaths as a broad logit-normal elicitation and uses the observed crude CFR,
outcome maturity scenarios, relative notification-timing scenarios, and true
symptomatic-case fatality scenarios to obtain the reporting rate for cases.
Pending-but-eventually-reported events are nuisance timing quantities, not
permanent omissions.
"""

from __future__ import annotations

import csv
import hashlib
import itertools
import json
import math
from datetime import date, datetime, timezone
from pathlib import Path
from statistics import NormalDist


ROOT = Path(__file__).resolve().parents[2]
SERIES_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PRIOR_CSV_PATH = ROOT / "prior_forecasts/underreporting/2026-10-27_full.csv"
FORECAST_DATE = date(2026, 11, 3)
ISSUE_TIME = datetime(2026, 11, 3, 0, 50, 55, tzinfo=timezone.utc)

# Named judgment calls.  The discrete supports are values paired with weights.
PARAMETERS = {
    "death_reporting_prior_median": 0.64,
    "death_reporting_logit_sd": 1.05,
    "true_cfr_scenarios": [
        {"value": 0.25, "weight": 0.05},
        {"value": 0.30, "weight": 0.20},
        {"value": 0.40, "weight": 0.50},
        {"value": 0.50, "weight": 0.20},
        {"value": 0.55, "weight": 0.05},
    ],
    "recency_window_days": [
        {"value": 7, "weight": 0.25},
        {"value": 14, "weight": 0.50},
        {"value": 21, "weight": 0.25},
    ],
    "recent_outcome_unrealized_share": [
        {"value": 0.25, "weight": 0.25},
        {"value": 0.50, "weight": 0.50},
        {"value": 0.75, "weight": 0.25},
    ],
    "relative_notification_fraction": [
        {"value": 0.85, "weight": 0.20},
        {"value": 1.00, "weight": 0.60},
        {"value": 1.0 / 0.85, "weight": 0.20},
    ],
    "new_qualitative_evidence_logit_shift": 0.0,
    "feasibility_rule": "condition on case reporting rate <= 1; do not clip",
    "input_independence": True,
    "recent_case_proxy": "last nonmissing cumulative cases at or before each boundary; no interpolation",
    "older_outcomes_realized": True,
    "cohort_assumption": "approximately stable cumulative capture across contributing cohorts",
    "bisection_iterations": 80,
}

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
PROBS = [i / 100 for i in range(5, 100, 5)]
QUANTILE_COLUMNS = HEADER[5:]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_series() -> list[dict]:
    rows = []
    with SERIES_PATH.open(newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            row = dict(raw)
            row["date"] = date.fromisoformat(row["date"])
            for field in raw:
                if field not in {"nom", "date"}:
                    row[field] = int(raw[field]) if raw[field] else None
            rows.append(row)
    return rows


def anchor_evidence(rows: list[dict], issue_time: datetime) -> dict:
    eligible = [r for r in rows if r["date"] <= issue_time.date()]
    confirmed_fields = (
        "national_cumulative_confirmed_cases",
        "national_cumulative_confirmed_deaths",
    )
    anchor_date = max(
        r["date"] for r in eligible if any(r[f] is not None for f in confirmed_fields)
    )

    def latest(field: str, on_or_before: date) -> tuple[date, int]:
        options = [(r["date"], r[field]) for r in eligible if r["date"] <= on_or_before and r[field] is not None]
        return max(options, key=lambda item: item[0])

    case_date, cases = latest(confirmed_fields[0], anchor_date)
    death_date, deaths = latest(confirmed_fields[1], anchor_date)
    recency = {}
    for item in PARAMETERS["recency_window_days"]:
        days = item["value"]
        boundary = date.fromordinal(anchor_date.toordinal() - days)
        base_date, base_cases = latest(confirmed_fields[0], boundary)
        increment = cases - base_cases
        recency[days] = {
            "boundary": boundary.isoformat(),
            "base_date": base_date.isoformat(),
            "base_cases": base_cases,
            "increment": increment,
            "share": increment / cases,
        }
    anchor_row = next(r for r in eligible if r["date"] == anchor_date)
    return {
        "anchor_date": anchor_date,
        "cases": cases,
        "case_value_date": case_date,
        "deaths": deaths,
        "death_value_date": death_date,
        "observed_cfr": deaths / cases,
        "recoveries": anchor_row["national_cumulative_recovered_cases"],
        "isolation_stock": anchor_row["national_suspected_cases_in_isolation"],
        "recency": recency,
    }


class Model:
    def __init__(self, evidence: dict, overrides: dict | None = None):
        overrides = overrides or {}
        death_median = overrides.get("death_median", PARAMETERS["death_reporting_prior_median"])
        death_sd = overrides.get("death_logit_sd", PARAMETERS["death_reporting_logit_sd"])
        self.mu = math.log(death_median / (1 - death_median)) + PARAMETERS["new_qualitative_evidence_logit_shift"]
        self.sd = death_sd
        self.normal = NormalDist()
        cfr_scenarios = overrides.get("cfr_scenarios", PARAMETERS["true_cfr_scenarios"])
        windows = overrides.get("windows", PARAMETERS["recency_window_days"])
        unrealized = overrides.get("unrealized", PARAMETERS["recent_outcome_unrealized_share"])
        notification = overrides.get("notification", PARAMETERS["relative_notification_fraction"])
        observed_cfr = evidence["observed_cfr"]
        components = []
        for f, window, u, h in itertools.product(cfr_scenarios, windows, unrealized, notification):
            recent_share = evidence["recency"][window["value"]]["share"]
            maturity = 1.0 - u["value"] * recent_share
            k = f["value"] * maturity * h["value"] / observed_cfr
            cap = min(1.0, 1.0 / k)
            weight = f["weight"] * window["weight"] * u["weight"] * h["weight"]
            components.append({
                "true_cfr": f["value"], "window_days": window["value"],
                "unrealized_share": u["value"], "notification_ratio": h["value"],
                "maturity": maturity, "k": k, "cap": cap, "prior_weight": weight,
            })
        self.components = components
        self.z = sum(c["prior_weight"] * self.death_cdf(c["cap"]) for c in components)

    def death_cdf(self, x: float) -> float:
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        logit = math.log(x / (1 - x))
        return self.normal.cdf((logit - self.mu) / self.sd)

    def cdf(self, metric: str, x: float) -> float:
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        total = 0.0
        if metric == "deaths":
            for c in self.components:
                total += c["prior_weight"] * self.death_cdf(min(c["cap"], x))
        elif metric == "cases":
            for c in self.components:
                total += c["prior_weight"] * self.death_cdf(min(c["cap"], x / c["k"]))
        else:
            raise ValueError(metric)
        return total / self.z

    def quantile(self, metric: str, probability: float) -> float:
        lo, hi = 0.0, 1.0
        for _ in range(PARAMETERS["bisection_iterations"]):
            mid = (lo + hi) / 2
            if self.cdf(metric, mid) < probability:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    def reporting_quantiles(self, metric: str) -> dict[float, float]:
        return {p: self.quantile(metric, p) for p in PROBS}


def transformed_quantiles(reporting: dict[float, float], quantity: str) -> list[float]:
    ordered = [reporting[p] for p in PROBS]
    if quantity == "reporting_rate":
        return ordered
    if quantity == "underreporting_rate":
        return [1.0 - value for value in reversed(ordered)]
    if quantity == "underreporting_factor":
        return [1.0 / value for value in reversed(ordered)]
    raise ValueError(quantity)


def format_value(quantity: str, value: float) -> str:
    return f"{value:.2f}" if quantity == "underreporting_factor" else f"{value:.3f}"


def make_rows(model: Model, evidence: dict) -> tuple[list[dict], dict]:
    rows = []
    unrounded = {}
    for metric in ("cases", "deaths"):
        reporting = model.reporting_quantiles(metric)
        unrounded[metric] = {"reporting_rate": {str(p): reporting[p] for p in PROBS}}
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            values = transformed_quantiles(reporting, quantity)
            unrounded[metric][quantity] = dict(zip(QUANTILE_COLUMNS, values))
            row = {
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": evidence["anchor_date"].isoformat(),
                "country": "DRC", "metric": metric, "quantity": quantity,
            }
            row.update({column: format_value(quantity, value) for column, value in zip(QUANTILE_COLUMNS, values)})
            rows.append(row)
    return rows, unrounded


def output_suffix() -> str:
    base_csv = ROOT / f"forecasts/underreporting/{FORECAST_DATE.isoformat()}_full.csv"
    base_md = ROOT / f"reasoning/{FORECAST_DATE.isoformat()}_underreporting-full.md"
    if not base_csv.exists() and not base_md.exists():
        return ""
    version = 2
    while True:
        suffix = f"_v{version}"
        csv_path = ROOT / f"forecasts/underreporting/{FORECAST_DATE.isoformat()}_full{suffix}.csv"
        md_path = ROOT / f"reasoning/{FORECAST_DATE.isoformat()}_underreporting-full{suffix}.md"
        if not csv_path.exists() and not md_path.exists():
            return suffix
        version += 1


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def validate_rows(rows: list[dict], expected: list[dict], evidence: dict) -> list[str]:
    checks = []
    assert len(rows) == 6
    checks.append("six rows")
    assert list(rows[0].keys()) == HEADER
    checks.append("exact header")
    assert rows == expected
    checks.append("every formatted cell reproduced from model")
    assert {(r["metric"], r["quantity"]) for r in rows} == {
        (m, q) for m in ("cases", "deaths") for q in ("reporting_rate", "underreporting_rate", "underreporting_factor")
    }
    assert all(r["forecast_date"] == FORECAST_DATE.isoformat() for r in rows)
    assert all(r["anchor_date"] == evidence["anchor_date"].isoformat() for r in rows)
    assert all(r["country"] == "DRC" for r in rows)
    checks.append("labels and dates")
    for row in rows:
        values = [float(row[c]) for c in QUANTILE_COLUMNS]
        assert values == sorted(values)
        if row["quantity"] == "reporting_rate":
            assert all(0 < x <= 1 for x in values)
        elif row["quantity"] == "underreporting_rate":
            assert all(0 <= x < 1 for x in values)
        else:
            assert all(x >= 1 for x in values)
    checks.append("support and quantile ordering")
    by_key = {(r["metric"], r["quantity"]): r for r in rows}
    for metric in ("cases", "deaths"):
        rep = by_key[(metric, "reporting_rate")]
        under = by_key[(metric, "underreporting_rate")]
        factor = by_key[(metric, "underreporting_factor")]
        for index, column in enumerate(QUANTILE_COLUMNS):
            reverse = QUANTILE_COLUMNS[-1 - index]
            # Rounding-aware checks of the exact monotone transforms.
            assert abs(float(under[column]) - (1 - float(rep[reverse]))) <= 0.0011
            # Reciprocal error expands the reporting-rate rounding error at
            # the low-rate tail; 0.03 covers rate (0.0005) plus factor (0.005)
            # formatting error over the present support.
            assert abs(float(factor[column]) - 1 / float(rep[reverse])) <= 0.03
    checks.append("rounded complements and reciprocals with reversed bounds")
    return checks


def fixed_scenario(value: float) -> list[dict]:
    return [{"value": value, "weight": 1.0}]


def med_factor(model: Model, metric: str) -> float:
    return 1 / model.quantile(metric, 0.5)


def main() -> None:
    rows = read_series()
    evidence = anchor_evidence(rows, ISSUE_TIME)
    model = Model(evidence)
    output_rows, unrounded = make_rows(model, evidence)
    suffix = output_suffix()
    csv_path = ROOT / f"forecasts/underreporting/{FORECAST_DATE.isoformat()}_full{suffix}.csv"
    audit_path = ROOT / f"reasoning/code/{FORECAST_DATE.isoformat()}_underreporting-audit{suffix}.json"
    write_csv(csv_path, output_rows)
    written = read_csv(csv_path)
    checks = validate_rows(written, output_rows, evidence)

    prior_comparison = None
    if PRIOR_CSV_PATH.exists():
        prior_rows = read_csv(PRIOR_CSV_PATH)
        prior_anchor = date.fromisoformat(prior_rows[0]["anchor_date"])
        prior_evidence = anchor_evidence(rows, datetime.combine(prior_anchor, datetime.min.time(), tzinfo=timezone.utc))
        prior_model = Model(prior_evidence)
        reconstructed, _ = make_rows(prior_model, prior_evidence)
        # Relabel forecast date because make_rows uses the current run date.
        for row in reconstructed:
            row["forecast_date"] = prior_rows[0]["forecast_date"]
        exact = reconstructed == prior_rows
        assert exact
        prior_comparison = {
            "prior_csv": str(PRIOR_CSV_PATH.relative_to(ROOT)),
            "prior_anchor_date": prior_anchor.isoformat(),
            "prior_cases": prior_evidence["cases"], "prior_deaths": prior_evidence["deaths"],
            "prior_observed_cfr": prior_evidence["observed_cfr"],
            "current_minus_prior_cases": evidence["cases"] - prior_evidence["cases"],
            "current_minus_prior_deaths": evidence["deaths"] - prior_evidence["deaths"],
            "cfr_change_percentage_points": 100 * (evidence["observed_cfr"] - prior_evidence["observed_cfr"]),
            "all_114_numeric_cells_and_labels_reconstructed_exactly": exact,
        }

    equal_notification = fixed_scenario(1.0)
    mature = fixed_scenario(0.0)
    sensitivities = {}
    sensitivity_specs = {
        "main": {},
        "equal_notification_fractions": {"notification": equal_notification},
        "mature_outcomes_and_equal_notifications": {"notification": equal_notification, "unrealized": mature},
        "death_prior_median_0.50": {"death_median": 0.50},
        "death_prior_median_0.80": {"death_median": 0.80},
        "fixed_true_cfr_0.30": {"cfr_scenarios": fixed_scenario(0.30)},
        "fixed_true_cfr_0.328_historical_meta_analysis": {"cfr_scenarios": fixed_scenario(0.328)},
        "fixed_true_cfr_0.50": {"cfr_scenarios": fixed_scenario(0.50)},
        "wider_relative_notification_uncertainty": {"notification": [
            {"value": 0.70, "weight": 0.20}, {"value": 1.0, "weight": 0.60},
            {"value": 1 / 0.70, "weight": 0.20},
        ]},
    }
    for name, overrides in sensitivity_specs.items():
        candidate = Model(evidence, overrides)
        sensitivities[name] = {
            "case_median_factor": med_factor(candidate, "cases"),
            "death_median_factor": med_factor(candidate, "deaths"),
            "feasible_prior_mass": candidate.z,
        }

    reporting = {metric: model.reporting_quantiles(metric) for metric in ("cases", "deaths")}
    conditional_totals = {
        metric: {
            "lo90": evidence[metric] / reporting[metric][0.95],
            "median": evidence[metric] / reporting[metric][0.50],
            "hi90": evidence[metric] / reporting[metric][0.05],
        } for metric in ("cases", "deaths")
    }
    central_share = evidence["recency"][14]["share"]
    central_maturity = 1 - 0.50 * central_share
    central_k = 0.40 * central_maturity / evidence["observed_cfr"]
    audit = {
        "forecast_date": FORECAST_DATE.isoformat(), "issue_time": ISSUE_TIME.isoformat(),
        "output_suffix": suffix, "csv_path": str(csv_path.relative_to(ROOT)),
        "input_path": str(SERIES_PATH.relative_to(ROOT)), "input_sha256": sha256(SERIES_PATH),
        "parameters": PARAMETERS,
        "evidence": {**evidence, "anchor_date": evidence["anchor_date"].isoformat(),
                     "case_value_date": evidence["case_value_date"].isoformat(),
                     "death_value_date": evidence["death_value_date"].isoformat()},
        "central_arithmetic": {
            "recent_14_day_share": central_share, "maturity": central_maturity,
            "case_to_death_reporting_ratio_k": central_k,
            "case_reporting_at_death_prior_median": PARAMETERS["death_reporting_prior_median"] * central_k,
        },
        "component_count": len(model.components), "feasible_prior_mass": model.z,
        "excluded_prior_mass": 1 - model.z, "components": model.components,
        "unrounded_quantiles": unrounded, "conditional_corrected_totals": conditional_totals,
        "sensitivities": sensitivities, "prior_comparison": prior_comparison,
        "validation_checks": checks,
    }
    with audit_path.open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, indent=2, sort_keys=True)
        handle.write("\n")
    print(json.dumps({
        "csv": str(csv_path.relative_to(ROOT)), "audit": str(audit_path.relative_to(ROOT)),
        "anchor": evidence["anchor_date"].isoformat(), "cases": evidence["cases"],
        "deaths": evidence["deaths"], "cfr": evidence["observed_cfr"],
        "feasible_mass": model.z, "checks": checks, "sensitivities": sensitivities,
    }, indent=2))


if __name__ == "__main__":
    main()
