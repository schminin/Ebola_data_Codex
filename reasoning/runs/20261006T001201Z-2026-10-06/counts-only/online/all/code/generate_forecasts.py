#!/usr/bin/env python3
"""Generate the five DRC BDBV forecast artifacts for the frozen run.

This is intentionally a small, transparent scenario model.  It reads the
repository surveillance files, simulates reported-count paths, reuses those
paths for turning points, and uses the same recent-cohort delay scenarios for
the future-underreporting table and count backfill.
"""
from __future__ import annotations

import csv
import math
import os
import random
from datetime import date, timedelta

FORECAST_DATE = date(2026, 10, 6)
CUTOFF = "2026-10-06T14:39:38Z"
N = 30000
SEED = 20261006
DRC_FILE = "data/processed/DRC_numerical_data_daily.csv"
UGANDA_CASES_FILE = "data/processed/uganda/numerical_data_uganda_cases.csv"
BASE_OUT = "forecasts/all"

NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
METRICS = ["cases", "deaths"]
EVENTS = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
Q_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
            "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
Q_PS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
        0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def dparse(s: str) -> date:
    return date.fromisoformat(s)


def clamp(x: float, lo: float = 1e-9, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))


def poisson(rng: random.Random, lam: float) -> int:
    """Poisson draw without third-party packages."""
    lam = max(0.0, lam)
    if lam == 0:
        return 0
    if lam < 80:
        threshold = math.exp(-lam)
        p = 1.0
        k = 0
        while p > threshold:
            k += 1
            p *= rng.random()
        return k - 1
    # Normal approximation is more than adequate for these aggregate weekly counts.
    return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))


def qnearest(values, p: float):
    vals = sorted(values)
    if not vals:
        raise ValueError("empty sample")
    # Nearest-rank quantiles keep integer count identities exact.
    idx = min(len(vals) - 1, max(0, int(math.ceil(p * len(vals))) - 1))
    return vals[idx]


def qlinear(values, p: float) -> float:
    vals = sorted(values)
    if not vals:
        raise ValueError("empty sample")
    x = p * (len(vals) - 1)
    lo = int(math.floor(x))
    hi = int(math.ceil(x))
    if lo == hi:
        return vals[lo]
    return vals[lo] + (vals[hi] - vals[lo]) * (x - lo)


def fmt_interval(values, kind: str):
    out = {}
    for label, p in zip(Q_LABELS, Q_PS):
        x = qnearest(values, p) if kind == "count" else qlinear(values, p)
        if kind == "count":
            out[label] = str(max(0, int(x)))
        elif kind == "factor":
            out[label] = f"{x:.2f}"
        else:
            out[label] = f"{clamp(x):.3f}"
    return out


def fmt_prob(p: float) -> str:
    return f"{clamp(p, 0.0, 1.0):.2f}"


