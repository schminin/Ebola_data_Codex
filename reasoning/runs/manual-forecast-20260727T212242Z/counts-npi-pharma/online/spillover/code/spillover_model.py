"""Deterministic four-week spillover-risk calculation for the 2026-07-27 run.

The country-specific 29-day endpoints are elicited risk inputs documented in
reasoning/2026-07-27_spread-forecast-full.md.  A constant discrete survival
hazard turns each endpoint into a cumulative probability at each Sunday.
This file deliberately only calculates and validates; the reviewed CSV is
stored separately as the immutable deliverable.
"""
from math import exp, log, prod

ENDPOINTS = {
    "Republic of the Congo": {"imported_case": 0.03, "local_transmission": 0.02},
    "Central African Republic": {"imported_case": 0.03, "local_transmission": 0.02},
    "South Sudan": {"imported_case": 0.14, "local_transmission": 0.05},
    "Rwanda": {"imported_case": 0.10, "local_transmission": 0.04},
    "Burundi": {"imported_case": 0.07, "local_transmission": 0.03},
    "Tanzania": {"imported_case": 0.05, "local_transmission": 0.02},
    "Zambia": {"imported_case": 0.03, "local_transmission": 0.02},
    "Angola": {"imported_case": 0.03, "local_transmission": 0.02},
    "Kenya": {"imported_case": 0.04, "local_transmission": 0.02},
}
DAYS = (8, 15, 22, 29)


def probability(endpoint, days):
    """Cumulative probability under a constant daily hazard."""
    return 1 - exp(-(-log(1 - endpoint) / 29) * days)


for country, endpoints in ENDPOINTS.items():
    imported = [probability(endpoints["imported_case"], d) for d in DAYS]
    local = [probability(endpoints["local_transmission"], d) for d in DAYS]
    assert all(a <= b for a, b in zip(imported, imported[1:]))
    assert all(a <= b for a, b in zip(local, local[1:]))
    assert all(a <= b for a, b in zip(local, imported))

for event in ("imported_case", "local_transmission"):
    aggregates = []
    for d in DAYS:
        values = [probability(x[event], d) for x in ENDPOINTS.values()]
        aggregate = 1 - prod(1 - value for value in values)
        assert max(values) <= aggregate <= sum(values)
        aggregates.append(aggregate)
    print(event, [f"{value:.2f}" for value in aggregates])
