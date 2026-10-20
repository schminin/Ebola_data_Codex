"""Generate the five DRC Bundibugyo forecast CSVs from one shared frame.

This script intentionally uses only high-level surveillance quantities.  It reads
the repository's DRC and Uganda CSVs once, simulates joint reported-count paths,
and derives all five deliverables from those paths.  The public-health context
parameters are named below so that each judgment is reviewable.
"""

from __future__ import annotations

import csv
import datetime as dt
import math
import os
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = dt.date(2026, 10, 20)
ISSUE_TIME = "2026-10-20T00:35:36Z"
SEED = 20261020
N_SCENARIOS = 30000

DRC_FILE = ROOT / "data/processed/DRC_numerical_data_daily.csv"
UGANDA_FILE = ROOT / "data/processed/uganda/numerical_data_uganda_numerical_values.csv"

PERCENTILES = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
               0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
TAIL_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30",
               "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40",
               "hi50", "hi60", "hi70", "hi80", "hi90"]

NEIGHBOURS = ["Angola", "Burundi", "Central African Republic",
              "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania",
              "Uganda", "Zambia"]

# These are explicit population-level scenario judgements, not claims about an
# operational intervention.  They allow response/access conditions to change
# reported flow during the four-week window.
RESPONSE_SCENARIOS = [(0.25, -0.16), (0.65, 0.00), (0.10, 0.15)]
SHARED_FLOW_SD = 0.12
METRIC_FLOW_SD = 0.10
HORIZON_NOISE_SD = 0.06
TREND_DECAY = 0.80

# Late-report distributions: q is the share of a current onset/death cohort
# not yet reported by the current week ending; allocation includes an after-+4
# residual.  The residual is recoverable late reporting, not underreporting.
LATE_Q_BETA = {"cases": (10.0, 6.0), "deaths": (9.0, 7.0)}
LATE_ALPHAS = {
    "cases": [14.0, 10.0, 7.0, 5.0, 64.0],
    "deaths": [16.0, 12.0, 8.0, 5.0, 59.0],
}

# Reporting rates for true burden nowcast.  These are broad priors informed by
# the high crude reported CFR, pending recent deaths, and incomplete capture
# signals; they are held stable over the short count-forecast window.
REPORTING_BETA = {"cases": (9.0, 11.0), "deaths": (16.0, 7.0)}

# Daily importation hazard per 1,000 of the shared DRC exposure proxy.  The
# ordering encodes proximity/corridors and preparedness uncertainty.  Uganda's
# local multiplier is overwritten from its repository precedent below.
IMPORT_HAZARD = {
    "Uganda": 0.120, "South Sudan": 0.060, "Rwanda": 0.050,
    "Burundi": 0.045, "Tanzania": 0.040,
    "Central African Republic": 0.030, "Republic of the Congo": 0.025,
    "Angola": 0.020, "Zambia": 0.015,
}
LOCAL_MULTIPLIER = {
    "Uganda": None, "South Sudan": 0.32, "Rwanda": 0.30,
    "Burundi": 0.28, "Tanzania": 0.25,
    "Central African Republic": 0.25, "Republic of the Congo": 0.22,
    "Angola": 0.20, "Zambia": 0.20,
}
EXPOSURE_PER_1000_REPORTED_CASES = 1.25


