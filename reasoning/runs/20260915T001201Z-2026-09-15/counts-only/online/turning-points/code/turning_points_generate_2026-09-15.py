from __future__ import annotations

import csv
import math
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = date(2026, 9, 15)
ROOT = Path('/work')
DRC_PATH = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
UG_CASES_PATH = ROOT / 'data/processed/uganda/numerical_data_uganda_cases.csv'
UG_VALUES_PATH = ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv'


def read_csv(path: Path):
    with path.open(newline='') as handle:
        return list(csv.DictReader(handle))


def parse_rows(path: Path, date_field='date'):
    rows = read_csv(path)
    for row in rows:
        row['_date'] = date.fromisoformat(row[date_field])
    return rows


def get_sunday_horizons():
    day = FORECAST_DATE + timedelta(days=(6 - FORECAST_DATE.weekday()) % 7)
    if day <= FORECAST_DATE:
        day += timedelta(days=7)
    return [day + timedelta(days=7 * i) for i in range(4)]


def output_path():
    directory = ROOT / 'forecasts/turning_points'
    directory.mkdir(parents=True, exist_ok=True)
    base = directory / f'{FORECAST_DATE.isoformat()}_full.csv'
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = directory / f'{FORECAST_DATE.isoformat()}_full_v{version}.csv'
        if not candidate.exists():
            return candidate
        version += 1


def fmt(value):
    return f'{value:.2f}'


def main():
    drc = parse_rows(DRC_PATH)
    ug_cases = parse_rows(UG_CASES_PATH)
    ug_values = parse_rows(UG_VALUES_PATH)

    drc_anchor = max(drc, key=lambda row: row['_date'])
    ug_case_anchor = max(ug_cases, key=lambda row: row['_date'])
    ug_death_anchor = max(ug_values, key=lambda row: row['_date'])
    assert drc_anchor['_date'] == date(2026, 9, 12)
    assert ug_case_anchor['_date'] == date(2026, 7, 28)
    assert ug_death_anchor['_date'] == date(2026, 7, 28)

    series = {
        'DRC': {
            'cases': (drc, 'national_cumulative_confirmed_cases'),
            'deaths': (drc, 'national_cumulative_confirmed_deaths'),
        },
        'Uganda': {
            'cases': (ug_cases, 'cumulative_confirmed_cases'),
            'deaths': (ug_values, 'cumulative_deaths'),
        },
    }
    anchors = {
        ('DRC', 'cases'): (drc_anchor['_date'], int(drc_anchor['national_cumulative_confirmed_cases'])),
        ('DRC', 'deaths'): (drc_anchor['_date'], int(drc_anchor['national_cumulative_confirmed_deaths'])),
        ('Uganda', 'cases'): (ug_case_anchor['_date'], int(ug_case_anchor['cumulative_confirmed_cases'])),
        ('Uganda', 'deaths'): (ug_death_anchor['_date'], int(ug_death_anchor['cumulative_deaths'])),
    }

    # Endpoint regime probabilities. Each inner tuple is plateau, peak_decline,
    # reacceleration; continued_trend and any_substantial_change are derived.
    probabilities = {
        ('DRC', 'cases'): [(0.12, 0.05, 0.12), (0.15, 0.07, 0.13),
                           (0.20, 0.10, 0.12), (0.23, 0.15, 0.10)],
        ('DRC', 'deaths'): [(0.10, 0.04, 0.09), (0.13, 0.06, 0.10),
                            (0.17, 0.09, 0.09), (0.20, 0.14, 0.08)],
        ('Uganda', 'cases'): [(0.03, 0.02, 0.13), (0.04, 0.02, 0.16),
                              (0.05, 0.03, 0.17), (0.04, 0.03, 0.15)],
        ('Uganda', 'deaths'): [(0.02, 0.01, 0.06), (0.03, 0.02, 0.07),
                               (0.04, 0.02, 0.08), (0.03, 0.02, 0.07)],
    }

    horizons = get_sunday_horizons()
    events = ['continued_trend', 'any_substantial_change', 'plateau', 'peak_decline', 'reacceleration']
    rows = []
    for country in ['DRC', 'Uganda']:
        for metric in ['cases', 'deaths']:
            anchor_date, _ = anchors[(country, metric)]
            for index, horizon_date in enumerate(horizons, start=1):
                plateau, peak, reaccel = probabilities[(country, metric)][index - 1]
                any_change = plateau + peak + reaccel
                values = {
                    'continued_trend': 1.0 - any_change,
                    'any_substantial_change': any_change,
                    'plateau': plateau,
                    'peak_decline': peak,
                    'reacceleration': reaccel,
                }
                for event in events:
                    rows.append({
                        'forecast_date': FORECAST_DATE.isoformat(),
                        'anchor_date': anchor_date.isoformat(),
                        'days_from_anchor': (horizon_date - anchor_date).days,
                        'country': country,
                        'metric': metric,
                        'event': event,
                        'horizon': f'+{index}',
                        'horizon_date': horizon_date.isoformat(),
                        'probability': fmt(values[event]),
                    })

    output = output_path()
    with output.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=['forecast_date', 'anchor_date', 'days_from_anchor',
                                                     'country', 'metric', 'event', 'horizon',
                                                     'horizon_date', 'probability'])
        writer.writeheader()
        writer.writerows(rows)

    # Print arithmetic used in the reasoning memo for independent inspection.
    print(f'output={output}')
    print('horizons=' + ','.join(d.isoformat() for d in horizons))
    for country, metric_map in series.items():
        for metric, (data, column) in metric_map.items():
            anchor_date, anchor_value = anchors[(country, metric)]
            print(f'anchor {country} {metric}: {anchor_value} on {anchor_date.isoformat()}')
            lookbacks = [7, 14, 21, 28] if country == 'DRC' else ([15] if metric == 'cases' else [11])
            for n in lookbacks:
                target = anchor_date - timedelta(days=n)
                candidates = [row for row in data if row['_date'] <= target]
                if not candidates:
                    continue
                start = max(candidates, key=lambda row: row['_date'])
                start_value = int(start[column])
                elapsed = (anchor_date - start['_date']).days
                r = math.log(anchor_value / start_value) / elapsed if start_value else float('nan')
                ratio = anchor_value / start_value if start_value else float('nan')
                proxy = math.exp(14 * r) if math.isfinite(r) else float('nan')
                print(f'  {start["_date"].isoformat()}->{anchor_date.isoformat()} n={elapsed} '
                      f'{start_value}->{anchor_value} ratio={ratio:.4f} r={r:.5f} '
                      f'doubling_halving={math.log(2)/r if r else "NA"} proxy14={proxy:.3f}')
            sunday_rows = [row for row in data if row['_date'].weekday() == 6 and row['_date'] >= date(2026, 8, 1)]
            if sunday_rows:
                points = [(row['_date'].isoformat(), int(row[column])) for row in sunday_rows]
                print(f'  sunday_points={points}')
                increments = [points[i][1] - points[i-1][1] for i in range(1, len(points))]
                print(f'  sunday_increments={increments}')
    assert len(rows) == 80


if __name__ == '__main__':
    main()
