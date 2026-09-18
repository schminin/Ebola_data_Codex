"""Summarise frozen report-date cumulative series for delay-nowcast evidence."""
import csv
from collections import defaultdict
from datetime import date, timedelta


def sunday(d):
    return d + timedelta(days=(6 - d.weekday()) % 7)


with open("data/processed/DRC_numerical_data_daily.csv", newline="") as f:
    rows = list(csv.DictReader(f))

last = {}
weekly = defaultdict(lambda: {"cases": 0, "deaths": 0, "negative": 0, "observed_days": set()})
for row in rows:
    d = date.fromisoformat(row["date"])
    week = sunday(d)
    for metric, column in (("cases", "national_cumulative_confirmed_cases"),
                           ("deaths", "national_cumulative_confirmed_deaths")):
        if not row[column]:
            continue
        value = int(row[column])
        if metric in last:
            change = value - last[metric]
            if change < 0:
                weekly[week]["negative"] += 1
            else:
                weekly[week][metric] += change
        # Preserve the last credible cumulative total after an apparent
        # superseded/low cumulative report, so its rebound is not treated as
        # a same-day case backlog.
        last[metric] = max(last.get(metric, value), value)
        weekly[week]["observed_days"].add(d)

print("DRC report-date weekly increments (negative correction excluded from positive flow):")
for week in sorted(weekly)[-6:]:
    x = weekly[week]
    print(week, "cases", x["cases"], "deaths", x["deaths"],
          "observed_days", len(x["observed_days"]), "negative_corrections", x["negative"])

with open("data/processed/uganda/numerical_data_uganda_cases.csv", newline="") as f:
    ug = list(csv.DictReader(f))
print("Uganda latest report date", ug[-1]["date"],
      "cumulative cases", ug[-1]["cumulative_confirmed_cases"],
      "latest daily increment", ug[-1]["new_confirmed_cases"])
