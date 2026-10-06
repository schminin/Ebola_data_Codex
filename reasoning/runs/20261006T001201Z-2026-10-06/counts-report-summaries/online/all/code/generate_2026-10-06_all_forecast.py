"""Generate the five DRC population-level forecast artifacts for 2026-10-06.

The script reads the frozen processed DRC series once.  It uses a seeded joint
Monte Carlo ensemble for reported confirmed counts; turning points and
spillover are functions of that same ensemble.  The other two deliverables
are separate reporting-state distributions, so pending reports are not
counted as permanent underreporting.
"""
from __future__ import annotations

import csv
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 10, 6)
CUTOFF = "2026-10-06T14:39:38Z"
N = 60000
SEED = 20261006

INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTROOT = ROOT / "forecasts/all"

INTERVAL_COLS = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
QUANTILES = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
             0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]

NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
MOVEMENT_WEIGHT = {
    "Angola": 0.18,
    "Burundi": 0.80,
    "Central African Republic": 0.65,
    "Republic of the Congo": 0.30,
    "Rwanda": 0.95,
    "South Sudan": 1.25,
    "Tanzania": 0.70,
    "Uganda": 1.45,
    "Zambia": 0.15,
}
# Higher values represent a prior for stronger preparedness/control, not a
# live measured score.  Missing live bilateral movement and sensitivity data
# are handled by hazard uncertainty instead of filled in as observations.
PREPAREDNESS = {
    "Angola": 0.78,
    "Burundi": 0.62,
    "Central African Republic": 0.52,
    "Republic of the Congo": 0.72,
    "Rwanda": 0.78,
    "South Sudan": 0.48,
    "Tanzania": 0.70,
    "Uganda": 0.65,
    "Zambia": 0.82,
}


def read_series():
    with INPUT.open(newline="") as f:
        rows = list(csv.DictReader(f))
    clean = []
    for r in rows:
        d = date.fromisoformat(r["date"])
        if d <= FORECAST_DATE:
            clean.append({
                "date": d,
                "cases": int(r["national_cumulative_confirmed_cases"]),
                "deaths": int(r["national_cumulative_confirmed_deaths"]),
            })
    if not clean:
        raise RuntimeError("No usable DRC rows")
    anchor = clean[-1]
    return clean, anchor


def next_sundays():
    # weekday(): Monday=0, Sunday=6.  Strictly after forecast date.
    delta = (6 - FORECAST_DATE.weekday()) % 7
    if delta == 0:
        delta = 7
    first = FORECAST_DATE + timedelta(days=delta)
    return [first + timedelta(days=7 * i) for i in range(4)]


def current_sunday():
    return FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() - 6) % 7)


def qdict(values, integer=False):
    x = sorted(values)
    qs = []
    for q in QUANTILES:
        pos = q * (len(x) - 1)
        lo = int(math.floor(pos))
        hi = int(math.ceil(pos))
        v = x[lo] + (x[hi] - x[lo]) * (pos - lo)
        qs.append(int(round(v)) if integer else float(v))
    return {k: v for k, v in zip(INTERVAL_COLS, qs)}


def poisson_sample(lam, rng):
    """Poisson draw; use exact Knuth inversion for small lambda and a normal
    approximation for large lambda after the gamma-Poisson overdispersion
    draw.  The latter is sufficiently accurate for these count means and
    avoids a slow large-lambda product loop in the standard library."""
    if lam <= 0:
        return 0
    if lam < 30:
        threshold = math.exp(-lam)
        product = 1.0
        k = 0
        while product > threshold:
            product *= rng.random()
            k += 1
        return k - 1
    return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))


def fmt_number(v):
    return str(int(v))


def fmt_rate(v):
    return f"{float(v):.3f}"


def fmt_factor(v):
    return f"{float(v):.2f}"


def choose_suffix():
    stem = FORECAST_DATE.isoformat()
    base = OUTROOT / "numbers" / f"{stem}_full.csv"
    if not base.exists():
        return ""
    n = 2
    while (OUTROOT / "numbers" / f"{stem}_full_v{n}.csv").exists():
        n += 1
    return f"_v{n}"


