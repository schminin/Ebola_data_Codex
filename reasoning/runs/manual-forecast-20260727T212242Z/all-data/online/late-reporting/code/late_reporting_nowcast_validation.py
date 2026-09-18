import csv

PATH = "/work/forecasts/future_underreporting/2026-07-27_full.csv"
with open(PATH, newline="") as handle:
    data = list(csv.DictReader(handle))

errors = []
if len(data) != 36:
    errors.append(f"expected 36 rows, found {len(data)}")
for row in data:
    values = [float(row[k]) for k in ("median", "lo50", "hi50", "lo90", "hi90")]
    if any(value < 0 or value > 1 for value in values) or not (values[3] <= values[1] <= values[0] <= values[2] <= values[4]):
        errors.append(f"interval error: {row}")

countries = sorted({row["country"] for row in data})
for country in countries:
    country_rows = [row for row in data if row["country"] == country]
    if len(country_rows) != 18:
        errors.append(f"{country}: expected 18 rows, found {len(country_rows)}")

keys = sorted({(row["country"], row["metric"]) for row in data})
for key in keys:
    group = [row for row in data if (row["country"], row["metric"]) == key]
    if len(group) != 9:
        errors.append(f"{key}: expected 9 rows, found {len(group)}")
    at = {(row["quantity"], row["horizon"]): row for row in group}
    unreported = float(at[("unreported_this_week", "0")]["median"])
    late_total = 0.0
    previous_still = None
    for horizon in range(1, 5):
        late_total += float(at[("late_report_fraction", f"+{horizon}")]["median"])
        still = float(at[("still_unreported_fraction", f"+{horizon}")]["median"])
        if abs(still - (unreported - late_total)) > 0.0011:
            errors.append(f"{key}: still mismatch at +{horizon}")
        if previous_still is not None and still > previous_still:
            errors.append(f"{key}: non-monotone still fraction at +{horizon}")
        previous_still = still
    if abs(unreported - (late_total + float(at[("still_unreported_fraction", "+4")]["median"]))) > 0.0011:
        errors.append(f"{key}: terminal coherence mismatch")

if errors:
    raise SystemExit("\n".join(errors))
print(f"validated {len(data)} rows; {len(countries)} countries and {len(keys)} country-metric groups; all coherence checks passed")
