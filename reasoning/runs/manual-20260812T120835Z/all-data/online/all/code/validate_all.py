from __future__ import annotations

import csv
import math
from pathlib import Path

BASE = Path('/work/forecasts/all')
DATE = '2026-08-12'
files = {k: BASE / k / f'{DATE}_full.csv'
         for k in ('numbers', 'turning_points', 'spread', 'underreporting', 'future_underreporting')}
data = {k: list(csv.DictReader(p.open(encoding='utf-8'))) for k, p in files.items()}
errors = []


def qs(row):
    return [float(row[k]) for k in ('lo90', 'lo50', 'median', 'hi50', 'hi90')]


def check_intervals(kind):
    for row in data[kind]:
        q = qs(row)
        if q != sorted(q):
            errors.append(f'{kind}: interval order {row}')


for kind in ('numbers', 'underreporting', 'future_underreporting'):
    check_intervals(kind)

for country in ('DRC', 'Uganda'):
    for kind, expected in (('numbers', 16), ('turning_points', 40),
                           ('underreporting', 6), ('future_underreporting', 18)):
        n = sum(row['country'] == country for row in data[kind])
        if n != expected:
            errors.append(f'{kind}: {country} row count {n}')
if len(data['spread']) != 80:
    errors.append(f'spread row count {len(data["spread"])}')

anchor = {('DRC', 'cases'): 4449, ('DRC', 'deaths'): 2061,
          ('Uganda', 'cases'): 20, ('Uganda', 'deaths'): 2}
for (country, metric), a in anchor.items():
    rows = [r for r in data['numbers'] if r['country'] == country and r['metric'] == metric]
    new = [r for r in rows if r['type'] == 'new']
    cumulative = [r for r in rows if r['type'] == 'cumulative']
    for q in ('median', 'lo50', 'hi50', 'lo90', 'hi90'):
        running = 0
        for n, c in zip(new, cumulative):
            if float(n[q]) != int(float(n[q])) or float(c[q]) != int(float(c[q])):
                errors.append(f'numbers non-integer {country}/{metric}')
            running += int(float(n[q]))
            if int(float(c[q])) != a + running:
                errors.append(f'numbers cumulative arithmetic {country}/{metric}/{q}')

horizons = ('2026-08-16', '2026-08-23', '2026-08-30', '2026-09-06')
for country in ('DRC', 'Uganda'):
    for metric in ('cases', 'deaths'):
        for h in horizons:
            r = [x for x in data['turning_points'] if x['country'] == country and x['metric'] == metric and x['horizon_date'] == h]
            p = {x['event']: float(x['probability']) for x in r}
            if round(sum(p[e] for e in ('continued_trend', 'plateau', 'peak_decline', 'reacceleration')), 2) != 1:
                errors.append(f'turning sum {country}/{metric}/{h}')
            if round(p['continued_trend'] + p['any_substantial_change'], 2) != 1:
                errors.append(f'turning any sum {country}/{metric}/{h}')
        for h in horizons:
            case = next(float(x['probability']) for x in data['turning_points'] if x['country'] == country and x['metric'] == 'cases' and x['event'] == 'any_substantial_change' and x['horizon_date'] == h)
            death = next(float(x['probability']) for x in data['turning_points'] if x['country'] == country and x['metric'] == 'deaths' and x['event'] == 'any_substantial_change' and x['horizon_date'] == h)
            if death > case:
                errors.append(f'death turning probability exceeds case {country}/{h}')

neighbors = ('Republic of the Congo', 'Central African Republic', 'South Sudan', 'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya')
for n in (*neighbors, 'ANY_NEIGHBOUR'):
    for event in ('imported_case', 'local_transmission'):
        p = [float(x['probability']) for x in data['spread'] if x['neighbour_country'] == n and x['event'] == event]
        if p != sorted(p):
            errors.append(f'spillover non-monotone {n}/{event}')
    for h in horizons:
        imp = next(float(x['probability']) for x in data['spread'] if x['neighbour_country'] == n and x['event'] == 'imported_case' and x['horizon_date'] == h)
        loc = next(float(x['probability']) for x in data['spread'] if x['neighbour_country'] == n and x['event'] == 'local_transmission' and x['horizon_date'] == h)
        if loc > imp:
            errors.append(f'spillover local > imported {n}/{h}')
for event in ('imported_case', 'local_transmission'):
    for h in horizons:
        p = [float(x['probability']) for x in data['spread'] if x['neighbour_country'] in neighbors and x['event'] == event and x['horizon_date'] == h]
        agg = next(float(x['probability']) for x in data['spread'] if x['neighbour_country'] == 'ANY_NEIGHBOUR' and x['event'] == event and x['horizon_date'] == h)
        exact = 1 - math.prod(1 - x for x in p)
        if abs(agg - exact) > 0.0011 or not (max(p) - 0.001 <= agg <= sum(p) + 0.001):
            errors.append(f'spillover aggregate bounds {event}/{h}')

for country in ('DRC', 'Uganda'):
    for metric in ('cases', 'deaths'):
        r = {x['quantity']: x for x in data['underreporting'] if x['country'] == country and x['metric'] == metric}
        rate, under, factor = r['reporting_rate'], r['underreporting_rate'], r['underreporting_factor']
        # Output quantiles are ordered as median, lo50, hi50, lo90, hi90.
        for q, inverse_q in (('median', 'median'), ('lo50', 'hi50'), ('hi50', 'lo50'), ('lo90', 'hi90'), ('hi90', 'lo90')):
            if abs(float(under[q]) - (1 - float(rate[inverse_q]))) > 0.002:
                errors.append(f'underreporting complement {country}/{metric}/{q}')
        for q, inverse_q in (('median', 'median'), ('lo50', 'hi50'), ('hi50', 'lo50'), ('lo90', 'hi90'), ('hi90', 'lo90')):
            if abs(float(factor[q]) - 1 / float(rate[inverse_q])) > 0.03:
                errors.append(f'underreporting factor {country}/{metric}/{q}')

for country in ('DRC', 'Uganda'):
    for metric in ('cases', 'deaths'):
        r = [x for x in data['future_underreporting'] if x['country'] == country and x['metric'] == metric]
        u = float(next(x for x in r if x['quantity'] == 'unreported_this_week')['median'])
        late = [float(next(x for x in r if x['quantity'] == 'late_report_fraction' and x['horizon'] == h)['median']) for h in ('+1', '+2', '+3', '+4')]
        still = [float(next(x for x in r if x['quantity'] == 'still_unreported_fraction' and x['horizon'] == h)['median']) for h in ('+1', '+2', '+3', '+4')]
        if still != sorted(still, reverse=True):
            errors.append(f'late-report still non-monotone {country}/{metric}')
        if abs(u - sum(late) - still[-1]) > 0.002:
            errors.append(f'late-report identity {country}/{metric}')

for kind in ('numbers', 'turning_points', 'spread'):
    for row in data[kind]:
        if row['forecast_date'] != DATE:
            errors.append(f'wrong forecast date {kind}')
        if row['horizon_date'] not in horizons:
            errors.append(f'wrong horizon date {kind}')

print({kind: len(value) for kind, value in data.items()})
print('errors', len(errors))
if errors:
    raise SystemExit('\n'.join(errors))
print('PASS: structural, interval, arithmetic, regime, spillover, transform, and late-reporting checks')
