"""Reported confirmed DRC counts only; Python standard library, no web I/O.

Run from the repository root. --check CSV recomputes and verifies without writing.
Every stochastic/structural judgment is declared in PARAMETERS and explained in BASIS.
"""
import argparse
import csv
import hashlib
import json
import math
import random
import statistics
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
META = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
METRICS = ('cases', 'deaths')
COLS = {m: 'national_cumulative_confirmed_' + m for m in METRICS}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QCOLS
PARAMETERS = {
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
    'calibration_scale_grid': [1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4],
    'coverage_floors': {'50': 0.50, '80': 0.80, '90': 0.90},
    'calibration_paths': 8000,
    'final_paths': 120000,
    'seed': 20261117,
    'missing_count_policy': 'exact_endpoints_only',
    'rounding': 'floor(x+0.5)',
    'quantile_method': 'inverse_empirical_CDF',
    'death_case_guard': 'cumulative_deaths_le_cumulative_cases',
}
BASIS = {
    'weekly_window_days': 'Weekly aggregation reduces reporting-day noise.',
    'trend_lookback_weeks': 'Three recent disjoint weeks, retained from prior specification.',
    'trend_shrinkage': 'Regularize the short trend toward zero; retained, not estimated biologically.',
    'trend_half_life_weeks': 'Statistical damping retained from prior; does not impose a future reversal.',
    'last_week_center_offset_days': 'Center of the seven discrete days ending at the anchor.',
    'daily_variation_lookback_days': 'Four reporting cycles, using only exact consecutive-day pairs.',
    'weekly_report_log_sd_floor': 'Retained floor for aggregate reporting instability; calibrated with overall scale.',
    'level_log_sd': 'Retained persistent level uncertainty; overall scale is recalibrated.',
    'weekly_growth_log_sd': 'Retained persistent trend uncertainty; overall scale is recalibrated.',
    'process_log_sd_per_sqrt_week': 'Retained accumulating forecast deviations; overall scale is recalibrated.',
    'case_death_gaussian_correlation': 'Judgment about shared national reporting conditions, not a fatality ratio; not identifiable from these data.',
    'explicit_intervention_log_adjustment_per_week': 'No separately identifiable additional national intervention effect size or timing.',
    'prior_error_log_adjustment': 'No resolved mounted-prior Sunday endpoint; no bias fit from a partial observation.',
    'under_ascertainment_multiplier': 'Reported confirmed counts only.',
    'backlog_or_right_edge_adjustment': 'No identifiable size or timing of a separate reporting correction.',
    'calibration_first_origin': 'Retained recent-era start; fitting window begins after the July discontinuity.',
    'calibration_origin_stride_days': 'Saturday origins match the current anchor weekday.',
    'holdout_endpoint_weeks': 'Reserve the latest observed Sunday from scale selection.',
    'calibration_scale_grid': 'Retained range of multiplicative uncertainty scales.',
    'coverage_floors': 'Coverage guard before choosing minimum normalized WIS; not a guarantee of future calibration.',
    'calibration_paths': 'Common random draws across scales reduce simulation noise in selection.',
    'final_paths': 'Monte Carlo size for all four intervals jointly.',
    'seed': 'Fixed reproducibility seed based on forecast date.',
    'missing_count_policy': 'No zero substitution, interpolation, or imputed Sunday outcomes.',
    'rounding': 'Nearest integer for a continuous aggregate-count predictive model.',
    'quantile_method': 'Order statistic ceil(p*N)-1; preserves exact anchor translation.',
    'death_case_guard': 'Logical cumulative constraint, applied to each simulated path.',
}
P = PARAMETERS
DAY = timedelta(days=1)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_data(cutoff):
    series = {m: {} for m in METRICS}
    with INPUT.open() as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        d = date.fromisoformat(row['date'])
        if row['nom'] != 'DRC' or d > cutoff:
            continue
        for m in METRICS:
            if row[COLS[m]].strip():
                assert d not in series[m], 'Duplicate dated metric'
                series[m][d] = int(row[COLS[m]])
    anchor = max(set(series['cases']) | set(series['deaths']))
    # Current contract permits different last-observed dates. This fit requires
    # exact common weekly endpoints and deliberately fails rather than imputing.
    for m in METRICS:
        assert anchor in series[m], 'Missing anchor metric: requires explicit stale-metric model'
        values = [series[m][d] for d in sorted(series[m])]
        assert all(v >= 0 for v in values)
        assert all(b >= a for a, b in zip(values, values[1:])), 'Revision needs explicit handling'
    return series, anchor


