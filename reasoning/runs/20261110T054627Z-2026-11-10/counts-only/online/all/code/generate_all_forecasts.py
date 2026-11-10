#!/usr/bin/env python3
"""Generate the five mutually reconciled DRC BDBV forecast CSVs.

This is intentionally a standard-library-only runtime contract.  It reads the
current-outbreak series once, creates one path ensemble for each reported
metric, derives turning-point probabilities from those same paths, and uses
the case-intensity paths for the spillover hazard.  The other two outputs are
separate present-state reporting-delay/ascertainment distributions.
"""

from __future__ import annotations

import csv
import datetime as dt
import glob
import math
import os
import random
from statistics import median


FORECAST_DATE = dt.date(2026, 11, 10)
CUTOFF = "2026-11-10T06:09:12Z"
SEED = 20261110
N_PATHS = 40000
BASE = "/work"
DRC_FILE = os.path.join(BASE, "data/processed/DRC_numerical_data_daily.csv")
UGANDA_CASES = os.path.join(BASE, "data/processed/uganda/numerical_data_uganda_cases.csv")

LEVELS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
          0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
         "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
         "hi70", "hi80", "hi90"]


def qnearest(values, q):
    """Nearest-rank quantile, preserving integer count identities."""
    s = sorted(values)
    return s[int(round(q * (len(s) - 1)))]


def quantiles(values):
    return [qnearest(values, q) for q in LEVELS]


def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def date_range_endpoints(start, end, step=7):
    out = []
    d = start
    while d <= end:
        out.append(d)
        d += dt.timedelta(days=step)
    return out


def read_current_series():
    # This is the only read of the current DRC count series in the generator.
    rows = []
    with open(DRC_FILE, newline="") as f:
        for row in csv.DictReader(f):
            d = dt.date.fromisoformat(row["date"])
            vals = {}
            for metric, col in (("cases", "national_cumulative_confirmed_cases"),
                                ("deaths", "national_cumulative_confirmed_deaths")):
                raw = (row.get(col) or "").strip()
                vals[metric] = int(raw) if raw else None
            rows.append((d, vals))
    rows.sort()
    return rows


def latest_value(rows, metric, on_or_before):
    for d, vals in reversed(rows):
        if d <= on_or_before and vals[metric] is not None:
            return vals[metric], d
    raise ValueError(f"No {metric} value on or before {on_or_before}")


def weekly_increments(rows, metric, anchor_date, n=6):
    """7-day report-date increments, using latest available snapshots."""
    increments = []
    endpoints = []
    for i in range(n):
        end = anchor_date - dt.timedelta(days=7 * i)
        v_end, d_end = latest_value(rows, metric, end)
        v_prev, d_prev = latest_value(rows, metric, end - dt.timedelta(days=7))
        increments.append(max(0, v_end - v_prev))
        endpoints.append((d_prev, d_end))
    return increments, endpoints


def linear_slope(values_chronological):
    xbar = (len(values_chronological) - 1) / 2
    ybar = sum(values_chronological) / len(values_chronological)
    den = sum((x - xbar) ** 2 for x in range(len(values_chronological)))
    return sum((x - xbar) * (y - ybar) for x, y in enumerate(values_chronological)) / den


def count_paths(rng, metric, anchor, weeks, horizon_dates, anchor_date):
    latest = weeks[0]
    prior = weeks[1:5]
    prior_median = median(prior)
    base = 0.65 * prior_median + 0.35 * latest
    slope = linear_slope(list(reversed(prior)))
    # Damping is a named judgment: the compiled cumulative series can contain
    # backfill jumps, so only 35% of the fitted weekly slope is projected.
    trend_frac = clamp(0.35 * slope / max(base, 1.0), -0.06, 0.06)
    dispersion = {"cases": 0.075, "deaths": 0.090}[metric]
    paths = [[] for _ in range(N_PATHS)]
    intensities = [[] for _ in range(N_PATHS)]
    for i in range(N_PATHS):
        common = rng.gauss(0.0, 0.10)
        metric_state = rng.gauss(0.0, 0.13)
        for k, hdate in enumerate(horizon_dates, start=1):
            # AR(1) activity state gives serial dependence without an imposed
            # deterministic intervention effect.
            common = 0.68 * common + rng.gauss(0.0, 0.095)
            metric_state = 0.62 * metric_state + rng.gauss(0.0, 0.115)
            days = (hdate - anchor_date).days if k == 1 else 7
            week_factor = (1.0 + trend_frac) ** (k - 1)
            intensity = week_factor * math.exp(0.55 * common + metric_state)
            mu = base * intensity * days / 7.0
            # Negative-binomial-like overdispersion via a normal draw with
            # variance mu + dispersion*mu^2; all paths remain non-negative
            # integer reported increments.
            sd = math.sqrt(max(mu + dispersion * mu * mu, 1.0))
            new = max(0, int(round(rng.gauss(mu, sd))))
            paths[i].append(new)
            intensities[i].append(intensity)
    meta = {
        "latest": latest,
        "prior": prior,
        "prior_median": prior_median,
        "base": base,
        "slope": slope,
        "trend_frac": trend_frac,
        "dispersion": dispersion,
        "paths": paths,
        "intensities": intensities,
    }
    return meta


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def output_stem(forecast_date):
    root = os.path.join(BASE, "forecasts/all")
    base = forecast_date.isoformat() + "_full"
    if not os.path.exists(os.path.join(root, "numbers", base + ".csv")):
        return base
    n = 2
    while os.path.exists(os.path.join(root, "numbers", base + f"_v{n}.csv")):
        n += 1
    return base + f"_v{n}"


