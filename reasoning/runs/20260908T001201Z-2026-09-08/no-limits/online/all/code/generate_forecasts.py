import csv
import math
from pathlib import Path

FORECAST = "2026-09-08"
ANCHOR = "2026-08-23"
CURRENT_WEEK = "2026-09-06"
SOURCE = "Democratic Republic of the Congo;Uganda"
HORIZONS = [
    (1, "2026-09-13", 21),
    (2, "2026-09-20", 28),
    (3, "2026-09-27", 35),
    (4, "2026-10-04", 42),
]
COUNTRIES = ["Democratic Republic of the Congo", "Uganda"]
OUT = Path("/work")

def write_csv(rel, header, rows):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


# Numbers: weekly reported increments with widening, asymmetric uncertainty.
# Cumulative bands are anchor plus the running sum of the corresponding
# increment bands, which preserves the cumulative >= anchor constraint.
num_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"]
num_specs = {
    "Democratic Republic of the Congo": {
        "cases": {
            "anchor": 5584,
            "new": ([575, 590, 610, 625], [455, 450, 440, 430], [710, 760, 820, 900], [315, 300, 285, 270], [900, 1020, 1150, 1300]),
        },
        "deaths": {
            "anchor": 2680,
            "new": ([300, 315, 325, 335], [220, 215, 210, 205], [380, 410, 450, 490], [145, 135, 125, 115], [500, 575, 650, 740]),
        },
    },
    "Uganda": {
        "cases": {
            "anchor": 20,
            "new": ([0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 2, 2], [0, 0, 0, 0], [3, 4, 5, 6]),
        },
        "deaths": {
            "anchor": 2,
            "new": ([0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [2, 2, 3, 3]),
        },
    },
}
num_rows = []
for country in COUNTRIES:
    for metric in ["cases", "deaths"]:
        anchor = num_specs[country][metric]["anchor"]
        arrays = num_specs[country][metric]["new"]
        for typ in ["new", "cumulative"]:
            running = [0, 0, 0, 0, 0]
            for idx, (h, date, days) in enumerate(HORIZONS):
                vals = [a[idx] for a in arrays]
                if typ == "new":
                    out = vals
                else:
                    running = [running[j] + vals[j] for j in range(5)]
                    out = [anchor + x for x in running]
                num_rows.append([FORECAST, ANCHOR, days, country, metric, typ, f"+{h}", date, *out])
write_csv("forecasts/all/numbers/2026-09-08_full.csv", num_header, num_rows)


# Turning points: mutually exclusive endpoint regimes plus their aggregate.
tp_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
tp_specs = {
    "Democratic Republic of the Congo": {
        "cases": ([0.56, 0.48, 0.42, 0.36], [0.13, 0.16, 0.18, 0.19], [0.10, 0.13, 0.17, 0.20], [0.21, 0.23, 0.23, 0.25]),
        "deaths": ([0.62, 0.55, 0.48, 0.42], [0.13, 0.16, 0.19, 0.20], [0.09, 0.12, 0.15, 0.19], [0.16, 0.17, 0.18, 0.19]),
    },
    "Uganda": {
        "cases": ([0.62, 0.56, 0.50, 0.45], [0.18, 0.19, 0.18, 0.16], [0.03, 0.04, 0.05, 0.05], [0.17, 0.21, 0.27, 0.34]),
        "deaths": ([0.68, 0.61, 0.55, 0.50], [0.17, 0.18, 0.17, 0.15], [0.02, 0.02, 0.03, 0.03], [0.13, 0.19, 0.25, 0.32]),
    },
}
tp_rows = []
for country in COUNTRIES:
    for metric in ["cases", "deaths"]:
        continued, plateau, decline, reaccel = tp_specs[country][metric]
        for idx, (h, date, days) in enumerate(HORIZONS):
            vals = {"continued_trend": continued[idx], "plateau": plateau[idx], "peak_decline": decline[idx], "reacceleration": reaccel[idx]}
            any_change = round(plateau[idx] + decline[idx] + reaccel[idx], 2)
            vals = {"continued_trend": continued[idx], "any_substantial_change": any_change, "plateau": plateau[idx], "peak_decline": decline[idx], "reacceleration": reaccel[idx]}
            for event in ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]:
                tp_rows.append([FORECAST, ANCHOR, days, country, metric, event, f"+{h}", date, f"{vals[event]:.2f}"])