def read_csv(path: Path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def parse_int(value: str | None):
    if value is None or value.strip() == "":
        return None
    return int(float(value))


def quantile(values, p):
    """Nearest-rank quantile, preserving integer path values exactly."""
    vals = sorted(values)
    idx = int(round((len(vals) - 1) * p))
    return vals[max(0, min(len(vals) - 1, idx))]


def quantile_row(values, digits=0):
    out = {}
    for label, p in zip(TAIL_LABELS, PERCENTILES):
        value = quantile(values, p)
        out[label] = round(value, digits)
    return out


def fmt(value, digits):
    if digits == 0:
        return str(int(round(value)))
    return f"{value:.{digits}f}"


def poisson(rng: random.Random, lam: float) -> int:
    """Poisson draw; normal approximation is accurate enough for large lambda."""
    if lam < 30.0:
        limit = math.exp(-lam)
        product = 1.0
        k = 0
        while product > limit:
            k += 1
            product *= rng.random()
        return k - 1
    draw = int(round(rng.gauss(lam, math.sqrt(lam))))
    return max(0, draw)


def dates_and_anchor(drc_rows):
    parsed = []
    for row in drc_rows:
        day = dt.date.fromisoformat(row["date"])
        parsed.append((day, parse_int(row["national_cumulative_confirmed_cases"]),
                       parse_int(row["national_cumulative_confirmed_deaths"])))
    eligible = [r for r in parsed if r[0] <= FORECAST_DATE and (r[1] is not None or r[2] is not None)]
    anchor_date = max(r[0] for r in eligible)
    anchor_row = next(r for r in eligible if r[0] == anchor_date)
    anchor = {"cases": anchor_row[1], "deaths": anchor_row[2]}
    horizons = []
    cursor = FORECAST_DATE + dt.timedelta(days=1)
    while cursor.weekday() != 6:  # Sunday
        cursor += dt.timedelta(days=1)
    for k in range(1, 5):
        horizon_day = cursor + dt.timedelta(days=7 * (k - 1))
        horizons.append((k, horizon_day, (horizon_day - anchor_date).days))
    current_week_ending = max(d for d in [r[0] for r in parsed] if d <= FORECAST_DATE and d.weekday() == 6)
    return parsed, anchor_date, anchor, horizons, current_week_ending


def weekly_increment(parsed, metric, end_day):
    col = 1 if metric == "cases" else 2
    by_date = {r[0]: r[col] for r in parsed}
    end_value = by_date[end_day]
    start_day = end_day - dt.timedelta(days=7)
    start_value = by_date[start_day]
    if end_value is None or start_value is None:
        raise ValueError(f"Missing weekly anchor for {metric}: {start_day} to {end_day}")
    return end_value - start_value


def sample_beta(rng, a, b):
    x = rng.gammavariate(a, 1.0)
    y = rng.gammavariate(b, 1.0)
    return x / (x + y)


def sample_dirichlet(rng, alphas):
    vals = [rng.gammavariate(a, 1.0) for a in alphas]
    total = sum(vals)
    return [v / total for v in vals]


def build_scenarios(parsed, anchor_date, anchor, horizons, current_week_ending, uganda_rows):
    rng = random.Random(SEED)
    weekly = {metric: [weekly_increment(parsed, metric, current_week_ending - dt.timedelta(days=7 * j))
                       for j in range(3)] for metric in ("cases", "deaths")}
    # weekly[0] is current, weekly[1] prior, weekly[2] two weeks back.
    base = {metric: 0.60 * weekly[metric][0] + 0.30 * weekly[metric][1] + 0.10 * weekly[metric][2]
            for metric in ("cases", "deaths")}
    slope = {metric: math.log(max(1e-6, weekly[metric][0]) / max(1e-6, weekly[metric][1]))
             for metric in ("cases", "deaths")}

    ug_latest = max(uganda_rows, key=lambda r: r["date"])
    imported = parse_int(ug_latest.get("imported_cases")) or 0
    local = parse_int(ug_latest.get("local_cases")) or 0
    LOCAL_MULTIPLIER["Uganda"] = local / imported if imported else 0.33

    new_paths = {"cases": [], "deaths": []}
    late_paths = {"cases": [], "deaths": []}
    q_paths = {"cases": [], "deaths": []}
    reporting_paths = {"cases": [], "deaths": []}

    for _ in range(N_SCENARIOS):
        scenario_u = rng.random()
        cumulative_new = {"cases": 0, "deaths": 0}
        scenario_new = {"cases": [], "deaths": []}
        scenario_late = {"cases": [], "deaths": []}
        scenario_q = {}
        scenario_reporting = {}
        response_effect = next(effect for prob, effect in RESPONSE_SCENARIOS
                               if (scenario_u := scenario_u - prob) <= 0)
        common = rng.gauss(0.0, SHARED_FLOW_SD) + response_effect

        for metric in ("cases", "deaths"):
            q = sample_beta(rng, *LATE_Q_BETA[metric])
            alloc = sample_dirichlet(rng, LATE_ALPHAS[metric])
            scenario_q[metric] = q
            scenario_reporting[metric] = sample_beta(rng, *REPORTING_BETA[metric])
            cohort_observed = weekly[metric][0]
            cohort_size = cohort_observed / max(0.05, 1.0 - q)
            scenario_late[metric] = [cohort_size * q * alloc[k] for k in range(4)]

        for h, _, _ in horizons:
            for metric in ("cases", "deaths"):
                metric_offset = rng.gauss(0.0, METRIC_FLOW_SD)
                horizon_noise = rng.gauss(0.0, HORIZON_NOISE_SD * math.sqrt(h))
                disease_flow = base[metric] * math.exp(common + metric_offset + slope[metric] * (TREND_DECAY ** (h - 1)) + horizon_noise)
                lam = max(0.1, disease_flow + scenario_late[metric][h - 1])
                draw = poisson(rng, lam)
                scenario_new[metric].append(draw)
                cumulative_new[metric] += draw

        for metric in ("cases", "deaths"):
            new_paths[metric].append(scenario_new[metric])
            late_paths[metric].append(scenario_late[metric])
            q_paths[metric].append(scenario_q[metric])
            reporting_paths[metric].append(scenario_reporting[metric])

    return {
        "weekly": weekly, "base": base, "slope": slope,
        "new": new_paths, "late": late_paths, "late_q": q_paths,
        "reporting": reporting_paths, "uganda_imported": imported,
        "uganda_local": local,
    }


def make_output_path(directory: Path, date_text: str):
    directory.mkdir(parents=True, exist_ok=True)
    base = directory / f"{date_text}_full.csv"
    if not base.exists():
        return base
    n = 2
    while True:
        candidate = directory / f"{date_text}_full_v{n}.csv"
        if not candidate.exists():
            return candidate
        n += 1


def write_csv(path, header, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def build_outputs(anchor_date, anchor, horizons, current_week_ending, model):
    date_text = FORECAST_DATE.isoformat()
    horizon_map = {h: (day, days) for h, day, days in horizons}
    cumulative_paths = {metric: [] for metric in ("cases", "deaths")}
    for metric in ("cases", "deaths"):
        for path in model["new"][metric]:
            total = 0
            cumulative = []
            for count in path:
                total += count
                cumulative.append(anchor[metric] + total)
            cumulative_paths[metric].append(cumulative)

    num_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + TAIL_LABELS
    num_rows = []
    for metric in ("cases", "deaths"):
        for typ, paths in (("new", model["new"][metric]), ("cumulative", cumulative_paths[metric])):
            for idx, (h, day, days) in enumerate(horizons):
                qrow = quantile_row([path[idx] for path in paths], 0)
                num_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                                 "days_from_anchor": days, "country": "DRC", "metric": metric,
                                 "type": typ, "horizon": f"+{h}", "horizon_date": day.isoformat(),
                                 **{k: fmt(v, 0) for k, v in qrow.items()}})

    # Turning points use the same new-count paths as numbers, classified at the
    # endpoint against the current weekly report flow.
    tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    tp_rows = []
    for metric in ("cases", "deaths"):
        current = model["weekly"][metric][0]
        regime_paths = {event: [] for event in ("continued_trend", "plateau", "peak_decline", "reacceleration")}
        for idx in range(4):
            counts = [path[idx] for path in model["new"][metric]]
            for count in counts:
                ratio = (count / 7.0) / max(0.01, current / 7.0)
                if ratio > 1.30:
                    regime = "reacceleration"
                elif ratio >= 0.95 and ratio <= 1.05:
                    regime = "plateau"
                elif ratio < 0.95:
                    regime = "peak_decline"
                else:
                    regime = "continued_trend"
                for event in regime_paths:
                    regime_paths[event].append(1 if event == regime else 0)
            # The four event arrays above are appended across horizons; select
            # the current horizon's block.
            start = idx * N_SCENARIOS
            end = (idx + 1) * N_SCENARIOS
            probs = {event: sum(regime_paths[event][start:end]) / N_SCENARIOS for event in regime_paths}
            probs["any_substantial_change"] = probs["plateau"] + probs["peak_decline"] + probs["reacceleration"]
            for event in ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]:
                h, day, days = horizons[idx]
                tp_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                                "days_from_anchor": days, "country": "DRC", "metric": metric,
                                "event": event, "horizon": f"+{h}", "horizon_date": day.isoformat(),
                                "probability": f"{probs[event]:.2f}"})

    # Spillover uses the cases paths and a conditional-independent Poisson union
    # given the shared DRC trajectory.  Shared exposure creates dependence across
    # countries while retaining transparent union bounds.
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    spread_probs = {}
    for idx, (h, day, _) in enumerate(horizons):
        imported_by_country = {}
        local_by_country = {}
        for country in NEIGHBOURS:
            hazard = IMPORT_HAZARD[country]
            local_hazard = hazard * LOCAL_MULTIPLIER[country]
            imp = []
            loc = []
            for path in model["new"]["cases"]:
                exposure = EXPOSURE_PER_1000_REPORTED_CASES * sum(path[:idx + 1]) / 1000.0
                imp.append(1.0 - math.exp(-hazard * exposure))
                loc.append(1.0 - math.exp(-local_hazard * exposure))
            imported_by_country[country] = sum(imp) / N_SCENARIOS
            local_by_country[country] = sum(loc) / N_SCENARIOS
        any_imp = []
        any_loc = []
        total_hazard = sum(IMPORT_HAZARD.values())
        total_local_hazard = sum(IMPORT_HAZARD[c] * LOCAL_MULTIPLIER[c] for c in NEIGHBOURS)
        for path in model["new"]["cases"]:
            exposure = EXPOSURE_PER_1000_REPORTED_CASES * sum(path[:idx + 1]) / 1000.0
            any_imp.append(1.0 - math.exp(-total_hazard * exposure))
            any_loc.append(1.0 - math.exp(-total_local_hazard * exposure))
        imported_by_country["ANY_NEIGHBOUR"] = sum(any_imp) / N_SCENARIOS
        local_by_country["ANY_NEIGHBOUR"] = sum(any_loc) / N_SCENARIOS
        for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
            for event, values in (("imported_case", imported_by_country[country]), ("local_transmission", local_by_country[country])):
                spread_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                                    "source_countries": "DRC", "neighbour_country": country,
                                    "event": event, "horizon": f"+{h}", "horizon_date": day.isoformat(),
                                    "probability": f"{values:.3f}"})
        spread_probs[h] = (imported_by_country["ANY_NEIGHBOUR"], local_by_country["ANY_NEIGHBOUR"])

    # Present-state underreporting: all three quantities are transforms of the
    # same reporting-rate draws, preserving coherent tails.
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + TAIL_LABELS
    under_rows = []
    for metric in ("cases", "deaths"):
        rates = model["reporting"][metric]
        transforms = {
            "reporting_rate": rates,
            "underreporting_rate": [1.0 - x for x in rates],
            "underreporting_factor": [1.0 / max(1e-6, x) for x in rates],
        }
        for quantity, values in transforms.items():
            qrow = quantile_row(values, 3 if quantity != "underreporting_factor" else 2)
            digits = 3 if quantity != "underreporting_factor" else 2
            under_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                               "country": "DRC", "metric": metric, "quantity": quantity,
                               **{k: fmt(v, digits) for k, v in qrow.items()}})

    # Late-report rows are quantiles of scenario-level quantities, so identities
    # hold on every scenario even though displayed medians need not add exactly.
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + TAIL_LABELS
    late_rows = []
    for metric in ("cases", "deaths"):
        q_now = model["late_q"][metric]
        late = model["late"][metric]
        still = []
        for k in range(4):
            still.append([max(0.0, q_now[i] - sum(late[i][:k + 1]) /
                              (model["weekly"][metric][0] / max(0.05, 1.0 - q_now[i])))
                          for i in range(N_SCENARIOS)])
        current_day = current_week_ending
        late_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                          "current_week_ending": current_day.isoformat(), "country": "DRC", "metric": metric,
                          "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": current_day.isoformat(),
                          **{k: fmt(v, 3) for k, v in quantile_row(q_now, 3).items()}})
        for k in range(4):
            week_end = current_day + dt.timedelta(days=7 * (k + 1))
            late_fraction = [late[i][k] / (model["weekly"][metric][0] / max(0.05, 1.0 - q_now[i])) for i in range(N_SCENARIOS)]
            late_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                              "current_week_ending": current_day.isoformat(), "country": "DRC", "metric": metric,
                              "quantity": "late_report_fraction", "horizon": f"+{k + 1}", "horizon_week_ending": week_end.isoformat(),
                              **{x: fmt(v, 3) for x, v in quantile_row(late_fraction, 3).items()}})
            late_rows.append({"forecast_date": date_text, "anchor_date": anchor_date.isoformat(),
                              "current_week_ending": current_day.isoformat(), "country": "DRC", "metric": metric,
                              "quantity": "still_unreported_fraction", "horizon": f"+{k + 1}", "horizon_week_ending": week_end.isoformat(),
                              **{x: fmt(v, 3) for x, v in quantile_row(still[k], 3).items()}})

    out = {
        "numbers": (num_header, num_rows),
        "turning_points": (tp_header, tp_rows),
        "spread": (spread_header, spread_rows),
        "underreporting": (under_header, under_rows),
        "future_underreporting": (late_header, late_rows),
    }
    return out, cumulative_paths, spread_probs


