"""Population reporting-delay scenarios; standard library only, no network access.

Run from any directory. Default creates versioned CSV/audit without overwriting.
--validate-only CSV regenerates all cells and checks the saved output read-only.
Numerical delay centers are elicited prior judgments, NOT estimated from totals.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
META = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
PRIOR_MD = ROOT / 'reasoning/2026-10-27_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-10-27_full.csv'
PARAMS = {
    'draws': 200000, 'sensitivity_draws': 40000,
    'seeds': {'cases': 20261103, 'deaths': 20261104},
    # Same zero-center innovation convention as mounted prior, one new cohort.
    'inherited_week_innovation_logit_sds': [0.15, 0.15, 0.15, 0.15],
    'new_week_innovation_logit_sd': 0.15,
    'headline_center_shift': 0.0, 'hazard_center_shift': 0.0,
    'hazard_logit_sd': 0.50, 'shared_severity_loading': 0.50,
    'week_days': 7, 'rounding_digits': 3,
    'path_tolerance': 1e-12, 'median_tolerance': 0.035,
    'rounding_allowance': 0.003,
    'slow_headline_odds_multiplier': 2.0,
    'slow_hazard_odds_multiplier': 0.5,
    'fast_headline_odds_multiplier': 0.5,
    'fast_hazard_odds_multiplier': 2.0,
    'within_week_timing': 'implicit week-averaged probabilities',
    'cross_metric_dependence': 'separate marginal simulations',
    'uncertainty_target': 'population probabilities; no finite-cohort noise',
    'count_context_assumption': 'local stationarity; six-day flow scaled to seven',
    'tail_extension': 'repeat positive pathwise H4 indefinitely',
    'quantile_method': 'linear interpolation at (n-1)*p',
    'antithetic': True,
}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QCOLS
COLS = {m: f'national_cumulative_confirmed_{m}' for m in ['cases', 'deaths']}
KEYS = [('unreported_this_week', 0)] + [('late_report_fraction', k) for k in range(1, 5)] + [('still_unreported_fraction', k) for k in range(1, 5)]


def quantiles(values):
    a = sorted(values)
    out = []
    for j in range(1, 20):
        h = (len(a) - 1) * j / 20
        i = int(h)
        out.append(a[i] + (h-i) * (a[min(i+1, len(a)-1)] - a[i]))
    return out


def logistic(x):
    return 1 / (1 + math.exp(-x))


def logit(x):
    return math.log(x / (1-x))


def prior_parameters():
    # Pin the discovered mounted prior so later reruns cannot select our output.
    text = PRIOR_MD.read_text()
    out = {}
    for metric in COLS:
        match = re.search(r'^\| ' + metric + r' \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \|$', text, re.M)
        assert match, f'Missing latent parameter row for {metric}'
        vals = list(map(float, match.groups()))
        out[metric] = dict(u=vals[0], headline_logit_sd=vals[1], hazards=vals[2:])
    return out


def evidence():
    runtime = json.loads((ROOT/'run-context.json').read_text())
    bundle = json.loads((ROOT/'bundle-metadata.json').read_text())
    cutoff = datetime.fromisoformat(runtime['issue_time_utc'].replace('Z', '+00:00'))
    assert datetime.fromisoformat(bundle['available_at'].replace('Z', '+00:00')) <= cutoff
    forecast = date.fromisoformat(runtime['forecast_date'])
    assert forecast == date(2026, 11, 3) and cutoff.date() == forecast
    week = forecast - timedelta(days=(forecast.weekday()+1) % 7)
    rows = [r for r in csv.DictReader(SOURCE.open()) if r['nom']=='DRC' and date.fromisoformat(r['date']) <= cutoff.date()]
    assert len({r['date'] for r in rows}) == len(rows)
    data = {r['date']: r for r in rows}
    anchor = max(r['date'] for r in rows if any(r[c] for c in COLS.values()))
    result = dict(runtime=runtime, current_week_ending=week.isoformat(), anchor_date=anchor,
                  cohort_start=(week-timedelta(days=6)).isoformat(), metrics={})
    for metric, col in COLS.items():
        vals = {dt: int(r[col]) for dt, r in data.items() if r[col]}
        dates = sorted(vals)
        assert all(vals[b]>=vals[a] for a,b in zip(dates,dates[1:]))
        latest = max(dt for dt in dates if dt<=anchor)
        previous_sunday = (week-timedelta(days=7)).isoformat()
        prev_sat = (date.fromisoformat(anchor)-timedelta(days=7)).isoformat()
        prevprev_sunday = (week-timedelta(days=14)).isoformat()
        flow = vals[anchor]-vals[previous_sunday]
        elapsed = (date.fromisoformat(anchor)-date.fromisoformat(previous_sunday)).days
        previous_flow = vals[prev_sat]-vals[prevprev_sunday]
        steps = []
        for a,b in zip(dates, dates[1:]):
            if previous_sunday < b <= anchor:
                days = (date.fromisoformat(b)-date.fromisoformat(a)).days
                steps.append(dict(start=a,end=b,days=days,increment=vals[b]-vals[a],daily_average=(vals[b]-vals[a])/days))
        weekly = []
        for offset in range(9, 0, -1):
            end = week-timedelta(days=7*offset)
            start = end-timedelta(days=7)
            if end.isoformat() in vals and start.isoformat() in vals:
                weekly.append(dict(end=end.isoformat(),start_value=vals[start.isoformat()],end_value=vals[end.isoformat()],increment=vals[end.isoformat()]-vals[start.isoformat()]))
        old_rows = list(csv.DictReader(PRIOR_CSV.open()))
        old_anchor = old_rows[0]['anchor_date']
        old_week = old_rows[0]['current_week_ending']
        historical_step = vals['2026-07-22']-vals['2026-07-21']
        historical_week = vals['2026-07-26']-vals['2026-07-19']
        result['metrics'][metric] = dict(anchor=vals[latest], metric_anchor_date=latest,
            weekly=weekly, steps=steps, flow_start=previous_sunday, flow_start_value=vals[previous_sunday],
            partial_flow=flow, elapsed_days=elapsed, previous_aligned_flow=previous_flow,
            aligned_change=flow/previous_flow-1, illustrative_N=flow/elapsed*7,
            previous_anchor_date=old_anchor, previous_anchor_value_now=vals[old_anchor],
            previous_cohort_sunday=old_week, previous_sunday_added=vals[old_week]-vals[old_anchor],
            all_new_reports_since_prior_anchor=vals[anchor]-vals[old_anchor],
            prior_plus1_visible_reports=flow,
            prior_plus1_fraction=next(float(r['median']) for r in old_rows if r['metric']==metric and r['quantity']=='late_report_fraction' and r['horizon']=='+1'),
            historical_step=historical_step, historical_week=historical_week,
            historical_step_share=historical_step/historical_week,
            october_gap_increment=vals['2026-10-09']-vals['2026-10-06'])
    meta = json.loads(META.read_text())
    conflicts = []
    for conflict in meta['github_parser_conflicts']:
        for diff in conflict['differences']:
            if diff['column'] in COLS.values():
                conflicts.append(dict(date=conflict['date'],metric=next(m for m,c in COLS.items() if c==diff['column']),reference=data[conflict['date']][diff['column']],github=diff['github_value'],parser=diff['parser_value']))
    result['conflicts'] = conflicts
    result['metadata_checked_at'] = meta['checked_at']
    result['metadata_github_latest'] = {x['column']: {'date':x['latest_date'],'value':x['latest_value']} for x in meta['github']['files'].values() if x['column'] in COLS.values()}
    result['fallback_url'] = meta['insp_fallback']['post_url']
    return result


def simulate(metric, prior, draws, new_shock=True, u_odds=1., h_odds=1.):
    rng = random.Random(PARAMS['seeds'][metric])
    base = prior[metric]
    variance = sum(x*x for x in PARAMS['inherited_week_innovation_logit_sds'])
    if new_shock:
        variance += PARAMS['new_week_innovation_logit_sd']**2
    innovation_sd = math.sqrt(variance)
    rho = PARAMS['shared_severity_loading']
    arrays = [[] for _ in KEYS]
    recovered = {2: [], 4: []}
    max_error = 0.
    for _ in range(draws//2):
        normal = [rng.gauss(0,1) for _ in range(10)]
        for sign in [1., -1.]:
            z = [sign*x for x in normal[:5]]
            d = [sign*x for x in normal[5:]]
            u = logistic(logit(base['u'])+PARAMS['headline_center_shift']+math.log(u_odds)+base['headline_logit_sd']*z[0]+innovation_sd*d[0])
            late, rem = [], []
            r = u
            for k in range(4):
                h = logistic(logit(base['hazards'][k])+PARAMS['hazard_center_shift']+math.log(h_odds)+PARAMS['hazard_logit_sd']*(-rho*z[0]+math.sqrt(1-rho*rho)*z[k+1])+innovation_sd*d[k+1])
                late.append(r*h)
                r *= 1-h
                rem.append(r)
                assert 0 <= r <= u and (k==0 or r<=rem[k-1])
                max_error = max(max_error, abs(r-(u-sum(late))))
            max_error = max(max_error, abs(u-sum(late)-rem[-1]), abs(1-((1-u)+sum(late)+rem[-1])))
            for a,v in zip(arrays, [u]+late+rem):
                assert 0<=v<=1
                a.append(v)
            for k in recovered:
                recovered[k].append(1-rem[k-1]/u)
    assert max_error < PARAMS['path_tolerance']
    q = [quantiles(a) for a in arrays]
    median_errors = [abs(q[0][9]-sum(q[j][9] for j in range(1,k+1))-q[4+k][9]) for k in range(1,5)]
    return dict(quantiles=q, max_path_error=max_error, max_median_error=max(median_errors),
                recovered_share={str(k):quantiles(a) for k,a in recovered.items()}, innovation_sd=innovation_sd)


def build_rows(e, sims):
    rows = []
    for metric, sim in sims.items():
        for (quantity,k),qs in zip(KEYS,sim['quantiles']):
            row = dict(zip(HEADER[:8],[e['runtime']['forecast_date'],e['anchor_date'],e['current_week_ending'],'DRC',metric,quantity,'0' if k==0 else f'+{k}',(date.fromisoformat(e['current_week_ending'])+timedelta(days=7*k)).isoformat()]))
            row.update({c:f'{v:.3f}' for c,v in zip(QCOLS,qs)})
            rows.append(row)
    return rows


def check_rows(rows):
    assert len(rows)==18
    assert len({(r['metric'],r['quantity'],r['horizon']) for r in rows})==18
    for r in rows:
        assert list(r)==HEADER and r['country']=='DRC'
        vals = [float(r[c]) for c in QCOLS]
        assert vals==sorted(vals) and all(0<=v<=1 for v in vals)
        assert all(re.fullmatch(r'\d\.\d{3}',r[c]) for c in QCOLS)
        assert date.fromisoformat(r['horizon_week_ending']).weekday()==6
    for metric in COLS:
        subset = [r for r in rows if r['metric']==metric]
        assert len(subset)==9
        for c in QCOLS:
            chain = [float(subset[i][c]) for i in [0,5,6,7,8]]
            assert chain==sorted(chain,reverse=True)
        for k in range(1,5):
            err = abs(float(subset[0]['median'])-sum(float(subset[j]['median']) for j in range(1,k+1))-float(subset[4+k]['median']))
            assert err <= PARAMS['median_tolerance']+PARAMS['rounding_allowance']


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--validate-only',type=Path)
    args=parser.parse_args()
    e, prior = evidence(), prior_parameters()
    sims={m:simulate(m,prior,PARAMS['draws']) for m in COLS}
    for sim in sims.values():
        assert sim['max_median_error'] <= PARAMS['median_tolerance']
    rows=build_rows(e,sims)
    check_rows(rows)
    # Also check the unrounded marginal quantile monotonicity.
    for sim in sims.values():
        for j in range(19):
            chain=[sim['quantiles'][i][j] for i in [0,5,6,7,8]]
            assert chain==sorted(chain,reverse=True)
    buffer=io.StringIO(newline='')
    writer=csv.DictWriter(buffer,fieldnames=HEADER,lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    content=buffer.getvalue()
    if args.validate_only:
        saved=list(csv.DictReader(args.validate_only.open()))
        check_rows(saved)
        assert args.validate_only.read_text()==content
        print('PASS: 18 rows, exact header and all 342 regenerated fraction cells; path and quantile constraints.')
        return
    sensitivity={}
    for name,opts in {
        'no_new_week_shock':dict(new_shock=False),
        'slower_reporting':dict(u_odds=PARAMS['slow_headline_odds_multiplier'],h_odds=PARAMS['slow_hazard_odds_multiplier']),
        'faster_reporting':dict(u_odds=PARAMS['fast_headline_odds_multiplier'],h_odds=PARAMS['fast_hazard_odds_multiplier']),
    }.items():
        sensitivity[name]={m:simulate(m,prior,PARAMS['sensitivity_draws'],**opts) for m in COLS}
    stamp=e['runtime']['forecast_date']
    n=1
    while True:
        suffix='' if n==1 else f'_v{n}'
        output=ROOT/f'forecasts/future_underreporting/{stamp}_full{suffix}.csv'
        audit=ROOT/f'reasoning/{stamp}_future-underreporting-audit{suffix}.json'
        reasoning=ROOT/f'reasoning/{stamp}_future-underreporting-full{suffix}.md'
        if not any(p.exists() for p in [output,audit,reasoning]):
            break
        n+=1
    output.parent.mkdir(parents=True,exist_ok=True)
    inputs=[SOURCE,META,PRIOR_MD,PRIOR_CSV,ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/outdated_INSP_reports.csv',Path(__file__)]
    report=dict(parameters=PARAMS,prior_parameters=prior,evidence=e,simulation=sims,sensitivity=sensitivity,
        input_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
        csv_sha256=hashlib.sha256(content.encode()).hexdigest(),
        outputs=dict(csv=str(output.relative_to(ROOT)),audit=str(audit.relative_to(ROOT)),reasoning=str(reasoning.relative_to(ROOT))))
    with output.open('x') as f: f.write(content)
    with audit.open('x') as f: json.dump(report,f,indent=2); f.write('\n')
    print(json.dumps(report['outputs']))
    for m,s in sims.items():
        print(m, 'headline and 90%:', [round(s['quantiles'][0][j],3) for j in [9,0,18]],
              'medians:',[round(q[9],3) for q in s['quantiles']],
              'max median discrepancy:',round(s['max_median_error'],5))


if __name__=='__main__':
    main()
