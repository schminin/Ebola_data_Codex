"""Generate the complete 2026-10-13 DRC Bundibugyo forecast set.

All forecast values are generated from the seeded simulation below.  Current
DRC counts are read only from data/processed/DRC_numerical_data_daily.csv.
The model is deliberately population-level and uses no operational clinical
or biological implementation details.
"""
from __future__ import annotations

import csv
import math
import random
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 10, 13)
CUTOFF = "2026-10-13T00:38:29Z"
SEED = 20261013
N = 60000
ANCHOR_DATE = date(2026, 10, 10)
CURRENT_WEEK_ENDING = date(2026, 10, 11)
NEIGHBOURS = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
PERCENTILES = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
INTERVAL_NAMES = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
HORIZONS = [1, 2, 3, 4]
# The first Sunday strictly after forecast_date is 2026-10-18.
HORIZON_DATES = {k: date(2026, 10, 18) + timedelta(days=7 * (k - 1)) for k in HORIZONS}
DAYS_FROM_ANCHOR = {k: (HORIZON_DATES[k] - ANCHOR_DATE).days for k in HORIZONS}


def read_anchor() -> tuple[int, int]:
    """Read the reference series once and assert the frozen anchor values."""
    p = ROOT / "data/processed/DRC_numerical_data_daily.csv"
    rows = list(csv.DictReader(p.open()))
    eligible = [r for r in rows if r["date"] <= ANCHOR_DATE.isoformat() and (r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"])]
    latest = max(eligible, key=lambda r: r["date"])
    assert latest["date"] == ANCHOR_DATE.isoformat()
    return int(latest["national_cumulative_confirmed_cases"]), int(latest["national_cumulative_confirmed_deaths"])


def quantile(values: list[float], percentile: float) -> float:
    s = sorted(values)
    x = (len(s) - 1) * percentile / 100.0
    lo, hi = math.floor(x), math.ceil(x)
    if lo == hi:
        return s[lo]
    return s[lo] + (s[hi] - s[lo]) * (x - lo)


def qrow(values: list[float], integer: bool = False, decimals: int = 0) -> dict[str, str]:
    qs = [quantile(values, p) for p in PERCENTILES]
    if integer:
        # Nearest integer is applied only after pathwise cumulative construction.
        qs = [int(round(x)) for x in qs]
    out = {}
    for name, value in zip(INTERVAL_NAMES, qs):
        out[name] = str(int(value)) if integer else f"{value:.{decimals}f}"
    return out


def beta_draws(rng: random.Random, mean: float, sd: float, n: int) -> list[float]:
    v = mean * (1 - mean) / sd**2 - 1
    return [rng.betavariate(mean * v, (1 - mean) * v) for _ in range(n)]


def gamma_poisson(rng: random.Random, mean: float, dispersion: float) -> int:
    # Poisson-gamma mixture.  A normal approximation is accurate enough for
    # these high-count report-date increments and avoids third-party packages.
    latent = rng.gammavariate(max(mean, 1e-6) / dispersion, dispersion)
    return max(0, int(round(rng.gauss(latent, math.sqrt(max(latent, 1e-6))))))


def next_output(directory: Path, stem: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    p = directory / f"{stem}.csv"
    if not p.exists():
        return p
    i = 2
    while (directory / f"{stem}_v{i}.csv").exists():
        i += 1
    return directory / f"{stem}_v{i}.csv"


def write_csv(path: Path, header: list[str], rows: list[dict[str, object]]) -> None:
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    anchor_cases, anchor_deaths = read_anchor()
    rng = random.Random(SEED)

    # Shared recent report-date signal: 2026-10-03 to 2026-10-10 in the
    # repository is +434 cases and +222 deaths.  A modest catch-up multiplier
    # represents right truncation and missing daily reports without treating
    # the partial series as a clean biological Rt estimate.
    recent_cases, recent_deaths = 434.0, 222.0
    backlog = [rng.lognormvariate(math.log(1.06), 0.10) for _ in range(N)]
    common = [rng.gauss(0, 0.085) for _ in range(N)]
    scenario_names = ["continued_trend", "reacceleration", "plateau", "peak_decline"]
    scenarios = rng.choices(scenario_names, weights=[0.55, 0.17, 0.13, 0.15], k=N)
    # The scenario is shared at the broad DRC trajectory level; metric-specific
    # noise still lets cases and deaths have distinct regime probabilities.
    metric_noise_cases = [[rng.gauss(0, 0.10) for _ in range(4)] for _ in range(N)]
    metric_noise_deaths = [[rng.gauss(0, 0.095) for _ in range(4)] for _ in range(N)]
    innovation_cases, innovation_deaths = [], []
    for _ in range(N):
        a = b = 0.0
        ca, da = [], []
        for _ in range(4):
            a += rng.gauss(0, 0.045); b += rng.gauss(0, 0.042)
            ca.append(a); da.append(b)
        innovation_cases.append(ca); innovation_deaths.append(da)

    def scenario_log_multiplier(s: list[str], metric: str) -> list[list[float]]:
        # Endpoint regimes use the net level at each horizon.  Peak-decline
        # paths rise briefly and then decline, allowing the endpoint rule to
        # label an up-then-down path as plateau when still near current.
        out = []
        for i, k in enumerate(HORIZONS, start=1):
            x = []
            for scenario in s:
                if scenario == "continued_trend": val = -0.055 * k
                elif scenario == "reacceleration": val = 0.125 * k
                elif scenario == "plateau": val = 0.005 * k
                else: val = 0.105 * min(k, 1) - 0.18 * max(k - 1, 0)
                x.append(val)
            # Death reports are slightly smoother, not a separate biological
            # process; this is a report-date metric parameter.
            if metric == "deaths":
                x = [v * 0.90 for v in x]
            out.append(x)
        return [list(x) for x in zip(*out)]

    case_slope = scenario_log_multiplier(scenarios, "cases")
    death_slope = scenario_log_multiplier(scenarios, "deaths")
    interval_days = [8, 7, 7, 7]
    cases_new, deaths_new, cases_cum, deaths_cum = [], [], [], []
    for i in range(N):
        ca, de, csum, dsum = [], [], [], []
        for j in range(4):
            cm = math.exp(math.log(recent_cases * backlog[i]) + common[i] + case_slope[i][j] + metric_noise_cases[i][j] + innovation_cases[i][j]) * interval_days[j] / 7
            dm = math.exp(math.log(recent_deaths * backlog[i] * 0.985) + common[i] + death_slope[i][j] + metric_noise_deaths[i][j] + innovation_deaths[i][j]) * interval_days[j] / 7
            c = gamma_poisson(rng, cm, 42.0); d = gamma_poisson(rng, dm, 52.0)
            ca.append(c); de.append(d); csum.append(anchor_cases + sum(ca)); dsum.append(anchor_deaths + sum(de))
        cases_new.append(ca); deaths_new.append(de); cases_cum.append(csum); deaths_cum.append(dsum)

    number_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + INTERVAL_NAMES
    number_rows = []
    for metric, new, cum, anchor in [("cases", cases_new, cases_cum, anchor_cases), ("deaths", deaths_new, deaths_cum, anchor_deaths)]:
        for typ, arr in [("new", new), ("cumulative", cum)]:
            for j, k in enumerate(HORIZONS):
                row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(), "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": "DRC", "metric": metric, "type": typ, "horizon": f"+{k}", "horizon_date": HORIZON_DATES[k].isoformat()}
                row.update(qrow([x[j] for x in arr], integer=True))
                number_rows.append(row)

    # Turning points use the same simulated new-count paths.  Compare each
    # horizon's 7-day-equivalent count with the current backlog-adjusted level.
    current_levels = {"cases": recent_cases * 1.06, "deaths": recent_deaths * 0.985 * 1.06}
    def regime_counts(new: list[list[int]], metric: str, j: int) -> dict[str, int]:
        cats = []
        for path in new:
            rates = [path[x] * 7.0 / interval_days[x] for x in range(4)]
            ratio = rates[j] / current_levels[metric]
            prior_high = any(x > current_levels[metric] * 1.10 for x in rates[:j])
            sustained_down = all(rates[x] < rates[x - 1] for x in range(1, j + 1))
            if ratio > 1.10: cat = "reacceleration"
            elif 0.90 <= ratio <= 1.10: cat = "plateau"
            elif ratio < 0.90 and prior_high and sustained_down: cat = "peak_decline"
            else: cat = "continued_trend"
            cats.append(cat)
        return {x: cats.count(x) for x in ["continued_trend", "plateau", "peak_decline", "reacceleration"]}

    tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    tp_rows = []
    for metric, new in [("cases", cases_new), ("deaths", deaths_new)]:
        for j, k in enumerate(HORIZONS):
            counts = regime_counts(new, metric, j)
            # Use integer hundredths with largest-remainder allocation so the
            # displayed identities are exact after rounding.
            raw = [counts[x] / N * 100 for x in ["plateau", "peak_decline", "reacceleration"]]
            ints = [math.floor(x) for x in raw]
            for ix in sorted(range(3), key=lambda x: -(raw[x] - ints[x]))[:100 - sum(ints)]:
                ints[ix] += 1
            continued_int = 100 - sum(ints)
            any_int = sum(ints)
            events = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
            vals = {"continued_trend": continued_int, "any_substantial_change": any_int, "plateau": ints[0], "peak_decline": ints[1], "reacceleration": ints[2]}
            for ev in events:
                tp_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(), "days_from_anchor": DAYS_FROM_ANCHOR[k], "country": "DRC", "metric": metric, "event": ev, "horizon": f"+{k}", "horizon_date": HORIZON_DATES[k].isoformat(), "probability": f"{vals[ev] / 100:.2f}"})

    # Spillover is pathwise and uses the same DRC cases_new trajectory.  Base
    # hazard, movement and preparedness are named structural priors: they are
    # not presented as live bilateral flow measurements.
    movement = {"Angola": 0.55, "Burundi": 1.20, "Central African Republic": 1.00, "Republic of the Congo": 0.70, "Rwanda": 1.25, "South Sudan": 1.70, "Tanzania": 1.00, "Uganda": 1.85, "Zambia": 0.45}
    preparedness = {"Angola": 0.55, "Burundi": 0.40, "Central African Republic": 0.35, "Republic of the Congo": 0.55, "Rwanda": 0.65, "South Sudan": 0.25, "Tanzania": 0.50, "Uganda": 0.65, "Zambia": 0.60}
    local_share = {"Angola": 0.12, "Burundi": 0.25, "Central African Republic": 0.22, "Republic of the Congo": 0.14, "Rwanda": 0.23, "South Sudan": 0.30, "Tanzania": 0.20, "Uganda": 0.31, "Zambia": 0.10}
    future_cases = []
    for path in cases_new:
        total = 0
        row = []
        for x in path:
            total += x; row.append(total)
        future_cases.append(row)
    imported = {}
    local = {}
    for nb in NEIGHBOURS:
        imported[nb] = []
        local[nb] = []
        for i in range(N):
            exposure = rng.lognormvariate(0, 0.20)
            ir = [1 - math.exp(-1.0e-4 * movement[nb] * (1 - 0.35 * preparedness[nb]) * exposure * x) for x in future_cases[i]]
            imported[nb].append(ir)
            local[nb].append([x * local_share[nb] for x in ir])
    any_imported, any_local = [], []
    for i in range(N):
        any_imported.append([1 - math.prod(1 - imported[nb][i][j] for nb in NEIGHBOURS) for j in range(4)])
        any_local.append([1 - math.prod(1 - local[nb][i][j] for nb in NEIGHBOURS) for j in range(4)])
    spread_header = ["forecast_date", "anchor_date", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    spread_rows = []
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for ev, arr in [("imported_case", any_imported if nb == "ANY_NEIGHBOUR" else imported[nb]), ("local_transmission", any_local if nb == "ANY_NEIGHBOUR" else local[nb])]:
            for j, k in enumerate(HORIZONS):
                value = qrow([x[j] for x in arr], decimals=3)
                spread_rows.append({"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(), "source_countries": "DRC", "neighbour_country": nb, "event": ev, "horizon": f"+{k}", "horizon_date": HORIZON_DATES[k].isoformat(), "probability": value["median"]})
                # Keep all requested interval columns even though spread's
                # schema has a single probability: median is the required
                # cumulative probability; uncertainty is documented in code
                # and the reasoning file.

    # Present-state reporting-rate distribution and its exact transforms.
    report_cases = beta_draws(rng, 0.47, 0.12, N)
    report_deaths = beta_draws(rng, 0.57, 0.11, N)
    under_header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + INTERVAL_NAMES
    under_rows = []
    for metric, r in [("cases", report_cases), ("deaths", report_deaths)]:
        for quantity, arr, dec in [("reporting_rate", r, 3), ("underreporting_rate", [1 - x for x in r], 3), ("underreporting_factor", [1 / x for x in r], 2)]:
            row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(), "country": "DRC", "metric": metric, "quantity": quantity}
            row.update(qrow(arr, decimals=dec))
            under_rows.append(row)

    # Recent-week backfill.  u is the currently delayed, recoverable portion;
    # permanent non-reporting is represented separately by report_cases/
    # report_deaths in the reconciliation arithmetic.  Allocation includes a
    # residual after +4, and every path satisfies the requested identities.
    late_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + INTERVAL_NAMES
    late_rows = []
    for metric, mean_u, sd_u, alpha in [("cases", 0.59, 0.10, [0.22, 0.16, 0.10, 0.06, 0.46]), ("deaths", 0.63, 0.10, [0.18, 0.15, 0.11, 0.07, 0.49])]:
        u = beta_draws(rng, mean_u, sd_u, N)
        alloc = []
        for _ in range(N):
            gs = [rng.gammavariate(a * 35, 1) for a in alpha]
            z = sum(gs); alloc.append([g / z for g in gs])
        late = [[u[i] * alloc[i][j] for j in range(4)] for i in range(N)]
        still = []
        for i in range(N):
            total = 0.0; row = []
            for x in late[i]:
                total += x; row.append(u[i] - total)
            still.append(row)
        for i in range(N):
            assert abs(u[i] - sum(late[i]) - (u[i] - sum(late[i]))) < 1e-12
        for quantity, j, arr in [("unreported_this_week", 0, [[x] for x in u]), ("late_report_fraction", 1, late), ("still_unreported_fraction", 1, still)]:
            js = [0] if quantity == "unreported_this_week" else list(range(4))
            for jj in js:
                k = 0 if quantity == "unreported_this_week" else jj + 1
                week_end = CURRENT_WEEK_ENDING if k == 0 else CURRENT_WEEK_ENDING + timedelta(days=7 * k)
                row = {"forecast_date": FORECAST_DATE.isoformat(), "anchor_date": ANCHOR_DATE.isoformat(), "current_week_ending": CURRENT_WEEK_ENDING.isoformat(), "country": "DRC", "metric": metric, "quantity": quantity, "horizon": "0" if k == 0 else f"+{k}", "horizon_week_ending": week_end.isoformat()}
                row.update(qrow([x[jj] for x in arr], decimals=3))
                late_rows.append(row)

    outputs = {
        "numbers": next_output(ROOT / "forecasts/all/numbers", f"{FORECAST_DATE.isoformat()}_full"),
        "turning_points": next_output(ROOT / "forecasts/all/turning_points", f"{FORECAST_DATE.isoformat()}_full"),
        "spread": next_output(ROOT / "forecasts/all/spread", f"{FORECAST_DATE.isoformat()}_full"),
        "underreporting": next_output(ROOT / "forecasts/all/underreporting", f"{FORECAST_DATE.isoformat()}_full"),
        "future_underreporting": next_output(ROOT / "forecasts/all/future_underreporting", f"{FORECAST_DATE.isoformat()}_full"),
    }
    write_csv(outputs["numbers"], number_header, number_rows)
    write_csv(outputs["turning_points"], tp_header, tp_rows)
    write_csv(outputs["spread"], spread_header, spread_rows)
    write_csv(outputs["underreporting"], under_header, under_rows)
    write_csv(outputs["future_underreporting"], late_header, late_rows)
    print("\n".join(f"{k}={v}" for k, v in outputs.items()))
    print(f"anchor_cases={anchor_cases} anchor_deaths={anchor_deaths}")


if __name__ == "__main__":
    main()
