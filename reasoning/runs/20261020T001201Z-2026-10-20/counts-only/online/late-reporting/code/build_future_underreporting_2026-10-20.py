"""Counts-only, population-level reporting-delay scenarios; Python standard library.

Run from any directory. Generation versions outputs without overwriting a prior.
--validate-only CSV regenerates all numbers and compares without writing files.
No biological or clinical methods, network calls, or incident-count likelihood.
"""
import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import math
from pathlib import Path
import random
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
CODE = Path(__file__).resolve()
TEMPLATE = CODE.with_name('future_underreporting_2026-10-20_template.md')
INPUT = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
METADATA = INPUT.with_name('DRC_numerical_data_daily_metadata.json')
RUNTIME = ROOT / 'run-context.json'
BUNDLE = ROOT / 'bundle-metadata.json'
REPLACEMENTS = INPUT.with_name('outdated_INSP_reports.csv')
CONTRACT = json.loads(RUNTIME.read_text())
DATE = dt.date.fromisoformat(CONTRACT['forecast_date'])
CUTOFF = dt.datetime.fromisoformat(CONTRACT['issue_time_utc'].replace('Z', '+00:00'))
assert DATE.isoformat() == '2026-10-20'
assert CUTOFF.isoformat() == '2026-10-20T00:35:36+00:00'
assert json.loads(BUNDLE.read_text())['available_at'] == CONTRACT['issue_time_utc']
WEEK_DAYS = 7
WEEK = DATE - dt.timedelta(days=(DATE.weekday() + 1) % WEEK_DAYS)
COLS = {m: 'national_cumulative_confirmed_' + m for m in ['cases', 'deaths']}
QCOLS = ['lo'+str(x) for x in range(90, 0, -10)] + ['median'] + ['hi'+str(x) for x in range(10, 100, 10)]
HEADER = ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending'] + QCOLS
PROBS = [i / 20 for i in range(1, 20)]

# Named judgments: retained dependence and weekly random-walk uncertainty from
# the mounted prior. None is estimated from report-date increments alone.
PARAMS = {
    'headline_center_shift': 0.0, 'hazard_center_shift': 0.0,
    'hazard_logit_sd': 0.50, 'shared_severity_loading': 0.50,
    'inherited_week_innovation_logit_sds': [0.15, 0.15],
    'new_week_innovation_logit_sd': 0.15,
    'draws': 200000, 'seeds': {'cases': 20261020, 'deaths': 20261021},
    'sensitivity_draws': 40000,
    'slow_headline_odds_multiplier': 2.0, 'slow_hazard_odds_multiplier': 0.5,
    'fast_headline_odds_multiplier': 0.5, 'fast_hazard_odds_multiplier': 2.0,
    'within_week_timing': 'implicit in week-averaged U and conditional Hk',
    'cross_metric_dependence': 'separate simulations; no joint count estimate',
    'uncertainty_target': 'uncertain population fractions; no finite-cohort noise',
    'count_context_assumption': 'locally stationary occurrence and stable delays',
    'tail_completion': 'repeat positive sampled H4 after week +4 indefinitely',
    'quantile_method': 'linear interpolation at (n-1)*p',
    'path_tolerance': 1e-12, 'median_tolerance': 0.03,
    'rounding_allowance': 0.003, 'rounding_digits': 3,
}
SOURCES = [
    {'title': 'Nowcasting by Bayesian Smoothing', 'url': 'https://pubmed.ncbi.nlm.nih.gov/32251464/',
     'published': '2020-04-06', 'accessed': DATE.isoformat(),
     'use': 'Abstract-level statistical support for delay uncertainty; no numeric parameters imported.'},
    {'title': 'A modelling approach for correcting reporting delays in disease surveillance data',
     'url': 'https://pubmed.ncbi.nlm.nih.gov/31292995/', 'published': '2019-07-10',
     'issue_date': '2019-09-30', 'accessed': DATE.isoformat(),
     'use': 'Abstract and reporting-triangle caption distinguish occurred-but-unreported from future events.'},
]
assert all(dt.date.fromisoformat(s['published']) <= CUTOFF.date() for s in SOURCES)

