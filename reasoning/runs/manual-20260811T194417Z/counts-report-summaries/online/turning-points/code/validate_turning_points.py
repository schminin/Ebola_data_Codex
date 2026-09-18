"""Validate the labelled turning-point forecast CSV."""
import csv
import sys
from collections import defaultdict


PATH = "forecasts/turning_points/2026-08-11_full.csv"
EVENTS = {
    "continued_trend",
    "any_substantial_change",
    "plateau",
    "peak_decline",
    "reacceleration",
}

with open(PATH, newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

expected_header = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "event", "horizon", "horizon_date", "probability",
]
if list(rows[0]) != expected_header:
    raise ValueError("unexpected CSV header")

groups = defaultdict(dict)
countries = set()
for row in rows:
    if row["event"] not in EVENTS:
        raise ValueError(f"bad event: {row['event']}")
    probability = float(row["probability"])
    if not 0 <= probability <= 1:
        raise ValueError(f"out-of-range probability: {row}")
    key = (row["country"], row["metric"], row["horizon"])
    if row["event"] in groups[key]:
        raise ValueError(f"duplicate event: {key}")
    groups[key][row["event"]] = probability
    countries.add(row["country"])

for key, probabilities in groups.items():
    if set(probabilities) != EVENTS:
        raise ValueError(f"incomplete event set: {key}")
    if abs(probabilities["continued_trend"] + probabilities["any_substantial_change"] - 1) > 0.01:
        raise ValueError(f"trend/change incoherent: {key}")
    if abs(probabilities["any_substantial_change"] - sum(probabilities[x] for x in EVENTS - {"continued_trend", "any_substantial_change"})) > 0.01:
        raise ValueError(f"regimes incoherent: {key}")

for country in countries:
    if sum(row["country"] == country for row in rows) != 40:
        raise ValueError(f"wrong row count for {country}")
    for horizon in ("+1", "+2", "+3", "+4"):
        deaths = groups[(country, "deaths", horizon)]["any_substantial_change"]
        cases = groups[(country, "cases", horizon)]["any_substantial_change"]
        if deaths > cases + 1e-9:
            raise ValueError(f"death change probability exceeds cases: {country} {horizon}")

if len(rows) != 40 * len(countries):
    raise ValueError("wrong total row count")
print(f"PASS: {len(rows)} rows; countries={','.join(sorted(countries))}; all coherence checks passed")
