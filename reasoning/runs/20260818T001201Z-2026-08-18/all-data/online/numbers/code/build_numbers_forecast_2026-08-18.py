import csv
from datetime import date
from pathlib import Path


ROOT = Path('/work')
FORECAST_DATE = date.fromisoformat('2026-08-18')
HORIZONS = [
    ('+1', date.fromisoformat('2026-08-23')),
    ('+2', date.fromisoformat('2026-08-30')),
    ('+3', date.fromisoformat('2026-09-06')),
    ('+4', date.fromisoformat('2026-09-13')),
]
HEADER = [
    'forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric',
    'type', 'horizon', 'horizon_date', 'median', 'lo50', 'hi50', 'lo90',
    'hi90',
]


def latest_valid_drc_pair():
    path = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
    valid = []
    with path.open(newline='') as handle:
        for row in csv.DictReader(handle):
            try:
                d = date.fromisoformat(row['date'])
                cases = int(row['national_cumulative_confirmed_cases'])
                deaths = int(row['national_cumulative_confirmed_deaths'])
            except (KeyError, TypeError, ValueError):
                continue
            if d <= date.fromisoformat('2026-08-11') and cases >= 0 and deaths >= 0:
                valid.append((d, cases, deaths))
    assert valid[-1] == (date.fromisoformat('2026-08-11'), 4566, 2128)
    return valid[-1]


def uganda_anchor():
    values_path = ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv'
    cases_path = ROOT / 'data/processed/uganda/numerical_data_uganda_cases.csv'
    with values_path.open(newline='') as handle:
        values = list(csv.DictReader(handle))
    with cases_path.open(newline='') as handle:
        cases = list(csv.DictReader(handle))
    assert values[-1]['date'] == '2026-07-28'
    assert cases[-1]['date'] == '2026-07-28'
    assert cases[-1]['cumulative_confirmed_cases'] == '20'
    assert values[-1]['cumulative_deaths'] == '2'
    return date.fromisoformat('2026-07-28'), 20, 2


def q(median, lo50, hi50, lo90, hi90):
    vals = (median, lo50, hi50, lo90, hi90)
    assert all(isinstance(v, int) and v >= 0 for v in vals)
    assert lo90 <= lo50 <= median <= hi50 <= hi90
    return {
        'median': median, 'lo50': lo50, 'hi50': hi50,
        'lo90': lo90, 'hi90': hi90,
    }


def add_country(rows, country, anchor_date, anchor_cases, anchor_deaths,
                case_new, case_cum, death_new, death_cum):
    quantiles = ('median', 'lo50', 'hi50', 'lo90', 'hi90')
    for metric, new_values, cumulative_values in (
        ('cases', case_new, case_cum),
        ('deaths', death_new, death_cum),
    ):
        anchor = anchor_cases if metric == 'cases' else anchor_deaths
        previous = anchor
        for i, ((horizon, horizon_date), new_q, cum_q) in enumerate(
            zip(HORIZONS, new_values, cumulative_values)
        ):
            for quantile in quantiles:
                assert cum_q[quantile] == anchor + sum(v[quantile] for v in new_values[:i + 1])
            assert cum_q['lo50'] >= anchor
            assert cum_q['lo90'] >= anchor
            assert cum_q['hi50'] >= cum_q['median']
            assert cum_q['hi90'] >= cum_q['hi50']
            assert cum_q['lo90'] <= cum_q['lo50']
            rows.append({
                'forecast_date': FORECAST_DATE.isoformat(),
                'anchor_date': anchor_date.isoformat(),
                'days_from_anchor': str((horizon_date - anchor_date).days),
                'country': country,
                'metric': metric,
                'type': 'new',
                'horizon': horizon,
                'horizon_date': horizon_date.isoformat(),
                **{k: str(v) for k, v in new_q.items()},
            })
            rows.append({
                'forecast_date': FORECAST_DATE.isoformat(),
                'anchor_date': anchor_date.isoformat(),
                'days_from_anchor': str((horizon_date - anchor_date).days),
                'country': country,
                'metric': metric,
                'type': 'cumulative',
                'horizon': horizon,
                'horizon_date': horizon_date.isoformat(),
                **{k: str(v) for k, v in cum_q.items()},
            })
        assert cumulative_values[-1]['median'] >= anchor


