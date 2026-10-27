"""Generate the five reconciled DRC forecast artifacts for 2026-10-27.

The model is deliberately population-level.  It uses only surveillance counts,
high-level public-health context, and aggregate mobility indicators.  All
forecast quantities are generated from Monte Carlo paths; CSV values are
quantiles of those paths rather than hand-entered forecasts.
"""
from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path

import random


FORECAST_DATE = date(2026, 10, 27)
ISSUE_TIME = "2026-10-27T00:39:54Z"
N = 60000
SEED = 20261027
METRICS = ["cases", "deaths"]
INTERVAL_NAMES = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
QUANTILES = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
             0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUT_ROOT = ROOT / "forecasts/all"


def sunday_after(d: date, k: int) -> date:
    """The kth Sunday strictly after d."""
    first = d + timedelta(days=(6 - d.weekday()) % 7 or 7)
    return first + timedelta(days=7 * (k - 1))


def read_series():
    rows = []
    with DATA.open(newline="") as f:
        for r in csv.DictReader(f):
            if r["nom"] != "DRC":
                continue
            rows.append({
                "date": date.fromisoformat(r["date"]),
                "cases": int(r["national_cumulative_confirmed_cases"]) if r["national_cumulative_confirmed_cases"] else None,
                "deaths": int(r["national_cumulative_confirmed_deaths"]) if r["national_cumulative_confirmed_deaths"] else None,
            })
    rows.sort(key=lambda x: x["date"])
    return rows


def quantiles(values):
    """Linear-interpolated quantiles, matching the stated percentile rule."""
    x = sorted(values)
    out = []
    for p in QUANTILES:
        pos = (len(x) - 1) * p
        lo = int(pos)
        hi = min(lo + 1, len(x) - 1)
        out.append(x[lo] + (x[hi] - x[lo]) * (pos - lo))
    return out


def quantile_row(values, integer=False, digits=3):
    q = quantiles(values)
    if integer:
        q = [int(round(v)) for v in q]
    else:
        q = [round(v, digits) for v in q]
    return dict(zip(INTERVAL_NAMES, q))