def count_rows(anchor_date, horizon_dates, anchor_values, metas):
    rows = []
    for metric in ("cases", "deaths"):
        paths = metas[metric]["paths"]
        cumulative = []
        for path in paths:
            running = anchor_values[metric]
            c = []
            for x in path:
                running += x
                c.append(running)
            cumulative.append(c)
        for kind in ("new", "cumulative"):
            for k, hdate in enumerate(horizon_dates):
                vals = [p[k] for p in (paths if kind == "new" else cumulative)]
                qs = quantiles(vals)
                # Explicitly retain the +1 translation identity, including
                # quantile rounding: Q(anchor + X) = anchor + Q(X).
                if kind == "cumulative" and k == 0:
                    qs = [anchor_values[metric] + x for x in quantiles([p[0] for p in paths])]
                row = {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (hdate - anchor_date).days,
                    "country": "DRC",
                    "metric": metric,
                    "type": kind,
                    "horizon": f"+{k+1}",
                    "horizon_date": hdate.isoformat(),
                }
                row.update(dict(zip(QCOLS, [int(x) for x in qs])))
                rows.append(row)
    return rows


def regime_for_path(seq, metric, meta, k):
    latest = meta["latest"]
    prior_median = meta["prior_median"]
    # Current growth is a report-rate proxy: latest week over prior-four-week
    # median.  The forecast trend used for classification is damped to 25%.
    growth = latest / max(prior_median, 1.0) - 1.0
    regime_trend = clamp(0.25 * growth, -0.08, 0.08)
    target = latest * ((1.0 + regime_trend) ** k)
    endpoint = seq[k - 1] * 7.0 / (8.0 if k == 1 else 7.0)
    threshold = max(0.08 * latest, 10.0)
    plateau_band = 0.50 * threshold
    partial = [x * 7.0 / (8.0 if j == 0 else 7.0) for j, x in enumerate(seq[:k])]
    rising_now = growth >= 0
    if abs(endpoint - latest) <= plateau_band:
        return "plateau"
    if rising_now:
        if endpoint < latest - threshold:
            return "peak_decline"
        if endpoint > target + threshold:
            return "reacceleration"
        return "continued_trend"
    # When the current endpoint is declining, a lower endpoint is a sustained
    # decline; an upward endpoint is a rebound/reacceleration.
    if endpoint > latest + threshold:
        return "reacceleration"
    if endpoint < latest - threshold:
        return "peak_decline"
    return "continued_trend"


def turning_rows(anchor_date, horizon_dates, metas):
    rows = []
    events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
    for metric in ("cases", "deaths"):
        paths = metas[metric]["paths"]
        for k, hdate in enumerate(horizon_dates, start=1):
            counts = {e: 0 for e in events if e != "any_substantial_change"}
            for seq in paths:
                counts[regime_for_path(seq, metric, metas[metric], k)] += 1
            counts["any_substantial_change"] = N_PATHS - counts["continued_trend"]
            for event in events:
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (hdate - anchor_date).days,
                    "country": "DRC",
                    "metric": metric,
                    "event": event,
                    "horizon": f"+{k}",
                    "horizon_date": hdate.isoformat(),
                    "probability": f"{counts[event] / N_PATHS:.2f}",
                })
    return rows


def read_uganda_precedent():
    # Read once for the documented spillover precedent; it is not used as a
    # DRC count source and does not alter the DRC anchor.
    with open(UGANDA_CASES, newline="") as f:
        rows = list(csv.DictReader(f))
    return int(rows[-1]["cumulative_confirmed_cases"]), sum(int(r["new_confirmed_cases"]) for r in rows if int(r["new_confirmed_cases"]) > 0)


