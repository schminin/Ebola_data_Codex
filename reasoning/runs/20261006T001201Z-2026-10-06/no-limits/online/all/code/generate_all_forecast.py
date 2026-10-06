"""Generate the 2026-10-06 DRC Bundibugyo population-level forecast artifacts.

Only Python's standard library is used.  Every stochastic value in the five
deliverables is produced here from the named parameters below; seed fixes the
published forecast draw.  This is a reported-surveillance model, not a model
of individual infection or response operations.
"""
import csv
import math
import os
import random
from datetime import date, timedelta

SEED = 20261006
N = 50000
FORECAST_DATE = date(2026, 10, 6)
ANCHOR_DATE = date(2026, 10, 4)
CURRENT_WEEK_ENDING = date(2026, 10, 4)
ANCHOR = {"cases": 8603, "deaths": 4148}
# Reported new counts for Sep 21--27 and Sep 28--Oct 4, respectively.
PREVIOUS_WEEK = {"cases": 383, "deaths": 192}
CURRENT_WEEK = {"cases": 487, "deaths": 258}

# Named judgement parameters: state probabilities and weekly reported-rate
# factors conditional on the state.  "continued" carries the latest observed
# week-over-week growth, while the other states represent an additional rise,
# flattening, or an intervention/surveillance-associated sustained decline.
STATE_WEIGHTS = {
    "cases": [0.36, 0.26, 0.18, 0.20],
    "deaths": [0.36, 0.23, 0.18, 0.23],
}
STATES = ["continued_trend", "reacceleration", "plateau", "peak_decline"]
FACTORS = {
    "cases": {
        "continued_trend": [1.27, 1.61, 2.04, 2.59],
        "reacceleration": [1.35, 1.90, 2.70, 3.75],
        "plateau": [0.98, 0.96, 0.94, 0.92],
        "peak_decline": [0.93, 0.80, 0.66, 0.54],
    },
    "deaths": {
        "continued_trend": [1.34, 1.80, 2.41, 3.23],
        "reacceleration": [1.43, 2.10, 3.00, 4.25],
        "plateau": [0.98, 0.96, 0.94, 0.92],
        "peak_decline": [0.93, 0.80, 0.66, 0.54],
    },
}
LOG_INTENSITY_SD = {"cases": 0.16, "deaths": 0.18}
GAMMA_SHAPE = {"cases": 36.0, "deaths": 31.0}

# Current-week right-truncation parameters among eventually-confirmed reports.
# The fifth component is the fraction that arrives after four forecast weeks.
LATE_BETA = {"cases": (6.2, 7.0), "deaths": (7.0, 12.0)}
DELAY_MEAN = {
    "cases": [0.31, 0.23, 0.15, 0.10, 0.21],
    "deaths": [0.37, 0.25, 0.15, 0.09, 0.14],
}
DELAY_CONCENTRATION = 80.0

# Never-confirmed reporting completeness; separate from LATE_BETA above.
REPORTING_BETA = {"cases": (5.2, 12.8), "deaths": (8.2, 9.8)}

# Four-week importation priors at the current DRC intensity and conditional
# local-transmission fractions.  Values encode route proximity, corridors,
# realized Uganda importation, and relative readiness, rather than movement
# counts (which are not publicly available at the cutoff).
ROUTE_P4 = {
    "Angola": .090, "Burundi": .180, "Central African Republic": .150,
    "Republic of the Congo": .060, "Rwanda": .250, "South Sudan": .420,
    "Tanzania": .200, "Uganda": .580, "Zambia": .130,
}
LOCAL_FRACTION = {
    "Angola": .17, "Burundi": .25, "Central African Republic": .22,
    "Republic of the Congo": .15, "Rwanda": .23, "South Sudan": .30,
    "Tanzania": .21, "Uganda": .27, "Zambia": .18,
}

