#!/usr/bin/env python3
"""Generate the DRC-only Bundibugyo five-file forecast set.

The model is intentionally population-level.  It uses the repository's DRC
report-date cumulative confirmed series as the only current-outbreak count
input.  A seeded ensemble of negative-binomial weekly reported-count paths is
used for Numbers and Turning Points; the same paths drive spillover.  Separate
seeded reporting-delay and ascertainment ensembles supply the two reporting
deliverables.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = dt.date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
CUTOFF = dt.date(2026, 9, 29)
N = 60000
Q_LEVELS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
Q_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
            "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
HORIZONS = [1, 2, 3, 4]
HORIZON_DATES = [dt.date(2026, 10, 4), dt.date(2026, 10, 11), dt.date(2026, 10, 18), dt.date(2026, 10, 25)]
HORIZON_DAYS = [8, 15, 22, 29]
INTERVAL_DAYS = [8, 7, 7, 7]
CURRENT_WEEK_ENDING = dt.date(2026, 9, 27)

NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]

NUM_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon",
              "horizon_date"] + Q_LABELS
TURN_HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon",
               "horizon_date", "probability"]
SPREAD_HEADER = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon",
                 "horizon_date", "probability"]
UNDER_HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q_LABELS
LATE_HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon",
               "horizon_week_ending"] + Q_LABELS


def read_drc():
    rows = []
    with (ROOT / "data/processed/DRC_numerical_data_daily.csv").open(newline="") as f:
        for r in csv.DictReader(f):
            d = dt.date.fromisoformat(r["date"])
            c = r["national_cumulative_confirmed_cases"]
            de = r["national_cumulative_confirmed_deaths"]
            rows.append({"date": d, "cases": int(c) if c else None, "deaths": int(de) if de else None})
    return sorted(rows, key=lambda x: x["date"])


def latest_value(rows, metric, on_or_before):
    vals = [r for r in rows if r["date"] <= on_or_before and r[metric] is not None]
    return vals[-1]


def qdict(values, integer=False, decimals=3):
    a = sorted(values)
    n = len(a)
    out = []
    for pct in Q_LEVELS:
        pos = (n - 1) * pct / 100.0
        lo = int(math.floor(pos))
        hi = int(math.ceil(pos))
        val = a[lo] + (a[hi] - a[lo]) * (pos - lo)
        out.append(val)
    if integer:
        out = [int(round(x)) for x in out]
    else:
        out = [round(x, decimals) for x in out]
    return dict(zip(Q_LABELS, out))


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def fmt_date(x):
    return x.isoformat()


def versioned_stem():
    base = FORECAST_DATE.isoformat() + "_full"
    n = 0
    while True:
        suffix = "" if n == 0 else f"_v{n+1}"
        stem = base + suffix
        paths = [ROOT / f"forecasts/all/{d}/{stem}.csv" for d in
                 ["numbers", "turning_points", "spread", "underreporting", "future_underreporting"]]
        reason_name = f"{FORECAST_DATE.isoformat()}_all-forecast-full" + ("" if n == 0 else f"_v{n+1}") + ".md"
        reason = ROOT / "reasoning" / reason_name
        if not any(p.exists() for p in paths) and not reason.exists():
            return stem, reason
        n += 1


def poisson(mean, rng):
    if mean <= 0:
        return 0
    if mean < 30:
        # Knuth's exact method is adequate for the small residual means here.
        limit = math.exp(-mean)
        k, p = 0, 1.0
        while p > limit:
            k += 1
            p *= rng.random()
        return k - 1
    # For the high weekly means, a continuity-corrected normal approximation
    # avoids a third-party dependency while preserving integer count paths.
    return max(0, int(round(rng.gauss(mean, math.sqrt(mean)))))


def negbin(mean, dispersion, rng):
    """Gamma-Poisson draw with Var = mean + mean^2/dispersion."""
    shape = dispersion
    scale = max(mean, 1e-9) / shape
    return poisson(rng.gammavariate(shape, scale), rng)


def make_count_ensemble(rows, anchor_date, anchors):
    """Return new and cumulative paths.  All count rows are report-date counts."""
    rng = random.Random(20260929)
    # Complete Sunday-ending reported additions before the right-truncated week.
    def value_on(d, metric):
        return latest_value(rows, metric, d)[metric]

    complete_ends = [dt.date(2026, 8, 30), dt.date(2026, 9, 6), dt.date(2026, 9, 13), dt.date(2026, 9, 20)]
    week7 = {}
    for metric in ("cases", "deaths"):
        vals = []
        for end in complete_ends:
            vals.append(value_on(end, metric) - value_on(end - dt.timedelta(days=7), metric))
        week7[metric] = vals

    partial_days = 6  # 2026-09-21 through the latest DRC row, 2026-09-26.
    partial = {m: value_on(anchor_date, m) - value_on(dt.date(2026, 9, 20), m) for m in ("cases", "deaths")}
    # The right-truncation multiplier is a named backlog parameter: it accounts
    # for a likely Sunday report and catch-up after the frozen Saturday row.
    backlog_median = 1.12
    backlog_log_sd = 0.14
    backlog_factor = [rng.lognormvariate(math.log(backlog_median), backlog_log_sd) for _ in range(N)]

    # Common reporting shock keeps cases and deaths on a joint path.
    common = [rng.gauss(0, 1) for _ in range(N)]
    case_noise = [rng.gauss(0, 0.12) for _ in range(N)]
    death_noise = [rng.gauss(0, 0.11) for _ in range(N)]
    # A smooth declining baseline is supported by 586 -> 572 -> 475 weekly
    # cases, while allowing rebound and plateau paths.
    rate_case_now = [(partial["cases"] / partial_days * 7.0) * x for x in backlog_factor]
    rate_death_now = [(partial["deaths"] / partial_days * 7.0) * x for x in backlog_factor]

    # Continuous latent trajectories, with occasional endpoint rebound or
    # peak-then-decline shocks.  Turning-point labels are assigned only after
    # negative-binomial counts are drawn, so no label is manually imposed.
    rebound = [rng.random() < 0.18 for _ in range(N)]
    peak_decline = [not rebound[i] and rng.random() < 0.16 for i in range(N)]
    initial_case = [rate_case_now[i] * math.exp(-0.065 + 0.09 * common[i] + case_noise[i]) for i in range(N)]
    initial_death = [rate_death_now[i] * math.exp(-0.055 + 0.08 * common[i] + death_noise[i]) for i in range(N)]
    case_rates = [[0.0] * 4 for _ in range(N)]
    death_rates = [[0.0] * 4 for _ in range(N)]
    for k in range(4):
        # A mild continuing decline is the central trajectory.
        for i in range(N):
            case_rates[i][k] = initial_case[i] * math.exp(-0.045 * k + 0.055 * common[i] * k)
            death_rates[i][k] = initial_death[i] * math.exp(-0.040 * k + 0.050 * common[i] * k)
    # Reacceleration: a trough then net rebound.
    for i in range(N):
        if rebound[i]:
            for k, mult in enumerate([0.90, 1.06, 1.20], start=1):
                case_rates[i][k] *= mult
            for k, mult in enumerate([0.92, 1.04, 1.14], start=1):
                death_rates[i][k] *= mult
    # Peak-decline: a near-term peak followed by a sustained fall.
        if peak_decline[i]:
            for k, mult in enumerate([1.25, 0.91, 0.75, 0.62]):
                case_rates[i][k] *= mult
            for k, mult in enumerate([1.22, 0.92, 0.78, 0.66]):
                death_rates[i][k] *= mult

    # Convert weekly-equivalent rates to interval means; +1 is the 8-day bridge.
    durations = INTERVAL_DAYS
    death_ratio = [math.exp(rng.gauss(math.log(0.505), 0.10)) for _ in range(N)]
    new_cases = [[negbin(case_rates[i][k] * durations[k] / 7.0, 35.0, rng) for k in range(4)] for i in range(N)]
    # death_rates are already on the observed death-report scale; normalize the
    # shared case/death shock around the current observed ratio rather than
    # multiplying the death scale by that ratio a second time.
    new_deaths = [[negbin(death_rates[i][k] * durations[k] / 7.0 * death_ratio[i] / 0.505, 45.0, rng) for k in range(4)] for i in range(N)]

    new = {"cases": new_cases, "deaths": new_deaths}
    cumulative = {}
    for metric in ("cases", "deaths"):
        cumulative[metric] = []
        for row in new[metric]:
            total = anchors[metric]
            cumrow = []
            for x in row:
                total += x
                cumrow.append(total)
            cumulative[metric].append(cumrow)
    return new, cumulative, {
        "week7": week7, "partial": partial, "partial_days": partial_days,
        "backlog_median": backlog_median, "backlog_log_sd": backlog_log_sd,
        "case_rates": case_rates, "death_rates": death_rates,
    }


def classify_paths(new_paths, current_level):
    """Endpoint regime classification on 7-day-equivalent new-count levels."""
    regimes = [[] for _ in range(4)]
    for row0 in new_paths:
        row = [row0[k] * 7.0 / INTERVAL_DAYS[k] for k in range(4)]
        for k in range(4):
            end = row[k]
            peak = max(row[:k + 1])
            if end > current_level * 1.10:
                label = "reacceleration"
            elif abs(end / current_level - 1.0) <= 0.10:
                label = "plateau"
            elif end < current_level * 0.80 and peak > current_level * 1.10:
                label = "peak_decline"
            else:
                label = "continued_trend"
            regimes[k].append(label)
    return regimes


def make_late_ensemble(metric, rng):
    """Fractions of a true recent-week cohort, with exact scenario identities."""
    if metric == "cases":
        u_mean, u_sd = 0.62, 0.10
        mean_parts = [0.11, 0.07, 0.04, 0.02, 0.38]
    else:
        u_mean, u_sd = 0.68, 0.10
        mean_parts = [0.12, 0.08, 0.06, 0.03, 0.39]
    # Beta parameters give an interior distribution while preserving [0,1].
    concentration = (u_mean * (1 - u_mean) / (u_sd ** 2) - 1)
    u = [rng.betavariate(u_mean * concentration, (1 - u_mean) * concentration) for _ in range(N)]
    # Dirichlet jitter is scaled to each path's current missing share.
    alpha = [x * 90.0 for x in mean_parts]
    parts = []
    for i in range(N):
        draws = [rng.gammavariate(a, 1.0) for a in alpha]
        denom = sum(draws)
        parts.append([x / denom * u[i] for x in draws])
    late = [x[:4] for x in parts]
    still = []
    for i in range(N):
        running = 0.0
        residuals = []
        for x in late[i]:
            running += x
            residuals.append(u[i] - running)
        still.append(residuals)
    return {"unreported_this_week": u, "late_report_fraction": late, "still_unreported_fraction": still}


def make_underreporting(metric, rng):
    # Logit-normal rates are wide enough to acknowledge access, community and
    # surveillance gaps, but stay strictly between zero and one.
    median = 0.48 if metric == "cases" else 0.58
    sd = 0.34 if metric == "cases" else 0.30
    return [1.0 / (1.0 + math.exp(-(math.log(median / (1 - median)) + rng.gauss(0, sd)))) for _ in range(N)]


def main():
    rows = read_drc()
    anchor_rows = {m: latest_value(rows, m, CUTOFF) for m in ("cases", "deaths")}
    anchor_date = max(r["date"] for r in anchor_rows.values())
    anchors = {m: latest_value(rows, m, anchor_date)[m] for m in ("cases", "deaths")}
    new, cumulative, diagnostics = make_count_ensemble(rows, anchor_date, anchors)
    stem, reason_path = versioned_stem()

    # Numbers
    num_rows = []
    for metric in ("cases", "deaths"):
        for typ, values in (("new", new[metric]), ("cumulative", cumulative[metric])):
            for k, horizon in enumerate(HORIZONS):
                q = qdict([row[k] for row in values], integer=True)
                num_rows.append([FORECAST_DATE, anchor_date, HORIZON_DAYS[k], "DRC", metric, typ,
                                 f"+{horizon}", HORIZON_DATES[k]] + [q[x] for x in Q_LABELS])
    write_csv(ROOT / f"forecasts/all/numbers/{stem}.csv", NUM_HEADER, num_rows)

    # Turning points: classes are derived from the same simulated new-count paths.
    turn_rows = []
    for metric in ("cases", "deaths"):
        current = diagnostics["partial"][metric] / diagnostics["partial_days"] * 7.0 * diagnostics["backlog_median"]
        labels_by_horizon = classify_paths(new[metric], current)
        for k, horizon in enumerate(HORIZONS):
            labels = labels_by_horizon[k]
            # Round the three mutually exclusive change regimes first, then
            # define their sum and complement so the displayed two-decimal
            # probabilities satisfy both requested identities exactly.
            counts = {x: round(labels.count(x) / float(N), 2) for x in
                      ["reacceleration", "plateau", "peak_decline"]}
            counts["any_substantial_change"] = round(sum(counts[x] for x in
                                                          ["reacceleration", "plateau", "peak_decline"]), 2)
            counts["continued_trend"] = round(1.0 - counts["any_substantial_change"], 2)
            for event in ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]:
                turn_rows.append([FORECAST_DATE, anchor_date, HORIZON_DAYS[k], "DRC", metric, event,
                                  f"+{horizon}", HORIZON_DATES[k], f"{counts[event]:.2f}"])
    write_csv(ROOT / f"forecasts/all/turning_points/{stem}.csv", TURN_HEADER, turn_rows)

    # Spillover: conditional Poisson seeding hazards use simulated DRC case
    # paths.  Weights encode border proximity/corridors, established importation
    # precedent, and preparedness uncertainty; no current neighbour counts are
    # substituted for repository data.
    rng = random.Random(20260930)
    weights = {
        "Angola": 0.18, "Burundi": 0.78, "Central African Republic": 0.62,
        "Republic of the Congo": 0.32, "Rwanda": 0.92, "South Sudan": 1.20,
        "Tanzania": 0.72, "Uganda": 1.45, "Zambia": 0.16,
    }
    control = {
        "Angola": 0.78, "Burundi": 0.72, "Central African Republic": 0.70,
        "Republic of the Congo": 0.75, "Rwanda": 0.60, "South Sudan": 0.70,
        "Tanzania": 0.66, "Uganda": 0.55, "Zambia": 0.82,
    }
    # A shared rate uncertainty is deliberately retained, while conditional
    # neighbour events are treated as independent for the union calculation.
    hazard_scale = [0.00012 * rng.lognormvariate(0, 0.20) for _ in range(N)]
    spread = {}
    for k, horizon in enumerate(HORIZONS):
        exposure = [row[k] - anchors["cases"] for row in cumulative["cases"]]
        for nb in NEIGHBOURS:
            p_imp = [1.0 - math.exp(-hazard_scale[i] * weights[nb] * (1.0 - 0.35 * control[nb]) * exposure[i]) for i in range(N)]
            # Local transmission is conditional on importation and preparedness.
            q_local = 0.12 + 0.22 * weights[nb] + 0.08 * (1.0 - control[nb])
            p_local = [x * min(0.55, q_local) for x in p_imp]
            spread[(nb, "imported_case", k)] = sum(p_imp) / N
            spread[(nb, "local_transmission", k)] = sum(p_local) / N
        # Product-complement union under the conditional-independence assumption.
        p_imp_paths = []
        p_local_paths = []
        for nb in NEIGHBOURS:
            pi = [1.0 - math.exp(-hazard_scale[i] * weights[nb] * (1.0 - 0.35 * control[nb]) * exposure[i]) for i in range(N)]
            ql = min(0.55, 0.12 + 0.22 * weights[nb] + 0.08 * (1.0 - control[nb]))
            p_imp_paths.append(pi)
            p_local_paths.append([x * ql for x in pi])
        union_imp = [1.0 - math.prod(1.0 - p_imp_paths[j][i] for j in range(len(NEIGHBOURS))) for i in range(N)]
        union_local = [1.0 - math.prod(1.0 - p_local_paths[j][i] for j in range(len(NEIGHBOURS))) for i in range(N)]
        spread[("ANY_NEIGHBOUR", "imported_case", k)] = sum(union_imp) / N
        spread[("ANY_NEIGHBOUR", "local_transmission", k)] = sum(union_local) / N

    spread_rows = []
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ["imported_case", "local_transmission"]:
            for k, horizon in enumerate(HORIZONS):
                spread_rows.append([FORECAST_DATE, anchor_date, "DRC", nb, event, f"+{horizon}",
                                    HORIZON_DATES[k], f"{spread[(nb, event, k)]:.3f}"])
    write_csv(ROOT / f"forecasts/all/spread/{stem}.csv", SPREAD_HEADER, spread_rows)

    # Present-state ascertainment, one distribution per metric, transformed into
    # reporting rate, complement, and reciprocal from identical draws.
    under_rows = []
    for metric in ("cases", "deaths"):
        rr = make_underreporting(metric, random.Random(20261000 + (0 if metric == "cases" else 1)))
        transforms = {
            "reporting_rate": rr,
            "underreporting_rate": [1.0 - x for x in rr],
            "underreporting_factor": [1.0 / x for x in rr],
        }
        for quantity, vals in transforms.items():
            q = qdict(vals, integer=False, decimals=2 if quantity == "underreporting_factor" else 3)
            under_rows.append([FORECAST_DATE, anchor_date, "DRC", metric, quantity] + [q[x] for x in Q_LABELS])
    write_csv(ROOT / f"forecasts/all/underreporting/{stem}.csv", UNDER_HEADER, under_rows)

    # Recoverable delay for the true cohort in the week ending 2026-09-27.
    late_rows = []
    for metric in ("cases", "deaths"):
        late = make_late_ensemble(metric, random.Random(20261100 + (0 if metric == "cases" else 1)))
        u = late["unreported_this_week"]
        q = qdict(u, integer=False, decimals=3)
        late_rows.append([FORECAST_DATE, anchor_date, CURRENT_WEEK_ENDING, "DRC", metric,
                          "unreported_this_week", "0", CURRENT_WEEK_ENDING] + [q[x] for x in Q_LABELS])
        for k, horizon in enumerate(HORIZONS):
            end = CURRENT_WEEK_ENDING + dt.timedelta(days=7 * horizon)
            for quantity in ("late_report_fraction", "still_unreported_fraction"):
                q = qdict([row[k] for row in late[quantity]], integer=False, decimals=3)
                late_rows.append([FORECAST_DATE, anchor_date, CURRENT_WEEK_ENDING, "DRC", metric,
                                  quantity, f"+{horizon}", end] + [q[x] for x in Q_LABELS])
    write_csv(ROOT / f"forecasts/all/future_underreporting/{stem}.csv", LATE_HEADER, late_rows)

    # Save machine-readable diagnostics for the Markdown trace, not as a user deliverable.
    diag = {
        "forecast_date": fmt_date(FORECAST_DATE), "issue_time": ISSUE_TIME,
        "anchor_date": fmt_date(anchor_date), "anchors": anchors,
        "week7": {m: [int(x) for x in diagnostics["week7"][m]] for m in ("cases", "deaths")},
        "partial": diagnostics["partial"], "partial_days": diagnostics["partial_days"],
        "backlog_median": diagnostics["backlog_median"], "backlog_log_sd": diagnostics["backlog_log_sd"],
        "horizon_dates": [fmt_date(x) for x in HORIZON_DATES], "horizon_days": HORIZON_DAYS,
        "current_week_ending": fmt_date(CURRENT_WEEK_ENDING), "neighbours": NEIGHBOURS,
        "stem": stem,
    }
    (ROOT / "tmp").mkdir(exist_ok=True)
    (ROOT / "tmp" / f"{stem}_diagnostics.json").write_text(json.dumps(diag, indent=2))
    print(json.dumps(diag, indent=2))


if __name__ == "__main__":
    main()