def main():
    drc_anchor_date, drc_cases, drc_deaths = latest_valid_drc_pair()
    ug_anchor_date, ug_cases, ug_deaths = uganda_anchor()

    # First DRC interval spans 12 calendar days from the 11-Aug anchor to
    # the next Sunday; subsequent intervals are seven-day reporting weeks.
    drc_case_new = [
        q(1000, 700, 1350, 300, 1900),
        q(650, 300, 1000, 200, 1850),
        q(670, 300, 1050, 150, 2000),
        q(690, 250, 1150, 100, 2200),
    ]
    drc_case_cum = [
        q(5566, 5266, 5916, 4866, 6466),
        q(6216, 5566, 6916, 5066, 8316),
        q(6886, 5866, 7966, 5216, 10316),
        q(7576, 6116, 9116, 5316, 12516),
    ]
    drc_death_new = [
        q(500, 300, 700, 150, 1100),
        q(345, 230, 650, 100, 1250),
        q(355, 200, 700, 80, 1400),
        q(365, 180, 760, 60, 1600),
    ]
    drc_death_cum = [
        q(2628, 2428, 2828, 2278, 3228),
        q(2973, 2658, 3478, 2378, 4478),
        q(3328, 2858, 4178, 2458, 5878),
        q(3693, 3038, 4938, 2518, 7478),
    ]

    # Uganda has had no new reported confirmations since 21-Jun in the
    # snapshot; the upper tail preserves small re-detection uncertainty.
    ug_case_new = [
        q(0, 0, 1, 0, 2),
        q(0, 0, 2, 0, 5),
        q(0, 0, 3, 0, 9),
        q(0, 0, 4, 0, 15),
    ]
    ug_case_cum = [
        q(20, 20, 21, 20, 22),
        q(20, 20, 23, 20, 27),
        q(20, 20, 26, 20, 36),
        q(20, 20, 30, 20, 51),
    ]
    ug_death_new = [
        q(0, 0, 0, 0, 1),
        q(0, 0, 1, 0, 2),
        q(0, 0, 2, 0, 3),
        q(0, 0, 3, 0, 5),
    ]
    ug_death_cum = [
        q(2, 2, 2, 2, 3),
        q(2, 2, 3, 2, 5),
        q(2, 2, 5, 2, 8),
        q(2, 2, 8, 2, 13),
    ]

    rows = []
    add_country(rows, 'DRC', drc_anchor_date, drc_cases, drc_deaths,
                drc_case_new, drc_case_cum, drc_death_new, drc_death_cum)
    add_country(rows, 'Uganda', ug_anchor_date, ug_cases, ug_deaths,
                ug_case_new, ug_case_cum, ug_death_new, ug_death_cum)

    # The final artifact uses one row per country x metric x type x horizon.
    assert len(rows) == 32
    assert all(r.keys() == set(HEADER) for r in rows)
    for r in rows:
        assert [r[k] for k in HEADER]
        assert int(r['lo90']) <= int(r['lo50']) <= int(r['median']) <= int(r['hi50']) <= int(r['hi90'])
    for country in ('DRC', 'Uganda'):
        assert sum(r['country'] == country for r in rows) == 16
    for country in ('DRC', 'Uganda'):
        for metric in ('cases', 'deaths'):
            for kind in ('new', 'cumulative'):
                subset = [r for r in rows if r['country'] == country and r['metric'] == metric and r['type'] == kind]
                assert len(subset) == 4
                if kind == 'new':
                    widths50 = [int(r['hi50']) - int(r['lo50']) for r in subset]
                    widths90 = [int(r['hi90']) - int(r['lo90']) for r in subset]
                    assert widths50 == sorted(widths50)
                    assert widths90 == sorted(widths90)
                else:
                    anchor = drc_cases if country == 'DRC' and metric == 'cases' else None
                    if country == 'DRC' and metric == 'deaths':
                        anchor = drc_deaths
                    if country == 'Uganda' and metric == 'cases':
                        anchor = ug_cases
                    if country == 'Uganda' and metric == 'deaths':
                        anchor = ug_deaths
                    assert all(int(r['median']) >= anchor for r in subset)
                    widths50 = [int(r['hi50']) - int(r['lo50']) for r in subset]
                    widths90 = [int(r['hi90']) - int(r['lo90']) for r in subset]
                    assert widths50 == sorted(widths50)
                    assert widths90 == sorted(widths90)

    output = ROOT / 'forecasts/numbers/2026-08-18_full.csv'
    suffix = 2
    while output.exists():
        output = ROOT / f'forecasts/numbers/2026-08-18_v{suffix}.csv'
        suffix += 1
    with output.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(output)


if __name__ == '__main__':
    main()