def fit(series, origin):
    ds = [origin - timedelta(days=P['weekly_window_days'] * j)
          for j in range(P['trend_lookback_weeks'], -1, -1)]
    vals = [series[d] for d in ds]
    inc = [b-a for a, b in zip(vals, vals[1:])]
    assert min(inc) > 0, 'Log-trend fit requires positive weekly additions'
    rate = inc[-1] / P['weekly_window_days']
    growth = P['trend_shrinkage'] * math.log(inc[-1]/inc[0]) / (len(inc)-1)
    daily = [series[d]-series[d-DAY] for d in sorted(series)
             if origin-timedelta(days=P['daily_variation_lookback_days']) < d <= origin and d-DAY in series]
    assert len(daily) > 1 and statistics.mean(daily) > 0
    cv = statistics.stdev(daily)/statistics.mean(daily)
    sd = max(P['weekly_report_log_sd_floor'], math.sqrt(math.log1p(cv*cv/P['weekly_window_days'])))
    return dict(endpoint_dates=[str(d) for d in ds], endpoint_values=vals,
                weekly_additions=inc, rate=rate, growth=growth, daily_cv=cv,
                daily_pairs=len(daily), report_log_sd=sd)


def exposure(t):
    decay = math.log(2)/P['trend_half_life_weeks']
    return P['last_week_center_offset_days']/7 + (1-math.exp(-decay*t/7))/decay


def geometry(offsets):
    starts = [0] + offsets[:-1]
    lengths = [b-a for a,b in zip(starts, offsets)]
    midpoints = [(a+1+b)/2 for a,b in zip(starts, offsets)]
    return starts, lengths, midpoints


def centers(fitted, offsets):
    starts, _, _ = geometry(offsets)
    return [sum(fitted['rate']*math.exp(fitted['growth']*exposure(t)
                + P['explicit_intervention_log_adjustment_per_week']*t/7
                + P['prior_error_log_adjustment'])
                for t in range(a+1,b+1)) * P['under_ascertainment_multiplier']
                + P['backlog_or_right_edge_adjustment'] for a,b in zip(starts,offsets)]


def draws(n, offsets, seed):
    rng = random.Random(seed)
    _, lengths, mid = geometry(offsets)
    result = []
    rho = P['case_death_gaussian_correlation']
    for _ in range(n):
        zc = [rng.gauss(0,1) for _ in range(10)]
        zd = [rho*z+math.sqrt(1-rho*rho)*rng.gauss(0,1) for z in zc]
        pair = []
        for z in (zc,zd):
            walk = 0.0
            prev = 0.0
            comp = []
            for h in range(4):
                walk += math.sqrt((mid[h]-prev)/7)*z[2+h]
                prev = mid[h]
                core = (P['level_log_sd']*z[0] + P['weekly_growth_log_sd']*exposure(mid[h])*z[1]
                        + P['process_log_sd_per_sqrt_week']*walk)
                reporting = math.sqrt(7/lengths[h])*z[6+h]
                comp.append((core,reporting))
            pair.append(comp)
        result.append(pair)
    return result


def simulate(fits, anchors, offsets, scales, noise):
    means = {m: centers(fits[m], offsets) for m in METRICS}
    samples = {m: {kind: [[] for _ in range(4)] for kind in ('new','cumulative')} for m in METRICS}
    guards = 0
    for pair in noise:
        totals = dict(anchors)
        for h in range(4):
            for j,m in enumerate(METRICS):
                core, reporting = pair[j][h]
                logshock = scales[m]*(core+fits[m]['report_log_sd']*reporting)
                v = math.floor(means[m][h]*math.exp(logshock)+0.5)
                if m == 'deaths' and totals[m]+v > totals['cases']:
                    guards += 1
                    v = max(0,totals['cases']-totals[m])
                previous = totals[m]
                totals[m] += v
                assert totals[m] == previous+v and v >= 0
                samples[m]['new'][h].append(v)
                samples[m]['cumulative'][h].append(totals[m])
            assert totals['deaths'] <= totals['cases']
    return samples, guards