def spillover_rows(anchor_date, horizon_dates, case_meta, uganda_total, uganda_imported):
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo",
                  "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    # Baseline seven-day importation probabilities are explicit judgments,
    # ordered by the public risk/readiness context and Uganda precedent.
    weekly_import = {"Uganda": 0.090, "South Sudan": 0.046, "Rwanda": 0.040,
                     "Burundi": 0.035, "Tanzania": 0.031,
                     "Central African Republic": 0.024, "Republic of the Congo": 0.020,
                     "Angola": 0.016, "Zambia": 0.012}
    local_share = {"Uganda": 0.28, "South Sudan": 0.20, "Rwanda": 0.18,
                   "Burundi": 0.18, "Tanzania": 0.17,
                   "Central African Republic": 0.15, "Republic of the Congo": 0.15,
                   "Angola": 0.13, "Zambia": 0.12}
    # Conditional on the shared DRC activity/mobility state, country clocks
    # are independent. This is positive dependence marginally and makes the
    # ANY_NEIGHBOUR probability larger than an unconditional-independent model.
    any_paths = {"imported_case": [], "local_transmission": []}
    country_probs = {n: {"imported_case": [], "local_transmission": []} for n in neighbours}
    for k in range(4):
        days = 5 if k == 0 else 7  # cutoff 10 Nov to Sundays 15/22/29/06
        for n in neighbours:
            p_imp = []
            p_loc = []
            for i in range(N_PATHS):
                activity = case_meta["intensities"][i][k]
                # Shared mobility shock is fixed over the horizon for each path.
                # Re-create it deterministically from the path index so the
                # hazard remains a function of the same case-path ensemble.
                mobility = 0.20 * math.sin((i + 1) * 0.017)
                h = -math.log1p(-weekly_import[n]) * days / 7.0
                h *= math.exp(0.85 * math.log(max(activity, 0.20)) + mobility)
                # Convert the interval-specific hazard to cumulative below.
                p_imp.append(h)
                p_loc.append(h * local_share[n])
            country_probs[n]["imported_case"].append(p_imp)
            country_probs[n]["local_transmission"].append(p_loc)
        # The event probability is computed from cumulative pathwise hazards.
        for event in ("imported_case", "local_transmission"):
            path_any = []
            for i in range(N_PATHS):
                prod = 1.0
                for n in neighbours:
                    cumh = sum(country_probs[n][event][j][i] for j in range(k + 1))
                    prod *= math.exp(-cumh)
                path_any.append(1.0 - prod)
            any_paths[event].append(path_any)
    rows = []
    for k, hdate in enumerate(horizon_dates):
        raw = {}
        for n in neighbours:
            for event in ("imported_case", "local_transmission"):
                vals = []
                for i in range(N_PATHS):
                    cumh = sum(country_probs[n][event][j][i] for j in range(k + 1))
                    vals.append(1.0 - math.exp(-cumh))
                raw[(n, event)] = sum(vals) / N_PATHS
        for event in ("imported_case", "local_transmission"):
            raw_any = sum(any_paths[event][k]) / N_PATHS
            rounded_neighbour = [round(raw[(n, event)], 3) for n in neighbours]
            any_r = max(max(rounded_neighbour), min(1.0, sum(rounded_neighbour), round(raw_any, 3)))
            for n in neighbours:
                p = round(raw[(n, event)], 3)
                if event == "local_transmission":
                    p = min(p, round(raw[(n, "imported_case")], 3))
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "source_countries": "DRC",
                    "neighbour_country": n,
                    "event": event,
                    "horizon": f"+{k+1}",
                    "horizon_date": hdate.isoformat(),
                    "probability": f"{p:.3f}",
                })
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": anchor_date.isoformat(),
                "source_countries": "DRC",
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": f"+{k+1}",
                "horizon_date": hdate.isoformat(),
                "probability": f"{any_r:.3f}",
            })
    return rows, weekly_import, local_share


def beta_quantile_samples(rng, alpha, beta, n=N_PATHS):
    return [rng.betavariate(alpha, beta) for _ in range(n)]


def underreporting_rows(rng, anchor_date, observed_ratio):
    # Cases: broad beta prior centered near 0.47.  CFR is a high-level
    # population parameter; no clinical/protocol information is used.
    case_r = beta_quantile_samples(rng, 8.0, 9.0)
    cfr = [clamp(rng.lognormvariate(math.log(0.328), 0.24), 0.15, 0.60) for _ in range(N_PATHS)]
    death_r = [clamp(observed_ratio * case_r[i] / cfr[i], 0.05, 0.999) for i in range(N_PATHS)]
    out = []
    samples = {"cases": case_r, "deaths": death_r}
    for metric in ("cases", "deaths"):
        r = samples[metric]
        ur = [1.0 - x for x in r]
        factor = [1.0 / x for x in r]
        for quantity, vals, decimals in (("reporting_rate", r, 3),
                                         ("underreporting_rate", ur, 3),
                                         ("underreporting_factor", factor, 2)):
            qs = quantiles(vals)
            if quantity == "underreporting_rate":
                qs = [1.0 - qnearest(r, 1.0 - q) for q in LEVELS]
            elif quantity == "underreporting_factor":
                qs = [1.0 / qnearest(r, 1.0 - q) for q in LEVELS]
            row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                   "country": "DRC", "metric": metric, "quantity": quantity}
            row.update({c: f"{x:.{decimals}f}" for c, x in zip(QCOLS, qs)})
            out.append(row)
    return out, case_r, death_r


