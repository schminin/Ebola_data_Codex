#!/usr/bin/env python3
"""Reproducible permanent-ascertainment nowcast for DRC BDBV, 2026-10-20.

The output is deliberately a distribution for ever-confirmed / true events through
the last reported DRC date.  It does not estimate the fraction of reports pending.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-10-20"
ISSUE_TIME = "2026-10-20T00:35:36Z"
COUNTRY = "DRC"
N_DRAWS = 400_000
SEED = 20261020
CSV_PATH = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_PATH = Path("forecasts/underreporting/2026-10-20_full.csv")
AUDIT_PATH = Path("reasoning/code/2026-10-20_underreporting-audit.json")

# Judgment parameters.  These are elicited uncertainty parameters, not samples sizes
# or measurements of permanent capture, unless explicitly noted below.
P = {
    # WHO 28-Aug multi-method outbreak-size range (3--4 x surveillance).
    "who_factor_low": 3.0,
    "who_factor_high": 4.0,
    # Persistent Oct surveillance/access gaps choose the low-capture end of it.
    "persistent_gap_position": 1.0,
    "case_logit_sd": 0.65,
    # Last weekly reported community-death share, Sep 28--Oct 4, and subjective
    # uncertainty concentration for transfer to cumulative/eventual reporting.
    "reported_community_share": 0.67,
    "community_share_concentration": 20.0,
    # Elicited location-specific death capture: broad community loss vs greater
    # visibility of facility deaths.  Concentrations are subjective, not data n.
    "community_capture_mean": 0.30,
    "community_capture_concentration": 7.0,
    "facility_capture_mean": 0.90,
    "facility_capture_concentration": 20.0,
    # Broad historic BDBV severity compatibility distribution.
    "cfr_median": 0.32,
    "cfr_log_sd": 0.30,
    # Report-date proxy only: account for deaths from very recently reported cases
    # that might not yet have occurred.  It is not a delay nowcast.
    "maturation_window_days": 28,
    "recent_outcomes_unrealized_min": 0.0,
    "recent_outcomes_unrealized_max": 0.75,
    # Nuisance ratio of death to case reporting-arrival completeness in CFR weight.
    "relative_delay_log_sd": 0.15,
}
PROBS = [i / 100 for i in range(5, 100, 5)]
NAMES = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
         "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity", *NAMES]


def logit(x: float) -> float:
    return math.log(x / (1.0 - x))


def inv_logit(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    z = math.exp(x)
    return z / (1.0 + z)


def weighted_quantiles(values: list[float], weights: list[float], probabilities: list[float]) -> list[float]:
    """Left-continuous weighted quantiles; no rounded quantity enters here."""
    pairs = sorted(zip(values, weights), key=lambda pair: pair[0])
    total = math.fsum(weight for _, weight in pairs)
    targets = [p * total for p in probabilities]
    out, cumulative, j = [], 0.0, 0
    for value, weight in pairs:
        cumulative += weight
        while j < len(targets) and cumulative >= targets[j]:
            out.append(value)
            j += 1
    if j != len(targets):
        raise RuntimeError("weighted quantile target not reached")
    return out


def load_anchor() -> tuple[str, float, float, float, int, float]:
    with CSV_PATH.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    eligible = [row for row in rows if row["date"] <= FORECAST_DATE and
                (row["national_cumulative_confirmed_cases"] or row["national_cumulative_confirmed_deaths"])]
    if not eligible:
        raise RuntimeError("no eligible DRC anchor row")
    anchor = eligible[-1]
    anchor_date = anchor["date"]
    cases = float(anchor["national_cumulative_confirmed_cases"])
    deaths = float(anchor["national_cumulative_confirmed_deaths"])
    recent_date = (date.fromisoformat(anchor_date) - timedelta(days=int(P["maturation_window_days"]))).isoformat()
    prior_rows = [row for row in rows if row["date"] <= recent_date and row["national_cumulative_confirmed_cases"]]
    if not prior_rows:
        raise RuntimeError("no historical case count for maturation proxy")
    prior_cases = float(prior_rows[-1]["national_cumulative_confirmed_cases"])
    recent_fraction = (cases - prior_cases) / cases
    return anchor_date, cases, deaths, prior_cases, int(P["maturation_window_days"]), recent_fraction


def make_draws(cases: float, deaths: float, recent_fraction: float) -> tuple[list[float], list[float], list[float], float]:
    rng = random.Random(SEED)
    center_factor = P["who_factor_low"] + P["persistent_gap_position"] * (P["who_factor_high"] - P["who_factor_low"])
    case_center = 1.0 / center_factor
    case_mu = logit(case_center)
    s_alpha = P["reported_community_share"] * P["community_share_concentration"]
    s_beta = (1.0 - P["reported_community_share"]) * P["community_share_concentration"]
    c_alpha = P["community_capture_mean"] * P["community_capture_concentration"]
    c_beta = (1.0 - P["community_capture_mean"]) * P["community_capture_concentration"]
    f_alpha = P["facility_capture_mean"] * P["facility_capture_concentration"]
    f_beta = (1.0 - P["facility_capture_mean"]) * P["facility_capture_concentration"]
    apparent_cfr = deaths / cases
    case_draws, death_draws, weights = [], [], []
    for _ in range(N_DRAWS):
        r_case = inv_logit(rng.gauss(case_mu, P["case_logit_sd"]))
        reported_community = rng.betavariate(s_alpha, s_beta)
        r_community = rng.betavariate(c_alpha, c_beta)
        r_facility = rng.betavariate(f_alpha, f_beta)
        r_death = 1.0 / (reported_community / r_community + (1.0 - reported_community) / r_facility)
        unrealized = rng.uniform(P["recent_outcomes_unrealized_min"], P["recent_outcomes_unrealized_max"])
        maturation = 1.0 - recent_fraction * unrealized
        relative_arrival = math.exp(rng.gauss(0.0, P["relative_delay_log_sd"]))
        implied_cfr = apparent_cfr * r_case / (r_death * maturation * relative_arrival)
        if implied_cfr >= 1.0:
            weight = 0.0
        else:
            z = math.log(implied_cfr / P["cfr_median"]) / P["cfr_log_sd"]
            weight = math.exp(-0.5 * z * z)
        case_draws.append(r_case)
        death_draws.append(r_death)
        weights.append(weight)
    ess = math.fsum(weights) ** 2 / math.fsum(weight * weight for weight in weights)
    return case_draws, death_draws, weights, ess


def transformed_quantiles(reporting: list[float]) -> dict[str, list[float]]:
    # Reverse first: Q_{1-R}(p)=1-Q_R(1-p), Q_{1/R}(p)=1/Q_R(1-p).
    return {
        "reporting_rate": reporting,
        "underreporting_rate": [1.0 - value for value in reversed(reporting)],
        "underreporting_factor": [1.0 / value for value in reversed(reporting)],
    }


def rounded(values: list[float], quantity: str) -> list[str]:
    places = 2 if quantity == "underreporting_factor" else 3
    return [f"{value:.{places}f}" for value in values]


def validate(rows: list[dict[str, str]], unrounded: dict[str, dict[str, list[float]]]) -> None:
    assert len(rows) == 6
    assert list(rows[0]) == HEADER
    for row in rows:
        vals = [float(row[name]) for name in NAMES]
        assert vals == sorted(vals), row
        if row["quantity"] == "reporting_rate":
            assert all(0.0 < x <= 1.0 for x in vals)
        elif row["quantity"] == "underreporting_rate":
            assert all(0.0 <= x < 1.0 for x in vals)
        else:
            assert all(x >= 1.0 for x in vals)
    for metric, qs in unrounded.items():
        r, u, f = qs["reporting_rate"], qs["underreporting_rate"], qs["underreporting_factor"]
        for i in range(len(PROBS)):
            assert abs(u[i] - (1.0 - r[-1-i])) < 1e-14
            assert abs(f[i] - (1.0 / r[-1-i])) < 1e-14


def main() -> None:
    anchor_date, cases, deaths, prior_cases, window, recent_fraction = load_anchor()
    case_draws, death_draws, weights, ess = make_draws(cases, deaths, recent_fraction)
    report_q = {
        "cases": weighted_quantiles(case_draws, weights, PROBS),
        "deaths": weighted_quantiles(death_draws, weights, PROBS),
    }
    all_q = {metric: transformed_quantiles(q) for metric, q in report_q.items()}
    rows = []
    for metric in ("cases", "deaths"):
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            row = {"forecast_date": FORECAST_DATE, "anchor_date": anchor_date, "country": COUNTRY,
                   "metric": metric, "quantity": quantity}
            row.update(dict(zip(NAMES, rounded(all_q[metric][quantity], quantity))))
            rows.append(row)
    validate(rows, all_q)
    with OUTPUT_PATH.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    digest = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
    audit = {
        "forecast_date": FORECAST_DATE, "issue_time": ISSUE_TIME, "seed": SEED, "n_draws": N_DRAWS,
        "input_csv": str(CSV_PATH), "input_sha256": digest, "anchor_date": anchor_date,
        "anchor_confirmed_cases": cases, "anchor_confirmed_deaths": deaths,
        "apparent_cfr": deaths / cases, "maturation_proxy_window_days": window,
        "maturation_proxy_cases_at_window_start": prior_cases, "recent_report_fraction": recent_fraction,
        "parameters": P, "effective_weighted_draws": ess, "quantile_probabilities": PROBS,
        "unrounded_quantiles": all_q,
        "death_reporting_gt_case_reporting_probability": sum(w for c, d, w in zip(case_draws, death_draws, weights) if d > c) / math.fsum(weights),
        "validation": "passed",
    }
    AUDIT_PATH.write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps({"output": str(OUTPUT_PATH), "audit": str(AUDIT_PATH), "anchor_date": anchor_date,
                      "cases": cases, "deaths": deaths, "effective_weighted_draws": ess}, indent=2))


if __name__ == "__main__":
    main()