def quantiles(values):
    values = sorted(values)
    n = len(values)
    return [values[(k*n+19)//20-1] for k in range(1,20)]


def qdict(samples):
    return {m: {kind: [quantiles(v) for v in hs] for kind,hs in kinds.items()} for m,kinds in samples.items()}


def score(y,q):
    total = 0.5*abs(y-q[9])
    for c in range(10,100,10):
        a = 1-c/100
        lo,hi = q[9-c//10],q[9+c//10]
        total += a/2*(hi-lo+2/a*max(lo-y,0)+2/a*max(y-hi,0))
    return total/9.5


def summarize(records):
    n = len(records)
    return dict(n=n, coverage={str(c): sum(r['q'][9-c//10] <= r['observed'] <= r['q'][9+c//10]
                 for r in records)/n for c in range(10,100,10)},
                normalized_wis=statistics.mean(r['wis']/r['normalizer'] for r in records))


def calibrate(series, anchor, offsets):
    sundays = sorted(d for d in set(series['cases']) & set(series['deaths']) if d.weekday()==6)
    holdout = sundays[-P['holdout_endpoint_weeks']]
    origin = date.fromisoformat(P['calibration_first_origin'])
    records = {str(s): {m: [] for m in METRICS} for s in P['calibration_scale_grid']}
    skipped = []
    while origin+timedelta(days=offsets[0]) <= holdout:
        try:
            fits = {m: fit(series[m],origin) for m in METRICS}
        except KeyError:
            skipped.append(str(origin))
            origin += timedelta(days=P['calibration_origin_stride_days'])
            continue
        anchors = {m: series[m][origin] for m in METRICS}
        noise = draws(P['calibration_paths'],offsets,P['seed']+origin.toordinal())
        for scale in P['calibration_scale_grid']:
            samples,_ = simulate(fits,anchors,offsets,{m:scale for m in METRICS},noise)
            qs = qdict(samples)
            for m in METRICS:
                for h,off in enumerate(offsets):
                    target = origin+timedelta(days=off)
                    prev = origin if h==0 else origin+timedelta(days=offsets[h-1])
                    if target > holdout or target not in series[m]:
                        continue
                    for kind in ('new','cumulative'):
                        if kind=='new' and prev not in series[m]:
                            continue
                        y = series[m][target]-(series[m][prev] if kind=='new' else 0)
                        q = qs[m][kind][h]
                        records[str(scale)][m].append(dict(origin=str(origin), target=str(target), horizon=h+1,
                            type=kind, observed=y, q=q, wis=score(y,q), normalizer=fits[m]['weekly_additions'][-1],
                            split='holdout' if target>=holdout else 'train'))
        origin += timedelta(days=P['calibration_origin_stride_days'])
    selected, summary, details = {}, {}, {}
    for m in METRICS:
        summary[m] = []
        for s in P['calibration_scale_grid']:
            train = [r for r in records[str(s)][m] if r['split']=='train']
            result = dict(scale=s, **summarize(train))
            result['passes'] = all(result['coverage'][c]>=floor for c,floor in P['coverage_floors'].items())
            summary[m].append(result)
        eligible = [x for x in summary[m] if x['passes']]
        chosen = min(eligible,key=lambda x:(x['normalized_wis'],x['scale'])) if eligible else summary[m][-1]
        selected[m] = chosen['scale']
        details[m] = records[str(chosen['scale'])][m]
    return dict(holdout_endpoint=str(holdout),train_target_end=str(holdout-timedelta(days=7)),
                selected=selected, candidates=summary, selected_records=details,
                skipped_origins=skipped)


def prior_comparison(series, forecast_date, anchor):
    files = sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv'))
    result = []
    for path in files:
        for row in csv.DictReader(path.open()):
            target = date.fromisoformat(row['horizon_date'])
            if target >= forecast_date:
                continue
            m, kind = row['metric'],row['type']
            previous = date.fromisoformat(row['anchor_date']) if row['horizon']=='+1' else target-timedelta(days=7)
            obsdate = max(d for d in series[m] if d<=target)
            if obsdate < previous:
                continue
            observed = series[m][obsdate] - (series[m][previous] if kind=='new' else 0)
            q = [int(row[c]) for c in QCOLS]
            resolved = obsdate==target
            result.append(dict(file=str(path.relative_to(ROOT)),metric=m,type=kind,target=str(target),
                observed_date=str(obsdate),resolved=resolved,observed=observed,median=q[9],
                difference=observed-q[9],q=q,wis=score(observed,q) if resolved else None))
    return result


def validate(rows, anchor, anchors, forecast_date, horizons):
    assert len(rows)==16
    assert len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
    lookup = {(r['metric'],r['type'],r['horizon']):r for r in rows}
    for r in rows:
        assert list(r)==HEADER
        assert r['country']=='DRC' and r['metric'] in METRICS and r['type'] in ('new','cumulative')
        h=int(r['horizon'][1:])-1
        assert r['horizon']==f'+{h+1}' and 0<=h<4
        assert r['forecast_date']==str(forecast_date) and r['anchor_date']==str(anchor)
        assert r['horizon_date']==str(horizons[h]) and horizons[h].weekday()==6 and horizons[h]>forecast_date
        assert r['days_from_anchor']==(horizons[h]-anchor).days
        q=[r[c] for c in QCOLS]
        assert all(type(v) is int and v>=0 for v in q) and q==sorted(q)
        if r['type']=='cumulative':
            assert all(v>=anchors[r['metric']] for v in q)
            for c in QCOLS:
                if h==0:
                    assert r[c]==anchors[r['metric']]+lookup[(r['metric'],'new','+1')][c]
                else:
                    assert r[c]>=lookup[(r['metric'],'cumulative',f'+{h}')][c]
    assert all((b-a).days==7 for a,b in zip(horizons,horizons[1:]))


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(map(str,r))+' |' for r in rows])


def report(audit, csvpath, auditpath):
    a=audit
    rows=a['rows']
    lines=[f"# DRC reported confirmed-count forecast — {a['forecast_date']}", '',
        f"Forecast date: **{a['forecast_date']}**. Information cutoff: **{a['issue_time_utc']}**. "
        f"Anchor: **{a['anchor_date']}: {a['anchors']['cases']:,} confirmed cases and {a['anchors']['deaths']:,} confirmed deaths**. Both metrics are reported on the anchor date.", '',
        f"CSV: [{csvpath.name}](../{csvpath.relative_to(ROOT)}). This artifact forecasts population-level reported confirmed counts only.", '',
        '## Evidence and cutoff', '',
        'The sole current-outbreak count source is [the frozen national CSV](../data/processed/DRC_numerical_data_daily.csv), '
        'columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. '
        'The runtime and bundle metadata establish the frozen issue time. Rows after its UTC date are excluded. '
        'There are no row-level publication timestamps, so intraday publication cannot be independently audited. '
        'The supplied vintage is accepted under the pipeline contract. Metadata has an obsolete July `checked_at` timestamp despite November entries; it is not a publication cutoff.', '',
        'The newest mounted prior is [November 10 reasoning](2026-11-10_numbers-forecast-full.md) and '
        '[November 10 CSV](../prior_forecasts/numbers/2026-11-10_full.csv). No prior executable is mounted. '
        'The code independently implements the prior statistical specification, refits it, and recalibrates uncertainty; no prior forecast quantiles are used as predictions.', '',
        'Anchor provenance in [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json): '
        '[INSP report 184, dated November 14, 2026](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). '
        'That URL is recorded provenance only and was not fetched. All disagreements below come from the in-repository metadata; the national series always wins.', '',
        table(['Date','Metric','GitHub value','Parser value','Retained series'],a['conflicts']), '',
        'Web research was restricted to statistical forecasting methods. Access date: 2026-11-17; only pre-cutoff methodological findings are used. '
        'No web current-outbreak counts, operational biological material, or clinical implementation details enter this work.', '',
        '- [Hyndman & Athanasopoulos, Forecasting: Principles and Practice, 3rd edition (2021)](https://otexts.com/fpp3/exponential-smoothing.html): '
        'supports damping extrapolated trends. The specific damping and uncertainty parameters are judgments documented below, not estimates from the book.',
        '- [Bracher et al., Evaluating epidemic forecasts in an interval format (2021-02-12)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618): '
        'supports weighted interval scoring and empirical coverage assessment.', '',
        'The prior reasoning records September qualitative response context, but it is old and was not independently refreshed here; it is not treated as evidence of November intervention effects. '
        'The available national counts do not identify a separate pharmaceutical or other intervention effect size or implementation date within this window. '
        'Any realized aggregate response effects can already be reflected in the reported trend. Setting `explicit_intervention_log_adjustment_per_week=0` '
        'means no identifiable extra adjustment, not exclusion of possible effects or a claim that interventions do not work. No causal turning point is imposed.', '',
        '## Frame and recent dynamics', '',
        table(['Horizon','Sunday','Days from anchor','New interval, inclusive'],
              [[f'+{h+1}',d,off,f"{date.fromisoformat(a['anchor_date'])+timedelta(days=(0 if h==0 else a['offsets'][h-1])+1)} to {d} ({a['lengths'][h]} days)"]
               for h,(d,off) in enumerate(zip(a['horizons'],a['offsets']))]), '',
        table(['Date','Cumulative cases','Weekly case addition','Cumulative deaths','Weekly death addition'],
              [[d,a['fits']['cases']['endpoint_values'][j], '—' if j==0 else a['fits']['cases']['weekly_additions'][j-1],
                a['fits']['deaths']['endpoint_values'][j], '—' if j==0 else a['fits']['deaths']['weekly_additions'][j-1]]
               for j,d in enumerate(a['fits']['cases']['endpoint_dates'])]), '']
    for m in METRICS:
        f=a['fits'][m]; w=f['weekly_additions']
        lines += [f"**{m.title()}.** Weekly changes are {w[1]}/{w[0]}−1 = {100*(w[1]/w[0]-1):.2f}% and "
                  f"{w[2]}/{w[1]}−1 = {100*(w[2]/w[1]-1):.2f}%. Starting daily rate r = {w[-1]}/7 = {f['rate']:.8f}. "
                  f"Weekly log trend g = 0.75 × log({w[-1]}/{w[0]})/2 = {f['growth']:.8f}; exp(g) = {math.exp(f['growth']):.6f}. "
                  f"Daily CV = {f['daily_cv']:.6f} from {f['daily_pairs']} consecutive-day pairs; reporting log SD = {f['report_log_sd']:.6f}.", '']
    lines += [f"Cumulative death/case reporting ratio = {a['anchors']['deaths']}/{a['anchors']['cases']} = "
              f"{100*a['anchors']['deaths']/a['anchors']['cases']:.2f}%; latest weekly addition ratio = "
              f"{a['fits']['deaths']['weekly_additions'][-1]}/{a['fits']['cases']['weekly_additions'][-1]} = "
              f"{100*a['fits']['deaths']['weekly_additions'][-1]/a['fits']['cases']['weekly_additions'][-1]:.2f}%. "
              'These are reporting ratios, not cohort fatality estimates. Deaths use their own fitted rate and trend; no fixed fatality multiplier or biological delay is imposed.', '',
        'The latest week shows essentially flat cases and a rebound in reported deaths. The three-week contrast remains mildly negative for both metrics, '
        'so the central extrapolation declines gently and damps toward a stable rate. This does not assert an uninterrupted observed decline or a future national turning point. '
        'The death starting rate is raised to reflect the rebound rather than carrying forward the prior lower death projection.', '',
        'Missing dates and blank confirmed-count cells are not zeros. Weekly endpoint differences retain multi-day reported totals without inventing daily reports. '
        'November 2 is absent; October 7–8 confirmed values are blank. No large confirmed-count jump is evident in the current fitting window. '
        'Earlier reporting jumps motivate fitting recent weeks and retaining uncertainty. Aggregate counts cannot separate backlogs, changing surveillance coverage, '
        'right-edge incompleteness, reporting delays, and incidence changes. No numerical backlog correction is identifiable. The eight-day first interval includes '
        'unobserved time after the anchor. Forecast nonnegative increments exclude downward revisions, as required by the output contract.', '',
        '## Joint predictive distribution', '',
        'For each metric independently fit r, g, and s_report above, then use coupled Gaussian draws across metrics. For days t after the anchor:', '',
        '```text\nlambda = log(2) / trend_half_life_weeks\nA(t) = 3/7 + (1-exp(-lambda*t/7))/lambda\n'
        'M[h] = sum over days t in interval h of r*exp(g*A(t) + delta*t/7 + bias)\n'
        'delta = explicit_intervention_log_adjustment_per_week = 0\nbias = prior_error_log_adjustment = 0\n'
        's_report = max(0.10, sqrt(log(1 + daily_CV^2/7)))\n'
        'B[0] = 0 at time 0\nB[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)\n'
        'shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]\n'
        '           + s_report*sqrt(7/L[h])*E[h]\n'
        'new[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)\n'
        'cumulative[h] = anchor + sum(new[1:h])\n```', '',
        'Normal(0,v) denotes variance v. Interval lengths L = [8,7,7,7] and midpoints u = [4.5,12,19,26] days. '
        'This is a rounded continuous lognormal model for large aggregate reported counts; no separate Poisson term is added. '
        'Level and trend draws persist across all four horizons; the Gaussian process walk accumulates; reporting draws are independent across intervals. '
        'Matching case/death components have correlation 0.60, using Z_death = 0.60 Z_case + sqrt(1−0.60²) Z_independent. '
        'Thus both metrics have distinct marginals but share reporting/path conditions. This correlation is an explicit judgment, not an estimated fatality relationship.', '',
        table(['Metric','M1','M2','M3','M4','Selected uncertainty scale'],
              [[m]+[f'{v:.6f}' for v in a['centers'][m]]+[a['calibration']['selected'][m]] for m in METRICS]), '',
        f"{P['final_paths']:,} joint paths are simulated. A cumulative deaths ≤ cases guard activated {a['guard_activations']} times "
        f"out of {4*P['final_paths']:,} path-intervals. Each path is checked for nonnegative increments and exact cumulative arithmetic. "
        'Each marginal quantile is the integer order statistic ceil(k*N/20)−1 for k=1,…,19, corresponding to the 5th,…,95th percentiles. '
        'Cumulative samples are summed before quantiling. Only +1 cumulative quantiles equal anchor plus the matching new quantiles.', '',
        '## Retrospective uncertainty calibration', '',
        f"Saturday origins start {P['calibration_first_origin']}; all fits use only observations dated at or before their origin. "
        f"Each hindcast has the same 8/7/7/7-day pattern. Exact training endpoints run through {a['calibration']['train_target_end']}; "
        f"{a['calibration']['holdout_endpoint']} is held out from scale selection. New and cumulative outcomes both enter. "
        'Missing endpoints are skipped. This uses the current data vintage, not reconstructed historical publication vintages; '
        'overlapping windows, correlated metrics/types, and later revisions limit any calibration claim.', '',
        '```text\nalpha = 1 - central_interval/100\nIS = hi-lo + (2/alpha)*max(lo-y,0) + (2/alpha)*max(y-hi,0)\n'
        'WIS = [0.5*abs(y-median) + sum((alpha/2)*IS for central=10,...,90)] / 9.5\n'
        'normalized_WIS = WIS / latest weekly reported addition at that origin\n```', '',
        'For each metric, select minimum mean normalized WIS among grid scales meeting pooled 50%, 80%, and 90% coverage floors. '
        'If none meets the floors, use the widest scale and disclose the failure. Other substantive parameters are retained from the prior method. '
        'Coverage for all nine levels is reported below; the small dependent sample cannot establish nominal coverage at every horizon.', '',
        table(['Metric','Scale','Targets','50% coverage','80% coverage','90% coverage','Normalized WIS','Pass'],
            [[m,x['scale'],x['n']]+[f"{100*x['coverage'][str(c)]:.1f}%" for c in (50,80,90)]+[f"{x['normalized_wis']:.6f}",x['passes']]
             for m in METRICS for x in a['calibration']['candidates'][m]]), '']
    for m in METRICS:
        rec=a['calibration']['selected_records'][m]
        train=[r for r in rec if r['split']=='train']
        summ=summarize(train)
        lines += [f"Selected-scale {m} coverage for central 10%,20%,…,90%: "+', '.join(f"{100*summ['coverage'][str(c)]:.1f}%" for c in range(10,100,10))+'.', '']
        if not any(x['passes'] for x in a['calibration']['candidates'][m]):
            lines += [f'**No uncertainty candidate met the coverage floors for {m}; widest scale used.**','']
    lines += [table(['Metric','Horizon','Targets','50% coverage','80% coverage','90% coverage'],
              [[m,f'+{h}',s['n']]+[f"{100*s['coverage'][str(c)]:.1f}%" for c in (50,80,90)]
               for m in METRICS for h in range(1,5)
               for s in [summarize([r for r in a['calibration']['selected_records'][m] if r['split']=='train' and r['horizon']==h])]]), '',
        'Held-out endpoint outcomes (all available origins and horizons; neither independent of each other nor a large validation sample):', '',
        table(['Metric','Origin','Horizon','Type','Observed','Median','Central 90%','WIS'],
              [[m,r['origin'],f"+{r['horizon']}",r['type'],r['observed'],r['q'][9],f"{r['q'][0]}–{r['q'][18]}",f"{r['wis']:.3f}"]
               for m in METRICS for r in a['calibration']['selected_records'][m] if r['split']=='holdout']), '',
        '## Mounted prior comparison and changes', '',
        'The prior November 10 forecast first targets November 15. That target has elapsed, but the frozen series ends November 14. '
        'The table gives partial progress only, with one day missing; no WIS or endpoint coverage is claimed for these unresolved targets.', '',
        table(['Metric','Type','Prior target','Observation date','Resolved','Observed so far','Prior median','Partial difference','Prior 50%','Prior 90%'],
            [[r['metric'],r['type'],r['target'],r['observed_date'],r['resolved'],r['observed'],r['median'],r['difference'],
              f"{r['q'][4]}–{r['q'][14]}",f"{r['q'][0]}–{r['q'][18]}"] for r in a['prior_comparison']]), '',
        'Cases so far remain below the prior median, while deaths already exceed it before the missing final day. '
        'This is consistent with updating the death rate upward, but cannot identify a systematic endpoint bias. '
        'Compared with the prior fit, weekly cases move from 453 to 456 and deaths from 220 to 245, all rederived from the national CSV. '
        'The three-week death decline is now much milder. The anchor advances by seven days; calibration includes newly resolved endpoints, '
        'and the holdout moves from November 1 to November 8. No ad hoc prior-error adjustment is applied. '
        f"Reselected scales are {a['calibration']['selected']['cases']} for cases and {a['calibration']['selected']['deaths']} for deaths "
        '(prior: 1.5 and 1.25 respectively). Seed and simulation implementation are new; substantive model structure is retained.', '',
        '## Forecast results', '',
        table(['Sunday','Metric','New median','New central 90%','Cumulative median','Cumulative central 90%'],
            [[n['horizon_date'],m,n['median'],f"{n['lo90']}–{n['hi90']}",c['median'],f"{c['lo90']}–{c['hi90']}"]
             for m in METRICS for h in range(1,5)
             for n in [next(r for r in rows if r['metric']==m and r['type']=='new' and r['horizon']==f'+{h}')]
             for c in [next(r for r in rows if r['metric']==m and r['type']=='cumulative' and r['horizon']==f'+{h}')]]), '']
    for m in METRICS:
        nr=[r for r in rows if r['metric']==m and r['type']=='new']
        cr=[r for r in rows if r['metric']==m and r['type']=='cumulative']
        lines += [f"{m.title()} central 90% widths: new {[r['hi90']-r['lo90'] for r in nr]}; "
                  f"cumulative {[r['hi90']-r['lo90'] for r in cr]}. New medians sum to {sum(r['median'] for r in nr)}, "
                  f"whereas +4 cumulative median minus anchor is {cr[-1]['median']-a['anchors'][m]}; marginal medians need not add.", '']
    lines += ['The first interval covers eight days, so its total is not directly comparable with later seven-day additions. '
        'Interval-specific reporting noise scales with sqrt(7/L); persistent level/trend uncertainty and the accumulating process walk '
        'broaden later new-count distributions. Cumulative intervals retain all earlier uncertainty and expand across horizons.', '',
        '## Named judgments and reproduction', '',
        table(['Parameter','Value','Basis'],[[k,f'`{json.dumps(v)}`',BASIS[k]] for k,v in P.items()]), '',
        'The aggregates are too thin to estimate intervention efficacy, changes in ascertainment, reporting-delay distributions, or death lag. '
        'No mechanistic quantities are filled in from biological or clinical materials. Historical coverage is limited evidence; '
        'these intervals are model-based and cannot guarantee nominal coverage under a structural reporting change.', '',
        f"Code: [reasoning/code/{Path(__file__).name}](code/{Path(__file__).name}). "
        f"Audit: [{auditpath.name}](code/{auditpath.name}); includes all parameters, input/code hashes, fits, scale candidates, "
        'selected-scale evaluation quantiles, prior comparison, and every CSV row. Python standard library only; no downloads are needed to reproduce.', '',
        '```bash',f'python reasoning/code/{Path(__file__).name} --check {csvpath.relative_to(ROOT)}','```','',
        '**Self-check: PASS.** Exact header; 16 unique rows; four correct future Sundays; nonnegative integer ordered quantiles; '
        '8-day bridge then three 7-day intervals; cumulative quantiles at least the anchor and nondecreasing across horizons; '
        'exact +1 quantile translation. Pathwise cumulative arithmetic and cumulative deaths ≤ cases are checked during simulation. '
        'A normal rerun chooses the next free shared `_vN` suffix for CSV, reasoning, and audit rather than overwriting.', '']
    return '\n'.join(lines)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',type=Path)
    args=parser.parse_args()
    runtime=json.loads((ROOT/'run-context.json').read_text())
    forecast_date=date.fromisoformat(runtime['forecast_date'])
    cutoff=datetime.fromisoformat(runtime['issue_time_utc'].replace('Z','+00:00'))
    assert str(forecast_date)=='2026-11-17' and runtime['issue_time_utc']=='2026-11-17T00:37:04Z'
    series,anchor=load_data(cutoff.date())
    first=forecast_date+DAY
    while first.weekday()!=6:
        first+=DAY
    horizons=[first+timedelta(days=7*h) for h in range(4)]
    offsets=[(d-anchor).days for d in horizons]
    fits={m:fit(series[m],anchor) for m in METRICS}
    anchors={m:series[m][anchor] for m in METRICS}
    calibration=calibrate(series,anchor,offsets)
    # Re-evaluate the holdout with the jointly selected marginal scales. Training
    # candidate simulations use equal scales; the guard is irrelevant in this run.
    for m in METRICS:
        for r in calibration['selected_records'][m]:
            if r['split']!='holdout':
                continue
            origin=date.fromisoformat(r['origin'])
            fs={k:fit(series[k],origin) for k in METRICS}
            aa={k:series[k][origin] for k in METRICS}
            ss,_=simulate(fs,aa,offsets,calibration['selected'],draws(P['calibration_paths'],offsets,P['seed']+origin.toordinal()))
            r['q']=quantiles(ss[m][r['type']][r['horizon']-1])
            r['wis']=score(r['observed'],r['q'])
    noise=draws(P['final_paths'],offsets,P['seed'])
    samples,guards=simulate(fits,anchors,offsets,calibration['selected'],noise)
    qs=qdict(samples)
    rows=[]
    for m in METRICS:
        for kind in ('new','cumulative'):
            for h in range(4):
                row=dict(forecast_date=str(forecast_date),anchor_date=str(anchor),days_from_anchor=offsets[h],
                    country='DRC',metric=m,type=kind,horizon=f'+{h+1}',horizon_date=str(horizons[h]))
                row.update(zip(QCOLS,qs[m][kind][h]))
                rows.append(row)
    validate(rows,anchor,anchors,forecast_date,horizons)
    if args.check:
        with args.check.open() as f:
            reader=csv.DictReader(f)
            assert reader.fieldnames==HEADER
            existing=list(reader)
        assert [{k:str(v) for k,v in r.items()} for r in rows]==existing, 'Reproduction mismatch'
        print('PASS: all structural checks and exact seeded CSV reproduction')
        return
    suffix=''
    version=1
    while True:
        csvpath=ROOT/f'forecasts/numbers/{forecast_date}_full{suffix}.csv'
        mdpath=ROOT/f'reasoning/{forecast_date}_numbers-forecast-full{suffix}.md'
        auditpath=ROOT/f'reasoning/code/{forecast_date}_numbers_forecast_audit{suffix}.json'
        if not any(p.exists() for p in (csvpath,mdpath,auditpath)):
            break
        version+=1
        suffix=f'_v{version}'
    metadata=json.loads(META.read_text())
    conflicts=[]
    for conflict in metadata.get('github_parser_conflicts',[]):
        for x in conflict['differences']:
            if x['column'] in COLS.values():
                m=next(m for m in METRICS if COLS[m]==x['column'])
                conflicts.append([conflict['date'],m,x['github_value'],x['parser_value'],series[m][date.fromisoformat(conflict['date'])]])
    inputs=[INPUT,META,ROOT/'run-context.json',ROOT/'bundle-metadata.json']
    inputs+=list((ROOT/'prior_forecasts/numbers').glob('*_full*.csv'))
    inputs+=list((ROOT/'reasoning').glob('*_numbers-forecast-full*.md'))
    audit=dict(forecast_date=str(forecast_date),issue_time_utc=runtime['issue_time_utc'],anchor_date=str(anchor),
        anchors=anchors,horizons=list(map(str,horizons)),offsets=offsets,lengths=geometry(offsets)[1],
        parameters=P,parameter_basis=BASIS,fits=fits,centers={m:centers(fits[m],offsets) for m in METRICS},
        calibration=calibration,prior_comparison=prior_comparison(series,forecast_date,anchor),conflicts=conflicts,
        guard_activations=guards,rows=rows,python_version=sys.version,
        input_sha256={str(p.relative_to(ROOT)):sha(p) for p in inputs},code_sha256=sha(Path(__file__)),self_check='PASS')
    with csvpath.open('x',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=HEADER)
        writer.writeheader(); writer.writerows(rows)
    audit['csv_sha256']=sha(csvpath)
    with auditpath.open('x') as f:
        json.dump(audit,f,indent=2)
        f.write('\n')
    with mdpath.open('x') as f:
        f.write(report(audit,csvpath,auditpath))
    print(json.dumps(dict(csv=str(csvpath.relative_to(ROOT)),reasoning=str(mdpath.relative_to(ROOT)),
        anchor_date=str(anchor),anchors=anchors,scales=calibration['selected'],guards=guards,self_check='PASS'),indent=2))


if __name__=='__main__':
    main()