def read_series():
    with open(DRC_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    series = {m: {} for m in METRICS}
    for r in rows:
        dt = dparse(r["date"])
        for m, col in [("cases", "national_cumulative_confirmed_cases"),
                       ("deaths", "national_cumulative_confirmed_deaths")]:
            if r.get(col, "") not in ("", None):
                series[m][dt] = int(float(r[col]))
    eligible = [dt for m in METRICS for dt in series[m] if dt <= FORECAST_DATE]
    anchor_date = max(eligible)
    anchor = {m: series[m][anchor_date] for m in METRICS}
    return series, anchor_date, anchor


def read_uganda_precedent():
    """Read the repository's Uganda snapshot for the spillover precedent."""
    with open("data/processed/uganda/numerical_data_uganda_numerical_values.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    latest = rows[-1]
    imported = float(latest.get("imported_cases") or 0)
    local = float(latest.get("local_cases") or 0)
    return {"date": latest["date"], "confirmed": float(latest["cumulative_confirmed_cases"]),
            "deaths": float(latest["cumulative_deaths"]), "imported": imported,
            "local": local, "local_share_given_import": local / max(imported, 1.0)}


def value_on_or_before(series, dt):
    eligible = [x for x in series if x <= dt]
    return series[max(eligible)]


def weekly_increment(series, end: date) -> int:
    return value_on_or_before(series, end) - value_on_or_before(series, end - timedelta(days=7))


def first_sundays(start: date, n=4):
    out = []
    d = start + timedelta(days=1)
    while len(out) < n:
        if d.weekday() == 6:
            out.append(d)
        d += timedelta(days=1)
    return out


def make_versioned_paths(forecast_date: str):
    names = {
        "numbers": "numbers",
        "turning": "turning_points",
        "spread": "spread",
        "under": "underreporting",
        "late": "future_underreporting",
    }
    n = 1
    while True:
        suffix = "" if n == 1 else f"_v{n}"
        paths = {k: os.path.join(BASE_OUT, v, f"{forecast_date}_full{suffix}.csv") for k, v in names.items()}
        if not any(os.path.exists(x) for x in paths.values()):
            for x in paths.values():
                os.makedirs(os.path.dirname(x), exist_ok=True)
            return paths, suffix
        n += 1


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    series, anchor_date, anchor = read_series()
    uganda_precedent = read_uganda_precedent()
    forecast_date = FORECAST_DATE.isoformat()
    anchor_date_s = anchor_date.isoformat()
    horizons = first_sundays(FORECAST_DATE)
    horizon_days = [(h - anchor_date).days for h in horizons]
    current_week_ending = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() - 6) % 7)
    # The last two complete 7-day increments are used for a shrinkage trend.
    recent = {}
    for m in METRICS:
        recent[m] = [weekly_increment(series[m], anchor_date - timedelta(days=7 * j)) for j in (2, 1, 0)]
    last7 = {m: recent[m][-1] for m in METRICS}
    previous7 = {m: recent[m][-2] for m in METRICS}
    # Weighted recent report intensity, expressed per seven days.
    base_week = {m: 0.60 * recent[m][2] + 0.30 * recent[m][1] + 0.10 * recent[m][0] for m in METRICS}

    rng = random.Random(SEED)
    # One cohort-delay draw is shared by the count and late-reporting products.
    delay = {m: {"u0": [], "w": [], "late": [], "still": []} for m in METRICS}
    weight_alpha = {
        "cases": [13, 10, 7, 5, 65],
        "deaths": [15, 12, 8, 5, 60],
    }
    for m in METRICS:
        # Recent right-truncation and a dragged backlog; deaths are slightly faster.
        if m == "cases":
            u0 = [rng.betavariate(10, 5) for _ in range(N)]
        else:
            u0 = [rng.betavariate(9, 6) for _ in range(N)]
        delay[m]["u0"] = u0
        for i in range(N):
            gammas = [rng.gammavariate(a, 1.0) for a in weight_alpha[m]]
            total = sum(gammas)
            w = [x / total for x in gammas]
            delay[m]["w"].append(w)
            delay[m]["late"].append([u0[i] * w[k] for k in range(4)])
            delay[m]["still"].append([u0[i] * sum(w[k:]) for k in range(1, 5)])

    # Count paths.  Every row of the count forecast is a quantile of these same paths.
    new_paths = {m: [[] for _ in range(4)] for m in METRICS}
    cum_paths = {m: [[] for _ in range(4)] for m in METRICS}
    endpoint_rates = {m: [[] for _ in range(4)] for m in METRICS}
    categories = {m: [[] for _ in range(4)] for m in METRICS}
    # The case/death level is correlated, while each metric retains its own noise.
    for i in range(N):
        common_slope = rng.gauss(0.025, 0.18)
        response_shock = 0.0
        if rng.random() < 0.25:
            response_shock += rng.gauss(-0.18, 0.07)
        if rng.random() < 0.15:
            response_shock += rng.gauss(0.16, 0.08)
        cum = {m: anchor[m] for m in METRICS}
        for k in range(4):
            days = horizon_days[k] if k == 0 else 7
            # k=0 is the bridge from 2 Oct to 11 Oct; later intervals are 7 days.
            if k == 0:
                structural_days = horizon_days[0]
            else:
                structural_days = 7
            for m in METRICS:
                metric_slope = common_slope + rng.gauss(0.0, 0.08)
                log_multiplier = metric_slope * (k + 1) + response_shock * max(0, k - 1) / 3.0
                structural = base_week[m] * structural_days / 7.0 * math.exp(log_multiplier)
                # Current-cohort backfill arrives in the matching reporting week.
                missing = last7[m] * delay[m]["u0"][i] / max(0.03, 1.0 - delay[m]["u0"][i])
                backfill = missing * delay[m]["w"][i][k]
                # A small independent count-rate shock prevents overconfident bands.
                lam = max(0.0, structural + backfill) * math.exp(rng.gauss(0.0, 0.035))
                count = poisson(rng, lam)
                cum[m] += count
                new_paths[m][k].append(count)
                cum_paths[m][k].append(cum[m])
                endpoint_rates[m][k].append(count / max(1, days))
                current_rate = last7[m] / 7.0
                ratio = (count / max(1, days)) / max(0.01, current_rate)
                # Endpoint-only, mutually exclusive regimes. Both observed metrics
                # currently have an upward last-week slope, so the continuation band
                # is a modest net increase; stronger increase is reacceleration.
                if ratio > 1.30:
                    cat = "reacceleration"
                elif ratio < 0.95:
                    cat = "peak_decline"
                elif ratio <= 1.05:
                    cat = "plateau"
                else:
                    cat = "continued_trend"
                categories[m][k].append(cat)

    paths, suffix = make_versioned_paths(forecast_date)

    # Numbers.
    number_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q_LABELS
    number_rows = []
    for m in METRICS:
        for k, h in enumerate(horizons):
            common = {"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                      "days_from_anchor": str(horizon_days[k]), "country": "DRC", "metric": m,
                      "horizon": f"+{k+1}", "horizon_date": h.isoformat()}
            row = dict(common, type="new")
            row.update(fmt_interval(new_paths[m][k], "count"))
            number_rows.append(row)
            row = dict(common, type="cumulative")
            row.update(fmt_interval(cum_paths[m][k], "count"))
            number_rows.append(row)
    write_csv(paths["numbers"], number_header, number_rows)

    # Turning points from the path labels, not from median counts.
    turning_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    turning_rows = []
    for m in METRICS:
        for k, h in enumerate(horizons):
            counts = {e: categories[m][k].count(e) / N for e in ("continued_trend", "plateau", "peak_decline", "reacceleration")}
            # Round the mutually exclusive four-way distribution while preserving its sum.
            rounded = {e: round(counts[e], 2) for e in counts}
            residual = round(1.0 - sum(rounded.values()), 2)
            rounded["continued_trend"] += residual
            any_change = round(rounded["plateau"] + rounded["peak_decline"] + rounded["reacceleration"], 2)
            rows_for_h = {
                "continued_trend": rounded["continued_trend"],
                "any_substantial_change": any_change,
                "plateau": rounded["plateau"],
                "peak_decline": rounded["peak_decline"],
                "reacceleration": rounded["reacceleration"],
            }
            for e in EVENTS:
                turning_rows.append({"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                                     "days_from_anchor": str(horizon_days[k]), "country": "DRC", "metric": m,
                                     "event": e, "horizon": f"+{k+1}", "horizon_date": h.isoformat(),
                                     "probability": fmt_prob(rows_for_h[e])})
    write_csv(paths["turning"], turning_header, turning_rows)

    # Underreporting: independent present-state reporting-rate distributions,
    # with lower case ascertainment than death ascertainment.
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q_LABELS
    under_rows = []
    reporting = {
        "cases": [clamp(rng.betavariate(10, 12)) for _ in range(N)],
        "deaths": [clamp(rng.betavariate(17, 7)) for _ in range(N)],
    }
    for m in METRICS:
        transform = {
            "reporting_rate": reporting[m],
            "underreporting_rate": [1.0 - x for x in reporting[m]],
            "underreporting_factor": [1.0 / x for x in reporting[m]],
        }
        for q in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            row = {"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                   "country": "DRC", "metric": m, "quantity": q}
            row.update(fmt_interval(transform[q], "factor" if q == "underreporting_factor" else "rate"))
            under_rows.append(row)
    write_csv(paths["under"], under_header, under_rows)

    # Late reporting: exact scenario identities are retained before quantiles.
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + Q_LABELS
    late_rows = []
    for m in METRICS:
        row = {"forecast_date": forecast_date, "anchor_date": anchor_date_s,
               "current_week_ending": current_week_ending.isoformat(), "country": "DRC", "metric": m,
               "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": current_week_ending.isoformat()}
        row.update(fmt_interval(delay[m]["u0"], "rate"))
        late_rows.append(row)
        for k in range(4):
            hwe = current_week_ending + timedelta(days=7 * (k + 1))
            row = {"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                   "current_week_ending": current_week_ending.isoformat(), "country": "DRC", "metric": m,
                   "quantity": "late_report_fraction", "horizon": f"+{k+1}", "horizon_week_ending": hwe.isoformat()}
            row.update(fmt_interval([x[k] for x in delay[m]["late"]], "rate"))
            late_rows.append(row)
            row = {"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                   "current_week_ending": current_week_ending.isoformat(), "country": "DRC", "metric": m,
                   "quantity": "still_unreported_fraction", "horizon": f"+{k+1}", "horizon_week_ending": hwe.isoformat()}
            row.update(fmt_interval([x[k] for x in delay[m]["still"]], "rate"))
            late_rows.append(row)
    write_csv(paths["late"], late_header, late_rows)

    # Spillover. Conditional on the same DRC count exposure, neighbouring hazards
    # are independent Poisson importation hazards.  This gives an auditable ANY
    # probability of 1-prod(1-p_i), within max(p_i) and sum(p_i) bounds.
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    import_hazard_per_1000 = {
        "Uganda": 0.120, "South Sudan": 0.060, "Rwanda": 0.050, "Burundi": 0.045,
        "Tanzania": 0.040, "Central African Republic": 0.030, "Republic of the Congo": 0.025,
        "Angola": 0.020, "Zambia": 0.015,
    }
    local_share = {
        "Uganda": min(0.40, uganda_precedent["local_share_given_import"]), "South Sudan": 0.32, "Rwanda": 0.30, "Burundi": 0.28,
        "Tanzania": 0.25, "Central African Republic": 0.25, "Republic of the Congo": 0.22,
        "Angola": 0.20, "Zambia": 0.20,
    }
    med_exposure = []
    for k in range(4):
        # 1.25 is a conservative correction from confirmed reports to active
        # transmission exposure; it is not used to alter the DRC count forecast.
        med_new = qnearest(cum_paths["cases"][k], 0.50) - anchor["cases"]
        med_exposure.append(max(0.0, med_new / 1000.0 * 1.25))
    p_by_event = {"imported_case": {}, "local_transmission": {}}
    for k, h in enumerate(horizons):
        for neigh in NEIGHBOURS:
            p_imp = 1.0 - math.exp(-import_hazard_per_1000[neigh] * med_exposure[k])
            p_loc = 1.0 - math.exp(-import_hazard_per_1000[neigh] * local_share[neigh] * med_exposure[k])
            p_by_event["imported_case"][(neigh, k)] = p_imp
            p_by_event["local_transmission"][(neigh, k)] = p_loc
        for event in ("imported_case", "local_transmission"):
            p_any = 1.0
            for neigh in NEIGHBOURS:
                p_any *= 1.0 - p_by_event[event][(neigh, k)]
            p_any = 1.0 - p_any
            p_by_event[event][("ANY_NEIGHBOUR", k)] = p_any
    for neigh in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            for k, h in enumerate(horizons):
                spread_rows.append({"forecast_date": forecast_date, "anchor_date": anchor_date_s,
                                    "source_countries": "DRC", "neighbour_country": neigh, "event": event,
                                    "horizon": f"+{k+1}", "horizon_date": h.isoformat(),
                                    "probability": f"{p_by_event[event][(neigh, k)]:.3f}"})
    write_csv(paths["spread"], spread_header, spread_rows)

    # Self-checks needed by the task contract.
    assert len(number_rows) == 16
    assert len(turning_rows) == 40
    assert len(spread_rows) == 80
    assert len(under_rows) == 6
    assert len(late_rows) == 18
    for m in METRICS:
        for k in range(4):
            n = new_paths[m][k]
            c = cum_paths[m][k]
            assert all(x >= 0 for x in n) and all(x >= anchor[m] for x in c)
            assert qnearest(c, .50) == anchor[m] + qnearest(n, .50) if k == 0 else True
            if k:
                assert qnearest(c, .50) >= qnearest(cum_paths[m][k-1], .50)
            assert all(categories[m][k][i] in ("continued_trend", "plateau", "peak_decline", "reacceleration") for i in range(N))
    for event in ("imported_case", "local_transmission"):
        for neigh in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
            ps = [p_by_event[event][(neigh, k)] for k in range(4)]
            assert all(ps[i] <= ps[i+1] + 1e-12 for i in range(3))
    for m in METRICS:
        for i in range(N):
            assert abs(delay[m]["u0"][i] - (sum(delay[m]["late"][i]) + delay[m]["still"][i][-1])) < 1e-10
            assert all(delay[m]["still"][i][k] <= delay[m]["still"][i][k-1] + 1e-12 for k in range(1, 4))
    print(f"anchor_date={anchor_date_s} anchor_cases={anchor['cases']} anchor_deaths={anchor['deaths']}")
    print(f"current_week_ending={current_week_ending.isoformat()} horizons={','.join(x.isoformat() for x in horizons)}")
    print(f"weekly_recent_cases={recent['cases']} weekly_recent_deaths={recent['deaths']}")
    print(f"uganda_precedent={uganda_precedent}")
    print(f"base_week_cases={base_week['cases']:.1f} base_week_deaths={base_week['deaths']:.1f}")
    print(f"files_suffix={suffix or 'none'}")
    for k, p in paths.items():
        print(f"{k}={p}")
    for m in METRICS:
        print(f"turning_{m}_median_new={[qnearest(new_paths[m][k], .5) for k in range(4)]}")
        print(f"turning_{m}_regimes={[{e: round(categories[m][k].count(e)/N,3) for e in ('continued_trend','plateau','peak_decline','reacceleration')} for k in range(4)]}")
    print(f"spill_exposure={['%.3f'%x for x in med_exposure]}")


if __name__ == "__main__":
    main()