def prior_key(p):
    v = re.search(r'_v(\d+)\.', p.name)
    return (p.name[:10], int(v.group(1)) if v else 1)

prior_candidates = [p for p in (ROOT/'reasoning').glob('*_future-underreporting-full*.md')
                    if p.name[:10] < DATE.isoformat()]
PRIOR_MD = max(prior_candidates, key=prior_key)
PRIOR_CSV = max((ROOT/'prior_forecasts/future_underreporting').glob(PRIOR_MD.name[:10]+'_full*.csv'), key=prior_key)
prior_text = PRIOR_MD.read_text()
for metric in COLS:
    match = re.search(r'^\| '+metric+r' \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \| (0\.\d{6}) \|$', prior_text, re.M)
    assert match, 'Missing latent prior parameter table'
    values = list(map(float, match.groups()))
    PARAMS[metric] = dict(u=values[0], headline_logit_sd=values[1], hazards=values[2:])

def quantiles(values):
    v = sorted(values)
    out = []
    for p in PROBS:
        j = (len(v)-1)*p
        lo, hi = math.floor(j), math.ceil(j)
        out.append(v[lo] + (j-lo)*(v[hi]-v[lo]))
    return out

def expit(x):
    return 1 / (1 + math.exp(-x))

def logit(p):
    return math.log(p / (1-p))

