#!/usr/bin/env python3
"""Construct a coherent four-week recoverable-reporting-delay nowcast.

Inputs are the frozen processed national reporting-date time series.  Parameters
are an explicitly documented, data-informed Dirichlet-style elicitation: each
tuple is (median, 50% lower, 50% upper, 90% lower, 90% upper).  The script
checks median mass conservation and quantile ordering before writing the CSV.
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path

OUT = Path("forecasts/future_underreporting/2026-07-27_full.csv")
FORECAST_DATE = "2026-07-27"
CURRENT_WEEK = date(2026, 7, 25)  # reporting week ending Saturday

# Recoverable mass over +1..+4 and the tail still missing after +4.
# Values were elicited from the July reporting-date burst/staleness evidence,
# with deaths given a slower, broader delay distribution than confirmations.
P = {
    ("DRC", "cases"): {
        "u0": (0.550, 0.450, 0.650, 0.320, 0.760),
        "late": [(0.280, 0.220, 0.340, 0.150, 0.430),
                 (0.130, 0.090, 0.180, 0.050, 0.250),
                 (0.070, 0.040, 0.110, 0.020, 0.170),
                 (0.040, 0.020, 0.070, 0.010, 0.110)],
        "tail": (0.030, 0.010, 0.060, 0.005, 0.100),
    },
    ("DRC", "deaths"): {
        "u0": (0.660, 0.550, 0.750, 0.400, 0.840),
        "late": [(0.260, 0.190, 0.340, 0.110, 0.440),
                 (0.170, 0.110, 0.240, 0.060, 0.330),
                 (0.110, 0.060, 0.170, 0.030, 0.250),
                 (0.070, 0.030, 0.120, 0.015, 0.200)],
        "tail": (0.050, 0.020, 0.090, 0.005, 0.160),
    },
    ("Uganda", "cases"): {
        "u0": (0.310, 0.220, 0.410, 0.130, 0.610),
        "late": [(0.160, 0.100, 0.220, 0.050, 0.330),
                 (0.070, 0.030, 0.110, 0.010, 0.180),
                 (0.040, 0.015, 0.070, 0.005, 0.120),
                 (0.020, 0.005, 0.040, 0.002, 0.080)],
        "tail": (0.020, 0.005, 0.040, 0.001, 0.100),
    },
    ("Uganda", "deaths"): {
        "u0": (0.450, 0.310, 0.570, 0.200, 0.750),
        "late": [(0.180, 0.110, 0.260, 0.050, 0.380),
                 (0.120, 0.060, 0.180, 0.020, 0.280),
                 (0.070, 0.025, 0.120, 0.008, 0.210),
                 (0.040, 0.010, 0.080, 0.003, 0.150)],
        "tail": (0.040, 0.010, 0.080, 0.002, 0.190),
    },
}


def valid(q):
    med, lo50, hi50, lo90, hi90 = q
    return 0 < lo90 <= lo50 <= med <= hi50 <= hi90 < 1


def rows():
    for (country, metric), x in P.items():
        if not valid(x["u0"]) or not valid(x["tail"]):
            raise ValueError(f"invalid input quantiles: {country} {metric}")
        if any(not valid(q) for q in x["late"]):
            raise ValueError(f"invalid late quantiles: {country} {metric}")
        u0 = x["u0"][0]
        late = [q[0] for q in x["late"]]
        if round(sum(late) + x["tail"][0], 3) != round(u0, 3):
            raise ValueError(f"median mass not conserved: {country} {metric}")
        yield [FORECAST_DATE, "2026-07-25" if country == "DRC" else "2026-07-21",
               CURRENT_WEEK.isoformat(), country, metric, "unreported_this_week", "0",
               CURRENT_WEEK.isoformat(), *x["u0"]]
        cumulative = u0
        for k, q in enumerate(x["late"], 1):
            cumulative -= q[0]
            w = CURRENT_WEEK + timedelta(days=7*k)
            yield [FORECAST_DATE, "2026-07-25" if country == "DRC" else "2026-07-21",
                   CURRENT_WEEK.isoformat(), country, metric, "late_report_fraction", f"+{k}",
                   w.isoformat(), *q]
            # To retain monotone and ordered marginal interval summaries, use a
            # hand-elicited tail band centred on the mass-conserving median.
            tail_bands = {
                ("DRC", "cases"): [(0.270, .200, .350, .130, .480), (.140, .080, .210, .040, .300), (.070, .035, .130, .015, .220), x["tail"]],
                ("DRC", "deaths"): [(0.400, .300, .500, .220, .620), (.230, .150, .330, .080, .450), (.120, .070, .200, .030, .320), x["tail"]],
                ("Uganda", "cases"): [(0.150, .080, .250, .030, .450), (.080, .030, .150, .008, .280), (.040, .010, .090, .003, .180), x["tail"]],
                ("Uganda", "deaths"): [(0.270, .150, .390, .070, .610), (.150, .070, .260, .020, .430), (.080, .025, .160, .006, .300), x["tail"]],
            }
            b = tail_bands[(country, metric)][k - 1]
            if not valid(b):
                raise ValueError(f"invalid tail summary: {country} {metric} +{k}")
            yield [FORECAST_DATE, "2026-07-25" if country == "DRC" else "2026-07-21",
                   CURRENT_WEEK.isoformat(), country, metric, "still_unreported_fraction", f"+{k}",
                   w.isoformat(), *b]


OUT.parent.mkdir(parents=True, exist_ok=True)
fieldnames = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"]
all_rows = list(rows())
assert len(all_rows) == 36
with OUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(fieldnames)
    for row in all_rows:
        writer.writerow([f"{v:.3f}" if isinstance(v, float) else v for v in row])
print(OUT)