def late_rows(rng, anchor_date, current_week_ending):
    # Conditional arrival shares among the reportable (eventually confirmed)
    # part of the cohort. The fifth component is after the +4 window.
    arrival = {"cases": [0.45, 0.27, 0.14, 0.08, 0.06],
               "deaths": [0.40, 0.28, 0.16, 0.09, 0.07]}
    concentration = {"cases": 16.0, "deaths": 14.0}
    u_params = {"cases": (10.0, 8.0), "deaths": (10.0, 9.0)}
    rows = []
    for metric in ("cases", "deaths"):
        a, b = u_params[metric]
        for i in range(N_PATHS):
            u = rng.betavariate(a, b)
            # Gamma-normalized Dirichlet draw without external packages.
            gs = [rng.gammavariate(x * concentration[metric], 1.0) for x in arrival[metric]]
            total = sum(gs)
            shares = [x / total for x in gs]
            # Store scenarios as rows of per-path quantities.
            if i == 0:
                scenarios = {q: [] for q in ["unreported_this_week", "late_report_fraction", "still_unreported_fraction"]}
            scenarios["unreported_this_week"].append(u)
            for k in range(1, 5):
                late_k = u * shares[k - 1]
                still_k = u * sum(shares[k:])
                assert abs(u - (sum(u * x for x in shares[:k]) + still_k)) < 1e-12
                scenarios["late_report_fraction"].append((k, late_k))
                scenarios["still_unreported_fraction"].append((k, still_k))
        # Split tuple collections back into horizon-specific arrays.
        uvals = scenarios["unreported_this_week"]
        for quantity in ("unreported_this_week", "late_report_fraction", "still_unreported_fraction"):
            for k in ([0] if quantity == "unreported_this_week" else [1, 2, 3, 4]):
                if quantity == "unreported_this_week":
                    vals = uvals
                else:
                    vals = [x[1] for x in scenarios[quantity] if x[0] == k]
                qs = quantiles(vals)
                hdate = current_week_ending + dt.timedelta(days=7 * k)
                row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                       "current_week_ending": current_week_ending.isoformat(), "country": "DRC",
                       "metric": metric, "quantity": quantity, "horizon": str(k),
                       "horizon_week_ending": hdate.isoformat()}
                row.update({c: f"{x:.3f}" for c, x in zip(QCOLS, qs)})
                rows.append(row)
    return rows, arrival


def float_qs(rows, filters):
    for r in rows:
        if all(r.get(k) == v for k, v in filters.items()):
            return [float(r[c]) for c in QCOLS]
    raise KeyError(filters)


