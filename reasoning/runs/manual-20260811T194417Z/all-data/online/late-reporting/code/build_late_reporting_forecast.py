"""Build the 2026-08-11 recoverable reporting-delay nowcast CSV.

All values are elicited cohort-reporting fractions; this script only performs
the required date assignment, formatting, and mechanical validation.
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = "2026-08-11"
WEEK_END = date(2026, 8, 9)
OUT = Path("forecasts/future_underreporting/2026-08-11_full_v2.csv")
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country",
    "metric", "quantity", "horizon", "horizon_week_ending", "median",
    "lo50", "hi50", "lo90", "hi90",
]

# Each tuple is (median, lo50, hi50, lo90, hi90).  The late components and
# residual are central delay-PMF components; their median values therefore
# exactly obey the cohort accounting identity.
SPEC = {
    ("DRC", "cases"): {
        "anchor": "2026-08-09",
        "u": (.640, .510, .755, .355, .875),
        "late": [(.300, .235, .365, .150, .440), (.170, .115, .215, .065, .270),
                 (.090, .055, .125, .028, .165), (.045, .022, .068, .010, .095)],
        "still": [(.340, .215, .520, .090, .725), (.170, .100, .350, .035, .485),
                  (.080, .042, .210, .012, .325), (.035, .015, .095, .004, .180)],
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-09",
        "u": (.740, .605, .845, .450, .935),
        "late": [(.265, .205, .315, .140, .375), (.215, .160, .265, .095, .325),
                 (.135, .090, .175, .045, .225), (.075, .045, .110, .020, .155)],
        "still": [(.475, .340, .640, .190, .795), (.260, .165, .415, .065, .600),
                  (.125, .070, .270, .025, .410), (.050, .022, .120, .007, .230)],
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28",
        "u": (.330, .195, .500, .080, .715),
        "late": [(.190, .105, .285, .045, .415), (.075, .038, .115, .014, .185),
                 (.035, .015, .060, .004, .100), (.015, .005, .028, .001, .055)],
        "still": [(.140, .055, .290, .015, .520), (.065, .020, .175, .004, .340),
                  (.030, .007, .105, .002, .245), (.015, .003, .065, .001, .190)],
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28",
        "u": (.400, .245, .570, .110, .770),
        "late": [(.180, .100, .265, .040, .395), (.100, .050, .155, .018, .250),
                 (.055, .020, .100, .006, .165), (.030, .008, .055, .002, .100)],
        "still": [(.220, .100, .470, .035, .650), (.120, .040, .315, .012, .500),
                  (.065, .013, .215, .004, .400), (.035, .007, .140, .002, .300)],
    },
}


def row(country, metric, anchor, quantity, horizon, values):
    med, lo50, hi50, lo90, hi90 = values
    week = WEEK_END + timedelta(days=7 * horizon)
    return {
        "forecast_date": FORECAST_DATE, "anchor_date": anchor,
        "current_week_ending": WEEK_END.isoformat(), "country": country,
        "metric": metric, "quantity": quantity,
        "horizon": "0" if horizon == 0 else f"+{horizon}",
        "horizon_week_ending": week.isoformat(), "median": f"{med:.3f}",
        "lo50": f"{lo50:.3f}", "hi50": f"{hi50:.3f}",
        "lo90": f"{lo90:.3f}", "hi90": f"{hi90:.3f}",
    }


rows = []
for (country, metric), d in SPEC.items():
    rows.append(row(country, metric, d["anchor"], "unreported_this_week", 0, d["u"]))
    for horizon, (late, still) in enumerate(zip(d["late"], d["still"]), 1):
        rows.append(row(country, metric, d["anchor"], "late_report_fraction", horizon, late))
        rows.append(row(country, metric, d["anchor"], "still_unreported_fraction", horizon, still))

assert len(rows) == 36
for r in rows:
    values = [float(r[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(0 <= x <= 1 for x in values) and values == sorted(values), r
for key, d in SPEC.items():
    assert abs(d["u"][0] - sum(x[0] for x in d["late"]) - d["still"][-1][0]) < .0005, key
    assert all(abs(d["still"][i][0] - (d["u"][0] - sum(x[0] for x in d["late"][:i+1]))) < .0005
               for i in range(4)), key
    for quantile in range(5):
        assert all(d["still"][i][quantile] >= d["still"][i+1][quantile] for i in range(3)), key

with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
print(OUT)