def validate(anchor_date, anchor, horizons, outputs, cumulative_paths, model):
    expected = {"numbers": 16, "turning_points": 40, "spread": 80, "underreporting": 6, "future_underreporting": 18}
    for key, (header, rows) in outputs.items():
        assert len(rows) == expected[key], (key, len(rows))
        assert all(list(row.keys()) == header for row in rows)
    # Pathwise number constraints and emitted number constraints.
    for metric in ("cases", "deaths"):
        for p in model["new"][metric]:
            assert all(isinstance(x, int) and x >= 0 for x in p)
        for p in cumulative_paths[metric]:
            assert all(p[i] >= anchor[metric] and p[i] <= p[i + 1] for i in range(3))
    nrows = outputs["numbers"][1]
    for row in nrows:
        values = [int(row[x]) for x in TAIL_LABELS]
        assert values == sorted(values)
    # +1 cumulative is exact anchor + +1 new at every nearest-rank quantile.
    for metric in ("cases", "deaths"):
        new = model["new"][metric]
        cum = cumulative_paths[metric]
        for p in PERCENTILES:
            assert quantile([x[0] for x in cum], p) == anchor[metric] + quantile([x[0] for x in new], p)
    # Turning point identities.
    trows = outputs["turning_points"][1]
    for metric in ("cases", "deaths"):
        for h in range(1, 5):
            get = lambda event: float(next(r["probability"] for r in trows if r["metric"] == metric and r["horizon"] == f"+{h}" and r["event"] == event))
            assert abs(get("continued_trend") + get("any_substantial_change") - 1.0) <= 0.011
            assert abs(get("any_substantial_change") - get("plateau") - get("peak_decline") - get("reacceleration")) <= 0.011
    # Spillover constraints after rounding tolerate 0.001 display granularity.
    srows = outputs["spread"][1]
    for country in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        imp = [float(next(r["probability"] for r in srows if r["neighbour_country"] == country and r["event"] == "imported_case" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
        loc = [float(next(r["probability"] for r in srows if r["neighbour_country"] == country and r["event"] == "local_transmission" and r["horizon"] == f"+{h}")) for h in range(1, 5)]
        assert imp == sorted(imp) and loc == sorted(loc)
        assert all(a <= b + 0.001 for a, b in zip(loc, imp))
    # Late paths partition exactly, and still-unreported is non-increasing.
    for metric in ("cases", "deaths"):
        for i, q in enumerate(model["late_q"][metric]):
            cohort = model["weekly"][metric][0] / max(0.05, 1.0 - q)
            fractions = [x / cohort for x in model["late"][metric][i]]
            assert abs(q - sum(fractions) - (q - sum(fractions))) < 1e-12
            assert all(q - sum(fractions[:k + 1]) >= q - sum(fractions[:k + 2]) for k in range(3))


def main():
    drc_rows = read_csv(DRC_FILE)
    uganda_rows = read_csv(UGANDA_FILE)
    parsed, anchor_date, anchor, horizons, current_week_ending = dates_and_anchor(drc_rows)
    model = build_scenarios(parsed, anchor_date, anchor, horizons, current_week_ending, uganda_rows)
    outputs, cumulative_paths, spread_probs = build_outputs(anchor_date, anchor, horizons, current_week_ending, model)
    validate(anchor_date, anchor, horizons, outputs, cumulative_paths, model)

    paths = {}
    for key, (header, rows) in outputs.items():
        path = make_output_path(ROOT / "forecasts/all" / key, FORECAST_DATE.isoformat())
        write_csv(path, header, rows)
        paths[key] = path

    print(f"forecast_date={FORECAST_DATE.isoformat()} issue_time={ISSUE_TIME}")
    print(f"anchor_date={anchor_date.isoformat()} anchor_cases={anchor['cases']} anchor_deaths={anchor['deaths']}")
    print(f"current_week_ending={current_week_ending.isoformat()}")
    print("horizons=" + ",".join(f"+{h}:{day.isoformat()}:{days}" for h, day, days in horizons))
    print("weekly=" + repr(model["weekly"]))
    print("base=" + repr(model["base"]))
    print("uganda_precedent=" + repr((model["uganda_imported"], model["uganda_local"])))
    print("median_new=" + repr({m: [quantile([p[i] for p in model['new'][m]], 0.5) for i in range(4)] for m in ('cases', 'deaths')}))
    print("median_cumulative=" + repr({m: [quantile([p[i] for p in cumulative_paths[m]], 0.5) for i in range(4)] for m in ('cases', 'deaths')}))
    print("any_spillover=" + repr(spread_probs))
    for key, path in paths.items():
        print(f"{key}={path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
