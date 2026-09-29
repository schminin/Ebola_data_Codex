"""Reproducible population-level reported-count forecast; Python standard library only.

Run from /work: python reasoning/code/2026-09-29_numbers_forecast_v3.py
Validate existing output: same command --validate forecasts/numbers/DATE_full.csv
All modeling judgments are named in PARAMS. No external counts or biological inputs.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import random
import statistics
import sys

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
CONTEXT = json.loads((ROOT / 'run-context.json').read_text())
ISSUE = dt.datetime.fromisoformat(CONTEXT['issue_time_utc'].replace('Z', '+00:00'))
DATE = dt.date.fromisoformat(CONTEXT['forecast_date'])
METRICS = ('cases', 'deaths')
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QCOLS
PARAMS = {
    'weekly_window_days': 7,
    'trend_lookback_weeks': 3,
    'trend_shrinkage': 0.75,
    'trend_half_life_weeks': 2.0,
    'last_week_center_offset_days': 3.0,
    'daily_variation_lookback_days': 28,
    'weekly_report_log_sd_floor': 0.10,
    'level_log_sd': 0.10,
    'weekly_growth_log_sd': 0.10,
    'process_log_sd_per_sqrt_week': 0.08,
    'case_death_gaussian_correlation': 0.60,
    'calibration_first_origin': '2026-08-15',
    'calibration_origin_stride_days': 7,
    'calibration_bridge_days': 8,
    'calibration_scale_grid': [1.0, 1.25, 1.5, 1.75, 2.0, 2.5],
    'calibration_pooling': 'each metric separately; pool new and cumulative and horizons',
    'calibration_min_coverage_50': 0.50,
    'calibration_min_coverage_80': 0.80,
    'calibration_min_coverage_90': 0.90,
    'calibration_paths': 6000,
    'final_paths': 100000,
    'seed': 20260929,
    'rounding': 'floor(x + 0.5)',
    'quantiles': 'inverse empirical CDF: sorted[ceil(p*n)-1]',
    'death_cumulative_cap_at_cases': True,
    'explicit_intervention_log_adjustment': 0.0,
}
RAW = list(csv.DictReader(SOURCE.open()))
DATA = {}
for row in RAW:
    day = dt.date.fromisoformat(row['date'])
    if row['nom'] != 'DRC' or day > ISSUE.date():
        continue
    if day in DATA:
        raise ValueError('Duplicate date')
    DATA[day] = {m: int(row['national_cumulative_confirmed_' + m])
                 for m in METRICS if row['national_cumulative_confirmed_' + m].strip()}
ANCHOR_DATE = max(d for d, vals in DATA.items() if vals)


def latest(origin, metric):
    day = max(d for d, vals in DATA.items() if d <= origin and metric in vals)
    return day, DATA[day][metric]


def exact(day, metric):
    return DATA.get(day, {}).get(metric)


def fit(origin, metric):
    w = PARAMS['weekly_window_days']
    # Complete endpoint differences; a missing intermediate report is not a zero.
    weeks = []
    for j in reversed(range(PARAMS['trend_lookback_weeks'])):
        end = origin - dt.timedelta(days=w*j)
        start = end - dt.timedelta(days=w)
        a, b = exact(start, metric), exact(end, metric)
        if a is None or b is None or b <= a:
            raise ValueError(f'Cannot fit complete positive weekly totals: {origin}, {metric}')
        weeks.append(b-a)
    growth = PARAMS['trend_shrinkage'] * math.log(weeks[-1] / weeks[0]) / (len(weeks)-1)
    # Reporting-noise estimate uses only consecutive-day pairs, never fills gaps.
    lo = origin - dt.timedelta(days=PARAMS['daily_variation_lookback_days'])
    daily = []
    for day in sorted(DATA):
        if lo < day <= origin:
            a, b = exact(day-dt.timedelta(days=1), metric), exact(day, metric)
            if a is not None and b is not None and b >= a:
                daily.append(b-a)
    cv = statistics.stdev(daily) / statistics.mean(daily)
    report_sd = max(PARAMS['weekly_report_log_sd_floor'], math.sqrt(math.log1p(cv*cv/w)))
    return dict(weeks_oldest_first=weeks, last_daily_rate=weeks[-1]/w,
                weekly_log_growth=growth, weekly_multiplier=math.exp(growth),
                daily_pairs=len(daily), daily_cv=cv, report_log_sd=report_sd)


def trend_time(day):
    w = PARAMS['weekly_window_days']
    decay = math.log(2) / PARAMS['trend_half_life_weeks']
    return PARAMS['last_week_center_offset_days']/w + (-math.expm1(-decay*day/w))/decay


def deterministic(fitted, lengths):
    result, start = [], 0
    for length in lengths:
        result.append(sum(fitted['last_daily_rate'] * math.exp(
            fitted['weekly_log_growth']*trend_time(t) + PARAMS['explicit_intervention_log_adjustment'])
            for t in range(start+1, start+length+1)))
        start += length
    return result


def simulate(origin, lengths, n, scale, seed):
    rng = random.Random(seed)
    fits = [fit(origin, m) for m in METRICS]
    bases = [deterministic(f, lengths) for f in fits]
    anchors = [latest(origin, m)[1] for m in METRICS]
    draws = {m: {'new': [[] for _ in lengths], 'cumulative': [[] for _ in lengths]} for m in METRICS}
    rho = PARAMS['case_death_gaussian_correlation']
    orthogonal = math.sqrt(1-rho*rho)
    def pair():
        a, b = rng.gauss(0, 1), rng.gauss(0, 1)
        return a, rho*a+orthogonal*b
    caps = 0
    for _ in range(n):
        level, slope = pair(), pair()
        walk = [0.0, 0.0]
        cumulative = anchors.copy()
        start, previous_mid = 0, 0.0
        for h, length in enumerate(lengths):
            mid = start + (length+1)/2
            diffusion, report = pair(), pair()
            increment = []
            for j in range(2):
                walk[j] += math.sqrt((mid-previous_mid)/7)*diffusion[j]
                shock = (PARAMS['level_log_sd']*level[j]
                         + PARAMS['weekly_growth_log_sd']*trend_time(mid)*slope[j]
                         + PARAMS['process_log_sd_per_sqrt_week']*walk[j]
                         + fits[j]['report_log_sd']*math.sqrt(7/length)*report[j])
                increment.append(math.floor(bases[j][h]*math.exp((scale[METRICS[j]] if isinstance(scale, dict) else scale)*shock)+0.5))
            if PARAMS['death_cumulative_cap_at_cases']:
                max_deaths = cumulative[0]+increment[0]-cumulative[1]
                if increment[1] > max_deaths:
                    caps += 1
                    increment[1] = max_deaths
            for j, metric in enumerate(METRICS):
                cumulative[j] += increment[j]
                assert increment[j] >= 0
                draws[metric]['new'][h].append(increment[j])
                draws[metric]['cumulative'][h].append(cumulative[j])
            start += length
            previous_mid = mid
    return draws, fits, bases, caps


def quantiles(values):
    ordered = sorted(values)
    return [ordered[math.ceil(p*len(ordered))-1] for p in PROBS]


def interval_score(q, y):
    score = 0.5*abs(y-q[9])
    for coverage in range(10, 100, 10):
        alpha = 1-coverage/100
        lo, hi = q[9-coverage//10], q[9+coverage//10]
        score += alpha/2*(hi-lo+2/alpha*max(lo-y, 0)+2/alpha*max(y-hi, 0))
    return score/9.5


def calibrate():
    origins = []
    origin = dt.date.fromisoformat(PARAMS['calibration_first_origin'])
    while origin + dt.timedelta(days=PARAMS['calibration_bridge_days']) <= ANCHOR_DATE:
        origins.append(origin)
        origin += dt.timedelta(days=PARAMS['calibration_origin_stride_days'])
    lengths = [PARAMS['calibration_bridge_days'], 7, 7, 7]
    candidates, records_by_scale = [], {}
    for scale in PARAMS['calibration_scale_grid']:
        records = []
        for i, origin in enumerate(origins):
            draws, _, bases, _ = simulate(origin, lengths, PARAMS['calibration_paths'], scale, PARAMS['seed']+i+1)
            for metric in METRICS:
                end, start = origin, origin
                for h, length in enumerate(lengths):
                    end += dt.timedelta(days=length)
                    if end > ANCHOR_DATE:
                        break
                    if exact(end, metric) is not None and exact(start, metric) is not None:
                        for kind in ('new', 'cumulative'):
                            y = exact(end, metric)-(exact(start, metric) if kind == 'new' else 0)
                            q = quantiles(draws[metric][kind][h])
                            # Normalize all scores by the training last-week count, not the outcome.
                            normalizer = fit(origin, metric)['weeks_oldest_first'][-1]
                            records.append(dict(origin=str(origin), horizon=h+1, metric=metric,
                                                type=kind, target_date=str(end), observed=y,
                                                quantiles=q, wis=interval_score(q, y),
                                                normalized_wis=interval_score(q, y)/normalizer))
                    start = end
        cov = {str(c): sum(r['quantiles'][9-c//10] <= r['observed'] <= r['quantiles'][9+c//10]
                          for r in records)/len(records) for c in range(10, 100, 10)}
        candidates.append(dict(scale=scale, n=len(records), coverage=cov,
                               mean_normalized_wis=statistics.mean(r['normalized_wis'] for r in records)))
        candidates[-1]['by_metric'] = {}
        for metric in METRICS:
            subset = [r for r in records if r['metric'] == metric]
            metric_coverage = {str(c): sum(r['quantiles'][9-c//10] <= r['observed'] <= r['quantiles'][9+c//10]
                                          for r in subset)/len(subset) for c in range(10, 100, 10)}
            candidates[-1]['by_metric'][metric] = dict(scale=scale, n=len(subset), coverage=metric_coverage,
                mean_normalized_wis=statistics.mean(r['normalized_wis'] for r in subset))
        records_by_scale[scale] = records
    selected = {'scale': {}, 'by_metric': {}}
    selected_records = []
    for metric in METRICS:
        metric_candidates = [c['by_metric'][metric] for c in candidates]
        eligible = [c for c in metric_candidates
                    if all(c['coverage'][str(coverage)] >= PARAMS[f'calibration_min_coverage_{coverage}']
                           for coverage in (50, 80, 90))]
        choice = min(eligible, key=lambda c: c['mean_normalized_wis']) if eligible else metric_candidates[-1]
        selected['scale'][metric] = choice['scale']
        selected['by_metric'][metric] = choice
        selected_records.extend(r for r in records_by_scale[choice['scale']] if r['metric'] == metric)
    return selected, candidates, selected_records


def validate(path):
    with Path(path).open() as file:
        reader = csv.DictReader(file)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert len(rows) == 16
    seen = set()
    for r in rows:
        key = (r['metric'], r['type'], r['horizon'])
        assert key not in seen
        seen.add(key)
        assert r['country'] == 'DRC' and r['metric'] in METRICS
        assert r['type'] in ('new', 'cumulative')
        assert r['forecast_date'] == str(DATE) and r['anchor_date'] == str(ANCHOR_DATE)
        h = int(r['horizon'][1:])
        assert r['horizon'] == '+'+str(h) and 1 <= h <= 4
        day = dt.date.fromisoformat(r['horizon_date'])
        assert day == SUNDAYS[h-1] and day.weekday() == 6
        assert int(r['days_from_anchor']) == (day-ANCHOR_DATE).days
        q = [int(r[c]) for c in QCOLS]
        assert all(str(v) == r[c] for c, v in zip(QCOLS, q))
        assert q == sorted(q) and min(q) >= 0
    lookup = {(r['metric'], r['type'], r['horizon']): r for r in rows}
    for metric in METRICS:
        anchor = latest(ANCHOR_DATE, metric)[1]
        for c in QCOLS:
            vals = [int(lookup[metric, 'cumulative', '+'+str(h)][c]) for h in range(1, 5)]
            assert min(vals) >= anchor and vals == sorted(vals)
            assert vals[0] == anchor + int(lookup[metric, 'new', '+1'][c])
    return {'status': 'passed', 'rows': len(rows), 'quantiles_per_row': len(QCOLS),
            'interval_lengths_days': LENGTHS, 'header_exact': True,
            'ordering_nonnegativity_anchor_floors_cumulative_monotonicity_bridge_equality': True}


first_sunday = DATE + dt.timedelta(days=(6-DATE.weekday()) % 7 or 7)
SUNDAYS = [first_sunday+dt.timedelta(days=7*h) for h in range(4)]
LENGTHS = [(first_sunday-ANCHOR_DATE).days, 7, 7, 7]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--validate')
    args = parser.parse_args()
    if args.validate:
        print(json.dumps(validate(args.validate), indent=2))
        return
    selected, candidates, calibration_records = calibrate()
    draws, fits, bases, caps = simulate(ANCHOR_DATE, LENGTHS, PARAMS['final_paths'], selected['scale'], PARAMS['seed'])
    # Check coherence on every simulated path, before reducing to marginal quantiles.
    for metric in METRICS:
        for i in range(PARAMS['final_paths']):
            running = latest(ANCHOR_DATE, metric)[1]
            for h in range(4):
                running += draws[metric]['new'][h][i]
                assert running == draws[metric]['cumulative'][h][i]
    out_dir = ROOT/'forecasts/numbers'
    out_dir.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = '' if version == 1 else '_v'+str(version)
        out = out_dir/f'{DATE}_full{suffix}.csv'
        reason = ROOT/'reasoning'/f'{DATE}_numbers-forecast-full{suffix}.md'
        audit_path = ROOT/'reasoning/code'/f'{DATE}_numbers_forecast_audit{suffix}.json'
        if not any(p.exists() for p in (out, reason, audit_path)):
            break
        version += 1
    with out.open('x', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        for j, metric in enumerate(METRICS):
            for kind in ('new', 'cumulative'):
                for h, target in enumerate(SUNDAYS):
                    q = quantiles(draws[metric][kind][h])
                    writer.writerow(dict(forecast_date=str(DATE), anchor_date=str(ANCHOR_DATE),
                                         days_from_anchor=(target-ANCHOR_DATE).days, country='DRC',
                                         metric=metric, type=kind, horizon='+'+str(h+1),
                                         horizon_date=str(target), **dict(zip(QCOLS, q))))
    audit = dict(runtime=CONTEXT, python=sys.version, parameters=PARAMS,
                 input_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                 script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 anchor_date=str(ANCHOR_DATE),
                 anchors={m: {'date': str(latest(ANCHOR_DATE, m)[0]), 'value': latest(ANCHOR_DATE, m)[1]} for m in METRICS},
                 fits=dict(zip(METRICS, fits)), deterministic_interval_counts=dict(zip(METRICS, bases)),
                 calibration_selected=selected, calibration_candidates=candidates,
                 calibration_records=calibration_records, capped_death_draws=caps,
                 output=str(out.relative_to(ROOT)), reasoning_path=str(reason.relative_to(ROOT)),
                 validation=validate(out))
    audit_path.write_text(json.dumps(audit, indent=2)+'\n')
    print(json.dumps({k: v for k, v in audit.items() if k not in ('calibration_records', 'parameters')}, indent=2))


if __name__ == '__main__':
    main()
