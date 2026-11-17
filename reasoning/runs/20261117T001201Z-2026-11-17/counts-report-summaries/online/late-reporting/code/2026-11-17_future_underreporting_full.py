"""DRC population reporting-delay scenarios, conditional on eventual reporting.

Run from /work with Python 3; standard library only. No network access. The
frozen report-date series cannot identify a delay distribution. All elicited
parameters are explicit below; no observed report flow is treated as an onset
cohort. Outputs preserve existing artifacts with a common next-free suffix.
"""
import csv
import hashlib
import json
import math
import platform
import random
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR_MD = ROOT / 'reasoning/2026-11-10_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-11-10_full.csv'
METRICS = ('cases', 'deaths')
COLS = {m: f'national_cumulative_confirmed_{m}' for m in METRICS}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending'] + QCOLS
PARAMETERS = {
    'cases': {'fast_center_days': 7., 'slow_center_days': 35.,
              'slow_weight_center': .20, 'shared_log_sd': .50, 'seed': 20261117},
    'deaths': {'fast_center_days': 10., 'slow_center_days': 42.,
               'slow_weight_center': .25, 'shared_log_sd': .60, 'seed': 20261118},
}
COMMON = {
    'fast_log_sd': .20, 'slow_excess_log_sd': .30, 'weight_logit_sd': .75,
    'weekly_drift_log_sd': .15, 'drift_baseline_date': '2026-09-29',
    'current_access_delay_multiplier': 1.10,
    'occurrence_growth_mean_per_day': 0., 'occurrence_growth_sd_per_day': .04,
    'observation_gap_delay_penalty_days': 0., 'week_days': 7,
    'number_of_paths_per_metric': 100000,
    'median_identity_tolerance': .04, 'path_identity_tolerance': 1e-12,
    'sensitivity_access_multipliers': [1., 1.10, 1.25],
    'sensitivity_scale_multipliers': [.70, 1., 1.30],
}
ASSUMPTIONS = {
    'delay_family': 'mixture of two exponential survivals, eventual reporting probability one',
    'parameter_status': 'elicited scenarios, not fitted or empirically calibrated',
    'access_judgment': 'retain prior 1.10; improving follow-up offset by continuing gaps; do not compound',
    'shape_judgment': 'fast catch-up and persistent slow minority; longer death attribution tail',
    'drift_judgment': 'inherited weekly random-walk variance for unresolved reporting-speed change',
    'within_week_occurrence': 'continuous exponential trend; uniform at zero growth',
    'future_speed': 'fixed within each cohort scenario across horizons; no scheduled response change',
    'weekday_effect': 'none: weekday reporting effects unidentified',
    'metric_dependence': 'independent simulations; no cross-metric joint claims',
    'cohort_sampling_noise': 'none: population fractions and unidentified eventual cohort sizes',
    'count_context': 'stationary report-flow illustration, latest six observed days scaled to seven',
    'missing_data': 'never zero-fill; missing extract day adds no event-to-report delay',
    'cutoff': 'frozen bundle availability; report-date rows at or before issue date',
    'quantiles': 'linear interpolation at p*(n-1), antithetic standard-normal draws',
}
WEB_SOURCES = [
    {'title': 'CDC: Behind the Model: Nowcasting', 'published': '2026-01-30',
     'accessed': '2026-11-17',
     'url': 'https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html',
     'use': 'Event/report linkage and archived vintages inform delay estimation; conceptual only.'},
    {'title': 'McGough et al.: Nowcasting by Bayesian Smoothing', 'published': '2020-04-06',
     'accessed': '2026-11-17',
     'url': 'https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735',
     'use': 'Delays can vary with time; conceptual only. No numerical parameter imported.'},
]


def integral(x):
    """Integral exp(-x*a) da, a in [0,7], stable near zero."""
    w = COMMON['week_days']
    return w if abs(x) < 1e-12 else -math.expm1(-w*x) / x


def residuals(fast, slow, weight, growth):
    z = integral(growth)
    a = (1-weight)*integral(growth+1/fast)/z
    b = weight*integral(growth+1/slow)/z
    return [a*math.exp(-7*k/fast)+b*math.exp(-7*k/slow) for k in range(5)]


def quantiles(values):
    s = sorted(values)
    out = []
    for p in PROBS:
        pos = p*(len(s)-1)
        i = int(pos)
        out.append(s[i]+(pos-i)*(s[min(i+1, len(s)-1)]-s[i]))
    return out


