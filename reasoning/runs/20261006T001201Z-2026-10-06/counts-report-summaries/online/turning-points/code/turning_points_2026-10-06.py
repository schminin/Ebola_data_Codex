"""Population-level endpoint-regime forecast. Standard library only; no network.

Run from /work: python reasoning/code/turning_points_2026-10-06.py
All current-outbreak numerical inputs come from the processed national series.
No predicted case/death counts are exported. Parameters are forecast judgments,
not estimated intervention effects. See the companion reasoning Markdown.
"""
import csv
import hashlib
import json
import math
import statistics
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 10, 6)
ISSUE_TIME = "2026-10-06T14:39:38Z"
INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PARAMETERS = {
    # Weekly aggregation limits day-of-week noise; six weeks retains the recent
    # rise/fall/rebound without allowing early outbreak/reporting changes to dominate.
    "week_days": 7,
    "historical_weeks": 6,
    "reporting_dispersion_days": 14,
    # Half the mass on damped continuation. Equal alternative mass reflects
    # ongoing public response versus dispersed activity and access/reporting gaps.
    "scenario_weights": {"damped_continuity": 0.50, "renewed_decline": 0.25,
                         "disruption_or_reporting_rebound": 0.25},
    # Deaths may adjust later, but these are reporting-curve judgments, not an
    # estimated biological case-to-death lag or an assumed intervention efficacy.
    "slope_adjustment_days": {"cases": 14.0, "deaths": 21.0},
    # Moderate upward alternative and conservative persistent-slope uncertainty
    # measured in units of the observed variation of weekly log growth.
    "upward_target_sd_multiple": 0.5,
    "slope_uncertainty_sd_multiple": 0.5,
    # Floors retain unmeasured revision uncertainty; extra death noise reflects
    # backfill and incomplete geographic allocation in the latest summaries.
    "reporting_log_sd_floor": {"cases": 0.10, "deaths": 0.15},
    # Explicit substantial-change definitions, not empirically calibrated cutoffs.
    "plateau_lower_relative_incidence": 0.80,
    "plateau_upper_relative_incidence": 1.20,
    "reacceleration_excess_over_current_trajectory": 1.25,
    "sustained_decline_min_days": 6,
    # No separable evidence supports a quantified pharmaceutical curve effect.
    "pharmaceutical_growth_offset_per_day": 0.0,
    "sensitivity_adjustment_days": [14, 21, 28],
    "sensitivity_threshold_scales": {"thresholds_25pct_narrower": 0.75, "thresholds_25pct_wider": 1.25},
    "rounding_units": 100,
}
REGIMES = ["continued_trend", "plateau", "peak_decline", "reacceleration"]
EVENTS = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
HEADER = "forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability".split(",")


def cdf(x):
    return (1 + math.erf(x / math.sqrt(2))) / 2


def apportion(probabilities):
    """Largest remainder makes four disjoint probabilities sum to exactly 1."""
    scaled = [PARAMETERS["rounding_units"] * probabilities[k] for k in REGIMES]
    units = [math.floor(x) for x in scaled]
    rank = sorted(range(len(units)), key=lambda i: (-(scaled[i] - units[i]), i))
    for i in rank[:PARAMETERS["rounding_units"] - sum(units)]:
        units[i] += 1
    out = dict(zip(REGIMES, units))
    out["any_substantial_change"] = sum(out[k] for k in REGIMES if k != "continued_trend")
    return out


def probabilities(t, r0, targets, tau, slope_sd, reporting_sd, threshold_scale=1.0):
    # An endpoint model for log of smoothed weekly incidence relative to anchor.
    # Integrate a damped slope: r(s) = target + (r0-target)*exp(-s/tau).
    persistence_time = tau * (1 - math.exp(-t / tau))
    scenario_details = {}
    total = dict.fromkeys(REGIMES, 0.0)
    # Uncertain persistent future slope plus two uncertain reported endpoints.
    sd = math.sqrt((slope_sd * t) ** 2 + 2 * reporting_sd ** 2)
    lower = math.log(PARAMETERS["plateau_lower_relative_incidence"]) * threshold_scale
    upper = math.log(PARAMETERS["plateau_upper_relative_incidence"]) * threshold_scale
    accel = max(upper, r0 * t + math.log(PARAMETERS["reacceleration_excess_over_current_trajectory"]) * threshold_scale)
    # Endpoint path convention: L(s)=r0*s + (X-r0*t)*(s/t)^2.
    # If X<lower, this smooth curve peaks then declines. Check that every
    # endpoint in the decline category implies at least six declining days.
    latest_decline_peak = r0*t*t/(2*(r0*t-lower))
    assert t-latest_decline_peak >= PARAMETERS["sustained_decline_min_days"]
    for name, target in targets.items():
        mu = target * t + (r0 - target) * persistence_time + PARAMETERS["pharmaceutical_growth_offset_per_day"] * t
        f0, f1, f2 = [cdf((bound - mu) / sd) for bound in (lower, upper, accel)]
        p = {"peak_decline": f0, "plateau": f1 - f0,
             "continued_trend": f2 - f1, "reacceleration": 1 - f2}
        weight = PARAMETERS["scenario_weights"][name]
        for regime in REGIMES:
            total[regime] += weight * p[regime]
        scenario_details[name] = {"weight": weight, "target_log_growth_per_day": target,
                                  "endpoint_mean_log_ratio": mu, "endpoint_log_sd": sd,
                                  "conditional_probabilities": p}
    return total, scenario_details


