"""Reproducible DRC reported-count forecast; Python standard library only.

Run from repository root. --check CSV recomputes without writing artifacts.
Normal runs preserve earlier artifacts using the next free shared _vN suffix.
All assumptions that affect the predictive distribution are named in PARAMS.
No biological or clinical procedures or web counts are inputs.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import statistics
from datetime import date, timedelta, datetime

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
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
    'prior_error_log_adjustment': 0.0,
    'under_ascertainment_multiplier': 1.0,
    'backlog_or_right_edge_adjustment': 0.0,
    'calibration_first_origin': '2026-08-22',
    'calibration_origin_stride_days': 7,
    'holdout_endpoint_weeks': 1,
    'calibration_scale_grid': [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0],
    'coverage_floors': {'50': 0.50, '80': 0.80, '90': 0.90},
    'scale_selection': 'minimum_normalized_WIS_among_passing',
    'calibration_paths': 8000,
    'final_paths': 120000,
    'seed': 20261027,
    'calibration_seed_offset': 1000,
    'calibration_metric_seed_stride': 100,
    'final_seed_offset': 10000,
    'holdout_seed_offset': 20000,
    'rounding': 'floor(x+0.5)',
    'quantile_method': 'inverse_empirical_CDF',
    'missing_count_policy': 'exact_endpoints_only',
    'death_case_guard': 'cumulative_deaths_le_cumulative_cases',
}
BASES = {
    'weekly_window_days': 'Full weeks reduce report-day noise.',
    'trend_lookback_weeks': 'Three recent weeks balance recency and noise; inherited method family.',
    'trend_shrinkage': 'Judgmental shrinkage toward zero, retained from prior method.',
    'trend_half_life_weeks': 'Statistical regularization of extrapolated growth, not a biological duration.',
    'last_week_center_offset_days': 'Center of seven discrete days ending at the anchor is three days earlier.',
    'daily_variation_lookback_days': 'Four reporting cycles; exact consecutive-day pairs only.',
    'weekly_report_log_sd_floor': 'Avoid false certainty from unusually smooth reports; then calibrated.',
    'level_log_sd': 'Shared uncertainty in starting rate; then calibrated.',
    'weekly_growth_log_sd': 'Shared uncertainty in growth; then calibrated.',
    'process_log_sd_per_sqrt_week': 'Persistent future deviations; then calibrated.',
    'case_death_gaussian_correlation': 'Judgmental positive shared reporting dependence, not a fitted biological link.',
    'explicit_intervention_log_adjustment_per_week': 'No separately identified effect magnitude, coverage or timing.',
    'prior_error_log_adjustment': 'No resolved exact prior horizon in this frozen vintage.',
    'under_ascertainment_multiplier': 'Target is reported counts only.',
    'backlog_or_right_edge_adjustment': 'Aggregate series does not identify a defensible correction.',
    'calibration_first_origin': 'Saturday origins match current anchor; all variability windows exclude July 22 jump.',
    'calibration_origin_stride_days': 'One origin per week, with matching 8/7/7/7-day intervals.',
    'holdout_endpoint_weeks': 'Reserve latest available Sunday from scale selection.',
    'calibration_scale_grid': 'Broadening-only grid retained from prior method.',
    'coverage_floors': 'Pooled 50/80/90 percent coverage screen; not a guarantee of future coverage.',
    'scale_selection': 'Penalize unnecessary width after coverage screening.',
    'calibration_paths': 'Common random numbers across scales reduce ranking noise.',
    'final_paths': 'Large coherent Monte Carlo sample for integer quantiles.',
    'seed': 'Run-specific reproducibility.',
    'calibration_seed_offset': 'Separate random stream family.',
    'calibration_metric_seed_stride': 'Separate marginal streams.',
    'final_seed_offset': 'Separate final joint simulation stream.',
    'holdout_seed_offset': 'Separate diagnostic stream; no retuning.',
    'rounding': 'Nonnegative integer reports.',
    'quantile_method': 'Order statistic preserves exact anchor translation.',
    'missing_count_policy': 'Missing reports are unobserved, not zero; no interpolated endpoints.',
    'death_case_guard': 'Logical cumulative bound, without a fixed fatality ratio.',
}
METRICS = ['cases', 'deaths']
QNAMES = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QNAMES


def iso(s):
    return date.fromisoformat(s)


def delta(n):
    return timedelta(days=n)


def load():
    context = json.loads((ROOT / 'run-context.json').read_text())
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    cutoff = datetime.fromisoformat(context['issue_time_utc'].replace('Z', '+00:00'))
    assert bundle['available_at'] == context['issue_time_utc']
    assert context['forecast_date'] == '2026-10-27'
    assert context['issue_time_utc'] == '2026-10-27T00:39:54Z'
    s = {m: {} for m in METRICS}
    for r in csv.DictReader(SOURCE.open()):
        if r['nom'] != 'DRC' or iso(r['date']) > cutoff.date():
            continue
        for m in METRICS:
            value = r['national_cumulative_confirmed_' + m]
            if value:
                assert iso(r['date']) not in s[m]
                s[m][iso(r['date'])] = int(value)
    anchor = max(max(s[m]) for m in METRICS)
    values = {m: s[m][max(d for d in s[m] if d <= anchor)] for m in METRICS}
    assert all(max(s[m]) == anchor for m in METRICS), 'This fit requires common final endpoints.'
    for m in METRICS:
        v = [s[m][d] for d in sorted(s[m])]
        assert all(a <= b for a, b in zip(v, v[1:])), 'Negative revisions need explicit re-framing.'
    forecast_date = iso(context['forecast_date'])
    first = forecast_date + delta((6 - forecast_date.weekday()) % 7 or 7)
    targets = [first + delta(7*h) for h in range(4)]
    days = [(d-anchor).days for d in targets]
    return context, s, anchor, values, targets, days


def A(t):
    lam = math.log(2) / PARAMS['trend_half_life_weeks']
    return PARAMS['last_week_center_offset_days']/7 + (1-math.exp(-lam*t/7))/lam


def fit(s, origin, days):
    assert PARAMS['trend_lookback_weeks'] == 3
    week = PARAMS['weekly_window_days']
    endpoints = [origin-delta(j*week) for j in range(3, -1, -1)]
    totals = [s[d] for d in endpoints]  # exact endpoints; never zero-fill
    w = [b-a for a, b in zip(totals, totals[1:])]
    assert min(w) > 0
    rate = w[-1]/week
    growth = PARAMS['trend_shrinkage'] * math.log(w[-1]/w[0])/2
    increments = [s[d]-s[d-delta(1)] for d in sorted(s)
                  if origin-delta(PARAMS['daily_variation_lookback_days']) < d <= origin
                  and d-delta(1) in s]
    cv = statistics.stdev(increments)/statistics.mean(increments)
    report_sd = max(PARAMS['weekly_report_log_sd_floor'], math.sqrt(math.log1p(cv*cv/week)))
    starts = [0] + days[:-1]
    lengths = [b-a for a, b in zip(starts, days)]
    midpoints = [(a+1+b)/2 for a, b in zip(starts, days)]
    centers = [sum(rate*math.exp(growth*A(t)
                   + PARAMS['explicit_intervention_log_adjustment_per_week']*t/7
                   + PARAMS['prior_error_log_adjustment'])
                   * PARAMS['under_ascertainment_multiplier']
                   + PARAMS['backlog_or_right_edge_adjustment']
                   for t in range(a+1, b+1)) for a, b in zip(starts, days)]
    return dict(origin=str(origin), endpoint_dates=list(map(str, endpoints)), endpoint_totals=totals,
                weekly_increments=w, daily_rate=rate, weekly_log_growth=growth,
                daily_pairs=len(increments), daily_cv=cv, report_log_sd=report_sd,
                lengths=lengths, midpoints=midpoints, centers=centers)


def shock(f, normals):
    level, trend = normals[:2]
    b = 0.0
    prev = 0.0
    result = []
    for h, u in enumerate(f['midpoints']):
        b += math.sqrt((u-prev)/7)*normals[2+2*h]
        result.append(PARAMS['level_log_sd']*level + PARAMS['weekly_growth_log_sd']*A(u)*trend
                      + PARAMS['process_log_sd_per_sqrt_week']*b
                      + f['report_log_sd']*math.sqrt(7/f['lengths'][h])*normals[3+2*h])
        prev = u
    return result


def marginal_shocks(f, n, seed):
    rng = random.Random(seed)
    return [shock(f, [rng.gauss(0, 1) for _ in range(10)]) for _ in range(n)]


def paths(f, shocks, scale, anchor):
    new = [[] for _ in range(4)]
    cumulative = [[] for _ in range(4)]
    for z in shocks:
        c = anchor
        for h in range(4):
            x = math.floor(f['centers'][h]*math.exp(scale*z[h])+0.5)
            c += x
            new[h].append(x)
            cumulative[h].append(c)
    return {'new': new, 'cumulative': cumulative}


def quantiles(values):
    v = sorted(values)
    # Integer arithmetic gives ceil(p*N)-1 for p=k/20 without float error.
    return [v[(k*len(v)+19)//20-1] for k in range(1, 20)]


def wis(q, y):
    score = 0.5*abs(y-q[9])
    for coverage in range(10, 100, 10):
        alpha = 1-coverage/100
        lo, hi = q[9-coverage//10], q[9+coverage//10]
        interval_score = hi-lo + 2/alpha*(max(lo-y, 0)+max(y-hi, 0))
        score += alpha/2*interval_score
    return score/9.5


def evaluate(pred, s, origin, days, endpoint_limit):
    result = []
    for h, t in enumerate(days):
        end = origin+delta(t)
        start = origin if h == 0 else origin+delta(days[h-1])
        if end > endpoint_limit or end not in s or start not in s:
            continue
        for typ in ['new', 'cumulative']:
            y = s[end] - (s[start] if typ == 'new' else 0)
            q = quantiles(pred[typ][h])
            result.append(dict(origin=str(origin), horizon=h+1, target=str(end), type=typ,
                               observed=y, quantiles=q, wis=wis(q, y),
                               coverage={str(c): q[9-c//10] <= y <= q[9+c//10]
                                         for c in range(10, 100, 10)}))
    return result


def calibrate(series, anchor, days):
    common_sundays = sorted(d for d in series['cases'] if d.weekday() == 6 and d in series['deaths'] and d <= anchor)
    holdout = common_sundays[-1]
    limit = holdout-delta(7*PARAMS['holdout_endpoint_weeks'])
    origin = iso(PARAMS['calibration_first_origin'])
    origins = []
    while origin+delta(days[0]) <= limit:
        origins.append(origin)
        origin += delta(PARAMS['calibration_origin_stride_days'])
    output = {}
    for mi, m in enumerate(METRICS):
        candidates = []
        all_records = {scale: [] for scale in PARAMS['calibration_scale_grid']}
        for oi, origin in enumerate(origins):
            f = fit(series[m], origin, days)
            seed = PARAMS['seed']+PARAMS['calibration_seed_offset']+mi*PARAMS['calibration_metric_seed_stride']+oi
            z = marginal_shocks(f, PARAMS['calibration_paths'], seed)
            for scale in PARAMS['calibration_scale_grid']:
                p = paths(f, z, scale, series[m][origin])
                records = evaluate(p, series[m], origin, days, limit)
                for r in records:
                    r['normalized_wis'] = r['wis']/f['weekly_increments'][-1]
                all_records[scale].extend(records)
        for scale, records in all_records.items():
            cov = {str(c): statistics.mean(r['coverage'][str(c)] for r in records) for c in range(10, 100, 10)}
            candidates.append(dict(scale=scale, n=len(records), coverage=cov,
                                   normalized_wis=statistics.mean(r['normalized_wis'] for r in records),
                                   passes=all(cov[c] >= floor for c, floor in PARAMS['coverage_floors'].items())))
        passing = [c for c in candidates if c['passes']]
        assert passing, 'No calibrated scale passed; revise model transparently before issuing.'
        selected = min(passing, key=lambda c: c['normalized_wis'])['scale']
        ho_origin = holdout-delta(days[0])
        f = fit(series[m], ho_origin, days)
        z = marginal_shocks(f, PARAMS['calibration_paths'], PARAMS['seed']+PARAMS['holdout_seed_offset']+mi)
        hp = paths(f, z, selected, series[m][ho_origin])
        selected_records = all_records[selected]
        by_horizon = {str(h): {'n': sum(r['horizon'] == h for r in selected_records),
                              'coverage': {str(c): statistics.mean(r['coverage'][str(c)] for r in selected_records if r['horizon'] == h)
                                           for c in range(10, 100, 10)}} for h in range(1, 5)}
        output[m] = dict(selected_scale=selected, candidates=candidates, selected_records=selected_records,
                         by_horizon=by_horizon, holdout=evaluate(hp, series[m], ho_origin, days, holdout))
    return dict(origins=list(map(str, origins)), target_limit=str(limit), holdout_endpoint=str(holdout), metrics=output)


def joint(fits, anchors, calibration):
    rng = random.Random(PARAMS['seed']+PARAMS['final_seed_offset'])
    rho = PARAMS['case_death_gaussian_correlation']
    predictions = {m: {typ: [[] for _ in range(4)] for typ in ['new', 'cumulative']} for m in METRICS}
    activations = 0
    for _ in range(PARAMS['final_paths']):
        zc = [rng.gauss(0, 1) for _ in range(10)]
        zd = [rho*z+math.sqrt(1-rho*rho)*rng.gauss(0, 1) for z in zc]
        z = {'cases': shock(fits['cases'], zc), 'deaths': shock(fits['deaths'], zd)}
        cumulative = anchors.copy()
        for h in range(4):
            for m in METRICS:
                scale = calibration['metrics'][m]['selected_scale']
                x = math.floor(fits[m]['centers'][h]*math.exp(scale*z[m][h])+0.5)
                if m == 'deaths' and cumulative[m]+x > cumulative['cases']:
                    x = cumulative['cases']-cumulative[m]
                    activations += 1
                assert x >= 0
                cumulative[m] += x
                predictions[m]['new'][h].append(x)
                predictions[m]['cumulative'][h].append(cumulative[m])
                assert cumulative[m] == anchors[m] + sum(predictions[m]['new'][j][-1] for j in range(h+1))
            assert cumulative['deaths'] <= cumulative['cases']
    return predictions, activations


def previous(series, forecast_date):
    files = sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv'))
    if not files:
        return dict(file=None, comparisons=[])
    path = files[-1]
    results = []
    rows = list(csv.DictReader(path.open()))
    for r in rows:
        end = iso(r['horizon_date'])
        if end >= forecast_date:
            continue
        m, typ = r['metric'], r['type']
        if int(r['horizon'][1:]) == 1:
            start = iso(r['anchor_date'])
        else:
            start = end-delta(7)
        record = dict(metric=m, type=typ, target=str(end), prior_median=int(r['median']),
                      prior_lo50=int(r['lo50']), prior_hi50=int(r['hi50']),
                      prior_lo90=int(r['lo90']), prior_hi90=int(r['hi90']))
        if end in series[m] and start in series[m]:
            y = series[m][end]-(series[m][start] if typ == 'new' else 0)
            q = list(map(lambda key: int(r[key]), QNAMES))
            record.update(status='resolved', observed=y, error=y-int(r['median']), wis=wis(q, y))
        else:
            d = max(d for d in series[m] if start <= d <= end)
            y = series[m][d]-(series[m][start] if typ == 'new' else 0)
            record.update(status='target_not_reported', latest_partial_date=str(d), partial_count=y,
                          partial_minus_prior_median=y-int(r['median']))
        results.append(record)
    return dict(file=str(path.relative_to(ROOT)), comparisons=results)


def make_rows(context, anchor, targets, days, pred):
    rows = []
    for m in METRICS:
        for typ in ['new', 'cumulative']:
            for h in range(4):
                r = dict(zip(HEADER[:8], [context['forecast_date'], str(anchor), days[h], 'DRC', m, typ, f'+{h+1}', str(targets[h])]))
                r.update(dict(zip(QNAMES, quantiles(pred[m][typ][h]))))
                rows.append(r)
    return rows


def validate(rows, anchors, context, anchor, targets, days):
    assert len(rows) == 16
    assert len({(r['metric'], r['type'], r['horizon']) for r in rows}) == 16
    assert days[0] == (targets[0]-anchor).days
    assert [b-a for a, b in zip(days, days[1:])] == [7, 7, 7]
    assert all(d.weekday() == 6 and d > iso(context['forecast_date']) for d in targets)
    for r in rows:
        assert list(r) == HEADER
        assert r['country'] == 'DRC'
        q = [r[k] for k in QNAMES]
        assert all(type(x) is int and x >= 0 for x in q)
        assert q == sorted(q)
    for m in METRICS:
        new = [r for r in rows if r['metric'] == m and r['type'] == 'new']
        cum = [r for r in rows if r['metric'] == m and r['type'] == 'cumulative']
        for k in QNAMES:
            assert cum[0][k] == anchors[m]+new[0][k]
            q = [r[k] for r in cum]
            assert q == sorted(q) and min(q) >= anchors[m]


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |', '| '+' | '.join(['---']*len(headers))+' |']
                     + ['| '+' | '.join(map(str, row))+' |' for row in rows])


def render(a, csv_path, audit_path):
    fdate = a['context']['forecast_date']
    out = [f'# DRC reported confirmed-count forecast — {fdate}',
           f"Forecast date: **{fdate}**. Information cutoff: **{a['context']['issue_time_utc']}**. "
           f"Anchor: **{a['anchor_date']}, {a['anchors']['cases']:,} confirmed cases and {a['anchors']['deaths']:,} confirmed deaths**; both observed on that date.",
           f"CSV: [{csv_path.name}](../{csv_path.relative_to(ROOT)}). This forecasts population-level reported confirmed counts only. Central intervals have empirical calibration on a small, overlapping retrospective sample; nominal coverage is not established for each individual horizon.",
           '## Evidence and cutoff',
           'All current-outbreak numerical inputs come from [the frozen national series](../data/processed/DRC_numerical_data_daily.csv), using only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Suspected counts and other countries do not enter. [run-context.json](../run-context.json) and [bundle-metadata.json](../bundle-metadata.json) establish the frozen issue time. Rows after its UTC date are excluded. No row-level publication timestamps are supplied: availability relies on the frozen-bundle contract. Backtests use this current data vintage, not reconstructed historical releases, so cannot capture all publication lags or revisions.',
           'The newest prior reasoning is [2026-10-20_numbers-forecast-full.md](2026-10-20_numbers-forecast-full.md); the mounted prior CSV is [2026-10-20_full.csv](../prior_forecasts/numbers/2026-10-20_full.csv). Prior scripts are not mounted. The method family is retained and independently implemented, refitted and recalibrated; prior forecast numbers are used only for comparison.',
           'The [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the October 24 anchor as the INSP fallback. Its top-level `checked_at` predates later records and is not a publication-time filter. Metadata conflicts include: October 11 cases 9,066 retained versus parser 9,065; October 1/4/5/6 parser 4 cases and 2 deaths versus much larger retained national cumulative totals; August 8 preferred 4,294 cases/1,960 deaths versus 4,209/1,916; August 25 preferred 2,744 deaths versus 2,755. The reference series is authoritative throughout; no conflict is silently replaced. These discrepancies support retaining a reporting-noise floor.',
           'External research was restricted to statistical forecasting methods and separable qualitative public-health excerpts. Access date: **2026-10-27**. Only dated information preceding the cutoff is used; no external current-outbreak case/death numbers, operational biological material, or clinical instructions enter code or reasoning.',
           table(['Source and publication date', 'Use'], [
               ['[Hyndman and Athanasopoulos, Forecasting: Principles and Practice, 3rd ed., 2021](https://otexts.com/fpp3/holt.html)', 'Rationale for damping extrapolated trends; no fitted parameters imported; this is our own log-rate model.'],
               ['[Bracher et al., 2021-02-12](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618)', 'Weighted interval score (WIS) and coverage evaluation.'],
               ['[Correction, 2022-10-05](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592)', 'Checked correction to illustrative scores/figures; does not change the scoring formula used here.'],
               ['[WHO AFRO, Surveillance strengthens the Ebola response, 2026-09-30](https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo)', 'Safe search excerpt only: surveillance expansion and the importance of community trust. All web numerical outbreak figures excluded.'],
               ['[Africa CDC, Ebola Response Shows Progress, 2026-09-17](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/)', 'Safe introductory search excerpt only: geographic heterogeneity, fragile progress and no confirmed peak at that publication date.'],
           ]),
           'Undated live outbreak-index material and other incidental search results were not used as evidence. The qualitative sources do not establish conditions changed after their publication dates. No web numerical parameter is imported.',
           '## Forecast frame and recent dynamics',
           table(['Horizon', 'Sunday', 'Days from anchor', 'New interval length'],
                 [[f'+{h+1}', a['targets'][h], a['days'][h], a['fits']['cases']['lengths'][h]] for h in range(4)]),
           'The first bridge is October 25–November 1 inclusive (eight days); it includes unobserved days before the issue date. Later intervals are seven days. Missing reports on October 7–8 and after October 24 are not zero. Exact seven-day endpoints span gaps; daily variability excludes pairs lacking either endpoint.',
           table(['Week ending', 'Cumulative cases', 'New cases', 'Cumulative deaths', 'New deaths'],
                 [[a['fits']['cases']['endpoint_dates'][j], a['fits']['cases']['endpoint_totals'][j],
                   '—' if j == 0 else a['fits']['cases']['weekly_increments'][j-1],
                   a['fits']['deaths']['endpoint_totals'][j], '—' if j == 0 else a['fits']['deaths']['weekly_increments'][j-1]] for j in range(4)])]
    for m in METRICS:
        f = a['fits'][m]
        w = f['weekly_increments']
        out.append(f"**{m.capitalize()}:** weekly changes `{w[1]}/{w[0]}−1 = {w[1]/w[0]-1:.2%}` and `{w[2]}/{w[1]}−1 = {w[2]/w[1]-1:.2%}`. Starting daily rate `{w[2]}/7 = {f['daily_rate']:.8f}`. Shrunken weekly log growth `0.75 × log({w[2]}/{w[0]})/2 = {f['weekly_log_growth']:.8f}`, multiplier `{math.exp(f['weekly_log_growth']):.6f}` before further damping. Daily CV `{f['daily_cv']:.6f}` uses `{f['daily_pairs']}` consecutive-day pairs; weekly reporting log SD is `{f['report_log_sd']:.6f}`.")
    out.extend([
        f"Cumulative reported death/case ratio is `{a['anchors']['deaths']}/{a['anchors']['cases']} = {a['anchors']['deaths']/a['anchors']['cases']:.2%}`; latest-week addition ratio is `{a['fits']['deaths']['weekly_increments'][-1]}/{a['fits']['cases']['weekly_increments'][-1]} = {a['fits']['deaths']['weekly_increments'][-1]/a['fits']['cases']['weekly_increments'][-1]:.2%}`. These are not cohort CFR estimates. Deaths have their own level, growth and calibrated uncertainty; no fixed CFR or case-to-death lag is imposed. The recent death increase raises the death forecast independently of cases.",
        'The recent data support positive reported-count growth, not a new turning point. Trend damping is a statistical regularizer and never reverses its sign. Reporting expansion, backlog release and right truncation can change the observed curve; their sizes cannot be separated here. Weekly aggregation reduces daily noise, but no numerical backlog, delay or right-edge correction is identifiable. The July 22 jump lies outside all final and calibration fitting windows; its cause is not inferred.',
        'Public qualitative evidence supports ongoing nonpharmaceutical response and surveillance changes, with heterogeneous effects. The admissible evidence supplies no defensible separate magnitude, population coverage or timing for a pharmaceutical effect in these four weeks. `explicit_intervention_log_adjustment_per_week = 0` therefore adds no independent intervention shift; this neither excludes benefits nor assumes no response. Existing effects can already enter observed rates, and uncertain future effects are represented by the predictive spread. A mechanistic intervention or mortality model is not identifiable from these aggregate counts.',
        '## Joint predictive calculation',
        'For each metric, W is the three disjoint weekly increments ending at the anchor; r is the latest weekly rate and g the shrunken log trend. The middle week contributes to the descriptive evidence; for three equally spaced log totals the oldest/latest contrast is also the fitted linear slope. For day t after the anchor:',
        '```text\nr = W_latest/7\ng = 0.75 * log(W_latest/W_oldest)/2\nlambda = log(2)/trend_half_life_weeks\nA(t) = 3/7 + (1-exp(-lambda*t/7))/lambda\nM[h] = sum over t in interval h of r*exp(g*A(t) + delta*t/7 + bias)\ndelta = 0; bias = 0; under_ascertainment_multiplier = 1; backlog_adjustment = 0\n```',
        table(['Metric', 'M1', 'M2', 'M3', 'M4', 'Selected scale'],
              [[m]+[f'{x:.6f}' for x in a['fits'][m]['centers']]+[a['calibration']['metrics'][m]['selected_scale']] for m in METRICS]),
        f"Lengths `L = {a['fits']['cases']['lengths']}` and interval midpoints `u = {a['fits']['cases']['midpoints']}` are measured in days after the anchor. Generate {PARAMS['final_paths']:,} joint case/death paths:",
        '```text\ns_report = max(0.10, sqrt(log(1+sample_daily_CV^2/7)))\nB[0] = 0; u[0] = 0\nB[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)\nshock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]\n           + s_report*sqrt(7/L[h])*E[h]\nnew[h] = floor(M[h]*exp(selected_scale*shock[h])+0.5)\ncumulative[h] = anchor + sum(new[1:h])\n```',
        'Here Normal uses mean and variance. Independent standard-normal component families supply level, trend, random-walk innovations and interval reporting noise. Level and trend draws persist across horizons; the random walk accumulates. Corresponding case/death Gaussian components have correlation 0.60, a judgmental reporting dependence. The final implementation creates death normals as `0.60*case_normal + sqrt(1−0.60²)*independent_normal`. This does not impose a biological fatality fraction or a lag. Centers are medians before rounding, with no lognormal mean correction.',
        f"Pathwise cumulative deaths are capped at cumulative cases only when necessary; interval deaths can exceed interval cases. This guard activated **{a['guard_activations']}** times out of {4*PARAMS['final_paths']:,} final path-intervals. Marginal calibration omits the cross-metric guard; the activation count measures its relevance in this run.",
        'Marginal quantiles are order statistics `ceil(p*N)−1`, at p = .05, .10, …, .95, of the integer new or cumulative samples. `loX`/`hiX` use p = (50−X/2)/100 and (50+X/2)/100. Cumulative samples are formed by summing each path before quantiling. Quantiles therefore need not add across horizons; +1 is exactly the anchor translation. Positive increments make cumulative quantiles non-decreasing.',
        '## Retrospective calibration and withheld endpoint',
        f"Calibration origins are Saturdays `{a['calibration']['origins'][0]}` through `{a['calibration']['origins'][-1]}`, seven days apart. They use the current matching eight-day bridge and three seven-day intervals. Each origin fit reads only observations dated on or before that origin; exact observed target endpoints no later than **{a['calibration']['target_limit']}** enter scale selection. **{a['calibration']['holdout_endpoint']}**, the latest observed Sunday, is withheld. October 25 cannot serve as a holdout because no observation is supplied.",
        'For each candidate scale use identical Gaussian draws within each metric/origin. Calculate `IS = hi−lo + 2/alpha*max(lo−y,0) + 2/alpha*max(y−hi,0)`, alpha = 1−coverage; `WIS = [0.5*abs(y−median) + sum(alpha/2*IS)]/9.5` over nine intervals. Normalize each score by that origin’s latest weekly addition, average across available new/cumulative targets, and select the lowest score among scales passing pooled 50%, 80%, 90% coverage floors. Stop rather than issue if none pass.',
        table(['Metric', 'Scale', 'Targets', '50% coverage', '80% coverage', '90% coverage', 'Normalized WIS', 'Pass'],
              [[m, ('**'+str(c['scale'])+'**') if c['scale'] == a['calibration']['metrics'][m]['selected_scale'] else c['scale'], c['n'],
                f"{c['coverage']['50']:.1%}", f"{c['coverage']['80']:.1%}", f"{c['coverage']['90']:.1%}", f"{c['normalized_wis']:.6f}", c['passes']]
               for m in METRICS for c in a['calibration']['metrics'][m]['candidates']])])
    for m in METRICS:
        cal = a['calibration']['metrics'][m]
        selected = next(c for c in cal['candidates'] if c['scale'] == cal['selected_scale'])
        out.append(f"{m.capitalize()}: selected-scale pooled coverage for central 10%, 20%, …, 90% is " + ', '.join(f'{v:.1%}' for v in selected['coverage'].values()) + '. By-horizon diagnostics (new and cumulative pooled) follow.')
        out.append(table(['Horizon', 'Targets', '50% coverage', '80% coverage', '90% coverage'],
                         [[h, v['n']]+[f"{v['coverage'][str(c)]:.1%}" for c in [50, 80, 90]] for h, v in cal['by_horizon'].items()]))
    out.extend([
        'These are in-sample calibration checks, with dependent overlapping forecasts and paired new/cumulative targets. Effective sample size is much smaller than the target count. One scale per metric avoids fitting nine separate coverage levels, but cannot guarantee calibration at each horizon or central interval. Method-family selection was informed by prior work, so the following held-out diagnostic is independent of scale fitting, not of every modeling judgment.',
        table(['Metric', 'Held-out bridge', 'Observed new', 'Median', 'Central 50%', 'Central 90%', 'WIS'],
              [[m, r['origin']+' → '+r['target'], r['observed'], r['quantiles'][9], f"{r['quantiles'][4]}–{r['quantiles'][14]}",
                f"{r['quantiles'][0]}–{r['quantiles'][18]}", f"{r['wis']:.3f}"] for m in METRICS for r in a['calibration']['metrics'][m]['holdout'] if r['type'] == 'new']),
        '## Mounted prior comparison',
        'The October 20 forecast targeted October 25, November 1, November 8 and November 15. Only October 25 has passed, but it has no observed endpoint in the frozen series. Exact forecast error, WIS and coverage are therefore **not scoreable**; October 24 is not substituted for October 25. The following partial counts are from the repository series and are lower bounds on October 25 under the no-downward-revision assumption:',
        table(['Metric', 'Type', 'Prior target', 'Partial date', 'Partial count', 'Prior median', 'Partial minus median', 'Prior central 50%', 'Prior central 90%'],
              [[r['metric'], r['type'], r['target'], r.get('latest_partial_date', 'resolved'), r.get('partial_count', r.get('observed')),
                r['prior_median'], r.get('partial_minus_prior_median', r.get('error')), f"{r['prior_lo50']}–{r['prior_hi50']}",
                f"{r['prior_lo90']}–{r['prior_hi90']}"] for r in a['previous']['comparisons']]),
        'Partial additions from October 18 to October 24 are `9964−9552 = 412` cases and `4841−4602 = 239` deaths. Deaths already exceed the prior full-interval median of 220 by 19; cases are still below the prior 486 median with one reporting day unobserved. This suggests upward pressure for deaths, but does not establish calibrated error or interval coverage at the target. This run responds through the updated death rate and positive trend, not an extra bias multiplier. Changes from the prior are the new anchor, updated case/death trends, eight-day bridge, matching Saturday calibration origins, and refitted scales. No exact resolved prior target is available to justify narrowing uncertainty or estimating systematic bias.',
        '## Forecast results',
        table(['Sunday', 'Metric', 'New median', 'New central 90%', 'Cumulative median', 'Cumulative central 90%'],
              [[a['targets'][h], m, next(r for r in a['rows'] if r['metric']==m and r['type']=='new' and r['horizon']==f'+{h+1}')['median'],
                str(next(r for r in a['rows'] if r['metric']==m and r['type']=='new' and r['horizon']==f'+{h+1}')['lo90'])+'–'+str(next(r for r in a['rows'] if r['metric']==m and r['type']=='new' and r['horizon']==f'+{h+1}')['hi90']),
                next(r for r in a['rows'] if r['metric']==m and r['type']=='cumulative' and r['horizon']==f'+{h+1}')['median'],
                str(next(r for r in a['rows'] if r['metric']==m and r['type']=='cumulative' and r['horizon']==f'+{h+1}')['lo90'])+'–'+str(next(r for r in a['rows'] if r['metric']==m and r['type']=='cumulative' and r['horizon']==f'+{h+1}')['hi90'])]
               for m in METRICS for h in range(4)])])
    for m in METRICS:
        n = [r for r in a['rows'] if r['metric'] == m and r['type'] == 'new']
        c = [r for r in a['rows'] if r['metric'] == m and r['type'] == 'cumulative']
        out.append(f"{m.capitalize()}: central 90% widths are `{[r['hi90']-r['lo90'] for r in n]}` for new and `{[r['hi90']-r['lo90'] for r in c]}` for cumulative. Sum of new medians is `{sum(r['median'] for r in n)}`; +4 cumulative median minus anchor is `{c[-1]['median']-a['anchors'][m]}`. The difference follows from quantiling after pathwise sums.")
    out.extend([
        'The eight-day bridge has greater exposure than the later weekly increments, so a lower +2 new median than +1 would not indicate falling daily rates. Its reporting-noise component scales with the interval length. Uncertainty then grows with shared growth error and persistent future deviations, and cumulative uncertainty retains all prior increments. The spread is about reported counts: no under-ascertainment correction or forecast of unreported infections is made. Downward cumulative revisions are outside the nonnegative-increment model.',
        '## Named judgments and reproduction',
        table(['Parameter', 'Value', 'Basis'], [[k, '`'+json.dumps(v)+'`', BASES[k]] for k, v in PARAMS.items()]),
        f"The complete calculation, reasoning renderer and structural validator are in [reasoning/code/2026-10-27_numbers_forecast.py](code/2026-10-27_numbers_forecast.py), using only Python’s standard library. The [audit JSON](code/{audit_path.name}) records parameters, input and code SHA-256 hashes, fitted centers, all selected-scale calibration targets/quantiles, coverage diagnostics, holdout results, prior comparison and every output row. All CSV values are generated; none are typed as forecasts.",
        'Seeds are `seed + calibration_seed_offset + metric_index*calibration_metric_seed_stride + origin_index` for calibration, `seed + holdout_seed_offset + metric_index` for holdout, and `seed + final_seed_offset` for the paired final simulation. Quantiles use exact integer order-statistic indices. Code files have ordinary non-executable permissions.',
        f"```bash\npython reasoning/code/2026-10-27_numbers_forecast.py --check {csv_path.relative_to(ROOT)}\n```",
        'Without `--check`, the script writes CSV, Markdown and audit using the next free common `_vN` suffix. `--check` recomputes all values and compares every CSV field without writing forecast artifacts.',
        '**Self-check: PASS.** Exactly 16 unique DRC metric × type × horizon rows; exact requested header; Sundays strictly after the runtime date; eight-day +1 bridge and seven-day later increments; nonnegative integer and ordered quantiles; cumulative quantiles at least the anchor and non-decreasing; +1 quantiles exactly anchor plus new quantiles. Path arithmetic and cumulative deaths ≤ cases are checked during simulation. Source and cutoff limitations are documented above.',
    ])
    return '\n\n'.join(out)+'\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    context, series, anchor, anchors, targets, days = load()
    fits = {m: fit(series[m], anchor, days) for m in METRICS}
    calibration = calibrate(series, anchor, days)
    pred, guard = joint(fits, anchors, calibration)
    rows = make_rows(context, anchor, targets, days, pred)
    validate(rows, anchors, context, anchor, targets, days)
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=HEADER, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    if args.check:
        with args.check.open(newline='') as fh:
            actual = list(csv.DictReader(fh))
        expected = list(csv.DictReader(io.StringIO(buf.getvalue())))
        assert actual == expected, 'CSV differs from deterministic recomputation'
        print('PASS: all 16 rows, all 19 quantiles and all metadata reproduce exactly; structural and path checks pass.')
        return
    fdate = context['forecast_date']
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        csv_path = ROOT/f'forecasts/numbers/{fdate}_full{suffix}.csv'
        md_path = ROOT/f'reasoning/{fdate}_numbers-forecast-full{suffix}.md'
        audit_path = ROOT/f'reasoning/code/{fdate}_numbers_forecast_audit{suffix}.json'
        if not any(p.exists() for p in [csv_path, md_path, audit_path]):
            break
        version += 1
    audit = dict(context=context, anchor_date=str(anchor), anchors=anchors, targets=list(map(str, targets)), days=days,
                 params=PARAMS, parameter_bases=BASES, fits=fits, calibration=calibration, guard_activations=guard,
                 previous=previous(series, iso(fdate)), rows=rows,
                 hashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE, Path(__file__), ROOT/'run-context.json', ROOT/'bundle-metadata.json', ROOT/'data/processed/DRC_numerical_data_daily_metadata.json', ROOT/'prior_forecasts/numbers/2026-10-20_full.csv', ROOT/'reasoning/2026-10-20_numbers-forecast-full.md']})
    md_text = render(audit, csv_path, audit_path)
    for p, value in [(csv_path, buf.getvalue()), (md_path, md_text), (audit_path, json.dumps(audit, indent=2)+'\n')]:
        with p.open('x') as fh:
            fh.write(value)
    print(json.dumps(dict(csv=str(csv_path.relative_to(ROOT)), reasoning=str(md_path.relative_to(ROOT)),
                          anchor=str(anchor), values=anchors, scales={m: calibration['metrics'][m]['selected_scale'] for m in METRICS},
                          guard_activations=guard, checks='PASS'), indent=2))


if __name__ == '__main__':
    main()
