#!/usr/bin/env python3
"""Build and validate the 2026-09-01 recoverable late-report nowcast."""
import csv
from pathlib import Path

OUT = Path("forecasts/future_underreporting/2026-09-01_full_v2.csv")
FIELDS = [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
WEEKS = {"0": "2026-08-30", "+1": "2026-09-06", "+2": "2026-09-13",
         "+3": "2026-09-20", "+4": "2026-09-27"}

# Each central vector is [unreported at week 0, late +1, late +2, late +3,
# late +4, still missing after +4].  Bounds are marginal uncertainty summaries.
MODEL = {
    ("DRC", "cases"): {
        "anchor": "2026-08-30", "central": [.600, .270, .160, .080, .040, .050],
        "bounds": {
            "u": (.520,.680,.420,.790),
            "l": [(.210,.330,.140,.410),(.110,.220,.060,.300),(.045,.130,.018,.220),(.020,.080,.006,.160)],
            "s": [(.230,.440,.120,.580),(.100,.280,.040,.440),(.045,.180,.015,.320),(.020,.120,.006,.250)],
        },
    },
    ("DRC", "deaths"): {
        "anchor": "2026-08-30", "central": [.700, .260, .180, .110, .070, .080],
        "bounds": {
            "u": (.610,.780,.490,.880),
            "l": [(.190,.340,.110,.450),(.115,.260,.055,.360),(.055,.180,.020,.290),(.025,.125,.008,.220)],
            "s": [(.410,.590,.240,.740),(.245,.450,.100,.620),(.120,.330,.040,.510),(.045,.220,.012,.390)],
        },
    },
    ("Uganda", "cases"): {
        "anchor": "2026-07-28", "central": [.900, .160, .160, .110, .080, .390],
        "bounds": {
            "u": (.800,.960,.650,.990),
            "l": [(.070,.260,.020,.390),(.060,.270,.015,.420),(.035,.210,.008,.350),(.020,.170,.004,.300)],
            "s": [(.580,.790,.340,.920),(.390,.660,.160,.860),(.240,.530,.070,.760),(.220,.560,.020,.640)],
        },
    },
    ("Uganda", "deaths"): {
        "anchor": "2026-07-28", "central": [.930, .120, .140, .120, .100, .450],
        "bounds": {
            "u": (.840,.980,.720,.995),
            "l": [(.045,.220,.010,.350),(.050,.250,.012,.390),(.040,.230,.009,.370),(.025,.200,.005,.330)],
            "s": [(.640,.830,.390,.950),(.430,.690,.180,.880),(.260,.560,.080,.780),(.250,.640,.025,.700)],
        },
    },
}

rows = []
for (country, metric), spec in MODEL.items():
    u, *tail = spec["central"]
    b = spec["bounds"]
    def add(quantity, horizon, median, bounds):
        lo50, hi50, lo90, hi90 = bounds
        rows.append({
            "forecast_date": "2026-09-01", "anchor_date": spec["anchor"],
            "current_week_ending": "2026-08-30", "country": country, "metric": metric,
            "quantity": quantity, "horizon": horizon, "horizon_week_ending": WEEKS[horizon],
            "median": f"{median:.3f}", "lo50": f"{lo50:.3f}", "hi50": f"{hi50:.3f}",
            "lo90": f"{lo90:.3f}", "hi90": f"{hi90:.3f}",
        })
    add("unreported_this_week", "0", u, b["u"])
    for k, p in enumerate(tail[:4], 1):
        add("late_report_fraction", f"+{k}", p, b["l"][k-1])
    remaining = u
    for k, p in enumerate(tail[:4], 1):
        remaining = round(remaining - p, 12)
        add("still_unreported_fraction", f"+{k}", remaining, b["s"][k-1])

assert len(rows) == 36
assert list(rows[0]) == FIELDS
for key, spec in MODEL.items():
    u, *tail = spec["central"]
    assert abs(u - sum(tail)) < 1e-9, key
    assert all(0 < x < 1 for x in spec["central"]), key
    still = [u - sum(tail[:k]) for k in range(1, 5)]
    assert all(a >= b for a, b in zip(still, still[1:])), key
for row in rows:
    values = [float(row[k]) for k in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert 0 <= values[0] <= values[1] <= values[2] <= values[3] <= values[4] <= 1, row

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
print(OUT)
