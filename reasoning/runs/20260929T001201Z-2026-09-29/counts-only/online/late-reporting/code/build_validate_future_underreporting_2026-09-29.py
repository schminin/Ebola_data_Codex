"""Prior-informed, population-level occurrence-week reporting-delay scenarios.

Run from the repository root with Python >=3.10 (standard library only).
No biological/clinical procedures or never-reported events are modeled.
Default: write the next free dated CSV and audit JSON, never overwrite.
--validate-only CSV: regenerate the scenarios and compare every formatted cell.

Judgments are collected in PARAMETERS. Numerical centers come from the mounted
prior, not a claimed fit to report-date totals. Aggregate report counts alone
cannot identify occurrence-to-report delays. See the dated reasoning Markdown.
"""
import argparse
import csv
import hashlib
import json
import math
import platform
import random
import statistics
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PARAMETERS = {
    'draws': 200000,
    'seed': 20260929,
    'headline_logit_sd_inflation': 1.5,  # nonidentification; no calibrated coverage
    'hazard_logit_sd': 0.50,  # 90% conditional odds multiplier about 0.44--2.28
    'shared_severity_loading': 0.50,  # slower early reporting accompanies slower catch-up
    'headline_logit_center_shift': 0.0,  # no identified evidence for a directional change
    'weekly_hazard_logit_center_shift': 0.0,
    'stationary_scale_days': 7,  # illustrative count scale only, never a fitted cohort size
    'rounding_decimals': 3,
    'median_closure_tolerance': 0.025,  # medians of joint fractions need not sum
    'quantile_method': 'linear interpolation at (n-1)*p',
    'beyond_four_weeks': 'repeat sampled fourth-week hazard; eventual survival tends to zero',
    'cross_metric_dependence': 'independent; no combined case/death total is estimated',
}
QUANTILES = ([f'lo{x}' for x in range(90, 0, -10)] + ['median']
             + [f'hi{x}' for x in range(10, 100, 10)])