def simulate(metric, n, new_sd, u_shift=0.0, h_shift=0.0):
    """One draw is a complete distribution over reporting weeks for the cohort."""
    rng = random.Random(PARAMS['seeds'][metric])
    p = PARAMS[metric]
    sd = math.sqrt(sum(s*s for s in PARAMS['inherited_week_innovation_logit_sds']) + new_sd**2)
    rho = PARAMS['shared_severity_loading']
    columns = [[] for _ in range(9)]  # U, L1..L4, R1..R4
    recovered = {k: [] for k in [2, 4]}
    max_error = 0.0
    for _ in range(n//2):
        z = [rng.gauss(0, 1) for _ in range(5)]
        innovation = [rng.gauss(0, 1) for _ in range(5)]
        for sign in (1, -1):
            u = expit(logit(p['u']) + PARAMS['headline_center_shift'] + u_shift
                      + sign*(p['headline_logit_sd']*z[0] + sd*innovation[0]))
            residual = u
            late, remaining = [], []
            for k, h0 in enumerate(p['hazards'], 1):
                h = expit(logit(h0) + PARAMS['hazard_center_shift'] + h_shift
                          + sign*(PARAMS['hazard_logit_sd']*(-rho*z[0] + math.sqrt(1-rho*rho)*z[k])
                                  + sd*innovation[k]))
                late.append(residual*h)
                residual *= 1-h
                remaining.append(residual)
                error = abs(residual - (u-sum(late)))
                max_error = max(max_error, error)
                assert error <= PARAMS['path_tolerance']
                assert 0 <= residual <= u
            mass = [1-u] + late + [remaining[-1]]
            assert abs(sum(mass)-1) <= PARAMS['path_tolerance']
            assert all(0 <= x <= 1 for x in mass)
            assert all(a >= b for a,b in zip([u]+remaining,remaining))
            for col,val in zip(columns,[u]+late+remaining): col.append(val)
            for k in recovered: recovered[k].append(1-remaining[k-1]/u)
    q = [quantiles(c) for c in columns]
    med = [r[9] for r in q]
    median_errors = [abs(med[0]-sum(med[1:k+1])-med[4+k]) for k in range(1,5)]
    return {'quantiles': q, 'recovered': {k: quantiles(v) for k,v in recovered.items()},
            'max_path_error': max_error, 'median_errors': median_errors, 'draws': n,
            'new_week_innovation_logit_sd': new_sd, 'u_shift': u_shift, 'h_shift': h_shift}

def evidence():
    raw = list(csv.DictReader(INPUT.open()))
    rows = [r for r in raw if r['nom']=='DRC' and dt.date.fromisoformat(r['date']) <= CUTOFF.date()]
    assert len({r['date'] for r in rows}) == len(rows)
    rows.sort(key=lambda r: r['date'])
    values = {m: {r['date']: int(r[c]) for r in rows if r[c]} for m,c in COLS.items()}
    anchor_date = max(date for v in values.values() for date in v)
    anchors = {m: {'date': max(v), 'value': v[max(v)]} for m,v in values.items()}
    def delta(m,a,b): return values[m][b]-values[m][a]
    weekly = []
    for back in range(7,-1,-1):
        end = WEEK-dt.timedelta(days=7*back)
        start = end-dt.timedelta(days=7)
        if all(end.isoformat() in v and start.isoformat() in v for v in values.values()):
            weekly.append({'week': str(end), **{m: delta(m,str(start),str(end)) for m in COLS}})
    latest_daily = []
    for day in range(7):
        end = WEEK-dt.timedelta(days=6-day)
        start = end-dt.timedelta(days=1)
        latest_daily.append({'date':str(end), **{m:delta(m,str(start),str(end)) for m in COLS}})
    prior_rows = list(csv.DictReader(PRIOR_CSV.open()))
    prior_anchor = prior_rows[0]['anchor_date']
    prior_week = prior_rows[0]['current_week_ending']
    assert prior_week == str(WEEK-dt.timedelta(days=7))
    comparison = {m: {
        'prior_anchor_value_now': values[m][prior_anchor],
        'prior_missing_sunday_reports': delta(m,prior_anchor,prior_week),
        'prior_plus_one_all_cohort_reports': delta(m,prior_week,str(WEEK)),
        'all_reports_since_prior_anchor': delta(m,prior_anchor,anchor_date),
        'prior_plus_one_late_median': float(next(r['median'] for r in prior_rows if r['metric']==m and r['quantity']=='late_report_fraction' and r['horizon']=='+1')),
        'prior_plus_one_residual_median': float(next(r['median'] for r in prior_rows if r['metric']==m and r['quantity']=='still_unreported_fraction' and r['horizon']=='+1')),
    } for m in COLS}
    negative_steps, gaps = {}, {}
    for m,v in values.items():
        negative_steps[m] = []
        gaps[m] = []
        items = list(v.items())
        for (a,x),(b,y) in zip(items,items[1:]):
            days = (dt.date.fromisoformat(b)-dt.date.fromisoformat(a)).days
            if y<x: negative_steps[m].append([a,b,y-x])
            if a>='2026-10-01' and days>1: gaps[m].append({'start':a,'end':b,'days':days,'increment':y-x,'daily_equivalent':(y-x)/days})
    metadata = json.loads(METADATA.read_text())
    conflicts=[]
    for item in metadata['github_parser_conflicts']:
        for diff in item['differences']:
            if diff['column'] in COLS.values():
                m = next(m for m,c in COLS.items() if c==diff['column'])
                conflicts.append({'date':item['date'],'metric':m,'reference':values[m][item['date']],
                                  **diff, 'url_not_fetched':item['post_url']})
    historical = {m:{'july_22_increment':delta(m,'2026-07-21','2026-07-22'),
                     'july_26_week':delta(m,'2026-07-19','2026-07-26')} for m in COLS}
    return dict(anchor_date=anchor_date, anchors=anchors, weekly=weekly, latest_daily=latest_daily,
                comparison=comparison, historical=historical, gaps=gaps, negative_steps=negative_steps,
                conflicts=conflicts, replacement_log=list(csv.DictReader(REPLACEMENTS.open())),
                metadata_checked_at=metadata['checked_at'], metadata_fallback=metadata['insp_fallback'],
                available_counts_timestamp_basis='frozen bundle; row-level publication times unavailable')

def make_rows(results, ev):
    rows=[]
    for metric in COLS:
        for i,q in enumerate(results[metric]['quantiles']):
            k = 0 if i==0 else ((i-1)%4)+1
            quantity = 'unreported_this_week' if i==0 else ('late_report_fraction' if i<=4 else 'still_unreported_fraction')
            row = dict(zip(HEADER[:8],[str(DATE),ev['anchor_date'],str(WEEK),'DRC',metric,quantity,
                                       '0' if k==0 else '+'+str(k),str(WEEK+dt.timedelta(days=7*k))]))
            row.update({c:f'{v:.3f}' for c,v in zip(QCOLS,q)})
            rows.append(row)
    return rows

def validate(rows,results):
    assert len(rows)==18
    assert len({(r['metric'],r['quantity'],r['horizon']) for r in rows})==18
    for row in rows:
        assert list(row)==HEADER
        assert row['country']=='DRC' and row['forecast_date']==str(DATE)
        assert row['current_week_ending']==str(WEEK)
        k=int(row['horizon'])
        assert row['horizon_week_ending']==str(WEEK+dt.timedelta(days=7*k))
        vals=[float(row[c]) for c in QCOLS]
        assert all(0<=v<=1 for v in vals) and vals==sorted(vals)
        assert all(re.fullmatch(r'\d\.\d{3}',row[c]) for c in QCOLS)
    for metric in COLS:
        rr=[r for r in rows if r['metric']==metric]
        assert len(rr)==9
        for rounded in (False,True):
            q = [[float(r[c]) for c in QCOLS] for r in rr] if rounded else results[metric]['quantiles']
            for a in q: assert a==sorted(a) and all(0<=x<=1 for x in a)
            for j in range(19):
                residuals=[q[0][j]]+[q[k][j] for k in range(5,9)]
                assert residuals==sorted(residuals,reverse=True)
            for k in range(1,5):
                err=abs(q[0][9]-sum(q[j][9] for j in range(1,k+1))-q[4+k][9])
                assert err <= PARAMS['median_tolerance'] + (PARAMS['rounding_allowance'] if rounded else 0)

def csv_text(rows):
    f=io.StringIO(newline='')
    writer=csv.DictWriter(f,fieldnames=HEADER,lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    return f.getvalue()

def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |', '| '+' | '.join(['---']*len(headers))+' |']+
                     ['| '+' | '.join(map(str,r))+' |' for r in rows])

def render_reasoning(results, ev, sensitivity, csv_path, audit_path):
    def band(q): return f'{q[9]:.3f} [{q[0]:.3f}, {q[18]:.3f}]'
    replacements={
        'CSV_PATH':str(csv_path.relative_to(ROOT)), 'AUDIT_PATH':str(audit_path.relative_to(ROOT)),
        'WEEKLY_TABLE':table(['Week ending','Case reports','Death reports'],[[r['week'],r['cases'],r['deaths']] for r in ev['weekly']]),
        'DAILY_TABLE':table(['Report date','Case additions','Death additions'],[[r['date'],r['cases'],r['deaths']] for r in ev['latest_daily']]),
        'PARAM_TABLE':table(['Metric','u*','Headline logit SD','h1*','h2*','h3*','h4*'],
                            [[m]+[f'{x:.6f}' for x in [PARAMS[m]['u'],PARAMS[m]['headline_logit_sd']]+PARAMS[m]['hazards']] for m in COLS]),
        'RESULT_TABLE':table(['Metric','Missing at week-end','Late +1','Late +2','Late +3','Late +4','After +4'],
                            [[m]+[band(results[m]['quantiles'][i]) for i in [0,1,2,3,4,8]] for m in COLS]),
        'RESIDUAL_TABLE':table(['Metric','Residual +1','Residual +2','Residual +3','Residual +4','Recovered by +2 / initial missing','Recovered by +4 / initial missing'],
                              [[m]+[f'{results[m]["quantiles"][i][9]:.3f}' for i in range(5,9)]+
                               [f'{results[m]["recovered"][k][9]:.3f}' for k in [2,4]] for m in COLS]),
        'COUNT_TABLE':table(['Metric','Illustrative N','Initially missing','Late +1','Late +2','Late +3','Late +4','After +4'],
                           [[m,ev['weekly'][-1][m]]+[f'{ev["weekly"][-1][m]*results[m]["quantiles"][i][9]:.1f}' for i in [0,1,2,3,4,8]] for m in COLS]),
        'SENSITIVITY_TABLE':table(['Scenario','Metric','Median initially missing','Median after +4'],
                                 [[name,m,f'{r["quantiles"][0][9]:.3f}',f'{r["quantiles"][8][9]:.3f}'] for name,rr in sensitivity.items() for m,r in rr.items()]),
        'VALIDATION_TABLE':table(['Metric','Maximum path identity error','Maximum unrounded median identity error'],
                                [[m,f'{results[m]["max_path_error"]:.3g}',f'{max(results[m]["median_errors"]):.5f}'] for m in COLS]),
        'CONFLICT_TABLE':table(['Date','Metric','Reference series','GitHub metadata','Parser metadata'],
                              [[r['date'],r['metric'],r['reference'],r['github_value'],r['parser_value']] for r in ev['conflicts']]),
    }
    content=TEMPLATE.read_text()
    for key,value in replacements.items(): content=content.replace('{{'+key+'}}',value)
    assert '{{' not in content
    return content

def hashfile(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--validate-only',type=Path)
    args=parser.parse_args()
    ev=evidence()
    results={m:simulate(m,PARAMS['draws'],PARAMS['new_week_innovation_logit_sd']) for m in COLS}
    rows=make_rows(results,ev)
    validate(rows,results)
    text=csv_text(rows)
    if args.validate_only:
        actual=args.validate_only.read_text()
        assert actual==text, 'CSV differs from deterministic regeneration'
        assert next(csv.reader(io.StringIO(actual)))==HEADER
        print(json.dumps({'validated':str(args.validate_only),'rows':len(rows),'fraction_cells':18*19,
                          'checks':'all paths, quantile order, residual monotonicity, dates, exact regeneration'}))
        return
    sensitivity={}
    for name,new_sd,us,hs in [
        ('no_new_week_shock',0.0,0.0,0.0),
        ('slower_reporting',PARAMS['new_week_innovation_logit_sd'],math.log(PARAMS['slow_headline_odds_multiplier']),math.log(PARAMS['slow_hazard_odds_multiplier'])),
        ('faster_reporting',PARAMS['new_week_innovation_logit_sd'],math.log(PARAMS['fast_headline_odds_multiplier']),math.log(PARAMS['fast_hazard_odds_multiplier']))]:
        sensitivity[name]={m:simulate(m,PARAMS['sensitivity_draws'],new_sd,us,hs) for m in COLS}
    version=1
    while True:
        suffix='' if version==1 else '_v'+str(version)
        csv_path=ROOT/f'forecasts/future_underreporting/{DATE}_full{suffix}.csv'
        md_path=ROOT/f'reasoning/{DATE}_future-underreporting-full{suffix}.md'
        audit_path=ROOT/f'reasoning/{DATE}_future-underreporting-audit{suffix}.json'
        if not any(p.exists() for p in [csv_path,md_path,audit_path]): break
        version+=1
    csv_path.parent.mkdir(parents=True,exist_ok=True)
    with csv_path.open('x') as f: f.write(text)
    with md_path.open('x') as f: f.write(render_reasoning(results,ev,sensitivity,csv_path,audit_path))
    input_paths=[INPUT,METADATA,REPLACEMENTS,RUNTIME,BUNDLE,PRIOR_MD,PRIOR_CSV,CODE,TEMPLATE]
    audit={'runtime':CONTRACT,'current_week_ending':str(WEEK),'parameters':PARAMS,'evidence':ev,
           'sources':SOURCES,'results':results,'sensitivity':sensitivity,
           'hashes':{str(p.relative_to(ROOT)):hashfile(p) for p in input_paths+[csv_path,md_path]},
           'python_version':sys.version,'checks_passed':True,'rows':18,'fraction_cells':342}
    with audit_path.open('x') as f: json.dump(audit,f,indent=2); f.write('\n')
    assert csv_path.read_text()==text
    print(json.dumps({'csv':str(csv_path),'reasoning':str(md_path),'audit':str(audit_path),
                      'summary':{m:{'headline':results[m]['quantiles'][0],
                                    'late_medians':[q[9] for q in results[m]['quantiles'][1:5]],
                                    'residual_medians':[q[9] for q in results[m]['quantiles'][5:]],
                                    'max_median_error':max(results[m]['median_errors'])} for m in COLS}},indent=2))

if __name__=='__main__': main()