def write_csv(path: Path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def choose_output(name: str, subdir: str) -> Path:
    base = OUT_ROOT / subdir / f"{FORECAST_DATE.isoformat()}_{name}.csv"
    if not base.exists():
        return base
    n = 2
    while True:
        candidate = OUT_ROOT / subdir / f"{FORECAST_DATE.isoformat()}_{name}_v{n}.csv"
        if not candidate.exists():
            return candidate
        n += 1


def neg_binomial_mean(rng, mean, size):
    """Fast overdispersed integer count with the requested mean.

    This is a moment-matched normal draw, clipped at zero.  Its variance is
    mean + mean^2/size, the negative-binomial variance used by the model.
    """
    mean = max(mean, 0.01)
    sd = math.sqrt(mean + mean * mean / size)
    return max(0, int(round(rng.gauss(mean, sd))))


def dirichlet_draw(rng, alpha):
    g = [rng.gammavariate(a, 1.0) for a in alpha]
    total = sum(g)
    return [v / total for v in g]


def categorical(rng, probs):
    u = rng.random()
    s = 0.0
    for i, p in enumerate(probs):
        s += p
        if u <= s:
            return i
    return len(probs) - 1


def main():
    rng = random.Random(SEED)
    series = read_series()
    cutoff = FORECAST_DATE  # issue time is same UTC date, so no post-cutoff rows are used
    available = [r for r in series if r["date"] <= cutoff and (r["cases"] is not None or r["deaths"] is not None)]
    anchor_date = max(r["date"] for r in available)
    anchor_row = next(r for r in available if r["date"] == anchor_date)
    anchor = {m: anchor_row[m] for m in METRICS}
    horizons = list(range(1, 5))
    horizon_dates = {k: sunday_after(FORECAST_DATE, k) for k in horizons}
    days_from_anchor = {k: (horizon_dates[k] - anchor_date).days for k in horizons}
    current_week_ending = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
    # current_week_ending is the latest Sunday on or before forecast_date.
    assert current_week_ending <= FORECAST_DATE and current_week_ending.weekday() == 6

    by_date = {r["date"]: r for r in series}
    now = {}
    previous = {}
    for m in METRICS:
        prior_date = anchor_date - timedelta(days=7)
        prior2_date = anchor_date - timedelta(days=14)
        now[m] = anchor[m] - by_date[prior_date][m]
        previous[m] = by_date[prior_date][m] - by_date[prior2_date][m]

    # Judgment parameters.  Recent growth is evidence for a nonstationary
    # process, but reporting artifacts keep the scenario mixture broad.
    regime_prob = {
        "cases": [0.34, 0.32, 0.21, 0.13],  # continued, reacceleration, plateau, peak/decline
        "deaths": [0.29, 0.37, 0.18, 0.16],
    }
    # 12% is the threshold for a substantial net endpoint change; 4% is a
    # near-zero endpoint band.  Classification is performed on weekly-equivalent
    # new counts, not cumulative counts, and is recalculated for each horizon.
    substantial = 0.12
    plateau_band = 0.04
    process_sd = {"cases": 0.055, "deaths": 0.070}
    nb_size = {"cases": 24.0, "deaths": 22.0}

    # Present-state reporting-rate distributions.  These are logit-normal
    # judgment distributions, informed by high CFR, contact-follow-up and
    # access uncertainty in the repository context; they are not used to
    # inflate the reported-count target.
    report_median = {"cases": 0.34, "deaths": 0.28}
    report_logit_sd = {"cases": 0.62, "deaths": 0.72}
    reporting_rate = {}
    for m in METRICS:
        mu = math.log(report_median[m] / (1 - report_median[m]))
        reporting_rate[m] = [1 / (1 + math.exp(-(mu + report_logit_sd[m] * rng.gauss(0, 1)))) for _ in range(N)]

    # Recent-week recoverable delay distributions.  The cohort is the true
    # onset/death cohort ending current_week_ending; u is the share not yet
    # reported at that date, conditional on eventually being reported.
    late_u_center = {"cases": 0.18, "deaths": 0.22}
    late_u_sd = {"cases": 0.045, "deaths": 0.055}
    u = {m: [min(0.48, max(0.02, late_u_center[m] + late_u_sd[m] * rng.gauss(0, 1))) for _ in range(N)] for m in METRICS}
    late_alloc = {
        "cases": [0.46, 0.27, 0.15, 0.08, 0.04],
        "deaths": [0.38, 0.29, 0.20, 0.09, 0.04],
    }
    # First four cells are reports in +1..+4; last cell is after +4.
    # A small Dirichlet draw represents uncertainty in delay shape.
    alloc = {}
    for m in METRICS:
        alpha = [v * 80.0 for v in late_alloc[m]]
        alloc[m] = [dirichlet_draw(rng, alpha) for _ in range(N)]

    increments = {}
    cumulative = {}
    regime_labels = {}
    for m in METRICS:
        # Independent metric-specific regime draws preserve the requested
        # metric-specific turning-point interpretation.
        states = [categorical(rng, regime_prob[m]) for _ in range(N)]
        recent_growth = now[m] / previous[m] - 1
        # These factors are named parameters: continued trend is restrained
        # growth, reacceleration is stronger growth, plateau is flat, and the
        # peak path rises once then declines.  Recent growth is used to justify
        # broad state weights rather than copied literally into every path.
        if m == "cases":
            factor = [[1.020, 1.025, 1.025, 1.025],
                               [1.095, 1.105, 1.115, 1.125],
                               [1.000, 1.000, 1.000, 1.000],
                               [1.120, 0.880, 0.880, 0.880]]
        else:
            factor = [[1.020, 1.020, 1.025, 1.025],
                               [1.105, 1.120, 1.135, 1.150],
                               [1.005, 1.005, 1.005, 1.005],
                               [1.120, 0.880, 0.880, 0.880]]
        factors = [factor[s] for s in states]
        process = [[math.exp(rng.gauss(0, process_sd[m])) for _ in range(4)] for _ in range(N)]
        # Treat +1 as the eight-day bridge from anchor_date to horizon_date;
        # +2..+4 are seven-day windows.
        durations = [days_from_anchor[1], 7, 7, 7]
        incident = []
        for i in range(N):
            row = []
            for k in range(4):
                mean = now[m] * factors[i][k] * process[i][k] * durations[k] / 7.0
                row.append(neg_binomial_mean(rng, mean, nb_size[m]))
            incident.append(row)
        # Backlog arrival from the same late-report scenarios used in 3.5.
        # The observed current flow is the denominator; infer the recoverable
        # true cohort as observed/(1-u), then allocate its missing reports.
        recoverable_missing = [now[m] * u[m][i] / (1 - u[m][i]) for i in range(N)]
        inc = []
        for i in range(N):
            inc.append([max(0, int(round(incident[i][k] + recoverable_missing[i] * alloc[m][i][k])) ) for k in range(4)])
        increments[m] = inc
        cumulative[m] = []
        for row in inc:
            total = anchor[m]
            out = []
            for v in row:
                total += v
                out.append(total)
            cumulative[m].append(out)

        # Turning-point classification uses endpoint net change versus the
        # current 7-day reported flow.  Up-then-down paths whose endpoint is
        # near current are therefore plateau, as required.
        ratio = [[inc[i][k] / durations[k] * 7.0 / now[m] for k in range(4)] for i in range(N)]
        labels = []
        for k in range(4):
            pass
        for i in range(N):
            labs = []
            for k in range(4):
                endpoint = ratio[i][k]
                peak_to_date = max(ratio[i][:k + 1])
                sustained_decline = True if k == 0 else all(ratio[i][j] <= ratio[i][j - 1] + 0.015 for j in range(1, k + 1))
                is_peak_decline = endpoint < 1 - substantial and peak_to_date > 1 + plateau_band and sustained_decline
                is_reaccel = endpoint > 1 + substantial
                is_plateau = abs(endpoint - 1) <= plateau_band
                labs.append("peak_decline" if is_peak_decline else ("reacceleration" if is_reaccel else ("plateau" if is_plateau else "continued_trend")))
            labels.append(labs)
        regime_labels[m] = labels

    # 3.1 Numbers: one joint path distribution for increments and cumulative.
    num_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVAL_NAMES
    num_rows = []
    for m in METRICS:
        for typ, matrix in [("new", increments[m]), ("cumulative", cumulative[m])]:
            for k in horizons:
                vals = quantile_row([row[k - 1] for row in matrix], integer=True)
                num_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                                 "days_from_anchor": days_from_anchor[k], "country": "DRC", "metric": m,
                                 "type": typ, "horizon": f"+{k}", "horizon_date": horizon_dates[k].isoformat(), **vals})
    num_path = choose_output("full", "numbers")
    write_csv(num_path, num_header, num_rows)

    # 3.2 Turning points: exact path counts from the same numbers scenarios.
    tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    tp_rows = []
    events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    for m in METRICS:
        for k in horizons:
            # list comprehension is intentionally explicit: these are path
            # weights from the same simulated distribution as Numbers.
            lab = [row[k - 1] for row in regime_labels[m]]
            probs = {e: sum(1 for x in lab if x == e) / N for e in ["continued_trend", "plateau", "peak_decline", "reacceleration"]}
            probs["any_substantial_change"] = 1 - probs["continued_trend"]
            for e in events:
                tp_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                                "days_from_anchor": days_from_anchor[k], "country": "DRC", "metric": m,
                                "event": e, "horizon": f"+{k}", "horizon_date": horizon_dates[k].isoformat(),
                                "probability": f"{probs[e]:.2f}"})
    tp_path = choose_output("full", "turning_points")
    write_csv(tp_path, tp_header, tp_rows)

    # 3.3 Spillover.  Exposure values are transparent qualitative priors
    # calibrated to the repository's border-passenger/mobility read: Uganda
    # is highest due to observed cross-border precedent; east/north neighbours
    # are intermediate; Angola/Zambia/Republic of the Congo are lower.
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    # Weekly baseline hazards are calibrated against the mounted 20-Oct
    # forecast, then increased coherently for the larger current DRC flow;
    # they remain qualitative priors because complete border-flow data are not
    # available.  Uganda is highest because the repository records 15 imported
    # and 5 local cases in its May--July series.
    exposure = {"Angola": 0.0060, "Burundi": 0.0330, "Central African Republic": 0.0150,
                "Republic of the Congo": 0.0054, "Rwanda": 0.0282, "South Sudan": 0.0240,
                "Tanzania": 0.0210, "Uganda": 0.0600, "Zambia": 0.0048}
    local_fraction = {"Angola": 0.25, "Burundi": 0.38, "Central African Republic": 0.35,
                     "Republic of the Congo": 0.25, "Rwanda": 0.24, "South Sudan": 0.32,
                     "Tanzania": 0.23, "Uganda": 0.30, "Zambia": 0.20}
    # Shared-path dependence: conditional on the DRC cases path, neighbour
    # importations are independent.  Marginally they are positively correlated
    # through the shared path, and ANY is computed pathwise to retain valid
    # max/sum bounds.
    shared_cases = [[increments["cases"][i][k] / (now["cases"] * days_from_anchor[k + 1] / 7.0) for k in range(4)] for i in range(N)]
    spread_header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    p_import_paths = {}
    p_local_paths = {}
    for country in neighbours:
        p_import_paths[country] = []
        p_local_paths[country] = []
        for i in range(N):
            cum = 0.0
            imp_row, local_row = [], []
            for k in range(4):
                cum += exposure[country] * shared_cases[i][k]
                imp_row.append(1 - math.exp(-cum))
                local_row.append(1 - math.exp(-cum * local_fraction[country]))
            p_import_paths[country].append(imp_row)
            p_local_paths[country].append(local_row)
    for country in neighbours + ["ANY_NEIGHBOUR"]:
        for event in ["imported_case", "local_transmission"]:
            for k in horizons:
                if country == "ANY_NEIGHBOUR":
                    paths = p_import_paths if event == "imported_case" else p_local_paths
                    p = []
                    for i in range(N):
                        none = 1.0
                        for c in neighbours:
                            none *= 1 - paths[c][i][k - 1]
                        p.append(1 - none)
                    probability = sum(p) / N
                    # Apply the required union bounds after the final 3-decimal
                    # display rounding as well as before it; this prevents a
                    # one-unit rounding artifact from violating max_i p_i <=
                    # ANY <= sum_i p_i in the published CSV.
                    rounded_neighbours = [round(sum(paths[c][i][k - 1] for i in range(N)) / N, 3) for c in neighbours]
                    probability = max(max(rounded_neighbours), min(min(1.0, sum(rounded_neighbours)), probability))
                else:
                    paths = p_import_paths if event == "imported_case" else p_local_paths
                    probability = sum(row[k - 1] for row in paths[country]) / N
                spread_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                                    "days_from_anchor": days_from_anchor[k], "source_countries": "DRC",
                                    "neighbour_country": country, "event": event, "horizon": f"+{k}",
                                    "horizon_date": horizon_dates[k].isoformat(), "probability": f"{probability:.3f}"})
    spread_path = choose_output("full", "spread")
    write_csv(spread_path, spread_header, spread_rows)

    # 3.4 Monotone transforms of the same reporting-rate draws.
    ur_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVAL_NAMES
    ur_rows = []
    for m in METRICS:
        transforms = [("reporting_rate", reporting_rate[m]),
                      ("underreporting_rate", [1 - x for x in reporting_rate[m]]),
                      ("underreporting_factor", [1 / x for x in reporting_rate[m]])]
        for qname, vals in transforms:
            q = quantile_row(vals, integer=False, digits=2 if qname == "underreporting_factor" else 3)
            q = {key: (f"{float(value):.2f}" if qname == "underreporting_factor" else f"{float(value):.3f}") for key, value in q.items()}
            ur_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                            "country": "DRC", "metric": m, "quantity": qname, **q})
    ur_path = choose_output("full", "underreporting")
    write_csv(ur_path, ur_header, ur_rows)

    # 3.5 Late reporting from the exact u/allocation scenarios above.
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVAL_NAMES
    late_rows = []
    for m in METRICS:
        late = [[u[m][i] * alloc[m][i][k] for k in range(4)] for i in range(N)]
        still = []
        for i in range(N):
            running = u[m][i]
            row = []
            for k in range(4):
                running -= late[i][k]
                row.append(running)
            still.append(row)
        entries = [("unreported_this_week", 0, u[m])]
        for k in horizons:
            entries.append(("late_report_fraction", k, [row[k - 1] for row in late]))
        for k in horizons:
            entries.append(("still_unreported_fraction", k, [row[k - 1] for row in still]))
        for quantity, k, vals in entries:
            q = quantile_row(vals, integer=False, digits=3)
            q = {key: f"{float(value):.3f}" for key, value in q.items()}
            week_end = current_week_ending + timedelta(days=7 * k)
            late_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                              "current_week_ending": current_week_ending.isoformat(), "country": "DRC", "metric": m,
                              "quantity": quantity, "horizon": 0 if k == 0 else f"+{k}",
                              "horizon_week_ending": week_end.isoformat(), **q})
    late_path = choose_output("full", "future_underreporting")
    write_csv(late_path, late_header, late_rows)

    # Lightweight machine-readable run metadata consumed by the validation
    # script and useful for the reasoning note.
    meta = ROOT / "tmp/forecast_run_2026-10-27.txt"
    meta.parent.mkdir(parents=True, exist_ok=True)
    meta.write_text("\n".join([
        f"issue_time={ISSUE_TIME}", f"anchor_date={anchor_date.isoformat()}",
        f"anchor_cases={anchor['cases']}", f"anchor_deaths={anchor['deaths']}",
        f"now_cases={now['cases']}", f"now_deaths={now['deaths']}",
        f"previous_cases={previous['cases']}", f"previous_deaths={previous['deaths']}",
        f"numbers={num_path}", f"turning_points={tp_path}", f"spread={spread_path}",
        f"underreporting={ur_path}", f"future_underreporting={late_path}",
    ]) + "\n")
    print(num_path)
    print(tp_path)
    print(spread_path)
    print(ur_path)
    print(late_path)


if __name__ == "__main__":
    main()