QS = [.05, .10, .15, .20, .25, .30, .35, .40, .45, .50,
      .55, .60, .65, .70, .75, .80, .85, .90, .95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median",
         "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

def quantiles(values, decimals=None):
    v = sorted(values)
    out = []
    for q in QS:
        # nearest-rank / inverse ECDF: preserves exact integer translations.
        x = v[math.ceil(q * len(v)) - 1]
        out.append(round(x, decimals) if decimals is not None else int(x))
    return out

def formatted_quantiles(values, decimals):
    """Fixed-decimal representation required for fractional CSV artifacts."""
    return [f"{x:.{decimals}f}" for x in quantiles(values, decimals)]

def poisson_normal(rng, mean):
    """Integer gamma-Poisson approximation; normal draw is accurate at means here."""
    lam = rng.gammavariate(GAMMA_SHAPE_ACTIVE, mean / GAMMA_SHAPE_ACTIVE)
    return max(0, int(round(rng.gauss(lam, math.sqrt(max(lam, 1.0))))))

def choose_state(rng, weights):
    x = rng.random(); c = 0.0
    for state, w in zip(STATES, weights):
        c += w
        if x <= c:
            return state
    return STATES[-1]

def dirichlet(rng, means, concentration):
    xs = [rng.gammavariate(max(.001, x * concentration), 1.0) for x in means]
    s = sum(xs)
    return [x / s for x in xs]

def horizons():
    return [date(2026, 10, 11) + timedelta(days=7*i) for i in range(4)]

def mkdirs():
    for p in ["forecasts/all/numbers", "forecasts/all/turning_points", "forecasts/all/spread",
              "forecasts/all/underreporting", "forecasts/all/future_underreporting"]:
        os.makedirs(p, exist_ok=True)

def generate():
    global GAMMA_SHAPE_ACTIVE
    rng = random.Random(SEED)
    late = {}; number_paths = {}; states_paths = {}
    # A shared simulation produces late-delay fractions and the backlog arrivals
    # embedded in Numbers, while count states/noise remain metric-specific.
    for metric in ("cases", "deaths"):
        a, b = LATE_BETA[metric]
        late[metric] = []
        number_paths[metric] = []
        states_paths[metric] = []
        mean_u = a / (a + b)
        expected_backlog = [CURRENT_WEEK[metric] * mean_u / (1 - mean_u) * w for w in DELAY_MEAN[metric][:4]]
        GAMMA_SHAPE_ACTIVE = GAMMA_SHAPE[metric]
        for _ in range(N):
            u = rng.betavariate(a, b)
            weights = dirichlet(rng, DELAY_MEAN[metric], DELAY_CONCENTRATION)
            # Expected eventual reports represented by this cohort; arrivals are
            # explicitly included in the future reported-count process.
            eventual = CURRENT_WEEK[metric] / max(.05, 1.0-u)
            backlog = [max(0, int(round(eventual * u * weights[k]))) for k in range(4)]
            state = choose_state(rng, STATE_WEIGHTS[metric])
            intensity = math.exp(rng.gauss(-.5 * LOG_INTENSITY_SD[metric]**2, LOG_INTENSITY_SD[metric]))
            new = []
            for k in range(4):
                fresh_mean = max(2.0, CURRENT_WEEK[metric] * FACTORS[metric][state][k] * intensity - expected_backlog[k])
                new.append(poisson_normal(rng, fresh_mean) + backlog[k])
            late[metric].append((u, weights))
            number_paths[metric].append(new)
            states_paths[metric].append(state)

    # Independent reporting-rate draws, then deterministic transformations.
    reporting = {}
    for metric in ("cases", "deaths"):
        a, b = REPORTING_BETA[metric]
        reporting[metric] = [rng.betavariate(a, b) for _ in range(N)]
    return late, number_paths, reporting

def write_numbers(paths):
    fn = f"forecasts/all/numbers/{FORECAST_DATE.isoformat()}_full.csv"
    hdr = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for metric in ("cases", "deaths"):
            cumulative = [[ANCHOR[metric] + sum(p[:k+1]) for p in paths[metric]] for k in range(4)]
            for k, h in enumerate(horizons()):
                days = (h - ANCHOR_DATE).days
                w.writerow([FORECAST_DATE, ANCHOR_DATE, days, "DRC", metric, "new", f"+{k+1}", h] + quantiles([p[k] for p in paths[metric]]))
                w.writerow([FORECAST_DATE, ANCHOR_DATE, days, "DRC", metric, "cumulative", f"+{k+1}", h] + quantiles(cumulative[k]))

def classify(metric, new, k):
    """Endpoint regimes from the same simulated reported weekly counts."""
    now = CURRENT_WEEK[metric]
    growth = now / PREVIOUS_WEEK[metric]
    end_ratio = new[k] / now
    continued_target = growth ** (k+1)
    # Plateau wins near-zero endpoints, including an up-then-down path.
    if .88 <= end_ratio <= 1.12:
        return "plateau"
    # Sustained below-now endpoint; for k=0 this is a first decline and is
    # counted as peak/decline because the observed current week is the peak.
    if end_ratio < .88 and (k == 0 or new[k] <= new[k-1]):
        return "peak_decline"
    if end_ratio > continued_target * 1.15:
        return "reacceleration"
    return "continued_trend"

def write_turning(paths):
    fn = f"forecasts/all/turning_points/{FORECAST_DATE.isoformat()}_full.csv"
    hdr = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for metric in ("cases", "deaths"):
            for k, h in enumerate(horizons()):
                counts = {s: 0 for s in STATES}
                for p in paths[metric]: counts[classify(metric, p, k)] += 1
                probs = {s: counts[s]/N for s in STATES}
                anychange = probs["reacceleration"] + probs["plateau"] + probs["peak_decline"]
                # Ordering is contract ordering; rounded complement preserves identity.
                vals = [("continued_trend", 1-round(anychange,2)), ("any_substantial_change", round(anychange,2)),
                        ("plateau", round(probs["plateau"],2)), ("peak_decline", round(probs["peak_decline"],2)),
                        ("reacceleration", round(probs["reacceleration"],2))]
                # Correct harmless 0.01 display rounding mismatch by assigning residual to continued.
                alt = sum(x[1] for x in vals[2:])
                vals[1] = ("any_substantial_change", round(alt,2))
                vals[0] = ("continued_trend", round(1-alt,2))
                for event, prob in vals:
                    w.writerow([FORECAST_DATE, ANCHOR_DATE, (h-ANCHOR_DATE).days, "DRC", metric, event, f"+{k+1}", h, f"{prob:.2f}"])

def write_spread(paths):
    # Mean DRC reported intensity from the exact Numbers ensemble.
    means = [sum(p[k] for p in paths["cases"])/N/CURRENT_WEEK["cases"] for k in range(4)]
    cum_i = []; s = 0.0
    for x in means: s += x; cum_i.append(s)
    fn = f"forecasts/all/spread/{FORECAST_DATE.isoformat()}_full.csv"
    hdr = ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    imports = {c: [] for c in ROUTE_P4}; locals_ = {c: [] for c in ROUTE_P4}
    for c, p4 in ROUTE_P4.items():
        lam = -math.log(1-p4)/cum_i[-1]
        for ci in cum_i:
            p = 1-math.exp(-lam*ci)
            imports[c].append(p); locals_[c].append(p*LOCAL_FRACTION[c])
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for c in ROUTE_P4:
            for event, dic in [("imported_case", imports), ("local_transmission", locals_)]:
                for k, h in enumerate(horizons()):
                    w.writerow([FORECAST_DATE, ANCHOR_DATE, (h-ANCHOR_DATE).days, "DRC", c, event, f"+{k+1}", h, f"{dic[c][k]:.3f}"])
        for event, dic in [("imported_case", imports), ("local_transmission", locals_)]:
            for k, h in enumerate(horizons()):
                # Conditional independence of routes given shared DRC intensity.
                p = 1.0
                for c in ROUTE_P4: p *= (1-dic[c][k])
                p = 1-p
                w.writerow([FORECAST_DATE, ANCHOR_DATE, (h-ANCHOR_DATE).days, "DRC", "ANY_NEIGHBOUR", event, f"+{k+1}", h, f"{p:.3f}"])

def write_underreporting(reporting):
    fn = f"forecasts/all/underreporting/{FORECAST_DATE.isoformat()}_full.csv"
    hdr = ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for metric in ("cases", "deaths"):
            rr = reporting[metric]
            # deterministic transforms at scenario level; re-sort gives correct reversed bounds.
            for q, vals, dec in [("reporting_rate", rr, 3), ("underreporting_rate", [1-x for x in rr], 3),
                                 ("underreporting_factor", [1/x for x in rr], 2)]:
                w.writerow([FORECAST_DATE, ANCHOR_DATE, "DRC", metric, q] + formatted_quantiles(vals, dec))

def write_late(late):
    fn = f"forecasts/all/future_underreporting/{FORECAST_DATE.isoformat()}_full.csv"
    hdr = ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"] + QCOLS
    with open(fn, "w", newline="") as f:
        w = csv.writer(f); w.writerow(hdr)
        for metric in ("cases", "deaths"):
            u = [x[0] for x in late[metric]]
            w.writerow([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, "DRC", metric, "unreported_this_week", "0", CURRENT_WEEK_ENDING] + formatted_quantiles(u, 3))
            for k, h in enumerate(horizons()):
                incremental = [x[0]*x[1][k] for x in late[metric]]
                still = [x[0]*(1-sum(x[1][:k+1])) for x in late[metric]]
                w.writerow([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, "DRC", metric, "late_report_fraction", f"+{k+1}", h] + formatted_quantiles(incremental, 3))
                w.writerow([FORECAST_DATE, ANCHOR_DATE, CURRENT_WEEK_ENDING, "DRC", metric, "still_unreported_fraction", f"+{k+1}", h] + formatted_quantiles(still, 3))

def main():
    mkdirs()
    late, paths, reporting = generate()
    write_numbers(paths); write_turning(paths); write_spread(paths)
    write_underreporting(reporting); write_late(late)

if __name__ == "__main__": main()