PCTS = [i / 100 for i in range(5, 100, 5)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QUANTILES
COLS = {m: f'national_cumulative_confirmed_{m}' for m in ['cases', 'deaths']}


def logit(x):
    return math.log(x / (1 - x))


def expit(x):
    return 1 / (1 + math.exp(-x))


def quantiles(values, probabilities=PCTS):
    ordered = sorted(values)
    out = []
    for p in probabilities:
        index = (len(ordered) - 1) * p
        low = int(index)
        high = min(low + 1, len(ordered) - 1)
        out.append(ordered[low] + (index - low) * (ordered[high] - ordered[low]))
    return out


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_inputs():
    runtime = json.loads((ROOT / 'run-context.json').read_text())
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    cutoff = datetime.fromisoformat(runtime['issue_time_utc'].replace('Z', '+00:00'))
    assert datetime.fromisoformat(bundle['available_at'].replace('Z', '+00:00')) <= cutoff
    forecast_date = date.fromisoformat(runtime['forecast_date'])
    assert forecast_date == cutoff.date() == date(2026, 9, 29)
    week = forecast_date - timedelta(days=(forecast_date.weekday() + 1) % 7)
    path = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
    rows = [r for r in csv.DictReader(path.open())
            if r['nom'] == 'DRC' and date.fromisoformat(r['date']) <= cutoff.date()]
    rows.sort(key=lambda r: r['date'])
    anchor = max(date.fromisoformat(r['date']) for r in rows if any(r[c] for c in COLS.values()))
    bydate = {r['date']: r for r in rows}
    prior_paths = sorted(p for p in (ROOT / 'prior_forecasts/future_underreporting').glob('*_full*.csv')
                         if date.fromisoformat(p.name[:10]) <= forecast_date)
    prior_path = prior_paths[-1]
    prior = [r for r in csv.DictReader(prior_path.open()) if r['country'] == 'DRC']
    assert all(r['forecast_date'] <= forecast_date.isoformat() for r in prior)
    return runtime, forecast_date, week, anchor, rows, bydate, prior_path, prior


def evidence(bydate, rows, week, anchor, prior):
    out = {}
    for metric, column in COLS.items():
        available = [(date.fromisoformat(r['date']), int(r[column])) for r in rows if r[column]]
        daily = [(d.isoformat(), (d - available[i-1][0]).days, v - available[i-1][1])
                 for i, (d, v) in enumerate(available) if i]
        def value(d):
            return int(bydate[d.isoformat() if isinstance(d, date) else d][column])
        previous_sunday = week - timedelta(days=7)
        full_week_ends = [previous_sunday - timedelta(days=7*j) for j in range(5, -1, -1)]
        partial = value(anchor) - value(previous_sunday)
        observed_days = (anchor - previous_sunday).days
        prior_anchor = date.fromisoformat(prior[0]['anchor_date'])
        prior_week = date.fromisoformat(prior[0]['current_week_ending'])
        full_last = value(previous_sunday) - value(previous_sunday - timedelta(days=7))
        out[metric] = {
            'anchor': value(anchor),
            'full_weeks': [{'ending': d.isoformat(), 'start_cumulative': value(d-timedelta(days=7)),
                            'end_cumulative': value(d), 'increment': value(d)-value(d-timedelta(days=7))}
                           for d in full_week_ends],
            'partial_increment': partial, 'observed_days': observed_days,
            'recent_increments': [r for r in daily if r[0] > previous_sunday.isoformat()],
            'scale_proxy': partial * PARAMETERS['stationary_scale_days'] / observed_days,
            'proxy_vs_previous_week_ratio': partial * 7 / observed_days / full_last,
            'recent_max_to_daily_mean': max(r[2] for r in daily if r[0] > previous_sunday.isoformat()) / (partial / observed_days),
            'july22_increment': value('2026-07-22') - value('2026-07-21'),
            'july26_week_increment': value('2026-07-26') - value('2026-07-19'),
            'prior_anchor_value_now': value(prior_anchor),
            'prior_week_ending_value_now': value(prior_week),
            'new_prior_sunday_addition': value(prior_week) - value(prior_anchor),
            'post_prior_week_reports_through_anchor': value(anchor) - value(prior_week),
            'negative_cumulative_steps': [r for r in daily if r[2] < 0],
            'missing_recent_fields': [r['date'] for r in rows if r['date'] >= '2026-09-01' and not r[column]],
        }
    return out


def simulate(metric, prior, seed, inflation=None, rho=None, draws=None):
    p = {(r['quantity'], int(r['horizon'])): r for r in prior if r['metric'] == metric}
    headline = p['unreported_this_week', 0]
    center = float(headline['median'])
    z95 = statistics.NormalDist().inv_cdf(0.95)
    base_sd = (logit(float(headline['hi90'])) - logit(float(headline['lo90']))) / (2*z95)
    inflation = PARAMETERS['headline_logit_sd_inflation'] if inflation is None else inflation
    rho = PARAMETERS['shared_severity_loading'] if rho is None else rho
    draws = PARAMETERS['draws'] if draws is None else draws
    assert draws % 2 == 0 and 0 <= rho <= 1
    hazards = []
    remaining = center
    for k in range(1, 5):
        late = float(p['late_report_fraction', k]['median'])
        hazards.append(late / remaining)
        remaining -= late
        assert abs(remaining - float(p['still_unreported_fraction', k]['median'])) < 1e-10
    store = {('unreported_this_week', 0): []}
    for k in range(1, 5):
        store['late_report_fraction', k] = []
        store['still_unreported_fraction', k] = []
    recovered_by_two = []
    rng = random.Random(seed)
    max_path_error = 0.0
    for _ in range(draws // 2):
        zz = [rng.gauss(0, 1) for _ in range(5)]
        # Antithetic normals reduce Monte Carlo error and preserve the U median.
        for sign in [-1, 1]:
            z = [sign*x for x in zz]
            u = expit(logit(center) + PARAMETERS['headline_logit_center_shift'] + inflation*base_sd*z[0])
            store['unreported_this_week', 0].append(u)
            residual = u
            lates = []
            for k, h0 in enumerate(hazards, 1):
                h = expit(logit(h0) + PARAMETERS['weekly_hazard_logit_center_shift']
                          + PARAMETERS['hazard_logit_sd']*(-rho*z[0]+math.sqrt(1-rho*rho)*z[k]))
                late = residual*h
                new_residual = residual-late
                assert 0 <= new_residual <= residual <= u <= 1
                residual = new_residual
                lates.append(late)
                store['late_report_fraction', k].append(late)
                store['still_unreported_fraction', k].append(residual)
                max_path_error = max(max_path_error, abs(residual-(u-sum(lates))))
                if k == 2:
                    recovered_by_two.append(1-residual/u)
            max_path_error = max(max_path_error, abs(u-(sum(lates)+residual)))
    q = {key: quantiles(vals) for key, vals in store.items()}
    median_closure = abs(q['unreported_this_week', 0][9] - sum(q['late_report_fraction', k][9] for k in range(1, 5)) - q['still_unreported_fraction', 4][9])
    assert max_path_error < 1e-12
    for j in range(len(PCTS)):
        residuals = [q['unreported_this_week', 0][j]] + [q['still_unreported_fraction', k][j] for k in range(1, 5)]
        assert all(a >= b for a,b in zip(residuals, residuals[1:]))
    calibration = {'prior_headline_median': center, 'prior_headline_lo90': float(headline['lo90']),
                   'prior_headline_hi90': float(headline['hi90']), 'prior_logit_sd': base_sd,
                   'current_logit_sd': base_sd*inflation, 'central_conditional_hazards': hazards,
                   'central_tail': remaining, 'max_path_identity_error': max_path_error,
                   'median_headline_closure_error': median_closure,
                   'median_share_initially_missing_recovered_by_two': statistics.median(recovered_by_two)}
    return q, calibration


def assemble(forecast_date, week, anchor, all_q):
    result = []
    for metric in COLS:
        keys = [('unreported_this_week', 0)] + [('late_report_fraction', k) for k in range(1, 5)] + [('still_unreported_fraction', k) for k in range(1, 5)]
        for quantity, k in keys:
            row = dict(zip(HEADER[:8], [forecast_date.isoformat(), anchor.isoformat(), week.isoformat(),
                            'DRC', metric, quantity, '0' if k == 0 else f'+{k}',
                            (week+timedelta(days=7*k)).isoformat()]))
            row.update({key: f'{v:.{PARAMETERS["rounding_decimals"]}f}' for key,v in zip(QUANTILES,all_q[metric][quantity,k])})
            result.append(row)
    return result


def validate(path, expected):
    with path.open(newline='') as handle:
        reader = csv.DictReader(handle)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert len(rows) == 18 and rows == expected
    for r in rows:
        v = [float(r[k]) for k in QUANTILES]
        assert all(0 <= x <= 1 for x in v)
        assert v == sorted(v)
        assert all(len(r[k].split('.')[1]) == 3 for k in QUANTILES)
    for metric in COLS:
        lookup = {(r['quantity'],int(r['horizon'])):r for r in rows if r['metric']==metric}
        assert len(lookup)==9
        for quantile in QUANTILES:
            seq = [float(lookup['unreported_this_week',0][quantile])] + [float(lookup['still_unreported_fraction',k][quantile]) for k in range(1,5)]
            assert all(a >= b for a,b in zip(seq,seq[1:]))
        for k in range(1,5):
            gap = abs(float(lookup['unreported_this_week',0]['median'])
                      -sum(float(lookup['late_report_fraction',j]['median']) for j in range(1,k+1))
                      -float(lookup['still_unreported_fraction',k]['median']))
            assert gap <= PARAMETERS['median_closure_tolerance']
    return {'passed': True, 'row_count':len(rows), 'header_exact':True,
            'all_cells_match_regeneration':True, 'quantile_order_and_bounds':True,
            'residual_quantile_monotonicity':True, 'median_closure_tolerance':PARAMETERS['median_closure_tolerance']}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--validate-only',type=Path)
    args=parser.parse_args()
    runtime,fd,week,anchor,rows,bydate,prior_path,prior=read_inputs()
    ev=evidence(bydate,rows,week,anchor,prior)
    all_q, calibration, context_counts = {}, {}, {}
    for index,metric in enumerate(COLS):
        all_q[metric],calibration[metric]=simulate(metric,prior,PARAMETERS['seed']+index)
        context_counts[metric]={f'{quantity}:{k}': ev[metric]['scale_proxy']*v[9] for (quantity,k),v in all_q[metric].items()}
    expected=assemble(fd,week,anchor,all_q)
    if args.validate_only:
        print(json.dumps(validate(args.validate_only,expected),indent=2))
        return
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        output=ROOT/f'forecasts/future_underreporting/{fd}_full{suffix}.csv'
        reasoning=ROOT/f'reasoning/{fd}_future-underreporting-full{suffix}.md'
        audit_path=ROOT/f'reasoning/{fd}_future-underreporting-audit{suffix}.json'
        if not any(p.exists() for p in [output,reasoning,audit_path]):
            break
        version+=1
    with output.open('x',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=HEADER,lineterminator='\n')
        writer.writeheader();writer.writerows(expected)
    validation=validate(output,expected)
    # Sensitivities are assumption checks, not independent evidence or model selection.
    sensitivity={}
    for label,inflate,rho in [('prior_width',1.0,0.5),('wider_width',2.0,0.5),('independent_hazards',1.5,0.0),('stronger_shared_severity',1.5,0.8)]:
        sensitivity[label]={}
        for index,metric in enumerate(COLS):
            qq,_=simulate(metric,prior,PARAMETERS['seed']+index,inflation=inflate,rho=rho,draws=40000)
            sensitivity[label][metric]={f'{quantity}:{k}':{'lo90':v[0],'median':v[9],'hi90':v[-1]} for (quantity,k),v in qq.items() if quantity=='unreported_this_week' or (quantity=='still_unreported_fraction' and k==4)}
    inputs=[ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/DRC_numerical_data_daily.csv',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',ROOT/'data/processed/outdated_INSP_reports.csv',prior_path,ROOT/'reasoning/2026-09-22_future-underreporting-full.md']
    audit={'runtime':runtime,'python_version':platform.python_version(),'parameters':PARAMETERS,
           'forecast_date':fd.isoformat(),'current_week_ending':week.isoformat(),'cohort_start':(week-timedelta(days=6)).isoformat(),
           'anchor_date':anchor.isoformat(),'input_sha256':{str(p.relative_to(ROOT)):sha256(p) for p in inputs},
           'code_sha256':sha256(Path(__file__)),'calibration':calibration,'evidence':ev,
           'illustrative_counts_from_stationary_flow_proxy':context_counts,'sensitivity':sensitivity,
           'validation':validation,'csv_path':str(output.relative_to(ROOT)), 'reasoning_path':str(reasoning.relative_to(ROOT)),
           'csv_sha256':sha256(output)}
    audit_path.write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps({'csv':str(output),'reasoning_to_write':str(reasoning),'audit':str(audit_path),
                      'calibration':calibration,'context_counts':context_counts,'validation':validation},indent=2))


if __name__ == '__main__':
    main()