def simulate(metric, forecast_date):
    p = PARAMETERS[metric]
    drift_weeks = (forecast_date-date.fromisoformat(COMMON['drift_baseline_date'])).days/7
    drift_sd = COMMON['weekly_drift_log_sd']*math.sqrt(drift_weeks)
    rng = random.Random(p['seed'])
    rs = [[] for _ in range(5)]
    ls = [[] for _ in range(4)]
    late_recovered = []
    max_error = 0.
    n = COMMON['number_of_paths_per_metric']
    for _ in range(n//2):
        normals = [rng.gauss(0, 1) for _ in range(6)]
        for sign in (1, -1):
            zs, zf, zl, zw, zd, zg = [sign*z for z in normals]
            scale = p['shared_log_sd']*zs + drift_sd*zd
            access = COMMON['current_access_delay_multiplier']
            fast = access*p['fast_center_days']*math.exp(scale+COMMON['fast_log_sd']*zf)
            slow = fast+access*(p['slow_center_days']-p['fast_center_days'])*math.exp(scale+COMMON['slow_excess_log_sd']*zl)
            logit = math.log(p['slow_weight_center']/(1-p['slow_weight_center']))+COMMON['weight_logit_sd']*zw
            weight = 1/(1+math.exp(-logit))
            growth = COMMON['occurrence_growth_mean_per_day']+COMMON['occurrence_growth_sd_per_day']*zg
            r = residuals(fast, slow, weight, growth)
            late = [r[k-1]-r[k] for k in range(1, 5)]
            assert all(0 <= v <= 1 for v in r+late)
            assert all(r[k] <= r[k-1] for k in range(1, 5))
            errs = [abs(r[0]-sum(late)-r[4])]
            errs += [abs(r[k]-(r[0]-sum(late[:k]))) for k in range(1, 5)]
            max_error = max(max_error, *errs)
            for target, value in zip(rs, r): target.append(value)
            for target, value in zip(ls, late): target.append(value)
            late_recovered.append((r[0]-r[4])/r[0])
    assert max_error < COMMON['path_identity_tolerance']
    return {'residual_quantiles': [quantiles(x) for x in rs],
            'late_quantiles': [quantiles(x) for x in ls],
            'fraction_of_initial_backlog_received_by_plus4': quantiles(late_recovered),
            'paths': n, 'max_path_identity_error': max_error,
            'drift_weeks': drift_weeks, 'drift_sd': drift_sd,
            'combined_scale_sd': math.hypot(p['shared_log_sd'], drift_sd)}


def validate_rows(rows, forecast_date, anchor_date, week_end):
    assert len(rows) == 18
    keys = {(r['metric'], r['quantity'], r['horizon']) for r in rows}
    assert len(keys) == 18
    max_median_errors = {}
    for r in rows:
        assert list(r) == HEADER
        assert r['forecast_date'] == forecast_date.isoformat()
        assert r['anchor_date'] == anchor_date.isoformat()
        assert r['current_week_ending'] == week_end.isoformat()
        assert r['country'] == 'DRC'
        k = int(r['horizon'])
        assert r['horizon_week_ending'] == (week_end+timedelta(days=7*k)).isoformat()
        assert r['quantity'] in ('unreported_this_week', 'late_report_fraction', 'still_unreported_fraction')
        assert r['horizon'] == ('0' if r['quantity']=='unreported_this_week' else f'+{k}')
        assert k == 0 if r['quantity']=='unreported_this_week' else k in (1, 2, 3, 4)
        vals = [float(r[q]) for q in QCOLS]
        assert all(math.isfinite(x) and 0 <= x <= 1 for x in vals)
        assert vals == sorted(vals)
    for m in METRICS:
        subset = [r for r in rows if r['metric']==m]
        assert len(subset) == 9
        r0 = next(r for r in subset if r['quantity']=='unreported_this_week')
        late = sorted([r for r in subset if r['quantity']=='late_report_fraction'], key=lambda r:int(r['horizon']))
        remaining = sorted([r for r in subset if r['quantity']=='still_unreported_fraction'], key=lambda r:int(r['horizon']))
        assert len(late)==len(remaining)==4
        for q in QCOLS:
            vals = [float(r[q]) for r in [r0]+remaining]
            assert all(vals[i]>=vals[i+1] for i in range(4))
        discrepancies = [abs(float(r0['median'])-sum(float(x['median']) for x in late[:k])-float(remaining[k-1]['median'])) for k in range(1, 5)]
        max_median_errors[m] = max(discrepancies)
        assert max(discrepancies) <= COMMON['median_identity_tolerance']
    return max_median_errors


def main():
    runtime = json.loads((ROOT/'run-context.json').read_text())
    forecast_date = date.fromisoformat(runtime['forecast_date'])
    issue = datetime.fromisoformat(runtime['issue_time_utc'].replace('Z', '+00:00'))
    assert forecast_date.isoformat() == '2026-11-17'
    assert runtime['issue_time_utc'] == '2026-11-17T00:37:04Z'
    bundle = json.loads((ROOT/'bundle-metadata.json').read_text())
    assert datetime.fromisoformat(bundle['available_at'].replace('Z','+00:00')) <= issue
    week_end = forecast_date-timedelta(days=(forecast_date.weekday()+1)%7)
    raw = list(csv.DictReader(SERIES.open()))
    raw = [r for r in raw if r['nom']=='DRC' and date.fromisoformat(r['date'])<=issue.date()]
    raw.sort(key=lambda r:r['date'])
    assert len({r['date'] for r in raw}) == len(raw)
    anchor_date = max(date.fromisoformat(r['date']) for r in raw if any(r[COLS[m]] for m in METRICS))
    observations = {m:{r['date']:int(r[COLS[m]]) for r in raw if r[COLS[m]]} for m in METRICS}
    def value(m, day): return observations[m][day]
    anchors = {m:{'value':value(m, max(observations[m])), 'date':max(observations[m])} for m in METRICS}
    weekly_windows = [('2026-10-11','2026-10-18'), ('2026-10-18','2026-10-25'),
                      ('2026-10-25','2026-11-01'), ('2026-11-01','2026-11-08'),
                      ('2026-11-08','2026-11-14')]
    weekly = [{ 'start_exclusive':a, 'end_inclusive':b,
                **{m:value(m,b)-value(m,a) for m in METRICS}} for a,b in weekly_windows]
    evidence = {}
    for m in METRICS:
        increments = [value(m,f'2026-11-{day:02}')-value(m,f'2026-11-{day-1:02}') for day in range(9,15)]
        flow = sum(increments)
        matched = value(m,'2026-11-07')-value(m,'2026-11-01')
        pairs = list(observations[m].items())
        historic = value(m,'2026-07-22')-value(m,'2026-07-21')
        historic_week = value(m,'2026-07-26')-value(m,'2026-07-19')
        evidence[m] = {'daily_9_to_14_nov': increments, 'six_day_flow':flow,
                       'matched_prior_six_day_flow':matched, 'matched_change':flow/matched-1,
                       'largest_daily_share':max(increments)/flow,
                       'july_22_addition':historic,'july_20_to_26_flow':historic_week,
                       'july_22_share':historic/historic_week,
                       'negative_observed_changes':sum(b[1]<a[1] for a,b in zip(pairs,pairs[1:])),
                       'prior_anchor_unchanged_value':value(m,'2026-11-07'),
                       'newly_visible_nov8':value(m,'2026-11-08')-value(m,'2026-11-07'),
                       'additions_since_prior_anchor':value(m,'2026-11-14')-value(m,'2026-11-07'),
                       'illustrative_eventual_cohort':flow*7/6}
    summary_metadata = {}
    for group in ('context','spread','npi','pharma'):
        # Only publication/provenance fields used here; never read descriptions.
        entries = json.loads((ROOT/f'data/{group}-summaries/{group}_summary.json').read_text())
        dates = sorted({h['date_report'] for e in entries for h in e.get('report_history',[]) if h.get('date_report') and h['date_report']<=issue.date().isoformat()})
        summary_metadata[group] = {'latest_eligible_publication':dates[-1], 'entries':len(entries)}
    results = {m:simulate(m,forecast_date) for m in METRICS}
    rows = []
    for m in METRICS:
        result = results[m]
        specs = [('unreported_this_week',0,result['residual_quantiles'][0])]
        specs += [('late_report_fraction',k,result['late_quantiles'][k-1]) for k in range(1,5)]
        specs += [('still_unreported_fraction',k,result['residual_quantiles'][k]) for k in range(1,5)]
        for quantity,k,q in specs:
            row = dict(zip(HEADER[:8],[forecast_date.isoformat(),anchor_date.isoformat(),week_end.isoformat(),'DRC',m,quantity,'0' if k==0 else f'+{k}',(week_end+timedelta(days=7*k)).isoformat()]))
            row.update(zip(QCOLS,q))
            rows.append(row)
    validate_rows(rows,forecast_date,anchor_date,week_end)
    # Independent midpoint quadrature checks the analytic within-week integral.
    quadrature_error = 0.
    for growth in (-.08,0.,.08):
        for fast,slow,w in [(2.,14.,.1),(7.7,38.5,.2),(11.,46.2,.25),(28.,100.,.5)]:
            n = 20000
            ages = [(i+.5)*7/n for i in range(n)]
            weights = [math.exp(-growth*a) for a in ages]
            for k,exact in enumerate(residuals(fast,slow,w,growth)):
                numeric = sum(v*((1-w)*math.exp(-(a+7*k)/fast)+w*math.exp(-(a+7*k)/slow)) for a,v in zip(ages,weights))/sum(weights)
                quadrature_error = max(quadrature_error,abs(numeric-exact))
    assert quadrature_error < 1e-8
    sensitivity = []
    for m in METRICS:
        p = PARAMETERS[m]
        for kind,multipliers in [('access',COMMON['sensitivity_access_multipliers']),('scale',COMMON['sensitivity_scale_multipliers'])]:
            for factor in multipliers:
                a = factor if kind=='access' else COMMON['current_access_delay_multiplier']*factor
                r = residuals(a*p['fast_center_days'],a*p['slow_center_days'],p['slow_weight_center'],0.)
                sensitivity.append({'metric':m,'type':kind,'factor':factor,'R0':r[0],'R4':r[4]})
    paths = None
    for version in range(1,10000):
        suffix = '' if version==1 else f'_v{version}'
        paths = {'csv':ROOT/f'forecasts/future_underreporting/{forecast_date}_full{suffix}.csv',
                 'reasoning':ROOT/f'reasoning/{forecast_date}_future-underreporting-full{suffix}.md',
                 'audit':ROOT/f'reasoning/code/{forecast_date}_future_underreporting_audit{suffix}.json'}
        if not any(p.exists() for p in paths.values()):break
    else:raise RuntimeError('No free version')
    for p in paths.values(): p.parent.mkdir(parents=True,exist_ok=True)
    with paths['csv'].open('x',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=HEADER,lineterminator='\n')
        writer.writeheader()
        writer.writerows({k:f'{v:.3f}' if k in QCOLS else v for k,v in r.items()} for r in rows)
    with paths['csv'].open() as f:
        reader=csv.DictReader(f)
        assert reader.fieldnames==HEADER
        rounded=list(reader)
    median_errors=validate_rows(rounded,forecast_date,anchor_date,week_end)
    for row in rounded:
        assert all(len(row[q].split('.')[1])==3 for q in QCOLS)
    prior_rows=list(csv.DictReader(PRIOR_CSV.open()))
    prior = {m:{q:next(r for r in prior_rows if r['metric']==m and r['quantity']==q and r['horizon']==('0' if q=='unreported_this_week' else '+1')) for q in ['unreported_this_week','late_report_fraction','still_unreported_fraction']} for m in METRICS}
    inputs=[SERIES,PRIOR_MD,PRIOR_CSV,ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json']
    inputs += [ROOT/f'data/{g}-summaries/{g}_summary.json' for g in summary_metadata]
    audit={'runtime':runtime,'python_version':platform.python_version(),'anchors':anchors,
           'current_week_ending':week_end.isoformat(),'parameters':PARAMETERS,'common':COMMON,
           'assumptions':ASSUMPTIONS,'web_sources':WEB_SOURCES,'summary_metadata':summary_metadata,
           'weekly_flows':weekly,'evidence':evidence,'prior_rows':prior,'results':results,
           'sensitivity':sensitivity,'rows_unrounded':rows,
           'validation':{'all_passed':True,'rounded_median_max_errors':median_errors,'quadrature_max_error':quadrature_error},
           'sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs+[Path(__file__)]},
           'output_paths':{k:str(p.relative_to(ROOT)) for k,p in paths.items()}}
    paths['audit'].write_text(json.dumps(audit,indent=2)+'\n')
    paths['reasoning'].write_text(make_report(audit))
    print(json.dumps({'paths':audit['output_paths'],'validation':audit['validation'],
                      'headlines':{m:results[m]['residual_quantiles'][0] for m in METRICS}},indent=2))


def make_report(a):
    f=lambda x:f'{x:.3f}'
    lines=[
        '# DRC reporting-delay / backfill nowcast — 2026-11-17',
        '',
        'The cohort is **9–15 November 2026**, cases by symptom onset and deaths by date of death, conditional on eventual confirmed reporting. Never-reported events are excluded. These are elicited population-delay scenario intervals, not a fitted posterior or calibrated confidence intervals. The eventual cohort sizes are unknown; finite-cohort sampling noise is not included.',
        '',
        '| Metric | Unreported at Sunday end: median (90% interval) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |',
        '|---|---|---|---|',
    ]
    for m in METRICS:
        r=a['results'][m];q=r['residual_quantiles'][0]
        lines.append(f"| {m} | {f(q[9])} ({f(q[0])}–{f(q[-1])}) | {' / '.join(f(x[9]) for x in r['late_quantiles'])} | {' / '.join(f(x[9]) for x in r['residual_quantiles'][1:])} |")
    lines += ['', '## Dates, provenance and reproduction', '',
        'Forecast date **2026-11-17** and shared issue time **2026-11-17T00:37:04Z** are read from `run-context.json` and checked against the runtime contract. `bundle-metadata.json` records availability at that issue time. The latest Sunday is **2026-11-15**. The anchor is **2026-11-14**, with **11,376 cumulative confirmed cases and 5,568 cumulative confirmed deaths**, both dated 14 November in `data/processed/DRC_numerical_data_daily.csv`. Horizons +1 through +4 end **22 November, 29 November, 6 December and 13 December 2026**; each horizon week ending is also its horizon date.',
        '',
        'The extract stops one day before cohort week end. Missing Sunday data do not establish zero reports or add one day to occurrence-to-report delay. R0 estimates reporting by Sunday end; it is not the fraction absent from the Saturday extract. Exact within-day occurrence and publication times are unavailable. The frozen bundle is treated as available by issue time; later report-date rows and later-dated source histories are excluded.',
        '',
        f"- CSV: `{a['output_paths']['csv']}`.",
        f"- Reasoning: `{a['output_paths']['reasoning']}`.",
        '- Code: `reasoning/code/2026-11-17_future_underreporting_full.py`.',
        f"- Audit: `{a['output_paths']['audit']}`; parameters, input hashes, unrounded quantiles, arithmetic and validation.",
        '- Reproduce from `/work`: `python reasoning/code/2026-11-17_future_underreporting_full.py`. Python standard library only; existing output files are preserved using the next common free `_vN` suffix.',
        '',
        'All outbreak case/death numbers used below come from the reference CSV. Local numerical metadata links the anchor to [INSP report 184, data dated 14 November](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). This is an in-repository provenance URL, not a web-fetched count source. Summary history gives publication **15 November** and screened-report metadata records screening **16 November**, before cutoff. The stale top-level numerical metadata check timestamp is not treated as publication time.',
        '',
        'Directory discovery found the newest cumulative files at `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`, all with histories through **15 November**. They supersede the dated September run files. Only separable population surveillance/access statements and geography/provenance fields were used. Pharma review was restricted to metadata; it contributes no numerical or descriptive model input. Spread metadata confirms ongoing DRC reporting across multiple locations but supplies no usable occurrence/report linkage. No operational biological or clinical content is incorporated. Entry indices below are zero-based; where local histories supply filenames rather than URLs, no URL is invented.',
        '',
        'Bounded external research supplied forecasting-method context only:', '']
    for source in WEB_SOURCES:
        lines.append(f"- [{source['title']}]({source['url']}), published {source['published']}, accessed {source['accessed']}: {source['use']}")
    lines += ['', 'Both sources predate cutoff. No web outbreak counts, numerical delay estimates or biological-method inputs were used. The method below is not fitted NobBS.',
        '', '## Report-flow evidence and truncation', '',
        '| Window (start exclusive, end inclusive) | Confirmed case additions | Confirmed death additions |',
        '|---|---:|---:|']
    for row in a['weekly_flows']:
        lines.append(f"| {row['start_exclusive']} → {row['end_inclusive']} | {row['cases']} | {row['deaths']} |")
    lines += ['', 'These are differences of cumulative report-date totals across all occurrence cohorts, not onset/death-date incidence. The last window covers six days. In particular, the latest full report week is 10,990 − 10,532 = **458 cases** and 5,354 − 5,126 = **228 deaths**; the current partial week is 11,376 − 10,990 = **386 cases** and 5,568 − 5,354 = **214 deaths**.', '']
    for m in METRICS:
        e=a['evidence'][m]
        lines.append(f"- {m.capitalize()}: daily additions on 9–14 November are **{', '.join(map(str,e['daily_9_to_14_nov']))}**, totaling **{e['six_day_flow']}**. Matched 2–7 November flow was **{e['matched_prior_six_day_flow']}**: change **{100*e['matched_change']:+.1f}%**. Largest current daily share is **{max(e['daily_9_to_14_nov'])}/{e['six_day_flow']} = {100*e['largest_daily_share']:.1f}%**. On 22 July, the addition was **{e['july_22_addition']}**, versus **{e['july_20_to_26_flow']}** for 20–26 July: **{100*e['july_22_share']:.1f}%**.")
    lines += ['',
        'Context entry **17**, INSP histories published 23–28 July, explicitly attributes the July jump mainly to retrospective national/provincial reconciliation and marks the latest occurrence curve as incomplete. That establishes historical batching and truncation, not a measured November delay. The latest additions contain no comparable isolated surge. The unknown age composition of all additions prevents translating their size into a cohort late fraction.',
        '',
        'There is no current occurrence-week curve, linked onset/report or death/report gap distribution, age of pending reports, or current incomplete-epi-week flag in the permitted evidence. Thus the magnitude of current right-truncation, a rapid 1–2-week catch-up component, and the 3–4+-week tail cannot be fitted. Changes in surveillance capacity can both speed reporting and uncover older events; their net effect is not identifiable, and no capacity multiplier is applied. Both metrics have zero negative changes between observed cumulative values, which does not rule out within-cohort revisions.',
        '',
        'Missing 7–8 October confirmed values span 186 cases / 110 deaths over 6–9 October; the missing 2 November row spans 136 / 72 over 1–3 November. These are multi-day additions, not one-day dumps. Missing cells are never zero-filled. `outdated_INSP_reports.csv` indexes superseded documents; it is not a numerical vintage or cohort revision triangle.',
        '',
        '**Source disagreements:** numerical metadata retains the reference 30 October deaths **5,058** over parser **5,372**, and 6 November cases **10,878** over parser **10,879**. It retains 11 October cases **9,066** over parser **9,065**, and reference October 1/4/5/6 totals over implausible parser values of 4 cases / 2 deaths. These alternatives are not observations used in this forecast. No newly listed case/death conflict after 6 November was found. Administrative indicators also contain inconsistencies: context entry 19 gives Bas-Uele 14 November completeness as 72% with 17/22, while the narrative states 77.3%. Neither is converted to case/death reporting completeness.',
        '', '## Latest surveillance context and parameter judgment', '',
        '- Context **18** (INSP histories published 10–15 November) reports national contact follow-up of **79.7%, 85.5%, 80.9%, 82.6%, 83.8%, 83.1%** on 9–14 November. This improves on the **69.8%** reported on 7 November, but geographic coverage changes and missing provinces limit comparability. NPI **295–296** corroborate improvement in Haut-Uele/Tshopo; Tshopo rose from 56.1% on 9 November to 86.0% on 14 November. These denominators are contacts, not eventual confirmed events.',
        '- Context **18** says Bafwasende activities remained suspended for insecurity on 9 November and South Ubangi contact data were missing on 11, 12 and 14 November. Context **150** says Haut-Uele alert reporting was absent/incomplete on 11–12 November and resumed on 13 November (publications 12–14 November). This is evidence of intermittent visibility, not measured cohort delay.',
        '- Context **206** records Bas-Uele administrative reporting at 64% on 9–11 November, with strike/connectivity constraints; **602** records an insecure, non-functional Tshopo reporting site on 11 November. Context **616–617**, published 15 November, records poor communication networks and insufficient communication resources for contact follow-up in North Ubangi on 14 November.',
        '- Context **240**, published 5 October, specifically describes delayed community-death alerts on 4 October; its latest histories through 5 November describe sparse community reporting. Context **234** also describes threats against community-death reporting. This supports a separate, longer death-attribution tail, without identifying its duration or national weight.',
        '',
        'Decision: **retain**, rather than compound, the prior `current_access_delay_multiplier = 1.10`. Improved contact follow-up and continuing reporting gaps give mixed evidence; neither justifies a precise national speed change. Preserve prior component centers, weights and uncertainty scales, and advance the inherited unresolved-drift clock from six to seven weeks. This is an explicit judgment, not a fitted mapping from surveillance percentages. Barriers that cause never-reporting remain outside the denominator.',
        '', '## Delay distribution and calculation of every CSV cell', '',
        'For delay D conditional on eventual reporting, use survival `S(d) = (1−w) exp(−d/tau_fast) + w exp(−d/tau_slow)`, d ≥ 0. Both components report eventually. Death delay begins at death; no onset-to-death interval is added. The exponential mixture is a deliberately simple early-plus-tail scenario family, not an observed delay law.',
        '', '| Parameter | Cases | Deaths | Basis |', '|---|---:|---:|---|',
        '| fast_center_days | 7 | 10 | Inherited elicited means: early catch-up; longer death attribution |',
        '| slow_center_days | 35 | 42 | Inherited tail means: historical reconciliation and persistent access gaps |',
        '| slow_weight_center | 0.20 | 0.25 | Elicited minority slow share; greater death-attribution uncertainty |',
        '| shared_log_sd | 0.50 | 0.60 | Broad overall speed uncertainty, larger for deaths |',
        '| fast_log_sd | 0.20 | 0.20 | Residual fast-mean uncertainty |',
        '| slow_excess_log_sd | 0.30 | 0.30 | Uncertainty in excess of slow over fast mean |',
        '| weight_logit_sd | 0.75 | 0.75 | Unidentified national slow-component mixture |',
        '| weekly_drift_log_sd | 0.15 | 0.15 | Inherited unresolved temporal drift convention |',
        '| drift_baseline_date | 2026-09-29 | 2026-09-29 | Inherited reference, not an observed change point |',
        '| current_access_delay_multiplier | 1.10 | 1.10 | Retained prior judgment given mixed new signals |',
        '| occurrence_growth_mean_per_day | 0 | 0 | Uniform occurrence within week at center |',
        '| occurrence_growth_sd_per_day | 0.04 | 0.04 | Mild unobserved within-week growth/decline |',
        '| observation_gap_delay_penalty_days | 0 | 0 | Missing extract day does not create event delay |',
        '',
        'Every numeric choice above is an assumption, not an estimate from these cumulative totals. `ASSUMPTIONS` additionally documents fixed speed over follow-up within a scenario, no weekday effect, independent metric simulations, no finite-cohort noise, and stationary-flow count context only.',
        '',
        'Draw independent standard normals zs, zf, zl, zw, zd, zg. With drift_weeks = (17 November − 29 September)/7 = 7:',
        '', '```text',
        'scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd',
        'tau_fast = access*fast_center_days*exp(scale + fast_log_sd*zf)',
        'tau_slow = tau_fast + access*(slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)',
        'w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)',
        'g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg',
        '```', '',
        f"Here access = 1.10. Drift SD is **{a['results']['cases']['drift_sd']:.4f}**; combined shared-scale SD is **{a['results']['cases']['combined_scale_sd']:.4f} cases / {a['results']['deaths']['combined_scale_sd']:.4f} deaths**. Drift enters once for this cohort, not separately at each horizon.",
        '',
        'Age a at Sunday end lies in [0,7], with density proportional to exp(−g*a). Let `I(x) = (1−exp(−7*x))/x`, with I(0)=7. The code integrates over occurrence times analytically:',
        '', '```text',
        'R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)',
        '     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)',
        'unreported_this_week = R[0]',
        'late_report_fraction[k] = R[k-1] - R[k], k=1,...,4',
        'still_unreported_fraction[k] = R[k], k=1,...,4',
        '```', '',
        'On every path, `R0 = sum(late[1:4]) + R4` and `Rk = R0 − sum(late[1:k])`. R tends to zero as horizon grows. R4 is the share reported after four weeks, not a never-reported fraction.',
        '',
        '`simulate`, `residuals`, and `quantiles` produce all **342 numeric quantile cells** from **100,000 paths per metric**: 50,000 six-normal draws plus their antithetic negatives, seeds **20261117** and **20261118**. Linear interpolation at p(n−1), p=.05,.10,…,.95, maps to `lo90,…,lo10,median,hi10,…,hi90`; lo10/hi10 are the 45th/55th percentiles. Quantiles are marginal summaries of coherent joint paths; they are not forced to add. Rounding occurs only when writing the CSV.',
        '', '## Sensitivity outside the probability intervals', '',
        'Fix growth at zero and weight at its center. Access rows multiply the unadjusted component means by the listed factor; scale rows multiply the 1.10-adjusted means by 0.70, 1.00 or 1.30. These named stresses illustrate unidentified delay scale and do not enter the CSV intervals.',
        '', '| Metric | Type | Multiplier | R0 | R4 |', '|---|---|---:|---:|---:|']
    for s in a['sensitivity']:
        lines.append(f"| {s['metric']} | {s['type']} | {s['factor']:.2f} | {f(s['R0'])} | {f(s['R4'])} |")
    lines += ['', '## Comparison with the mounted prior', '',
        'Read `reasoning/2026-11-10_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-10_full.csv`. The prior cohort ends **8 November**, and its +1 window ends **15 November**, one day beyond the current anchor. Prior code and a previous full numerical vintage are not mounted.', '']
    for m in METRICS:
        p=a['prior_rows'][m];e=a['evidence'][m]
        q=p['unreported_this_week']
        lines.append(f"- {m.capitalize()}: prior R0 **{q['median']} ({q['lo90']}–{q['hi90']})**, +1 late **{p['late_report_fraction']['median']}**, +1 residual **{p['still_unreported_fraction']['median']}**. The old 7 November anchor remains **{e['prior_anchor_unchanged_value']:,}**. Newly visible 8 November adds **{e['newly_visible_nov8']}**; 9–14 November adds **{e['six_day_flow']}**; total since the old anchor is **{e['additions_since_prior_anchor']}**.")
    lines += ['',
        'The prior report-date anchors and the historical values quoted in its evidence remain consistent with this extract. The new Sunday point completes a report week; it is not a measured occurrence-cohort revision. New additions mix earlier cohorts, the prior cohort and new events, so its eventual denominator, realized late fractions and interval coverage **cannot be scored**. No central delay parameter is recalibrated to those mixed-cohort additions. Changes are the new cohort/anchor, updated report-flow arithmetic and surveillance evidence, one more week of drift uncertainty, and new simulation seeds; central delay assumptions remain unchanged. This is a newly computed distribution, not copied prior CSV values.',
        '', '## Implied late counts for context only', '',
        'For eventual cohort size N, missing counts are N*Rk and late counts N*late[k]. N is not identified. A named stationary-flow illustration sets **N_cases = 386×7/6 = 450.3** and **N_deaths = 214×7/6 = 249.7**, assuming approximate balance between incoming older reports and outgoing delayed reports, and a representative missing Sunday. These are hypothetical scales, not measured onset/death cohorts or count forecasts. The preceding full report-week flow was 458 / 228. No report flow is divided by a same-week reporting fraction, which would mix cohorts.',
        '', '| Metric | Illustrative N | Missing at week end | Late +1 / +2 / +3 / +4 | After +4 |', '|---|---:|---:|---|---:|']
    for m in METRICS:
        n=a['evidence'][m]['illustrative_eventual_cohort'];r=a['results'][m]
        lines.append(f"| {m} | {n:.1f} | {n*r['residual_quantiles'][0][9]:.1f} | {' / '.join(f'{n*x[9]:.1f}' for x in r['late_quantiles'])} | {n*r['residual_quantiles'][4][9]:.1f} |")
    lines += ['',
        'These products use fixed N and marginal medians, so their sums need not agree exactly; scenario counts do. The CSV contains fractions only.',
        '', '## Validation and limits', '',
        'All 200,000 paths pass bounds, residual monotonicity and both mass identities at tolerance 1e−12. Independent midpoint quadrature checks the analytic integration (maximum absolute error '+f"{a['validation']['quadrature_max_error']:.2e}"+'). Unrounded and reloaded rounded CSV values pass exact header, 18 unique rows, nine per metric, country/horizon/date labels, three decimals, quantile order, and residuals non-increasing and no larger than R0 at every quantile. Approximate marginal-median identities use the prespecified 0.04 tolerance without adjusting any quantile.', '']
    for m in METRICS:
        lines.append(f"- {m.capitalize()}: maximum path identity error {a['results'][m]['max_path_identity_error']:.2e}; largest rounded marginal-median identity discrepancy {a['validation']['rounded_median_max_errors'][m]:.3f}.")
    lines += ['',
        '**All checks passed.** Main uncertainties are unidentifiable event/report linkage and cohort denominators, missing Sunday, no revision triangle, unknown geographic weights, unmeasured reporting-capacity changes, the elicited mixture shape and scale, and possible future changes in access. Scenario intervals do not establish empirical coverage and exclude finite-cohort variation. This is a reporting-delay/backfill nowcast among eventual confirmed reports; it excludes never-reported cases/deaths and does not forecast four-week counts.', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    main()
