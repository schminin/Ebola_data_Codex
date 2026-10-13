"""Reproducible population-level forecast of DRC reported confirmed counts.

Python standard library only. Run from repository root. No network requests.
Every modeling judgment is in PARAMS; factual inputs come from the frozen series.
Default execution writes a new, versioned CSV, audit JSON, and reasoning Markdown.
--check CSV recomputes everything and checks exact equality without writing files.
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
SCRIPT = Path(__file__).relative_to(ROOT).as_posix()
METRICS = ('cases', 'deaths')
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
    'explicit_intervention_log_adjustment_per_week': 0.0,
    'calibration_first_origin': '2026-08-15',
    'calibration_origin_stride_days': 7,
    'calibration_scale_grid': [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0],
    'coverage_floors': {'50': 0.50, '80': 0.80, '90': 0.90},
    'calibration_paths': 8000,
    'final_paths': 120000,
    'seed': 20261013,
    'calibration_seed_offset': 1000,
    'calibration_metric_seed_stride': 100,
    'final_seed_offset': 10000,
    'rounding': 'floor(x + 0.5)',
    'quantile_method': 'inverse empirical CDF: sorted[ceil(p*N)-1]',
    'missing_counts': 'missing, never zero; exact endpoints required for fit and scoring',
    'death_case_guard': 'cap each death increment at cumulative cases minus previous cumulative deaths',
    'scale_selection': 'lowest mean weekly-normalized WIS among scales passing coverage floors; fail if none',
}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QCOLS
PROBS = [i / 20 for i in range(1, 20)]
SOURCES = [
    {'title': 'WHO Disease Outbreak News DON618', 'published': '2026-09-25',
     'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618',
     'use': 'Only qualitative geographic heterogeneity and conflict, displacement, access, and surveillance constraints. No web counts used.'},
    {'title': 'WHO AFRO: Scaling up to stay ahead of the Ebola outbreak', 'published': '2026-09-30',
     'url': 'https://afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak',
     'use': 'Only qualitative response scale-up and fragile progress amid persistent transmission and new hotspots.'},
    {'title': 'WHO AFRO emergencies index (date cross-check for the preceding feature)', 'published': '2026-09-30 entry',
     'url': 'https://afro.who.int/health-topics/emergencies',
     'use': 'Only the dated September 30 feature listing; later or undated material not used.'},
    {'title': 'Hyndman and Athanasopoulos, Forecasting: Principles and Practice, section 8.2', 'published': '2021, third edition',
     'url': 'https://otexts.com/fpp3/holt.html',
     'use': 'General motivation for damped trend extrapolation; no numerical parameter imported.'},
    {'title': 'Bracher et al., Evaluating epidemic forecasts in an interval format', 'published': '2021-02-12',
     'url': 'https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618',
     'use': 'Weighted interval score (WIS) and empirical interval coverage for retrospective evaluation.'},
]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_inputs():
    contract = json.loads((ROOT / 'run-context.json').read_text())
    forecast_date = dt.date.fromisoformat(contract['forecast_date'])
    cutoff = dt.datetime.fromisoformat(contract['issue_time_utc'].replace('Z', '+00:00'))
    assert forecast_date == cutoff.date()
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    assert dt.datetime.fromisoformat(bundle['available_at'].replace('Z', '+00:00')) <= cutoff
    data = {m: {} for m in METRICS}
    with SOURCE.open() as f:
        rows = list(csv.DictReader(f))
    assert len({r['date'] for r in rows}) == len(rows)
    for row in rows:
        day = dt.date.fromisoformat(row['date'])
        if day > cutoff.date():
            continue
        for m in METRICS:
            value = row['national_cumulative_confirmed_' + m].strip()
            if value:
                data[m][day] = int(value)
    anchor_date = max(max(v) for v in data.values())
    anchor_dates = {m: max(t for t in data[m] if t <= anchor_date) for m in METRICS}
    anchors = {m: data[m][anchor_dates[m]] for m in METRICS}
    # Here both metrics are contemporaneous; refuse silently to use stale baselines.
    assert all(t == anchor_date for t in anchor_dates.values())
    sunday = forecast_date + dt.timedelta(days=1)
    while sunday.weekday() != 6:
        sunday += dt.timedelta(days=1)
    targets = [sunday + dt.timedelta(days=7*h) for h in range(4)]
    offsets = [(t-anchor_date).days for t in targets]
    bounds = [(1 if h == 0 else offsets[h-1]+1, b) for h, b in enumerate(offsets)]
    return contract, data, forecast_date, anchor_date, anchors, targets, bounds


def damping(t):
    lam = math.log(2) / PARAMS['trend_half_life_weeks']
    w = PARAMS['weekly_window_days']
    return PARAMS['last_week_center_offset_days']/w + (1-math.exp(-lam*t/w))/lam


def fit(data, origin, bounds):
    w = PARAMS['weekly_window_days']
    dates = [origin-dt.timedelta(days=w*k) for k in range(PARAMS['trend_lookback_weeks'], -1, -1)]
    endpoints = [data[t] for t in dates]
    weeks = [b-a for a, b in zip(endpoints, endpoints[1:])]
    assert all(v > 0 for v in weeks), 'This local model requires positive weekly increments.'
    rate = weeks[-1]/w
    growth = PARAMS['trend_shrinkage']*math.log(weeks[-1]/weeks[0])/(len(weeks)-1)
    daily = [data[t]-data[t-dt.timedelta(days=1)] for t in sorted(data)
             if origin-dt.timedelta(days=PARAMS['daily_variation_lookback_days']) < t <= origin
             and t-dt.timedelta(days=1) in data]
    assert all(v >= 0 for v in daily)
    cv = statistics.stdev(daily)/statistics.mean(daily)
    report_sd = max(PARAMS['weekly_report_log_sd_floor'], math.sqrt(math.log(1+cv*cv/w)))
    centers = [sum(rate*math.exp(growth*damping(t) + PARAMS['explicit_intervention_log_adjustment_per_week']*t/w)
                   for t in range(a, b+1)) for a, b in bounds]
    return {'endpoint_dates': [str(t) for t in dates], 'endpoints': endpoints, 'weeks': weeks,
            'rate': rate, 'growth': growth, 'weekly_multiplier': math.exp(growth),
            'daily_pairs': len(daily), 'daily_cv': cv, 'report_sd': report_sd, 'centers': centers}


def noise_paths(fits, bounds, n, seed):
    """Joint Gaussian level, damped-trend, random-walk, and transient noise."""
    rng = random.Random(seed)
    rho = PARAMS['case_death_gaussian_correlation']
    rho_residual = math.sqrt(1-rho*rho)
    w = PARAMS['weekly_window_days']
    mids = [(a+b)/2 for a,b in bounds]
    lens = [b-a+1 for a,b in bounds]
    growth_load = [PARAMS['weekly_growth_log_sd']*damping(u) for u in mids]
    walk_steps = [math.sqrt((u-(mids[h-1] if h else 0))/w) for h,u in enumerate(mids)]
    report_load = [[f['report_sd']*math.sqrt(w/L) for L in lens] for f in fits]
    def draw():
        z = rng.gauss(0, 1)
        return [z] if len(fits) == 1 else [z, rho*z+rho_residual*rng.gauss(0, 1)]
    for _ in range(n):
        level, trend = draw(), draw()
        walk = [0.0]*len(fits)
        result = [[] for _ in fits]
        for h in range(4):
            innovation, report = draw(), draw()
            for m in range(len(fits)):
                walk[m] += walk_steps[h]*innovation[m]
                result[m].append(PARAMS['level_log_sd']*level[m] + growth_load[h]*trend[m]
                                 + PARAMS['process_log_sd_per_sqrt_week']*walk[m] + report_load[m][h]*report[m])
        yield result


def increments(centers, shock, scale):
    return [max(0, math.floor(c*math.exp(scale*z)+0.5)) for c,z in zip(centers, shock)]


def quantiles(values):
    values = sorted(values)
    return [values[max(0, math.ceil(p*len(values))-1)] for p in PROBS]


def score(q, observed):
    wis = 0.5*abs(observed-q[9])
    coverage = {}
    for c in range(10,100,10):
        alpha = 1-c/100
        lo, hi = q[9-c//10], q[9+c//10]
        interval_score = hi-lo+2/alpha*max(lo-observed,0)+2/alpha*max(observed-hi,0)
        wis += alpha/2*interval_score
        coverage[str(c)] = int(lo <= observed <= hi)
    return wis/9.5, coverage


def calibrate(data, anchor_date, bounds):
    scales, reports = {}, {}
    for mi, m in enumerate(METRICS):
        records = {s: [] for s in PARAMS['calibration_scale_grid']}
        origin = dt.date.fromisoformat(PARAMS['calibration_first_origin'])
        origins = []
        index = 0
        while origin+dt.timedelta(days=bounds[0][1]) <= anchor_date:
            fitted = fit(data[m], origin, bounds)
            noises = [v[0] for v in noise_paths([fitted], bounds, PARAMS['calibration_paths'],
                      PARAMS['seed']+PARAMS['calibration_seed_offset']+mi*PARAMS['calibration_metric_seed_stride']+index)]
            observed = []
            for h,(a,b) in enumerate(bounds):
                target, start = origin+dt.timedelta(days=b), origin+dt.timedelta(days=a-1)
                if target in data[m] and start in data[m] and target <= anchor_date:
                    observed.append((h, data[m][target]-data[m][start], data[m][target]-data[m][origin]))
            origins.append({'origin': str(origin), 'fit': fitted,
                            'targets': [{'horizon': h+1, 'new': y, 'cumulative_increase': z} for h,y,z in observed]})
            for scale in records:
                draws = [[[] for _ in range(4)] for _ in range(2)]
                for noise in noises:
                    new = increments(fitted['centers'], noise, scale)
                    total = 0
                    for h,v in enumerate(new):
                        total += v
                        draws[0][h].append(v)
                        draws[1][h].append(total)
                for h,y,z in observed:
                    for typ,truth in enumerate((y,z)):
                        q = quantiles(draws[typ][h])
                        wis, coverage = score(q, truth)
                        records[scale].append({'origin': str(origin), 'horizon': h+1,
                                               'type': ('new','cumulative')[typ], 'observed_increase': truth,
                                               'quantiles_increase': q, 'wis': wis,
                                               'normalized_wis': wis/fitted['weeks'][-1], 'coverage': coverage})
            index += 1
            origin += dt.timedelta(days=PARAMS['calibration_origin_stride_days'])
        summary = []
        for scale, rows in records.items():
            cov = {str(c): statistics.mean(r['coverage'][str(c)] for r in rows) for c in range(10,100,10)}
            summary.append({'scale': scale, 'n': len(rows), 'coverage': cov,
                            'mean_normalized_wis': statistics.mean(r['normalized_wis'] for r in rows),
                            'passes': all(cov[c] >= floor for c,floor in PARAMS['coverage_floors'].items())})
        eligible = [r for r in summary if r['passes']]
        assert eligible, 'No candidate scale meets retrospective coverage floors.'
        chosen = min(eligible, key=lambda r: r['mean_normalized_wis'])
        scales[m] = chosen['scale']
        reports[m] = {'origins': origins, 'summary': summary, 'selected': chosen,
                      'selected_scores': records[scales[m]]}
    return scales, reports


def simulate(fits, anchors, bounds, scales):
    draws = {m: {typ: [[] for _ in range(4)] for typ in ('new','cumulative')} for m in METRICS}
    guard = 0
    for noise in noise_paths([fits[m] for m in METRICS], bounds, PARAMS['final_paths'], PARAMS['seed']+PARAMS['final_seed_offset']):
        new = {m: increments(fits[m]['centers'], noise[i], scales[m]) for i,m in enumerate(METRICS)}
        totals = dict(anchors)
        for h in range(4):
            totals['cases'] += new['cases'][h]
            permitted = totals['cases']-totals['deaths']
            if new['deaths'][h] > permitted:
                guard += 1
                new['deaths'][h] = permitted
            totals['deaths'] += new['deaths'][h]
            for m in METRICS:
                assert totals[m] == anchors[m]+sum(new[m][:h+1])
                draws[m]['new'][h].append(new[m][h])
                draws[m]['cumulative'][h].append(totals[m])
            assert 0 <= totals['deaths'] <= totals['cases']
    return {m: {typ: [quantiles(v) for v in hs] for typ,hs in td.items()} for m,td in draws.items()}, guard


def prior_comparison(data, forecast_date, anchor_date):
    files = sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv'))
    reasoning = sorted((ROOT/'reasoning').glob('*_numbers-forecast-full*.md'))
    result = {'forecast_files_found': [p.relative_to(ROOT).as_posix() for p in files],
              'prior_reasoning_files_found': [p.relative_to(ROOT).as_posix() for p in reasoning], 'comparisons': []}
    for p in files:
        with p.open() as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            target = dt.date.fromisoformat(row['horizon_date'])
            if target >= forecast_date or row['type'] != 'cumulative':
                continue
            m = row['metric']
            old_anchor = dt.date.fromisoformat(row['anchor_date'])
            endpoint = max(t for t in data[m] if t <= min(target,anchor_date))
            partial = data[m][endpoint]-data[m][old_anchor]
            comp = {'file': p.relative_to(ROOT).as_posix(), 'metric': m, 'target': str(target),
                    'exact_target_observed': target in data[m], 'observed_through': str(endpoint),
                    'observed_cumulative': data[m][endpoint], 'increase_from_prior_anchor': partial,
                    'prior_anchor_value_current_vintage': data[m][old_anchor],
                    'prior_cumulative_median': int(row['median']),
                    'prior_cumulative_lo90': int(row['lo90']), 'prior_cumulative_hi90': int(row['hi90']),
                    'remaining_to_prior_cumulative_median': int(row['median'])-data[m][endpoint]}
            if target in data[m]:
                comp['exact_wis'], comp['exact_coverage'] = score([int(row[c]) for c in QCOLS],data[m][target])
            result['comparisons'].append(comp)
    return result


def make_rows(q, forecast_date, anchor_date, targets):
    rows = []
    for m in METRICS:
        for typ in ('new','cumulative'):
            for h,target in enumerate(targets):
                row = dict(zip(HEADER[:8], [str(forecast_date),str(anchor_date),(target-anchor_date).days,'DRC',m,typ,f'+{h+1}',str(target)]))
                row.update(dict(zip(QCOLS,q[m][typ][h])))
                rows.append(row)
    return rows


def validate(rows, forecast_date, anchor_date, anchors, targets, bounds):
    assert len(rows) == 16
    assert {tuple(r[k] for k in ('metric','type','horizon')) for r in rows} == {
        (m,t,f'+{h}') for m in METRICS for t in ('new','cumulative') for h in range(1,5)}
    for r in rows:
        assert list(r) == HEADER
        assert r['forecast_date'] == str(forecast_date) and r['anchor_date'] == str(anchor_date)
        assert r['country'] == 'DRC'
        h = int(r['horizon'][1:])-1
        assert r['horizon_date'] == str(targets[h]) and int(r['days_from_anchor']) == (targets[h]-anchor_date).days
        vals = [int(r[c]) for c in QCOLS]
        assert all(str(v) == str(r[c]) for v,c in zip(vals,QCOLS))
        assert min(vals) >= 0 and vals == sorted(vals)
        if r['type'] == 'cumulative':
            assert min(vals) >= anchors[r['metric']]
    lookup = {(r['metric'],r['type'],r['horizon']): r for r in rows}
    for m in METRICS:
        for c in QCOLS:
            vals = [int(lookup[m,'cumulative',f'+{h}'][c]) for h in range(1,5)]
            assert vals == sorted(vals)
            assert vals[0] == anchors[m]+int(lookup[m,'new','+1'][c])
    assert bounds[0] == (1,(targets[0]-anchor_date).days)
    assert all(b-a+1 == 7 for a,b in bounds[1:])
    assert all(t.weekday() == 6 and t > forecast_date for t in targets)
    assert (targets[0]-forecast_date).days <= 7
    return 'PASS: schema, 16 unique rows, dates, interval lengths, integer nonnegativity, quantile ordering, cumulative monotonicity, and +1 translation; path arithmetic checked during simulation.'


def markdown(audit, csv_path, audit_path):
    fits, q, scales = audit['fits'], audit['quantiles'], audit['scales']
    fd, ad = audit['forecast_date'], audit['anchor_date']
    out = [f'# DRC reported confirmed-count forecast — {fd}', '',
           f'Issued using the frozen cutoff **{audit["issue_time_utc"]}**, from `run-context.json` and `bundle-metadata.json`. '
           'The targets are population-level reported confirmed cases and confirmed deaths in DRC. These are nominal central predictive intervals, '
           'retrospectively calibrated on a small, overlapping sample; exact future coverage is not established.', '',
           f'CSV: [{csv_path}](../{csv_path}). Reproducible code: [{SCRIPT}](code/{Path(SCRIPT).name}). '
           f'Full parameters, source hashes, calibration scores, and all output rows: [{audit_path}](code/{Path(audit_path).name}).', '',
           '## Evidence and source discipline', '',
           'The only current-outbreak count input is [the processed DRC series](../data/processed/DRC_numerical_data_daily.csv), '
           'using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. '
           f'The latest date with either count is **{ad}**. Both are present: **{audit["anchors"]["cases"]:,} cases and {audit["anchors"]["deaths"]:,} deaths**. '
           'Dates through the cutoff were eligible; the frozen bundle establishes availability because individual publication timestamps are not supplied. '
           'No later web report or external case/death number updates this anchor.', '',
           'Directory discovery found the latest prior reasoning at `reasoning/2026-10-06_numbers-forecast-full.md` and the mounted prior forecast '
           'at `prior_forecasts/numbers/2026-10-06_full.csv`. Its referenced code/audit files are not mounted. The model has been independently implemented and refitted; prior forecast values are used only for comparison.', '',
           'The [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) records parser/source disagreements. '
           'For example, its October 6 conflict has parser values 4 cases / 2 deaths versus retained national-series values 8,728 / 4,205. '
           'October 1, 4, and 5 have similar small parser totals; these are not substituted for the designated national cumulative series. '
           'The metadata also records an August 25 death discrepancy (2,755 versus the retained 2,744). Its top-level `checked_at` is stale; the pipeline issue time governs the frozen data. '
           'The WHO September 23 national endpoint agrees with the repository at that common date, but web counts are not inputs. '
           'No additional numerical reconciliation is inferred.', '',
           'Web research was restricted to population-level qualitative excerpts and statistical forecasting methods, accessed **2026-10-13**. '
           'Only dated information published before the issue cutoff is used. Operational material and linked guidance were excluded. '
           'The response feature date is checked against WHO’s dated index because search-engine relative dates are inconsistent.', '',
           '| Source / publication date | Safe use |', '|---|---|']
    for s in SOURCES:
        out.append(f'| [{s["title"]}]({s["url"]}) — {s["published"]} | {s["use"]} |')
    out += ['', '## Forecast frame and recent dynamics', '',
            '| Horizon | Sunday | Days from anchor | New interval, inclusive |', '|---|---|---:|---|']
    for h,(a,b) in enumerate(audit['bounds']):
        start = dt.date.fromisoformat(ad)+dt.timedelta(days=a)
        out.append(f'| +{h+1} | {audit["targets"][h]} | {b} | {start} to {audit["targets"][h]} ({b-a+1} days) |')
    out += ['', 'The first horizon bridges October 11–18. Missing reports after the anchor are unobserved, not zero. '
            'October 7 and 8 also have blank confirmed-count fields. The October 6–9 increase is 186 cases and 110 deaths across three days; '
            'it is not assigned to October 9 as a one-day incidence spike. Weekly endpoints include the entire increase without inventing missing daily observations.', '',
            '| Week ending | Cumulative cases | Weekly cases | Cumulative deaths | Weekly deaths |', '|---|---:|---:|---:|---:|']
    for i,day in enumerate(fits['cases']['endpoint_dates']):
        wc = '—' if i == 0 else fits['cases']['weeks'][i-1]
        wd = '—' if i == 0 else fits['deaths']['weeks'][i-1]
        out.append(f'| {day} | {fits["cases"]["endpoints"][i]} | {wc} | {fits["deaths"]["endpoints"][i]} | {wd} |')
    for m in METRICS:
        f = fits[m]; w = f['weeks']
        out += ['', f'{m.title()}: weekly changes are `{w[1]}/{w[0]} - 1 = {100*(w[1]/w[0]-1):.2f}%` and '
                f'`{w[2]}/{w[1]} - 1 = {100*(w[2]/w[1]-1):.2f}%`. '
                f'The baseline daily rate is `{w[2]}/7 = {f["rate"]:.6f}`. '
                f'The shrunken weekly log trend is `0.75 × log({w[2]}/{w[0]})/2 = {f["growth"]:.8f}`, '
                f'a multiplier of `{f["weekly_multiplier"]:.6f}` before further horizon damping.']
    out += ['', 'The latest case week is below the preceding week but above the week before it; death additions rise modestly. '
            'Neither provides sufficient evidence to impose a new turning point. Cumulative death/case ratio is '
            f'`4336/8978 = {100*4336/8978:.2f}%`; the latest weekly addition ratio is '
            f'`222/434 = {100*222/434:.2f}%`. These are reported aggregate ratios, not cohort CFR estimates. '
            'Deaths have a separate baseline, growth, and uncertainty scale; no fixed CFR or biological case-to-death lag is inferred.', '',
            'The historical July 22 jump is 369 cases and 236 deaths in the repository. It may reflect reporting artifacts, '
            'but that cannot be established here. It is outside the final fit and all calibration trend windows; it remains within '
            'the first calibration origin’s 28-day daily-variation window. Missing observations are omitted from daily variability estimation, '
            'never filled with zeros. The final 28-day window has 25 valid consecutive-day differences per metric.', '',
            'Response scale-up can contribute to the observed trend, while geographic heterogeneity and access constraints can obscure it. '
            'The admissible evidence does not identify a separate quantitative pharmaceutical or nonpharmaceutical effect, its timing, or its coverage within these four weeks. '
            '`explicit_intervention_log_adjustment_per_week = 0` therefore adds no separately quantified effect; it does not assume interventions are ineffective or exclude their effects from reported data. '
            'Potential changes are represented by uncertain levels, growth, and persistent deviations. No inferred testing scale-up, backlog redistribution, right-edge correction, '
            'or under-ascertainment multiplier is applied: the data cannot identify one.', '',
            '## Calculation and joint predictive distribution', '',
            'For each metric and anchor, `W` contains three disjoint seven-day differences. Define:', '',
            '```text', 'r = W_latest / 7', 'g = 0.75 × log(W_latest / W_oldest) / 2',
            'lambda = log(2) / 2', 'A(t) = 3/7 + (1 - exp(-lambda × t/7)) / lambda',
            'M[h] = sum(t=a[h]..b[h]) r × exp(g × A(t) + delta × t/7)',
            'delta = 0', '```', '',
            'The 3/7 offset moves from the center of the last observed week to its endpoint. Damping weakens extrapolated log growth with '
            'a two-week half-life; this is statistical, not a biological parameter. The oldest/latest log contrast uses all three weeks’ endpoint span '
            'and is equivalent to the slope through equally spaced log weekly totals; the middle week informs interpretation and checking.', '',
            '| Metric | Rate/day | Log growth/week | M1 | M2 | M3 | M4 |', '|---|---:|---:|---:|---:|---:|---:|']
    for m in METRICS:
        f = fits[m]
        out.append(f'| {m} | {f["rate"]:.6f} | {f["growth"]:.8f} | ' + ' | '.join(f'{v:.3f}' for v in f['centers'])+' |')
    out += ['', 'For interval midpoints `u = (4.5, 12, 19, 26)` and lengths `L = (8, 7, 7, 7)`, simulate:', '',
            '```text', 's_report = max(0.10, sqrt(log(1 + daily_CV^2/7)))',
            'B[0] = 0; B[h] - B[h-1] ~ Normal(0, (u[h]-u[h-1])/7), u[0] = 0',
            'shock[h] = 0.10 Z_level + 0.10 A(u[h]) Z_trend + 0.08 B[h]',
            '           + s_report sqrt(7/L[h]) E[h]',
            'new[h] = floor(M[h] × exp(scale[metric] × shock[h]) + 0.5)',
            'cumulative[h] = anchor[metric] + sum(new[1:h])', '```', '',
            'Here interval labels in the random-walk equation start at one. `Z_level`, `Z_trend`, and independent standard-normal report errors `E[h]` '
            'are independent component families. Level and trend shocks persist across all four intervals; the random walk creates further positive dependence. '
            'Corresponding case/death Gaussian components have correlation 0.60. This is a judgmental shared reporting dependence, not an estimated mechanistic relationship. '
            'No mean correction is made to lognormal shocks: M is a marginal median center before rounding and the rare guard. '
            'The standard deviation uses sample daily CV (ddof=1).', '']
    for m in METRICS:
        f = fits[m]
        out.append(f'- {m}: daily CV `{f["daily_cv"]:.6f}`, `s_report = {f["report_sd"]:.6f}`, selected scale `{scales[m]:.2f}`.')
    out += ['', f'The code generates {PARAMS["final_paths"]:,} joint paths. The death increment is capped only when needed to keep cumulative deaths '
            f'no greater than cumulative cases; this activated {audit["guard_activations"]} times across {4*PARAMS["final_paths"]:,} path-interval combinations. '
            'It does not constrain deaths to be below cases within an individual interval. Calibration uses the unguarded separate marginals; '
            'the audit gives the guard frequency so that this approximation is visible.', '',
            'Each marginal quantile is `sorted_draws[ceil(p × N) - 1]`, with `p = .05, .10, ..., .95`. '
            'Central X% uses percentiles 50−X/2 and 50+X/2. All reported values are integers. '
            'Cumulative values are calculated on paths before quantiles are taken. Their quantiles therefore need not equal sums of marginal new quantiles; '
            'only +1 is an exact anchor translation.', '',
            '## Retrospective calibration and its limits', '',
            'Calibration origins are Saturdays August 15, 22, 29, September 5, 12, 19, and 26. Each fit uses only observations through its origin '
            'and the same 8/7/7/7-day structure, giving Sunday targets. Origins precede simulated issue dates by the same three days as the current anchor. '
            'Only exact observed endpoints are scored. The latest resolved target is October 4. '
            'There are 7, 6, 5, and 4 resolved targets at +1 through +4 respectively: 22 horizon outcomes, scored as both new and cumulative '
            '(44 dependent scores per metric). Retrospective inputs are the current data vintage; no archived release vintages exist to reproduce historical publication delays or revisions.', '',
            'For central coverage c and alpha=1−c, `IS = upper−lower + 2/alpha × max(lower−y,0) + 2/alpha × max(y−upper,0)`. '
            '`WIS = [0.5 × abs(y−median) + sum((alpha/2) × IS)] / 9.5` across the nine intervals. '
            'Each WIS is normalized by the origin’s latest weekly addition, then averaged over new/cumulative targets. '
            'Using 8,000 draws and common random numbers across candidates, choose the lowest mean normalized WIS among scales '
            'meeting pooled 50%, 80%, and 90% coverage floors. Failure of every candidate stops the run rather than silently weakening the floors.', '',
            '| Metric | Scale | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Passes |', '|---|---:|---:|---:|---:|---:|---|']
    for m in METRICS:
        for r in audit['calibration'][m]['summary']:
            mark = '**' if r['scale'] == scales[m] else ''
            out.append(f'| {m} | {mark}{r["scale"]:.2f}{mark} | {100*r["coverage"]["50"]:.1f}% | {100*r["coverage"]["80"]:.1f}% | '
                       f'{100*r["coverage"]["90"]:.1f}% | {r["mean_normalized_wis"]:.5f} | {r["passes"]} |')
    for m in METRICS:
        r = audit['calibration'][m]['selected']
        out += ['', f'Selected {m} coverage for nominal central 10%, 20%, …, 90%: ' + ', '.join(f'{100*r["coverage"][str(c)]:.1f}%' for c in range(10,100,10))+'.']
    out += ['', 'These are in-sample uncertainty calibration diagnostics, not an independent validation claim. '
            'Overlapping horizons, new/cumulative dependence, few origins, and possible data revisions make the effective sample much smaller than 44. '
            'All nine levels cannot be defensibly calibrated separately; one scale per metric avoids nine-level fitting. '
            'No unsupported claim of exact nominal coverage is made. Shape and dependence remain judgmental.', '',
            '## Mounted prior forecast comparison', '']
    for c in audit['prior']['comparisons']:
        out.append(f'- {c["metric"]}, prior Sunday {c["target"]}: exact endpoint observed = **{c["exact_target_observed"]}**. '
                   f'Through {c["observed_through"]}, the increase from its October 2 anchor is '
                   f'`{c["observed_cumulative"]} − {c["prior_anchor_value_current_vintage"]} = {c["increase_from_prior_anchor"]}`. '
                   f'The prior cumulative median was {c["prior_cumulative_median"]}, with central 90% interval '
                   f'{c["prior_cumulative_lo90"]}–{c["prior_cumulative_hi90"]}; '
                   f'{c["remaining_to_prior_cumulative_median"]} additional reports would reach that median.')
    out += ['', 'October 11 has passed, but neither confirmed-count endpoint is in the frozen repository; +2 onward have not passed. '
            'Thus zero mounted prior horizons can be scored exactly. October 10 totals are inside the prior October 11 outer intervals, '
            'but comparing partial totals with a later interval is not a coverage score. The remaining one-day additions required to reach the prior medians '
            'are plausible relative to recent reports, so this comparison supplies no defensible directional bias correction. '
            'Accordingly no prior-error adjustment is fitted. Relative to the prior method, the current run refreshes the anchor, '
            'updates three-week rates/trends, changes the bridge from nine to eight days, recalibrates with Saturday origins and newly resolved outcomes, '
            'and excludes missing-day pairs from daily variability. The prior selected scales were 1.50 for cases and 2.00 for deaths; '
            f'the new selections are {scales["cases"]:.2f} and {scales["deaths"]:.2f}.', '',
            '## Results and interval behavior', '',
            '| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |', '|---|---|---:|---|---:|---|']
    for m in METRICS:
        for h,target in enumerate(audit['targets']):
            n,c = q[m]['new'][h],q[m]['cumulative'][h]
            out.append(f'| {target} | {m} | {n[9]} | {n[0]}–{n[-1]} | {c[9]} | {c[0]}–{c[-1]} |')
    for m in METRICS:
        widths = {t:[v[-1]-v[0] for v in q[m][t]] for t in ('new','cumulative')}
        out += ['', f'{m.title()} central 90% widths: new `{widths["new"]}`; cumulative `{widths["cumulative"]}`. '
                f'Summing new medians gives `{sum(v[9] for v in q[m]["new"])}`, while the +4 cumulative median increase is '
                f'`{q[m]["cumulative"][3][9]} − {audit["anchors"][m]} = {q[m]["cumulative"][3][9]-audit["anchors"][m]}`.']
    out += ['', 'The eight-day bridge includes October 11–12 before the forecast date and October 13–18 from the forecast date through Sunday. '
            'Its greater exposure increases counts; `sqrt(7/L)` averages transient interval noise over the longer interval. '
            'Later horizons accumulate shared growth and process uncertainty, widening relative new-count intervals and absolute cumulative intervals. '
            'Uncertainty is about future reported totals, including variable reporting; it is not an estimate of unreported infections.', '',
            '## Named judgments and reproducibility', '',
            '| Parameter | Value | Basis |', '|---|---|---|',
            '| `weekly_window_days`, `trend_lookback_weeks` | 7, 3 | Smooth report-day noise while retaining the recent reversal in case additions. |',
            '| `trend_shrinkage` | 0.75 | Retain most short-term signal but shrink noisy three-week growth toward zero. |',
            '| `trend_half_life_weeks`, `last_week_center_offset_days` | 2, 3 | Damped extrapolation; offset is the last-week midpoint. |',
            '| `daily_variation_lookback_days` | 28 | Recent variability over several reporting cycles. |',
            '| `weekly_report_log_sd_floor` | 0.10 | Preserve report noise when the observed series is smooth or missing some days. |',
            '| `level_log_sd`, `weekly_growth_log_sd`, `process_log_sd_per_sqrt_week` | 0.10, 0.10, 0.08 | Base level, trend, and persistent uncertainty; empirically scaled, not biological constants. |',
            '| `case_death_gaussian_correlation` | 0.60 | Moderate shared reporting dependence; no identifiable joint estimate. |',
            '| `explicit_intervention_log_adjustment_per_week` | 0 | No separately identifiable quantitative intervention effect. |',
            '| `calibration_first_origin`, `calibration_origin_stride_days` | 2026-08-15, 7 | Saturday anchors, recent historical behavior, July step outside trend windows. |',
            '| `calibration_scale_grid` | 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4 | Broadening-only candidates; ample range to satisfy screening floors. |',
            '| `coverage_floors`, `scale_selection` | 50/80/90% floors, then minimum normalized WIS | Balance missed intervals and width, with small-sample caveats. |',
            '| `calibration_paths`, `final_paths` | 8,000; 120,000 | Monte Carlo approximation, deterministic seeds. |',
            '| `seed`, stream offsets | 20261013; calibration +1000+100×metric_index+origin_index; final +10000 | Reproducibility and separate random streams. |',
            '| `rounding`, `quantile_method` | floor(x+0.5); inverse empirical CDF | Integer counts and exact +1 translation. |',
            '| `missing_counts`, `death_case_guard` | Exact endpoints; pathwise cumulative death bound | Preserve missingness and logical count coherence. |', '',
            'No model selection or uncertainty parameter is changed after inspecting final forecast quantiles. '
            'The script stops for unavailable fit endpoints, nonpositive weekly increments, or failure of calibration floors. '
            'No executable permission is required and no external packages are needed.', '',
            '```bash', f'python {SCRIPT} --check {csv_path}', '```', '',
            'Default execution (without `--check`) writes the next free CSV/reasoning/audit version; existing artifacts are preserved. '
            '`--check` recomputes the calibration, joint simulation, and every CSV field without writing output. '
            'The audit stores input and script SHA-256 hashes plus every calibration target and selected-scale quantile.', '',
            f'**Self-check:** {audit["validation"]}', '',
            'This artifact forecasts reported counts only. It does not forecast curve-shape change, spillover, under-ascertainment, or individual outcomes.', '']
    return '\n'.join(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    contract, data, fd, ad, anchors, targets, bounds = load_inputs()
    fits = {m: fit(data[m],ad,bounds) for m in METRICS}
    scales, calibration = calibrate(data,ad,bounds)
    q, guard = simulate(fits,anchors,bounds,scales)
    rows = make_rows(q,fd,ad,targets)
    validation = validate(rows,fd,ad,anchors,targets,bounds)
    if args.check:
        with args.check.open() as f:
            reader = csv.DictReader(f)
            assert reader.fieldnames == HEADER
            existing = list(reader)
        validate(existing,fd,ad,anchors,targets,bounds)
        assert existing == [{k:str(v) for k,v in r.items()} for r in rows], 'Reproduction mismatch'
        print(json.dumps({'reproduction': 'PASS: all 304 quantiles and all labels exactly match', 'validation': validation}))
        return
    suffix = ''
    version = 1
    while True:
        csv_path = f'forecasts/numbers/{fd}_full{suffix}.csv'
        reasoning_path = f'reasoning/{fd}_numbers-forecast-full{suffix}.md'
        audit_path = f'reasoning/code/{fd}_numbers_forecast_audit{suffix}.json'
        if not any((ROOT/p).exists() for p in (csv_path,reasoning_path,audit_path)):
            break
        version += 1
        suffix = f'_v{version}'
    prior = prior_comparison(data,fd,ad)
    audit = {'forecast_date': str(fd), 'issue_time_utc': contract['issue_time_utc'], 'anchor_date': str(ad),
             'anchors': anchors, 'targets': [str(t) for t in targets], 'bounds': bounds,
             'params': PARAMS, 'sources': SOURCES, 'sources_accessed': str(fd),
             'sha256': {'input': digest(SOURCE), 'script': digest(Path(__file__)),
                        'runtime_contract': digest(ROOT/'run-context.json'),
                        'metadata': digest(ROOT/'data/processed/DRC_numerical_data_daily_metadata.json')},
             'python': sys.version, 'fits': fits, 'scales': scales, 'calibration': calibration,
             'quantiles': q, 'guard_activations': guard, 'prior': prior, 'rows': rows, 'validation': validation}
    with (ROOT/csv_path).open('x',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=HEADER,lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    audit['sha256']['output_csv'] = digest(ROOT/csv_path)
    (ROOT/audit_path).write_text(json.dumps(audit,indent=2)+'\n')
    (ROOT/reasoning_path).write_text(markdown(audit,csv_path,audit_path))
    print(json.dumps({'csv': csv_path, 'reasoning': reasoning_path, 'audit': audit_path,
                      'anchor_date': str(ad), 'anchors': anchors, 'scales': scales,
                      'guard_activations': guard, 'validation': validation},indent=2))


if __name__ == '__main__':
    main()