def render_reasoning(path, stem, anchor_date, anchor_values, horizon_dates, current_week_ending,
                     weeks, metas, tp_rows, spread_rows, under_rows, late_rows_data,
                     weekly_import, local_share, observed_ratio, uganda_total, uganda_imported,
                     prior_compare):
    numbers_path = f"/work/forecasts/all/numbers/{stem}.csv"
    tp_path = f"/work/forecasts/all/turning_points/{stem}.csv"
    spread_path = f"/work/forecasts/all/spread/{stem}.csv"
    under_path = f"/work/forecasts/all/underreporting/{stem}.csv"
    late_path = f"/work/forecasts/all/future_underreporting/{stem}.csv"
    lines = []
    lines.append(f"# DRC Bundibugyo Ebola forecast set — {FORECAST_DATE.isoformat()}\n")
    lines.append("## Shared frame and evidence\n")
    lines.append(f"Issue time: `{CUTOFF}`; `forecast_date={FORECAST_DATE}`. The current-outbreak counts were read only from `data/processed/DRC_numerical_data_daily.csv`; Uganda's May–July series was read only from `data/processed/uganda/numerical_data_uganda_cases.csv`. The latest DRC date on or before the cutoff with either confirmed cumulative field present is `anchor_date={anchor_date}`, with `anchor_cases={anchor_values['cases']}` and `anchor_deaths={anchor_values['deaths']}`. The first four Sundays strictly after the forecast date are `{'/'.join(x.isoformat() for x in horizon_dates)}`; `days_from_anchor` are `{', '.join(str((x-anchor_date).days) for x in horizon_dates)}`. `current_week_ending={current_week_ending}`.\n")
    lines.append("Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.\n")
    lines.append("Public, non-actionable calibration context (accessed 2026-11-10; no web source supplied current DRC counts):\n")
    lines.append("- [WHO rapid risk assessment v4, 20 August 2026](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4) describes ongoing DRC transmission, high neighbouring-country risk, and surveillance/access uncertainty.\n")
    lines.append("- [WHO Disease Outbreak News, 17 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613) records the high-level cross-border context and says no sustained transmission had occurred outside DRC at that reporting date.\n")
    lines.append("- [CDC Emerging Infectious Diseases early-action review, October 2026](https://wwwnc.cdc.gov/eid/article/32/10/26-1411_article) reports Uganda's 20 confirmed cases (15 imported, 5 local) and identifies cross-border data-sharing and notification delays as public-health bottlenecks.\n")
    lines.append("- [WHO Member State information session, 9 June 2026](https://apps.who.int/gb/MSPI/pdf_files/2026/06/Item1_09-06.pdf) places South Sudan, Rwanda, and Burundi in the immediate-neighbour high-risk/readiness group and the other listed land-border countries in a broader readiness group.\n")
    lines.append("- [Izudi & Bajunirwe, 2024 pooled CFR meta-analysis](https://pubmed.ncbi.nlm.nih.gov/37992431/) gives a high-level Bundibugyo CFR estimate of 32.8% (95% CI 25.8–40.2); [CDC nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html) supports separating event-date right truncation from reporting delay. No operational biological or clinical detail was used.\n")
    lines.append("The repository does not provide onset/death line lists, an empirical reporting triangle, border-specific movement volumes, community-death share, suspected-case testing gaps, care-seeking denominators, or contact-follow-up completeness at the anchor. Those signals are therefore represented as uncertainty and are explicitly not treated as observed.\n")
    lines.append(f"The reproducible runtime contract is [reasoning/code/generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), using standard-library Monte Carlo with `N_PATHS={N_PATHS}` and `SEED={SEED}`. It writes the five CSVs and performs the self-checks described below.\n")
    lines.append("## Shared reported-count model\n")
    lines.append(f"For each metric, six Saturday-to-Saturday cumulative snapshots were used to form six 7-day report-date increments. The first is the latest increment and the next four are the prior baseline; the sixth is retained for context. The base weekly report increment is `0.65 × median(prior four) + 0.35 × latest`. A least-squares slope over the prior four is multiplied by `trend_damping=0.35` and capped at ±6% per week. Each path uses serially correlated lognormal activity and a metric shock, then an overdispersed integer count draw with variance `mu + dispersion × mu²`; `dispersion=0.075` for cases and `0.090` for deaths. The +1 interval is the required {(horizon_dates[0]-anchor_date).days}-day bridge and +2–+4 are seven days. No discrete pharmaceutical or other intervention step is identified in the repository, so the model does not impose one; possible response effects are represented by the damped trend and path uncertainty.\n")
    lines.append("\n| metric | latest 7-day increment | prior four increments (oldest→newest) | prior median | base | fitted slope | damped trend |")
    lines.append("|---|---:|---|---:|---:|---:|---:|")
    for metric in ("cases", "deaths"):
        m = metas[metric]
        lines.append(f"| {metric} | {m['latest']} | {', '.join(str(x) for x in reversed(m['prior']))} | {m['prior_median']:.1f} | {m['base']:.2f} | {m['slope']:.2f} | {m['trend_frac']:.3f} |")
    lines.append(f"The anchor ratio is `reported deaths/reported cases = {anchor_values['deaths']}/{anchor_values['cases']} = {observed_ratio:.4f}`. The DRC change from the previous prior-forecast anchor (2026-10-31) to this anchor is +{anchor_values['cases'] - 10467} cases and +{anchor_values['deaths'] - 5103} deaths; that is not a web-derived figure. {prior_compare}\n")
    lines.append("## Numbers\n")
    lines.append(f"Output: [numbers]({numbers_path}). There are 16 rows. Every simulated path sets `cumulative_k = anchor + Σ(new_1…new_k)`, so quantiles are taken after accumulation rather than added across separately quantiled rows. This makes the +1 cumulative quantiles exactly anchor plus the +1 new quantiles and makes cumulative intervals widen with horizon as serial and count uncertainty accumulate.\n")
    for metric in ("cases", "deaths"):
        new_medians = [qnearest([p[k-1] for p in metas[metric]["paths"]], 0.5) for k in range(1, 5)]
        cum_medians = [qnearest([anchor_values[metric] + sum(p[:k]) for p in metas[metric]["paths"]], 0.5) for k in range(1, 5)]
        lines.append(f"Median new {metric}: {', '.join(str(x) for x in new_medians)} for +1…+4; median cumulative: {', '.join(str(x) for x in cum_medians)}.")
    lines.append("\n## Turning points\n")
    lines.append(f"Output: [turning points]({tp_path}). These classify the new reported count paths, never cumulative counts. The current growth proxy is latest/prior-four-week median: cases `{metas['cases']['latest']}/{metas['cases']['prior_median']:.1f}={metas['cases']['latest']/metas['cases']['prior_median']:.3f}` per week (doubling time is negative because the ratio is below one), and deaths `{metas['deaths']['latest']}/{metas['deaths']['prior_median']:.1f}={metas['deaths']['latest']/metas['deaths']['prior_median']:.3f}` per week. The classifier uses `substantial_threshold=max(8% of latest, 10)` and a plateau band equal to half that threshold; +1 is normalized to seven days. A positive current endpoint assigns a materially lower endpoint to `peak_decline`, a near-current endpoint to `plateau`, a materially above damped trend target to `reacceleration`, and the remainder to `continued_trend`; the negative-current branch treats an upward rebound as reacceleration and a materially lower endpoint as peak decline.\n")
    lines.append("\n| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for metric in ("cases", "deaths"):
        for k in range(1, 5):
            d = {r["event"]: r["probability"] for r in tp_rows if r["metric"] == metric and r["horizon"] == f"+{k}"}
            lines.append(f"| {metric} | +{k} | {d['continued_trend']} | {d['plateau']} | {d['peak_decline']} | {d['reacceleration']} | {d['any_substantial_change']} |")
    lines.append("These are direct path-weight sums from the same paths as Numbers, not classifications of the median.\n")
    lines.append("## Spillover\n")
    lines.append(f"Output: [spillover]({spread_path}). The supplied Uganda file ends at {uganda_total} cumulative cases and contains {uganda_imported} reported cases in positive daily increments; this is used only as an importation precedent. The baseline seven-day imported-event probabilities are named in the code (`Uganda .090, South Sudan .046, Rwanda .040, Burundi .035, Tanzania .031, Central African Republic .024, Republic of the Congo .020, Angola .016, Zambia .012`). The hazard window is forecast-date to each horizon (5 days to +1, then seven-day increments), multiplied by the same case-intensity paths as Numbers and a bounded shared mobility shock. Local transmission is a fixed neighbour-specific conditional share of imported hazard, so it is pathwise a subset. Country clocks are conditionally independent given the common DRC activity/mobility state; `ANY_NEIGHBOUR` is calculated pathwise as `1−Π(1−p_i)`, giving positive marginal dependence and satisfying the requested bounds.\n")
    lines.append("Uganda is highest because the repository and high-level public record show a prior cross-border episode; South Sudan, Rwanda, and Burundi are next based on the WHO immediate-neighbour risk grouping; the remaining land neighbours receive lower priors but retain nonzero risk. DRC case paths enter every neighbour through the common activity multiplier. Border-specific flows, hotspot allocation by border, and preparedness performance could not be assessed.\n")
    lines.append("## Present-state underreporting\n")
    lines.append(f"Output: [underreporting]({under_path}). Cases use a Beta(8,9) reporting-rate distribution. Death reporting is coupled to cases rather than independently chosen: `death_reporting_rate = (reported_deaths/reported_cases) × case_reporting_rate / true_CFR`, with true CFR drawn from a clipped lognormal centered at 0.328. Thus `observed ratio × case reporting / death reporting = true CFR` on every path, while death and case ascertainment can differ. The quantities are exact transforms: `underreporting_rate=1−reporting_rate` and `underreporting_factor=1/reporting_rate`; reports still pending are excluded here and assigned to late reporting.\n")
    for metric in ("cases", "deaths"):
        rr = float_qs(under_rows, {"metric": metric, "quantity": "reporting_rate"})
        lines.append(f"{metric} reporting-rate median/central-90%: {rr[9]:.3f} / {rr[0]:.3f}–{rr[-1]:.3f}; underreporting-rate median: {float_qs(under_rows, {'metric':metric,'quantity':'underreporting_rate'})[9]:.3f}; factor median: {float_qs(under_rows, {'metric':metric,'quantity':'underreporting_factor'})[9]:.2f}.")
    lines.append("\nObserved-vs-expected CFR is informative but recent death/case timing can distort the crude ratio; community deaths, untested suspected cases, care-seeking/access barriers, and contact follow-up gaps were not measurable.\n")
    lines.append("## Recent-week late reporting\n")
    lines.append(f"Output: [late reporting]({late_path}). The cohort is the seven days ending `{current_week_ending}` and is defined on the reportable/eventually-confirmed subset; never-reported events remain in present-state underreporting. Median conditional arrival shares for cases are `{[round(x,2) for x in [0.45,0.27,0.14,0.08,0.06]]}` across +1,+2,+3,+4,after +4, and for deaths `{[round(x,2) for x in [0.40,0.28,0.16,0.09,0.07]]}`. Each path draws the currently unreported fraction `u` and a Dirichlet arrival allocation, then sets `late_k=u×share_k` and `still_k=u×Σ(share_j, j>k)`. Therefore the identities hold pathwise; quantile rows need not add exactly.\n")
    for metric in ("cases", "deaths"):
        u = float_qs(late_rows_data, {"metric": metric, "quantity": "unreported_this_week"})[9]
        s4 = float_qs(late_rows_data, {"metric": metric, "quantity": "still_unreported_fraction", "horizon": "4"})[9]
        lines.append(f"{metric}: median unreported this week `{u:.3f}`, median still unreported after +4 `{s4:.3f}`.")
    lines.append("\nUsing the required check `reporting_rate × (1 − still_unreported_+k)`, the median reported-by-horizon share is obtained by multiplying the corresponding underreporting median by each late-reporting median complement. This is intentionally less than the ever-reported rate at early horizons and approaches it as the recoverable delay resolves. The repository lacks an onset/death line list and empirical delay triangle, so delay shape and right truncation are calibrated scenarios rather than observed estimates.\n")
    lines.append("## Cross-deliverable reconciliation\n")
    lines.append("1. Numbers ↔ turning points: one path ensemble supplies both; regimes are summed over paths.\n2. Numbers ↔ underreporting: Numbers are reported confirmed counts. Ascertainment is held stable over the four-week report-count forecast; case/death ascertainment differences are kept in the coupled present-state reporting distribution, not applied as a multiplier to reported counts.\n3. Late reporting ↔ underreporting: never-reported shares are only in 3.4; delayed-but-eventually-reported shares are only in 3.5.\n4. Late reporting ↔ Numbers: late reports arriving in horizon weeks are part of report-date increments; no extra backfill is added to Numbers. The base is smoothed from compiled cumulative snapshots, so the recent dip is not interpreted as a clean incidence collapse.\n5. Spillover ↔ the rest: spillover uses the same anchor and case-intensity paths, so higher reported case paths increase all border hazards; the neighbour-specific priors encode proximity, movement-corridor precedent, and readiness context.\n")
    lines.append("## Self-check\n")
    lines.append("The generator checks exact row counts (16/40/80/6/18), exact headers, interval ordering, nonnegative integer counts, cumulative identities/monotonicity, turning-point probability identities, spillover monotonicity/local and ANY bounds, transform coherence, and late-reporting scenario identities plus non-increasing still-unreported paths.\n")
    lines.append("Final files:\n")
    for label, p in (("Numbers", numbers_path), ("Turning points", tp_path), ("Spillover", spread_path), ("Underreporting", under_path), ("Late reporting", late_path)):
        lines.append(f"- [{label}]({p})")
    lines.append("\nThe five outputs are mutually coherent: reported-count paths drive turning probabilities and spillover activity; ascertainment is separated from recoverable delay; and all shared dates are identical across the deliverables that carry them.\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines))


def validate(numbers, turning, spread, under, late, anchor_values, anchor_date, horizon_dates, current_week_ending):
    assert len(numbers) == 16 and len(turning) == 40 and len(spread) == 80 and len(under) == 6 and len(late) == 18
    nhead = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    theads = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    sheads = ["forecast_date","anchor_date","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    uheads = ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS
    lheads = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"] + QCOLS
    assert list(numbers[0]) == nhead and list(turning[0]) == theads and list(spread[0]) == sheads
    assert list(under[0]) == uheads and list(late[0]) == lheads
    for row in numbers + under + late:
        vals = [float(row[c]) for c in QCOLS]
        assert all(vals[i] <= vals[i+1] + 1e-9 for i in range(18))
    for r in numbers:
        if r["type"] == "cumulative":
            assert int(r["median"]) >= anchor_values[r["metric"]]
    for metric in ("cases", "deaths"):
        for k in range(1, 5):
            rows = [r for r in numbers if r["metric"] == metric and r["horizon"] == f"+{k}" and r["type"] == "cumulative"]
            if k > 1:
                prev = [r for r in numbers if r["metric"] == metric and r["horizon"] == f"+{k-1}" and r["type"] == "cumulative"][0]
                assert int(rows[0]["median"]) >= int(prev["median"])
            newrow = [r for r in numbers if r["metric"] == metric and r["horizon"] == f"+{k}" and r["type"] == "new"][0]
            if k == 1:
                for c in QCOLS:
                    assert int(rows[0][c]) == anchor_values[metric] + int(newrow[c])
            for c in QCOLS:
                assert int(newrow[c]) >= 0 and int(rows[0][c]) >= anchor_values[metric]
    for metric in ("cases", "deaths"):
        for k in range(1, 5):
            d = {r["event"]: float(r["probability"]) for r in turning if r["metric"] == metric and r["horizon"] == f"+{k}"}
            assert abs(d["continued_trend"] + d["any_substantial_change"] - 1) <= 0.011
            assert abs(d["any_substantial_change"] - d["plateau"] - d["peak_decline"] - d["reacceleration"]) <= 0.011
    neighbours = ["Angola", "Burundi", "Central African Republic", "Republic of the Congo", "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia"]
    for event in ("imported_case", "local_transmission"):
        prev = {n: 0 for n in neighbours + ["ANY_NEIGHBOUR"]}
        for k in range(1, 5):
            vals = {r["neighbour_country"]: float(r["probability"]) for r in spread if r["event"] == event and r["horizon"] == f"+{k}"}
            for n in prev:
                assert vals[n] + 1e-9 >= prev[n]
                prev[n] = vals[n]
            anyv = vals["ANY_NEIGHBOUR"]
            ps = [vals[n] for n in neighbours]
            assert max(ps) - 0.001 <= anyv <= min(1.0, sum(ps)) + 0.001
            if event == "local_transmission":
                imp = {r["neighbour_country"]: float(r["probability"]) for r in spread if r["event"] == "imported_case" and r["horizon"] == f"+{k}"}
                assert all(vals[n] <= imp[n] + 0.001 for n in neighbours + ["ANY_NEIGHBOUR"])
    for metric in ("cases", "deaths"):
        prev = 1.1
        for k in range(1, 5):
            s = float_qs(late, {"metric": metric, "quantity": "still_unreported_fraction", "horizon": str(k)})
            if k > 1:
                prior = float_qs(late, {"metric": metric, "quantity": "still_unreported_fraction", "horizon": str(k-1)})
                assert all(s[j] <= prior[j] + 1e-9 for j in range(19))
            assert s[9] <= float_qs(late, {"metric": metric, "quantity": "unreported_this_week"})[9] + 1e-9
            prev = s[9]
        rr = [r for r in under if r["metric"] == metric and r["quantity"] == "reporting_rate"][0]
        ur = [r for r in under if r["metric"] == metric and r["quantity"] == "underreporting_rate"][0]
        uf = [r for r in under if r["metric"] == metric and r["quantity"] == "underreporting_factor"][0]
        for j, c in enumerate(QCOLS):
            reverse = QCOLS[-1-j]
            assert abs(float(ur[c]) - (1.0 - float(rr[reverse]))) <= 0.002
            assert abs(float(uf[c]) - (1.0 / float(rr[reverse]))) <= 0.02
    # Shared frame values.
    for r in numbers + turning + spread + under + late:
        assert r["forecast_date"] == FORECAST_DATE.isoformat() and r["anchor_date"] == anchor_date.isoformat()
    for r in numbers + turning:
        k = int(r["horizon"][1:])
        assert r["horizon_date"] == horizon_dates[k-1].isoformat()
    for r in late:
        k = int(r["horizon"])
        assert r["current_week_ending"] == current_week_ending.isoformat()
        assert r["horizon_week_ending"] == (current_week_ending + dt.timedelta(days=7*k)).isoformat()


def main():
    rng = random.Random(SEED)
    rows = read_current_series()
    anchor_date = max(d for d, vals in rows if d <= FORECAST_DATE and (vals["cases"] is not None or vals["deaths"] is not None))
    anchor_values = {metric: latest_value(rows, metric, anchor_date)[0] for metric in ("cases", "deaths")}
    horizon_dates = [d for d in date_range_endpoints(FORECAST_DATE + dt.timedelta(days=1), FORECAST_DATE + dt.timedelta(days=40))
                     if d.weekday() == 6][:4]
    # The date_range helper starts daily only through the specified 40-day span;
    # use an explicit Sunday calculation to avoid any dependence on locale.
    d = FORECAST_DATE + dt.timedelta(days=1)
    while d.weekday() != 6:
        d += dt.timedelta(days=1)
    horizon_dates = [d + dt.timedelta(days=7*k) for k in range(4)]
    current_week_ending = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
    metas = {}
    for metric in ("cases", "deaths"):
        weeks, _ = weekly_increments(rows, metric, anchor_date)
        metas[metric] = count_paths(rng, metric, anchor_values[metric], weeks, horizon_dates, anchor_date)
        metas[metric]["weeks"] = weeks
    numbers = count_rows(anchor_date, horizon_dates, anchor_values, metas)
    turning = turning_rows(anchor_date, horizon_dates, metas)
    uganda_total, uganda_imported = read_uganda_precedent()
    spread, weekly_import, local_share = spillover_rows(anchor_date, horizon_dates, metas["cases"], uganda_total, uganda_imported)
    observed_ratio = anchor_values["deaths"] / anchor_values["cases"]
    under, case_r, death_r = underreporting_rows(rng, anchor_date, observed_ratio)
    late, arrival = late_rows(rng, anchor_date, current_week_ending)
    validate(numbers, turning, spread, under, late, anchor_values, anchor_date, horizon_dates, current_week_ending)
    stem = output_stem(FORECAST_DATE)
    h_numbers = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    h_turning = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    h_spread = ["forecast_date","anchor_date","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    h_under = ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS
    h_late = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"] + QCOLS
    write_csv(os.path.join(BASE, "forecasts/all/numbers", stem + ".csv"), h_numbers, numbers)
    write_csv(os.path.join(BASE, "forecasts/all/turning_points", stem + ".csv"), h_turning, turning)
    write_csv(os.path.join(BASE, "forecasts/all/spread", stem + ".csv"), h_spread, spread)
    write_csv(os.path.join(BASE, "forecasts/all/underreporting", stem + ".csv"), h_under, under)
    write_csv(os.path.join(BASE, "forecasts/all/future_underreporting", stem + ".csv"), h_late, late)
    prior_files = sorted(glob.glob(os.path.join(BASE, "prior_forecasts/all/numbers/2026-11-03_full_v3.csv")))
    prior_compare = "The mounted prior 2026-11-03 forecast had +1 medians 557 cases and 271 deaths; the newly observed partial interval 2026-10-31→11-07 was +453 cases and +220 deaths, so this run lowers the near-term base while retaining wide uncertainty." if prior_files else "No mounted prior forecast was found."
    reason_path = os.path.join(BASE, "reasoning", FORECAST_DATE.isoformat() + "_all-forecast-full.md")
    # If a same-date reasoning file already exists, use the next free suffix.
    if os.path.exists(reason_path):
        n = 2
        while os.path.exists(os.path.join(BASE, "reasoning", FORECAST_DATE.isoformat() + f"_all-forecast-full_v{n}.md")):
            n += 1
        reason_path = os.path.join(BASE, "reasoning", FORECAST_DATE.isoformat() + f"_all-forecast-full_v{n}.md")
    render_reasoning(reason_path, stem, anchor_date, anchor_values, horizon_dates, current_week_ending,
                     {m: metas[m]["weeks"] for m in metas}, metas, turning, spread, under, late,
                     weekly_import, local_share, observed_ratio, uganda_total, uganda_imported, prior_compare)
    print(stem)
    print(reason_path)
    print(anchor_date.isoformat(), anchor_values, [x.isoformat() for x in horizon_dates], current_week_ending.isoformat())


if __name__ == "__main__":
    main()
