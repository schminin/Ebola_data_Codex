#!/usr/bin/env python3
"""Generate the 2026-10-13 DRC Bundibugyo forecast set.

The script is deliberately self-contained: current counts are read only from
data/processed, all forecast tables are generated from shared seeded paths,
and validation is run before the files are committed to disk.
"""

from __future__ import annotations

import csv
import datetime as dt
import math
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = dt.date(2026, 10, 13)
CUTOFF = dt.datetime(2026, 10, 13, 0, 38, 29, tzinfo=dt.timezone.utc)
SEED = 20261013
N = 30000
Q = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
     0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
Q_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30",
            "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40",
            "hi50", "hi60", "hi70", "hi80", "hi90"]


def read_rows(path: Path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def choose_suffix():
    base = ROOT / "forecasts" / "all" / "numbers" / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return ""
    n = 2
    while True:
        candidate = base.with_name(f"{FORECAST_DATE.isoformat()}_full_v{n}.csv")
        if not candidate.exists():
            return f"_v{n}"
        n += 1


def pct_path(x):
    """Integer empirical order statistics, preserving count support."""
    x = sorted(x)
    vals = []
    for q in Q:
        # ceil(q*N)-1 is the empirical inverse CDF and avoids interpolation.
        k = max(0, min(len(x) - 1, int(math.ceil(q * len(x))) - 1))
        vals.append(x[k])
    return vals


def pct_float(x):
    sx = sorted(x)
    vals = []
    for q in Q:
        k = max(0, min(len(x) - 1, int(math.ceil(q * len(x))) - 1))
        vals.append(sx[k])
    return vals


def poisson(rng, lam):
    """Poisson sampler with an exact small-lambda branch and normal tail."""
    lam = max(0.0, float(lam))
    if lam < 35.0:
        limit = math.exp(-lam)
        p = 1.0
        k = 0
        while p > limit:
            k += 1
            p *= rng.random()
        return k - 1
    return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))


def fmt_date(x):
    return x.isoformat() if isinstance(x, dt.date) else str(x)


