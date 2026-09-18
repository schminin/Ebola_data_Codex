import csv
import math
from datetime import date

forecast_date = date(2026, 7, 28)
anchor_date = date(2026, 7, 25)
days = [8, 15, 22, 29]
horizon_dates = [date(2026, 8, 2), date(2026, 8, 9), date(2026, 8, 16), date(2026, 8, 23)]
endpoints = {
    "South Sudan": {"imported_case": 0.14, "local_transmission": 0.05},
    "Rwanda": {"imported_case": 0.10, "local_transmission": 0.04},
    "Burundi": {"imported_case": 0.07, "local_transmission": 0.03},
    "Tanzania": {"imported_case": 0.05, "local_transmission": 0.02},
    "Kenya": {"imported_case": 0.04, "local_transmission": 0.02},
    "Republic of the Congo": {"imported_case": 0.03, "local_transmission": 0.02},
    "Central African Republic": {"imported_case": 0.03, "local_transmission": 0.02},
    "Zambia": {"imported_case": 0.03, "local_transmission": 0.02},
    "Angola": {"imported_case": 0.03, "local_transmission": 0.02},
}
countries = list(endpoints)
events = ["imported_case", "local_transmission"]

def prob(endpoint, day):
    lam = -math.log(1.0 - endpoint) / 29.0
    return 1.0 - math.exp(-lam * day)

values = {country: {event: [prob(endpoints[country][event], day) for day in days]
                    for event in events}
          for country in countries}
for country in countries:
    for event in events:
        v = values[country][event]
        assert all(0 <= x <= 1 for x in v)
        assert v == sorted(v)
    assert all(a <= b for a, b in zip(values[country]["local_transmission"], values[country]["imported_case"]))

aggregates = {}
for event in events:
    aggregates[event] = []
    for idx in range(4):
        indiv = [values[country][event][idx] for country in countries]
        total = 1.0 - math.prod(1.0 - x for x in indiv)
        assert max(indiv) <= total <= sum(indiv)
        aggregates[event].append(total)

rows = []
for country in countries:
    for event in events:
        for idx, (day, horizon_date) in enumerate(zip(days, horizon_dates), 1):
            rows.append([str(forecast_date), str(anchor_date), day, "DRC;Uganda", country, event,
                         f"+{idx}", str(horizon_date), f"{values[country][event][idx-1]:.2f}"])
for event in events:
    for idx, (day, horizon_date) in enumerate(zip(days, horizon_dates), 1):
        rows.append([str(forecast_date), str(anchor_date), day, "DRC;Uganda", "ANY_NEIGHBOUR", event,
                     f"+{idx}", str(horizon_date), f"{aggregates[event][idx-1]:.2f}"])

assert len(rows) == 80
rounded = {}
for row in rows:
    country, event, horizon, p = row[4], row[5], row[6], float(row[8])
    rounded.setdefault((country,event), []).append(p)
for v in rounded.values(): assert v == sorted(v)
for country in countries:
    assert all(a <= b for a,b in zip(rounded[(country,"local_transmission")], rounded[(country,"imported_case")]))
for event in events:
    for i in range(4):
        x = rounded[("ANY_NEIGHBOUR",event)][i]
        y = [rounded[(country,event)][i] for country in countries]
        assert max(y) <= x <= sum(y)

writer = csv.writer(__import__('sys').stdout, lineterminator='\n')
writer.writerow(["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"])
writer.writerows(rows)
print("# raw aggregate values", file=__import__('sys').stderr)
for event in events:
    print(event, [round(x, 8) for x in aggregates[event]], file=__import__('sys').stderr)