def main():
    series, anchor = read_series()
    horizons = next_sundays()
    week0 = current_sunday()
    days_from_anchor = [(d - anchor["date"]).days for d in horizons]
    interval_days = [days_from_anchor[0]] + [7, 7, 7]
    suffix = choose_suffix()
    for sub in ["numbers", "turning_points", "spread", "underreporting", "future_underreporting"]:
        (OUTROOT / sub).mkdir(parents=True, exist_ok=True)

    # Recent rate: report-date increments from the last available Sunday to
    # the anchor, annualised to a 7-day level.  This is explicitly a reporting
    # signal, not an onset-date incidence estimate.
    lookup = {r["date"]: r for r in series}
    prior_date = anchor["date"] - timedelta(days=5)
    if prior_date not in lookup:
        prior_date = anchor["date"] - timedelta(days=7)
    observed_days = (anchor["date"] - prior_date).days
    recent_cases = anchor["cases"] - lookup[prior_date]["cases"]
    recent_deaths = anchor["deaths"] - lookup[prior_date]["deaths"]
    case_rate = recent_cases * 7.0 / observed_days
    death_rate = recent_deaths * 7.0 / observed_days
    observed_ratio = recent_deaths / max(recent_cases, 1)

    rng = random.Random(SEED)
    # Named count-model parameters.
    backlog_median = 1.08
    backlog_log_sd = 0.12
    case_decline_log_slope = -0.045
    death_decline_log_slope = -0.040
    common_log_sd = 0.095
    case_specific_log_sd = 0.115
    death_specific_log_sd = 0.105
    case_dispersion = 38.0
    death_dispersion = 48.0
    scenario_prob = {"continued": 0.66, "rebound": 0.20, "peak_decline": 0.14}

    # Common latent reporting/transmission shocks keep cases and deaths
    # related, while separate count draws retain metric-specific uncertainty.
    common = [[0.0] * 4 for _ in range(N)]
    for i in range(N):
        common[i][0] = rng.gauss(0, common_log_sd)
    for j in range(1, 4):
        for i in range(N):
            common[i][j] = 0.60 * common[i][j - 1] + rng.gauss(0, common_log_sd * math.sqrt(1 - 0.60**2))
    case_noise = [[rng.gauss(0, case_specific_log_sd) for _ in range(4)] for _ in range(N)]
    death_noise = [[rng.gauss(0, death_specific_log_sd) for _ in range(4)] for _ in range(N)]
    backlog = [rng.lognormvariate(math.log(backlog_median), backlog_log_sd) for _ in range(N)]
    scenario = []
    for _ in range(N):
        u = rng.random()
        scenario.append("continued" if u < scenario_prob["continued"] else ("rebound" if u < scenario_prob["continued"] + scenario_prob["rebound"] else "peak_decline"))
    scenario_case = [[1.0] * 4 for _ in range(N)]
    scenario_death = [[1.0] * 4 for _ in range(N)]
    for i, s in enumerate(scenario):
        if s == "rebound":
            scenario_case[i] = [1.00, 1.05, 1.15, 1.22]
            scenario_death[i] = [1.00, 1.04, 1.13, 1.20]
        elif s == "peak_decline":
            scenario_case[i] = [1.10, 1.00, 0.82, 0.68]
            scenario_death[i] = [1.10, 1.00, 0.84, 0.70]
    base_case_factor = [math.exp(case_decline_log_slope * j) for j in range(4)]
    base_death_factor = [math.exp(death_decline_log_slope * j) for j in range(4)]
    duration_scale = [d / 7.0 for d in interval_days]

    case_mean = [[0.0] * 4 for _ in range(N)]
    death_mean = [[0.0] * 4 for _ in range(N)]
    for i in range(N):
        for j in range(4):
            case_mean[i][j] = case_rate * duration_scale[j] * backlog[i] * base_case_factor[j] * scenario_case[i][j] * math.exp(common[i][j] + case_noise[i][j])
            death_mean[i][j] = death_rate * duration_scale[j] * backlog[i] * base_death_factor[j] * scenario_death[i][j] * math.exp(common[i][j] + death_noise[i][j])
    # Keep the reported death/case relationship near the observed recent
    # report-date ratio, rather than independently inventing a CFR path.
    ratio_adjust = observed_ratio / max(death_rate / max(case_rate, 1e-9), 1e-9)
    for i in range(N):
        for j in range(4):
            death_mean[i][j] *= ratio_adjust

    case_new = [[0] * 4 for _ in range(N)]
    death_new = [[0] * 4 for _ in range(N)]
    for i in range(N):
        for j in range(4):
            case_lambda = rng.gammavariate(case_dispersion, case_mean[i][j] / case_dispersion)
            death_lambda = rng.gammavariate(death_dispersion, death_mean[i][j] / death_dispersion)
            case_new[i][j] = poisson_sample(case_lambda, rng)
            death_new[i][j] = poisson_sample(death_lambda, rng)
    case_cum = []
    death_cum = []
    for i in range(N):
        cs, ds, cc, dc = 0, 0, [], []
        for j in range(4):
            cs += case_new[i][j]
            ds += death_new[i][j]
            cc.append(anchor["cases"] + cs)
            dc.append(anchor["deaths"] + ds)
        case_cum.append(cc)
        death_cum.append(dc)

    # Numbers: quantiles of the joint path distribution.
    number_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVAL_COLS
    number_rows = []
    for metric, new_paths, cum_paths in [("cases", case_new, case_cum), ("deaths", death_new, death_cum)]:
        for typ, paths in [("new", new_paths), ("cumulative", cum_paths)]:
            for j, hdate in enumerate(horizons):
                vals = qdict([row[j] for row in paths], integer=True)
                number_rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                    "days_from_anchor": str(days_from_anchor[j]), "country": "DRC", "metric": metric,
                    "type": typ, "horizon": f"+{j+1}", "horizon_date": hdate.isoformat(),
                    **{k: fmt_number(v) for k, v in vals.items()},
                })

    # Turning points use the same new-count paths, expressed as 7-day rates.
    current_case_level = case_rate * backlog_median
    current_death_level = death_rate * backlog_median
    turning_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    turning_rows = []
    regime_params = {"upward_threshold": 1.10, "plateau_band": 0.10, "decline_threshold": 0.90}
    event_order = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    for metric, paths, current_level in [("cases", case_new, current_case_level), ("deaths", death_new, current_death_level)]:
        rates = [[paths[i][j] * 7.0 / interval_days[j] for j in range(4)] for i in range(N)]
        for j, hdate in enumerate(horizons):
            endpoint = [rates[i][j] / current_level for i in range(N)]
            probs = {e: 0.0 for e in ["continued_trend", "plateau", "peak_decline", "reacceleration"]}
            for i in range(N):
                if endpoint[i] > regime_params["upward_threshold"]:
                    regime = "reacceleration"
                elif abs(endpoint[i] - 1.0) <= regime_params["plateau_band"]:
                    regime = "plateau"
                else:
                    prior = rates[i][:j + 1]
                    peak_idx = max(range(len(prior)), key=lambda k: prior[k])
                    has_peak = (peak_idx < j and prior[peak_idx] / current_level > regime_params["upward_threshold"])
                    sustained = has_peak and all(prior[k + 1] < prior[k] for k in range(peak_idx, j))
                    if endpoint[i] < regime_params["decline_threshold"] and sustained:
                        regime = "peak_decline"
                    else:
                        regime = "continued_trend"
                probs[regime] += 1.0 / N
            component = {e: round(probs[e], 2) for e in ["plateau", "peak_decline", "reacceleration"]}
            any_out = round(sum(component.values()), 2)
            cont_out = round(1.0 - any_out, 2)
            out = {
                "continued_trend": cont_out,
                "any_substantial_change": any_out,
                **component,
            }
            for event in event_order:
                turning_rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                    "days_from_anchor": str(days_from_anchor[j]), "country": "DRC", "metric": metric,
                    "event": event, "horizon": f"+{j+1}", "horizon_date": hdate.isoformat(),
                    "probability": f"{out[event]:.2f}",
                })

    # Spillover: conditional independent destination events given a shared
    # DRC path; the shared path carries DRC trajectory dependence into all
    # destinations.  The union is computed pathwise before averaging.
    base_hazard = 0.00010
    hazard_noise_sd = 0.20
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    p_import = {}
    p_local = {}
    # Spillover window starts after the information cutoff, so the hazard is
    # exposed to forecast increments only, not the pre-cutoff anchor stock.
    future_case_cum = []
    for i in range(N):
        running = 0
        row = []
        for j in range(4):
            running += case_new[i][j]
            row.append(running)
        future_case_cum.append(row)
    for nb in NEIGHBOURS:
        h = [base_hazard * MOVEMENT_WEIGHT[nb] * (1 - 0.35 * PREPAREDNESS[nb]) * math.exp(rng.gauss(0, hazard_noise_sd)) for _ in range(N)]
        local_share = min(0.35, 0.08 + 0.18 * MOVEMENT_WEIGHT[nb] / max(MOVEMENT_WEIGHT.values()) + 0.07 * (1 - PREPAREDNESS[nb]))
        p_import[nb] = [[1 - math.exp(-h[i] * future_case_cum[i][j]) for j in range(4)] for i in range(N)]
        p_local[nb] = [[p_import[nb][i][j] * local_share for j in range(4)] for i in range(N)]
    p_any_import = []
    p_any_local = []
    for i in range(N):
        p_any_import.append([1 - math.prod(1 - p_import[n][i][j] for n in NEIGHBOURS) for j in range(4)])
        p_any_local.append([1 - math.prod(1 - p_local[n][i][j] for n in NEIGHBOURS) for j in range(4)])

    spread_mean = {}
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event, arr in [("imported_case", p_any_import if nb == "ANY_NEIGHBOUR" else p_import[nb]),
                           ("local_transmission", p_any_local if nb == "ANY_NEIGHBOUR" else p_local[nb])]:
            spread_mean[(nb, event)] = [sum(row[j] for row in arr) / N for j in range(4)]
    # First write neighbour rows; union rows are constrained after rounding so
    # the displayed values obey the requested bounds as well as the raw paths.
    for nb in NEIGHBOURS:
        for event in ["imported_case", "local_transmission"]:
            for j, hdate in enumerate(horizons):
                spread_rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                    "source_countries": "DRC", "neighbour_country": nb, "event": event,
                    "horizon": f"+{j+1}", "horizon_date": hdate.isoformat(),
                    "probability": f"{spread_mean[(nb, event)][j]:.3f}",
                })
    for event, raw_union in [("imported_case", p_any_import), ("local_transmission", p_any_local)]:
        for j, hdate in enumerate(horizons):
            neighbor_values = [float(f"{spread_mean[(nb, event)][j]:.3f}") for nb in NEIGHBOURS]
            lower = max(neighbor_values)
            upper = min(1.0, sum(neighbor_values))
            val = min(upper, max(lower, float(f"{sum(row[j] for row in raw_union) / N:.3f}")))
            spread_rows.append({
                "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                "source_countries": "DRC", "neighbour_country": "ANY_NEIGHBOUR", "event": event,
                "horizon": f"+{j+1}", "horizon_date": hdate.isoformat(), "probability": f"{val:.3f}",
            })

    # Present-state ascertainment: one reporting-rate distribution per metric,
    # transformed into its complement and reciprocal.
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVAL_COLS
    under_rows = []
    reporting_params = {"cases": (0.47, 0.45), "deaths": (0.57, 0.40)}
    for metric in ["cases", "deaths"]:
        median_rate, logit_sd = reporting_params[metric]
        z = [rng.gauss(0, 1) for _ in range(N)]
        base_logit = math.log(median_rate / (1 - median_rate))
        logit = [base_logit + logit_sd * v for v in z]
        rate = [1 / (1 + math.exp(-v)) for v in logit]
        transformed = {
            "reporting_rate": rate,
            "underreporting_rate": [1 - v for v in rate],
            "underreporting_factor": [1 / v for v in rate],
        }
        for quantity, arr in transformed.items():
            q = qdict(arr, integer=False)
            under_rows.append({
                "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                "country": "DRC", "metric": metric, "quantity": quantity,
                **{k: (fmt_factor(v) if quantity == "underreporting_factor" else fmt_rate(v)) for k, v in q.items()},
            })

    # Recoverable late reporting for the seven days ending current_week_ending.
    # u is the fraction not yet reported at week end among reports that will
    # eventually arrive.  The Dirichlet allocation makes the partition exact
    # on every simulation path.
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVAL_COLS
    late_rows = []
    late_params = {
        "cases": (0.60, 0.11, [0.15, 0.10, 0.06, 0.03, 0.66]),
        "deaths": (0.64, 0.11, [0.14, 0.10, 0.08, 0.04, 0.64]),
    }
    late_store = {}
    for metric in ["cases", "deaths"]:
        mean_u, sd_u, alloc_mean = late_params[metric]
        var = sd_u**2
        beta_k = mean_u * (1 - mean_u) / var - 1
        u_alpha, u_beta = mean_u * beta_k, (1 - mean_u) * beta_k
        u = [rng.betavariate(u_alpha, u_beta) for _ in range(N)]
        # Concentration 70 leaves meaningful but not extreme allocation noise.
        alloc = []
        for _ in range(N):
            draws = [rng.gammavariate(a * 70.0, 1.0) for a in alloc_mean]
            total = sum(draws)
            alloc.append([v / total for v in draws])
        late_inc = [[u[i] * alloc[i][j] for j in range(4)] for i in range(N)]
        still = [[0.0] * 4 for _ in range(N)]
        for j in range(4):
            for i in range(N):
                still[i][j] = u[i] - sum(late_inc[i][:j + 1])
        late_store[metric] = (u, late_inc, still)
        records = [("unreported_this_week", "0", week0, [[v] for v in u]),]
        for j in range(4):
            records.extend([
                ("late_report_fraction", f"+{j+1}", horizons[j], [[late_inc[i][j]] for i in range(N)]),
                ("still_unreported_fraction", f"+{j+1}", horizons[j], [[still[i][j]] for i in range(N)]),
            ])
        for quantity, horizon, hdate, arr in records:
            q = qdict([row[0] for row in arr], integer=False)
            late_rows.append({
                "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor["date"].isoformat(),
                "current_week_ending": week0.isoformat(), "country": "DRC", "metric": metric,
                "quantity": quantity, "horizon": horizon, "horizon_week_ending": hdate.isoformat(),
                **{k: fmt_rate(v) for k, v in q.items()},
            })

    def write_csv(subdir, name, header, rows):
        path = OUTROOT / subdir / f"{FORECAST_DATE.isoformat()}_full{suffix}.csv"
        with path.open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        return path

    paths = {
        "numbers": write_csv("numbers", "numbers", number_header, number_rows),
        "turning_points": write_csv("turning_points", "turning_points", turning_header, turning_rows),
        "spread": write_csv("spread", "spread", spread_header, spread_rows),
        "underreporting": write_csv("underreporting", "underreporting", under_header, under_rows),
        "future_underreporting": write_csv("future_underreporting", "future_underreporting", late_header, late_rows),
    }

    summary = {
        "forecast_date": FORECAST_DATE.isoformat(), "cutoff": CUTOFF,
        "anchor_date": anchor["date"].isoformat(), "anchor_cases": anchor["cases"], "anchor_deaths": anchor["deaths"],
        "current_week_ending": week0.isoformat(), "horizons": [d.isoformat() for d in horizons],
        "days_from_anchor": days_from_anchor, "interval_days": interval_days,
        "prior_date_for_recent_rate": prior_date.isoformat(), "observed_days": observed_days,
        "recent_cases": recent_cases, "recent_deaths": recent_deaths, "recent_case_rate_7d": case_rate,
        "recent_death_rate_7d": death_rate, "recent_death_case_ratio": observed_ratio,
        "median_new_cases": [qdict([row[j] for row in case_new], integer=True)["median"] for j in range(4)],
        "median_new_deaths": [qdict([row[j] for row in death_new], integer=True)["median"] for j in range(4)],
        "median_cumulative_cases": [qdict([row[j] for row in case_cum], integer=True)["median"] for j in range(4)],
        "median_cumulative_deaths": [qdict([row[j] for row in death_cum], integer=True)["median"] for j in range(4)],
        "paths": {k: str(v.relative_to(ROOT)) for k, v in paths.items()},
        "params": {
            "backlog_median": backlog_median, "backlog_log_sd": backlog_log_sd,
            "case_decline_log_slope": case_decline_log_slope, "death_decline_log_slope": death_decline_log_slope,
            "common_log_sd": common_log_sd, "case_specific_log_sd": case_specific_log_sd,
            "death_specific_log_sd": death_specific_log_sd, "case_dispersion": case_dispersion,
            "death_dispersion": death_dispersion, "scenario_prob": scenario_prob,
            "turning_point": regime_params, "spillover_base_hazard": base_hazard,
            "spillover_hazard_log_sd": hazard_noise_sd, "reporting_params": reporting_params,
            "late_reporting_params": late_params,
        },
    }
    tmp = ROOT / "tmp"
    tmp.mkdir(exist_ok=True)
    (tmp / "2026-10-06_forecast_summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    print(json.dumps(summary, indent=2, default=str))


if __name__ == "__main__":
    main()