write_csv("forecasts/all/turning_points/2026-09-08_full.csv", tp_header, tp_rows)


# Spillover: cumulative country-level probabilities. ANY_NEIGHBOUR is the
# independent-combination complement, computed separately for each event/date.
neighbours = ["Republic of the Congo", "Central African Republic", "South Sudan", "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]
imported = {
    "Republic of the Congo": [0.08, 0.15, 0.23, 0.31],
    "Central African Republic": [0.11, 0.20, 0.31, 0.41],
    "South Sudan": [0.20, 0.35, 0.49, 0.60],
    "Rwanda": [0.14, 0.24, 0.34, 0.44],
    "Burundi": [0.09, 0.16, 0.24, 0.32],
    "Tanzania": [0.13, 0.23, 0.33, 0.43],
    "Zambia": [0.07, 0.13, 0.20, 0.27],
    "Angola": [0.04, 0.08, 0.12, 0.17],
    "Kenya": [0.17, 0.29, 0.41, 0.52],
}
local = {
    "Republic of the Congo": [0.010, 0.021, 0.035, 0.052],
    "Central African Republic": [0.030, 0.060, 0.095, 0.135],
    "South Sudan": [0.085, 0.165, 0.255, 0.350],
    "Rwanda": [0.055, 0.105, 0.165, 0.230],
    "Burundi": [0.035, 0.070, 0.115, 0.165],
    "Tanzania": [0.050, 0.100, 0.155, 0.215],
    "Zambia": [0.025, 0.050, 0.080, 0.115],
    "Angola": [0.012, 0.025, 0.042, 0.062],
    "Kenya": [0.075, 0.145, 0.225, 0.310],
}
spread_header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"]
spread_rows = []
for event, table in [("imported_case", imported), ("local_transmission", local)]:
    for idx, (h, date, days) in enumerate(HORIZONS):
        for country in neighbours:
            spread_rows.append([FORECAST, ANCHOR, days, SOURCE, country, event, f"+{h}", date, f"{table[country][idx]:.3f}"])
        any_p = 1 - math.prod(1 - table[country][idx] for country in neighbours)
        spread_rows.append([FORECAST, ANCHOR, days, SOURCE, "ANY_NEIGHBOUR", event, f"+{h}", date, f"{any_p:.3f}"])
write_csv("forecasts/all/spread/2026-09-08_full.csv", spread_header, spread_rows)


# Underreporting: one reporting-rate distribution, then exact transforms.
ur_header = ["forecast_date", "anchor_date", "country", "metric", "quantity", "median", "lo50", "hi50", "lo90", "hi90"]
ur_rates = {
    "Democratic Republic of the Congo": {
        "cases": [0.330, 0.230, 0.440, 0.130, 0.610],
        "deaths": [0.460, 0.340, 0.580, 0.210, 0.730],
    },
    "Uganda": {
        "cases": [0.830, 0.700, 0.910, 0.540, 0.970],
        "deaths": [0.870, 0.750, 0.940, 0.600, 0.980],
    },
}
ur_rows = []
for country in COUNTRIES:
    for metric in ["cases", "deaths"]:
        med, lo50, hi50, lo90, hi90 = ur_rates[country][metric]
        distributions = {
            "reporting_rate": [med, lo50, hi50, lo90, hi90],
            "underreporting_rate": [1-med, 1-hi50, 1-lo50, 1-hi90, 1-lo90],
            "underreporting_factor": [1/med, 1/hi50, 1/lo50, 1/hi90, 1/lo90],
        }
        for quantity in ["reporting_rate", "underreporting_rate", "underreporting_factor"]:
            vals = distributions[quantity]
            if quantity == "underreporting_factor":
                formatted = [f"{x:.2f}" for x in vals]
            else:
                formatted = [f"{x:.3f}" for x in vals]
            ur_rows.append([FORECAST, ANCHOR, country, metric, quantity, formatted[0], formatted[1], formatted[2], formatted[3], formatted[4]])
write_csv("forecasts/all/underreporting/2026-09-08_full.csv", ur_header, ur_rows)


# Recent-week recoverable delay. Each metric's five quantile tracks are built
# so the residual is the exact quantile-wise remainder at +4.
future_header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
delay = {
    "Democratic Republic of the Congo": {
        "cases": {
            "unreported": [0.430, 0.310, 0.550, 0.210, 0.680],
            "late": {
                1: [0.120, 0.080, 0.160, 0.050, 0.200],
                2: [0.090, 0.060, 0.120, 0.040, 0.160],
                3: [0.065, 0.045, 0.085, 0.025, 0.110],
                4: [0.045, 0.030, 0.060, 0.015, 0.080],
            },
        },
        "deaths": {
            "unreported": [0.370, 0.260, 0.480, 0.160, 0.610],
            "late": {
                1: [0.100, 0.060, 0.140, 0.035, 0.190],
                2: [0.080, 0.050, 0.110, 0.025, 0.150],
                3: [0.060, 0.035, 0.080, 0.018, 0.110],
                4: [0.040, 0.025, 0.050, 0.012, 0.060],
            },
        },
        "Uganda": {},
    },
    "Uganda": {
        "cases": {
            "unreported": [0.240, 0.140, 0.350, 0.060, 0.500],
            "late": {
                1: [0.070, 0.040, 0.100, 0.012, 0.150],
                2: [0.050, 0.028, 0.070, 0.008, 0.100],
                3: [0.040, 0.018, 0.050, 0.004, 0.070],
                4: [0.030, 0.010, 0.040, 0.002, 0.050],
            },
        },
        "deaths": {
            "unreported": [0.180, 0.100, 0.300, 0.040, 0.450],
            "late": {
                1: [0.055, 0.030, 0.090, 0.008, 0.140],
                2: [0.040, 0.020, 0.065, 0.006, 0.100],
                3: [0.030, 0.012, 0.045, 0.003, 0.070],
                4: [0.020, 0.008, 0.035, 0.002, 0.050],
            },
        },
    },
}
# Remove the deliberately unused placeholder to keep the data model explicit.
delay["Democratic Republic of the Congo"].pop("Uganda")
future_rows = []
for country in COUNTRIES:
    for metric in ["cases", "deaths"]:
        spec = delay[country][metric]
        u = spec["unreported"]
        def fmt(vals):
            return [f"{x:.3f}" for x in vals]
        future_rows.append([FORECAST, ANCHOR, CURRENT_WEEK, country, metric, "unreported_this_week", 0, CURRENT_WEEK, *fmt(u)])
        cumulative_late = [0.0] * 5
        for h, date, _days in HORIZONS:
            late = spec["late"][h]
            cumulative_late = [cumulative_late[j] + late[j] for j in range(5)]
            still = [u[j] - cumulative_late[j] for j in range(5)]
            future_rows.append([FORECAST, ANCHOR, CURRENT_WEEK, country, metric, "late_report_fraction", f"+{h}", date, *fmt(late)])
            future_rows.append([FORECAST, ANCHOR, CURRENT_WEEK, country, metric, "still_unreported_fraction", f"+{h}", date, *fmt(still)])
write_csv("forecasts/all/future_underreporting/2026-09-08_full.csv", future_header, future_rows)