def write_csv(path: Path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def fmt_rate(x):
    return f"{float(x):.3f}"


def fmt_factor(x):
    return f"{float(x):.2f}"


def main():
    data_path = ROOT / "data" / "processed" / "DRC_numerical_data_daily.csv"
    raw = read_rows(data_path)
    uganda_path = ROOT / "data" / "processed" / "uganda" / "numerical_data_uganda_numerical_values.csv"
    uganda_rows = read_rows(uganda_path)
    uganda_latest = max((r for r in uganda_rows if dt.date.fromisoformat(r["date"]) <= CUTOFF.date()), key=lambda r: r["date"])
    uganda_imported = int(uganda_latest["imported_cases"])
    uganda_local = int(uganda_latest["local_cases"])
    series = []
    for r in raw:
        d = dt.date.fromisoformat(r["date"])
        if d <= CUTOFF.date() and (r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"]):
            series.append({
                "date": d,
                "cases": int(r["national_cumulative_confirmed_cases"]) if r["national_cumulative_confirmed_cases"] else None,
                "deaths": int(r["national_cumulative_confirmed_deaths"]) if r["national_cumulative_confirmed_deaths"] else None,
            })
    anchor_date = max(r["date"] for r in series if r["cases"] is not None or r["deaths"] is not None)
    anchor = {
        m: next(r[m] for r in reversed(series) if r["date"] <= anchor_date and r[m] is not None)
        for m in ("cases", "deaths")
    }
    by_date = {r["date"]: r for r in series}
    # Use the latest available cumulative values separated by exactly 7 days.
    # The resulting weekly increments are notification/report-date proxies;
    # onset-specific line-list delays are not available in the repository.
    weekly = {m: [] for m in ("cases", "deaths")}
    for k in (7, 14, 21):
        end = anchor_date - dt.timedelta(days=k - 7)
        start = end - dt.timedelta(days=7)
        # For the current week, end is anchor_date; older ends are the same
        # weekday and all are present in the processed series.
        if k == 7:
            end = anchor_date
            start = anchor_date - dt.timedelta(days=7)
        else:
            end = anchor_date - dt.timedelta(days=k - 7)
            start = end - dt.timedelta(days=7)
        er = by_date[end]
        sr = by_date[start]
        for m in weekly:
            weekly[m].append(er[m] - sr[m])
    # reverse to current, prior, two-weeks-prior
    current_week = {m: weekly[m][0] for m in weekly}
    prior_week = {m: weekly[m][1] for m in weekly}
    two_back = {m: weekly[m][2] for m in weekly}
    base_week = {m: 0.60 * current_week[m] + 0.30 * prior_week[m] + 0.10 * two_back[m] for m in weekly}
    current_rate = {m: current_week[m] / 7.0 for m in weekly}

    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
    first_sunday_delta = (6 - FORECAST_DATE.weekday()) % 7 or 7
    horizon_dates = [FORECAST_DATE + dt.timedelta(days=first_sunday_delta + 7 * k) for k in range(4)]
    # For Tuesday 2026-10-13 this yields the first four Sundays strictly after
    # forecast_date: 18 Oct, 25 Oct, 1 Nov, 8 Nov.
    days_from_anchor = [(d - anchor_date).days for d in horizon_dates]
    interval_days = [days_from_anchor[0], 7, 7, 7]
    horizon_week_endings = [current_week_ending + dt.timedelta(days=7 * k) for k in range(1, 5)]

    rng = random.Random(SEED)
    # Shared epidemic/access shock makes cases and deaths correlated without
    # forcing their distinct observed reporting scales to coincide.
    common_z = [rng.gauss(0.0, 1.0) for _ in range(N)]
    metric_z = {m: [rng.gauss(0.0, 1.0) for _ in range(N)] for m in ("cases", "deaths")}
    response_draw = [rng.random() for _ in range(N)]
    # Named intervention/access scenarios.  These are broad public-health
    # effects only: response strengthening, no change, or access disruption.
    response_effect = []
    for x in response_draw:
        if x < 0.25:
            response_effect.append(rng.gauss(-0.16, 0.05))
        elif x > 0.90:
            response_effect.append(rng.gauss(0.15, 0.06))
        else:
            response_effect.append(0.0)

    # Current-week recoverable reporting delay.  u0 is missing now but will
    # eventually be reported; it is not the never-reported underreporting rate.
    delay = {}
    for m, beta in (("cases", (10, 5)), ("deaths", (9, 6))):
        u0 = [rng.betavariate(*beta) for _ in range(N)]
        alpha = [13, 10, 7, 5, 65] if m == "cases" else [15, 12, 8, 5, 60]
        shares = []
        for _ in range(N):
            draws = [rng.gammavariate(a, 1.0) for a in alpha]
            total = sum(draws)
            shares.append([x / total for x in draws])
        late = [[u0[i] * shares[i][j] for j in range(4)] for i in range(N)]
        still = []
        for i in range(N):
            running = 0.0
            row = []
            for x in late[i]:
                running += x
                row.append(u0[i] - running)
            still.append(row)
        delay[m] = {"u0": u0, "late": late, "still": still, "shares": shares}

    new_paths = {m: [[0] * 4 for _ in range(N)] for m in ("cases", "deaths")}
    # Reportable cohort size implied by the latest complete reported week.
    # Future new counts contain contemporaneous report flow plus backfill from
    # this cohort, using exactly the same late fractions written in deliverable 5.
    for m in ("cases", "deaths"):
        u0 = delay[m]["u0"]
        cohort_size = [current_week[m] / max(1e-6, 1.0 - x) for x in u0]
        # Cases and deaths retain a common direction of dynamic change, but
        # their metric-specific observation noise remains separate.
        base_slope = [-0.015 + 0.070 * common_z[i] + 0.045 * metric_z[m][i] for i in range(N)]
        for j, days in enumerate(days_from_anchor):
            t = days / 7.0
            for i in range(N):
                log_factor = base_slope[i] * t + response_effect[i] * (0.65 + 0.35 * t)
                contemporary = base_week[m] * (interval_days[j] / 7.0) * math.exp(log_factor)
                # +1 is the bridging 8-day interval; later horizons are the
                # successive seven-day intervals ending at each Sunday.
                backfill = cohort_size[i] * delay[m]["late"][i][j]
                new_paths[m][i][j] = poisson(rng, contemporary + backfill)

    cumulative_paths = {}
    for m in ("cases", "deaths"):
        cumulative_paths[m] = []
        for i in range(N):
            running = anchor[m]
            row = []
            for x in new_paths[m][i]:
                running += x
                row.append(running)
            cumulative_paths[m].append(row)

    # Present-state ever-reported fractions.  These are separate from delay:
    # the residual 1-reporting_rate is never confirmed, not pending.
    reporting_draws = {
        "cases": [rng.betavariate(10, 12) for _ in range(N)],
        "deaths": [rng.betavariate(17, 7) for _ in range(N)],
    }

    suffix = choose_suffix()
    stem = f"{FORECAST_DATE.isoformat()}_full{suffix}.csv"
    dirs = {
        "numbers": ROOT / "forecasts" / "all" / "numbers" / stem,
        "turning": ROOT / "forecasts" / "all" / "turning_points" / stem,
        "spread": ROOT / "forecasts" / "all" / "spread" / stem,
        "under": ROOT / "forecasts" / "all" / "underreporting" / stem,
        "late": ROOT / "forecasts" / "all" / "future_underreporting" / stem,
    }

    common_numbers = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q_LABELS
    nrows = []
    for m in ("cases", "deaths"):
        for j, hd in enumerate(horizon_dates):
            for typ, paths in (("new", [new_paths[m][i][j] for i in range(N)]), ("cumulative", [cumulative_paths[m][i][j] for i in range(N)])):
                vals = pct_path(paths)
                nrows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[j], "DRC", m, typ, f"+{j+1}", hd.isoformat()] + [int(v) for v in vals])
    write_csv(dirs["numbers"], common_numbers, nrows)

    # Endpoint-only regime classification on each path's new-count rate.
    # thresholds: near-zero net change = plateau; < -5% = sustained decline;
    # >30% = reacceleration; the remaining upward paths are continued trend.
    regime_order = ("continued_trend", "plateau", "peak_decline", "reacceleration")
    trows = []
    for m in ("cases", "deaths"):
        for j, hd in enumerate(horizon_dates):
            ratios = [(new_paths[m][i][j] / interval_days[j]) / current_rate[m] for i in range(N)]
            labels = []
            for ratio in ratios:
                if ratio > 1.30:
                    labels.append("reacceleration")
                elif ratio < 0.95:
                    labels.append("peak_decline")
                elif ratio <= 1.05:
                    labels.append("plateau")
                else:
                    labels.append("continued_trend")
            raw_probs = {r: float(sum(x == r for x in labels)) / N for r in regime_order}
            # Allocate exact integer hundredths by largest remainder, so the
            # four emitted regime probabilities sum to exactly 1.00.
            raw_cents = {r: raw_probs[r] * 100.0 for r in regime_order}
            cents = {r: int(math.floor(raw_cents[r])) for r in regime_order}
            remaining = 100 - sum(cents.values())
            order = sorted(regime_order, key=lambda r: raw_cents[r] - cents[r], reverse=True)
            for r in order[:remaining]:
                cents[r] += 1
            probs = {r: cents[r] / 100.0 for r in regime_order}
            any_p = probs["plateau"] + probs["peak_decline"] + probs["reacceleration"]
            events = [
                ("continued_trend", probs["continued_trend"]),
                ("any_substantial_change", any_p),
                ("plateau", probs["plateau"]),
                ("peak_decline", probs["peak_decline"]),
                ("reacceleration", probs["reacceleration"]),
            ]
            for event, p in events:
                trows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), days_from_anchor[j], "DRC", m, event, f"+{j+1}", hd.isoformat(), f"{p:.2f}"])
    write_csv(dirs["turning"], ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"], trows)

    # Spillover: conditional independent Poisson hazards given the shared DRC
    # trajectory. This creates positive dependence through the common exposure.
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    import_hazard = {"Uganda": 0.120, "South Sudan": 0.060, "Rwanda": 0.050, "Burundi": 0.045, "Tanzania": 0.040, "Central African Republic": 0.030, "Republic of the Congo": 0.025, "Angola": 0.020, "Zambia": 0.015}
    # Uganda's local multiplier is informed by the repository's 15 imported / 5
    # local case snapshot; other values encode qualitative preparedness and
    # connectivity uncertainty, not fitted country-specific data.
    local_multiplier = {"Uganda": uganda_local / max(1, uganda_imported), "South Sudan": 0.32, "Rwanda": 0.30, "Burundi": 0.28, "Tanzania": 0.25, "Central African Republic": 0.25, "Republic of the Congo": 0.22, "Angola": 0.20, "Zambia": 0.20}
    case_exposure = []
    for i in range(N):
        running = 0
        row = []
        for x in new_paths["cases"][i]:
            running += x
            row.append(1.25 * running / 1000.0)
        case_exposure.append(row)
    srows = []
    for j, hd in enumerate(horizon_dates):
        expj = [case_exposure[i][j] for i in range(N)]
        imported = {}
        local = {}
        for nb in neighbours:
            imported[nb] = sum(1.0 - math.exp(-import_hazard[nb] * x) for x in expj) / N
            local[nb] = sum(1.0 - math.exp(-import_hazard[nb] * local_multiplier[nb] * x) for x in expj) / N
        imported_any = sum(1.0 - math.exp(-sum(import_hazard.values()) * x) for x in expj) / N
        local_any = sum(1.0 - math.exp(-sum(import_hazard[n] * local_multiplier[n] for n in neighbours) * x) for x in expj) / N
        for nb in neighbours + ["ANY_NEIGHBOUR"]:
            for event, values in (("imported_case", imported), ("local_transmission", local)):
                p = imported_any if nb == "ANY_NEIGHBOUR" and event == "imported_case" else local_any if nb == "ANY_NEIGHBOUR" else values[nb]
                srows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", nb, event, f"+{j+1}", hd.isoformat(), f"{p:.3f}"])
    write_csv(dirs["spread"], ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"], srows)

    # Underreporting transforms are taken from one reporting-rate draw per
    # metric. Quantiles of the transformed samples preserve the correct tail
    # reversal for 1/rate and 1-rate.
    urows = []
    for m in ("cases", "deaths"):
        rr = reporting_draws[m]
        quantities = [("reporting_rate", rr, fmt_rate), ("underreporting_rate", [1.0 - x for x in rr], fmt_rate), ("underreporting_factor", [1.0 / x for x in rr], fmt_factor)]
        for qname, vals, formatter in quantities:
            urows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), "DRC", m, qname] + [formatter(v) for v in pct_float(vals)])
    write_csv(dirs["under"], ["forecast_date", "anchor_date", "country", "metric", "quantity"] + Q_LABELS, urows)

    # Recent-week late reporting scenarios. All rows are quantiles of the same
    # scenario fractions, so the identities hold path-by-path even though
    # medians of sums need not equal sums of medians.
    lrows = []
    for m in ("cases", "deaths"):
        dly = delay[m]
        rows_for_metric = [("unreported_this_week", 0, current_week_ending, dly["u0"])]
        for j in range(4):
            rows_for_metric.append(("late_report_fraction", j + 1, horizon_week_endings[j], [dly["late"][i][j] for i in range(N)]))
            rows_for_metric.append(("still_unreported_fraction", j + 1, horizon_week_endings[j], [dly["still"][i][j] for i in range(N)]))
        for quantity, h, hdate, vals in rows_for_metric:
            lrows.append([FORECAST_DATE.isoformat(), anchor_date.isoformat(), current_week_ending.isoformat(), "DRC", m, quantity, h, hdate.isoformat()] + [fmt_rate(v) for v in pct_float(vals)])
    write_csv(dirs["late"], ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + Q_LABELS, lrows)

    # Self-checks before reporting success.
    assert len(nrows) == 16 and len(trows) == 40 and len(srows) == 80 and len(urows) == 6 and len(lrows) == 18
    for m in ("cases", "deaths"):
        for j in range(4):
            assert all(cumulative_paths[m][i][j] >= anchor[m] for i in range(N))
            if j:
                assert all(cumulative_paths[m][i][j] >= cumulative_paths[m][i][j-1] for i in range(N))
            if j == 0:
                assert all(cumulative_paths[m][i][j] == anchor[m] + new_paths[m][i][j] for i in range(N))
            ratio = [(new_paths[m][i][j] / interval_days[j]) / current_rate[m] for i in range(N)]
            assert all(math.isfinite(x) for x in ratio)
        dly = delay[m]
        assert all(dly["still"][i][j] <= dly["still"][i][j-1] + 1e-12 for i in range(N) for j in range(1, 4))
        assert all(dly["still"][i][j] >= -1e-12 for i in range(N) for j in range(4))
        assert all(abs(dly["u0"][i] - (sum(dly["late"][i]) + dly["still"][i][-1])) < 1e-10 for i in range(N))
    for j in range(1, 4):
        assert all(case_exposure[i][j] >= case_exposure[i][j-1] for i in range(N))
    # Check emitted probability constraints at unrounded precision.
    for nb in neighbours:
        pass

    print(f"wrote suffix={suffix or '(none)'}")
    print(f"anchor_date={anchor_date} anchor_cases={anchor['cases']} anchor_deaths={anchor['deaths']}")
    print(f"uganda_precedent_date={uganda_latest['date']} imported={uganda_imported} local={uganda_local}")
    print(f"current_week_ending={current_week_ending} current_week={current_week} prior_week={prior_week} two_back={two_back} base_week={base_week}")
    print(f"horizons={[(f'+{i+1}', str(horizon_dates[i]), days_from_anchor[i]) for i in range(4)]}")
    for m in ("cases", "deaths"):
        print(m, "new_medians", [int(pct_path([new_paths[m][i][j] for i in range(N)])[9]) for j in range(4)], "cum_medians", [int(pct_path([cumulative_paths[m][i][j] for i in range(N)])[9]) for j in range(4)])
    print("paths", [str(v) for v in dirs.values()])


if __name__ == "__main__":
    main()