def main():
    rows = list(csv.DictReader(INPUT.open()))
    rows = [r for r in rows if r["nom"] == "DRC" and date.fromisoformat(r["date"]) <= FORECAST_DATE]
    anchor = max(date.fromisoformat(r["date"]) for r in rows
                 if r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"])
    by_date = {date.fromisoformat(r["date"]): r for r in rows}
    first_sunday = FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7 or 7)
    horizons = [first_sunday + timedelta(days=7 * k) for k in range(4)]
    diagnostics = {"forecast_date": str(FORECAST_DATE), "issue_time": ISSUE_TIME,
                   "anchor_date": str(anchor), "input_sha256": hashlib.sha256(INPUT.read_bytes()).hexdigest(),
                   "parameters": PARAMETERS, "metrics": {}, "prior_review": {}}
    output_rows = []
    for metric in ("cases", "deaths"):
        col = "national_cumulative_confirmed_" + metric
        metric_anchor = max(d for d, row in by_date.items() if d <= anchor and row[col])
        assert metric_anchor == anchor, "This implementation requires both metric anchors on the common date"
        dates = [anchor - timedelta(days=7 * k) for k in range(PARAMETERS["historical_weeks"], -1, -1)]
        cumulative = [int(by_date[d][col]) for d in dates]
        weekly = [b-a for a, b in zip(cumulative, cumulative[1:])]
        assert all(w > 0 for w in weekly)
        rates = [math.log(b/a)/7 for a, b in zip(weekly, weekly[1:])]
        r0 = rates[-1]
        assert r0 > 0, "Classifier is specified for the current positive rebound trajectory"
        recent_negative = [r for r in rates if r < 0]
        targets = {"damped_continuity": statistics.mean(rates),
                   "renewed_decline": statistics.mean(recent_negative),
                   "disruption_or_reporting_rebound": r0 + PARAMETERS["upward_target_sd_multiple"] * statistics.stdev(rates)}
        poisson_rate_sd = math.sqrt(1/weekly[-1] + 1/weekly[-2])/7
        slope_sd = max(poisson_rate_sd, PARAMETERS["slope_uncertainty_sd_multiple"] * statistics.stdev(rates))
        # Daily dispersion within the last two complete weeks; gaps are errors, never zeros.
        daily = []
        for k in range(PARAMETERS["reporting_dispersion_days"]):
            d = anchor - timedelta(days=k)
            daily.append(int(by_date[d][col]) - int(by_date[d-timedelta(days=1)][col]))
        assert all(v >= 0 for v in daily)
        reporting_sd = max(PARAMETERS["reporting_log_sd_floor"][metric],
                           statistics.stdev(daily)/statistics.mean(daily)/math.sqrt(7))
        info = {"anchor": cumulative[-1], "anchor_value_date": str(metric_anchor),
                "weekly_boundary_dates": list(map(str, dates)), "cumulative_boundaries": cumulative,
                "weekly_additions": weekly, "weekly_ratios": [math.exp(r*7) for r in rates],
                "weekly_log_growth_per_day": rates, "current_doubling_days": math.log(2)/r0,
                "fourteen_day_growth_per_day": math.log(weekly[-1]/weekly[-3])/14,
                "slope_sd": slope_sd, "poisson_rate_sd": poisson_rate_sd,
                "historical_slope_sd": statistics.stdev(rates), "reporting_log_sd": reporting_sd,
                "targets": targets, "horizons": []}
        for k, hd in enumerate(horizons, 1):
            t = (hd-anchor).days
            p, detail = probabilities(t, r0, targets, PARAMETERS["slope_adjustment_days"][metric], slope_sd, reporting_sd)
            rounded = apportion(p)
            sensitivity = {}
            for label, scale in PARAMETERS["sensitivity_threshold_scales"].items():
                q, _ = probabilities(t, r0, targets, PARAMETERS["slope_adjustment_days"][metric], slope_sd, reporting_sd, scale)
                sensitivity[label] = 1-q["continued_trend"]
            tau_sensitivity = {}
            for tau in PARAMETERS["sensitivity_adjustment_days"]:
                q, _ = probabilities(t, r0, targets, tau, slope_sd, reporting_sd)
                tau_sensitivity[str(tau)] = round(1-q["continued_trend"], 4)
            info["horizons"].append({"horizon": f"+{k}", "date": str(hd), "days_from_anchor": t,
                                      "raw_probabilities": p, "probability_percent": rounded,
                                      "scenario_calculations": detail, "sensitivity_any_change": sensitivity,
                                      "sensitivity_adjustment_days": tau_sensitivity})
            for event in EVENTS:
                output_rows.append([str(FORECAST_DATE), str(anchor), t, "DRC", metric, event,
                                    f"+{k}", str(hd), f"{rounded[event]/100:.2f}"])
        # Partial update relative to mounted prior; do not score absent endpoints.
        old_anchor = date(2026, 9, 26)
        old_w = int(by_date[old_anchor][col])-int(by_date[old_anchor-timedelta(days=7)][col])
        new_w = weekly[-1]
        diagnostics["prior_review"][metric] = {"prior_anchor_weekly_additions": old_w,
            "latest_weekly_additions": new_w, "relative_change": new_w/old_w-1,
            "new_reports_since_prior_anchor": cumulative[-1]-int(by_date[old_anchor][col]),
            "observed_endpoint_scores": None,
            "reason": "2026-10-04 endpoint passed issue date, but series ends 2026-10-02; no full endpoint observed."}
        diagnostics["metrics"][metric] = info
    # Use a shared free suffix for CSV, audit JSON and reasoning Markdown.
    n = 1
    while True:
        suffix = "" if n == 1 else f"_v{n}"
        output = ROOT / f"forecasts/turning_points/{FORECAST_DATE}_full{suffix}.csv"
        reasoning = ROOT / f"reasoning/{FORECAST_DATE}_turning-point-forecast-full{suffix}.md"
        audit = ROOT / f"reasoning/code/{FORECAST_DATE}_turning-point-audit{suffix}.json"
        if not any(p.exists() for p in (output, reasoning, audit)):
            break
        n += 1
    with output.open("w", newline="") as f:
        writer = csv.writer(f); writer.writerow(HEADER); writer.writerows(output_rows)
    parsed = list(csv.DictReader(output.open()))
    assert list(parsed[0]) == HEADER and len(parsed) == 40
    assert len({(r["metric"], r["horizon"], r["event"]) for r in parsed}) == 40
    for metric in ("cases", "deaths"):
        for k, hd in enumerate(horizons, 1):
            subset = [r for r in parsed if r["metric"] == metric and r["horizon"] == f"+{k}"]
            p = {r["event"]: round(float(r["probability"])*100) for r in subset}
            assert all(0 <= v <= 100 for v in p.values())
            assert p["continued_trend"] + p["any_substantial_change"] == 100
            assert p["any_substantial_change"] == sum(p[e] for e in ["plateau", "peak_decline", "reacceleration"])
            assert all(r["horizon_date"] == str(hd) and int(r["days_from_anchor"]) == (hd-anchor).days for r in subset)
            assert hd.weekday() == 6 and hd > FORECAST_DATE
    diagnostics["validation"] = "PASS: 40 unique rows, exact header, bounds, dates, both identities in integer hundredths"
    diagnostics["output_csv"] = str(output.relative_to(ROOT))
    diagnostics["reasoning_path"] = str(reasoning.relative_to(ROOT))
    audit.write_text(json.dumps(diagnostics, indent=2)+"\n")
    print(json.dumps({"csv": str(output), "reasoning": str(reasoning), "audit": str(audit), "validation": diagnostics["validation"]}))
    for m, x in diagnostics["metrics"].items():
        print(m, "rates", x["weekly_log_growth_per_day"], "SD", x["slope_sd"], x["reporting_log_sd"])
        for h in x["horizons"]:
            print(h["date"], h["probability_percent"], h["sensitivity_any_change"])


if __name__ == "__main__":
    main()
