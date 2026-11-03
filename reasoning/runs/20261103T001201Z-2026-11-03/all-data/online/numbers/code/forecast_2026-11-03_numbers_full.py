"""Reproducible reported-count forecast. Python standard library only; run from /work.

All judgments are in PARAMS and their rationale is in BASIS. No web calls or
biological/clinical implementation inputs. All output quantiles come from paths.
"""
import csv
import hashlib
import json
import math
import random
import sys
from datetime import date, timedelta
from pathlib import Path

DATE = date(2026, 11, 3)
CUTOFF = '2026-11-03T00:50:55Z'
SOURCE = Path('data/processed/DRC_numerical_data_daily.csv')
METRICS = ('cases', 'deaths')
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + QCOLS
PARAMS = dict(history_weeks=4, week_days=7, horizons=4,
    latest_level_weight=0.75, short_growth_weight=0.5, growth_shrinkage=0.5,
    weekly_growth_damping=0.8, log_sd_base={'cases':0.25,'deaths':0.27},
    log_sd_per_extra_week=0.08, residual_rmse_inflation=1.15,
    minimum_calibration_outcomes=4, persistent_variance_fraction=0.65,
    cross_metric_shock_correlation=0.60, additional_intervention_log_effect=0.0,
    additional_mobility_log_effect=0.0, backtest_first_origin='2026-08-08',
    paths=200000, backtest_paths=20000, seed=20261103, backtest_seed_offset=1000,
    rounding='floor(x+0.5)', quantile_method='empirical inverse CDF',
    enforce_deaths_within_cases=True)
BASIS = dict(history_weeks='Four weeks smooth reporting variation while retaining recent dynamics.',
    week_days='Calendar definition.', horizons='Required four Sundays.',
    latest_level_weight='Retain prior responsive 75/25 newest/previous-week smoothing.',
    short_growth_weight='Equal weight on weekly and fortnight growth evidence.',
    growth_shrinkage='Retain prior halving of noisy growth extrapolation.',
    weekly_growth_damping='Retain prior gradual damping without forcing a sign change.',
    log_sd_base='Prior conservative reporting-risk floors; slightly greater death uncertainty. Small retrospective samples and continuing disruptions do not justify narrowing.',
    log_sd_per_extra_week='Prior allowance for greater elapsed-lead uncertainty, including an extended bridge.',
    residual_rmse_inflation='Small-sample buffer above empirical log RMSE.',
    minimum_calibration_outcomes='At least four earlier completed residuals before empirical widening.',
    persistent_variance_fraction='Shared reporting/access conditions across intervals; judgment, not fitted.',
    cross_metric_shock_correlation='Shared national conditions with metric-specific noise; judgment, not a causal conversion.',
    additional_intervention_log_effect='No identified additional national effect beyond recent rates; benefits and disruptions both plausible.',
    additional_mobility_log_effect='Mobility inputs are stale and partial, with no identified current national effect.',
    backtest_first_origin='Post-July reconciliation regime; Saturday origins match current anchor.',
    paths='Monte Carlo precision for integer quantiles.', backtest_paths='Adequate simulation size for small retrospective samples.',
    seed='Date-derived reproducibility, not fitted.', backtest_seed_offset='Separate historical random streams.',
    rounding='Nonnegative integer path increments.', quantile_method='Order statistic preserves exact anchor shifts.',
    enforce_deaths_within_cases='Cumulative confirmed deaths cannot exceed cumulative confirmed cases.')

def load_series():
    series={m:{} for m in METRICS}
    for r in csv.DictReader(SOURCE.open()):
        d=date.fromisoformat(r['date'])
        if d>DATE: continue
        for m in METRICS:
            v=r['national_cumulative_confirmed_'+m]
            if v: series[m][d]=int(v)
    return series

def fit(series, anchor, leads):
    out={}
    for m in METRICS:
        endpoints=[series[m][anchor-timedelta(days=7*j)] for j in range(5)]
        w=[endpoints[j]-endpoints[j+1] for j in range(4)]
        assert min(w)>0
        a=PARAMS['latest_level_weight']; b=PARAMS['short_growth_weight']
        level=(a*w[0]+(1-a)*w[1])/7
        gs=math.log(w[0]/w[1]); gl=0.5*math.log((w[0]+w[1])/(w[2]+w[3]))
        growth=PARAMS['growth_shrinkage']*(b*gs+(1-b)*gl)
        rates=[]; h=0
        for day in range(1,max(leads)+1):
            h+=growth/7*PARAMS['weekly_growth_damping']**((day-1)/7)
            rates.append(level*math.exp(h+PARAMS['additional_intervention_log_effect']+PARAMS['additional_mobility_log_effect']))
        starts=[0]+leads[:-1]
        out[m]=dict(anchor=series[m][anchor],endpoints=endpoints,weeks=w,level=level,
                    short_growth=gs,long_growth=gl,growth=growth,rates=rates,
                    centers=[sum(rates[a:b]) for a,b in zip(starts,leads)])
    return out

def scales(records, origin, leads):
    out={}; details=[]
    for m in METRICS:
        out[m]=[]
        for k,lead in enumerate(leads):
            errors=[r['log_error'] for r in records if r['metric']==m and r['k']==k and r['target']<=origin.isoformat()]
            rmse=math.sqrt(sum(e*e for e in errors)/len(errors)) if errors else None
            floor=PARAMS['log_sd_base'][m]+PARAMS['log_sd_per_extra_week']*max(0,(lead-7)/7)
            empirical=PARAMS['residual_rmse_inflation']*rmse if len(errors)>=PARAMS['minimum_calibration_outcomes'] else 0
            s=max(floor,empirical,out[m][-1] if k else 0)
            out[m].append(s)
            details.append(dict(metric=m,horizon=k+1,n=len(errors),log_rmse=rmse,floor=floor,scale=s))
    return out,details

def simulate(fitted, sd, n, seed):
    rng=random.Random(seed)
    values={(m,t):[[] for _ in range(4)] for m in METRICS for t in ('new','cumulative')}
    p=PARAMS['persistent_variance_fraction']; c=PARAMS['cross_metric_shock_correlation']
    caps=0
    for _ in range(n):
        u=rng.gauss(0,1)
        z={m:math.sqrt(c)*u+math.sqrt(1-c)*rng.gauss(0,1) for m in METRICS}
        cumulative={m:fitted[m]['anchor'] for m in METRICS}
        sums={m:0 for m in METRICS}
        for k in range(4):
            common=rng.gauss(0,1)
            for m in METRICS:
                e=math.sqrt(c)*common+math.sqrt(1-c)*rng.gauss(0,1)
                shock=sd[m][k]*(math.sqrt(p)*z[m]+math.sqrt(1-p)*e)
                inc=math.floor(fitted[m]['centers'][k]*math.exp(shock)+0.5)
                if m=='deaths' and PARAMS['enforce_deaths_within_cases']:
                    room=cumulative['cases']-cumulative['deaths']
                    if inc>room: caps+=1; inc=room
                assert inc>=0
                cumulative[m]+=inc; sums[m]+=inc
                assert cumulative[m]==fitted[m]['anchor']+sums[m]
                values[m,'new'][k].append(inc)
                values[m,'cumulative'][k].append(cumulative[m])
    quantiles={}
    for key,intervals in values.items():
        quantiles[key]=[]
        for vals in intervals:
            vals.sort()
            quantiles[key].append([vals[(j*n+19)//20-1] for j in range(1,20)])
    return quantiles,caps

def score(q,y):
    wis=0.5*abs(y-q[9]); coverage={}
    for width in range(10,100,10):
        j=(100-width)//10-1; lo=q[j]; hi=q[18-j]; alpha=1-width/100
        score=hi-lo+2/alpha*(max(lo-y,0)+max(y-hi,0))
        wis+=alpha/2*score; coverage[str(width)]=int(lo<=y<=hi)
    return dict(wis=wis/9.5,coverage=coverage)

def validate(rows, fitted, anchor, targets):
    assert len(rows)==16
    assert len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
    for r in rows:
        assert list(r)==HEADER and r['country']=='DRC'
        k=int(r['horizon'][1:])-1
        assert r['horizon_date']==targets[k].isoformat() and targets[k].weekday()==6 and targets[k]>DATE
        assert r['days_from_anchor']==(targets[k]-anchor).days
        q=[r[x] for x in QCOLS]
        assert all(isinstance(x,int) and x>=0 for x in q) and q==sorted(q)
    for m in METRICS:
        inc=[r for r in rows if r['metric']==m and r['type']=='new']
        cum=[r for r in rows if r['metric']==m and r['type']=='cumulative']
        for q in QCOLS:
            assert cum[0][q]==fitted[m]['anchor']+inc[0][q]
            assert all(r[q]>=fitted[m]['anchor'] for r in cum)
            assert [r[q] for r in cum]==sorted(r[q] for r in cum)
    assert all((targets[k]-targets[k-1]).days==7 for k in range(1,4))

def main():
    series=load_series(); anchor=max(set(series['cases'])|set(series['deaths']))
    # Latest reported value per metric; the current anchor contains both.
    anchors={m:max(d for d in series[m] if d<=anchor) for m in METRICS}
    assert all(d==anchor for d in anchors.values()), 'Update fit for asynchronous metric endpoints.'
    first=DATE+timedelta(days=(6-DATE.weekday())%7 or 7)
    targets=[first+timedelta(days=7*k) for k in range(4)]
    leads=[(d-anchor).days for d in targets]; fitted=fit(series,anchor,leads)
    records=[]; evaluations=[]
    origin=date.fromisoformat(PARAMS['backtest_first_origin']); index=0
    while origin<anchor:
        try: f=fit(series,origin,leads)
        except KeyError: origin+=timedelta(days=7); continue
        sd,_=scales(records,origin,leads)
        quant,_=simulate(f,sd,PARAMS['backtest_paths'],PARAMS['seed']+PARAMS['backtest_seed_offset']+index)
        for m in METRICS:
            for k,lead in enumerate(leads):
                end=origin+timedelta(days=lead); start=origin if k==0 else origin+timedelta(days=leads[k-1])
                if end>anchor or end not in series[m] or start not in series[m]: continue
                observed=series[m][end]-series[m][start]
                if observed<=0: continue
                records.append(dict(origin=origin.isoformat(),target=end.isoformat(),metric=m,k=k,
                    observed=observed,center=f[m]['centers'][k],log_error=math.log(observed/f[m]['centers'][k])))
                for kind in ('new','cumulative'):
                    y=observed if kind=='new' else series[m][end]
                    q=quant[m,kind][k]
                    evaluations.append(dict(origin=origin.isoformat(),target=end.isoformat(),metric=m,type=kind,
                        horizon=k+1,observed=y,quantiles=q,**score(q,y)))
        origin+=timedelta(days=7);index+=1
    sd,calibration=scales(records,anchor,leads)
    quant,caps=simulate(fitted,sd,PARAMS['paths'],PARAMS['seed'])
    rows=[]
    for m in METRICS:
        for kind in ('new','cumulative'):
            for k,t in enumerate(targets):
                r=dict(forecast_date=DATE.isoformat(),anchor_date=anchor.isoformat(),days_from_anchor=leads[k],
                       country='DRC',metric=m,type=kind,horizon=f'+{k+1}',horizon_date=t.isoformat())
                r.update(zip(QCOLS,quant[m,kind][k])); rows.append(r)
    validate(rows,fitted,anchor,targets)
    Path('forecasts/numbers').mkdir(parents=True,exist_ok=True)
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        output=Path(f'forecasts/numbers/{DATE}_full{suffix}.csv')
        reasoning=Path(f'reasoning/{DATE}_numbers-forecast-full{suffix}.md')
        diagnostics=Path(f'reasoning/{DATE}_numbers-diagnostics{suffix}.json')
        if not any(p.exists() for p in (output,reasoning,diagnostics)): break
        version+=1
    prior_path=Path('prior_forecasts/numbers/2026-10-27_full.csv')
    prior=list(csv.DictReader(prior_path.open()))
    prior_comparison=[]
    for m in METRICS:
        r=next(r for r in prior if r['metric']==m and r['type']=='new' and r['horizon']=='+1')
        pa=date.fromisoformat(r['anchor_date']); pt=date.fromisoformat(r['horizon_date'])
        latest=max(d for d in series[m] if pa<d<=min(pt,anchor))
        oldfit=fit(series,pa,[(pt-pa).days+7*k for k in range(4)])
        partial=series[m][latest]-series[m][pa]
        prior_comparison.append(dict(metric=m,anchor=str(pa),target=str(pt),last_observed=str(latest),
            observed_partial=partial,days_observed=(latest-pa).days,days_total=(pt-pa).days,
            prior_median=int(r['median']),prior_lo90=int(r['lo90']),prior_hi90=int(r['hi90']),
            reconstructed_partial_center=sum(oldfit[m]['rates'][:(latest-pa).days]),
            old_level=oldfit[m]['level'],old_growth=oldfit[m]['growth'],endpoint_observed=pt in series[m]))
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE,Path(__file__),Path('reasoning/code/numbers_2026-11-03_context.md'),prior_path,Path('reasoning/2026-10-27_numbers-forecast-full.md')]}
    diag=dict(forecast_date=str(DATE),cutoff=CUTOFF,anchor=str(anchor),leads=leads,parameters=PARAMS,
              fitted=fitted,calibration=calibration,residuals=records,evaluations=evaluations,
              prior_comparison=prior_comparison,death_cap_events=caps,rows=rows,hashes=hashes,python=sys.version)
    with output.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=HEADER);w.writeheader();w.writerows(rows)
    diagnostics.write_text(json.dumps(diag,indent=2)+'\n')
    md=[f'DRC reported confirmed count forecast — {DATE}\n',f'CSV: `{output}`. Anchor: **{anchor}: {fitted["cases"]["anchor"]:,} confirmed cases and {fitted["deaths"]["anchor"]:,} confirmed deaths**. Information cutoff: **{CUTOFF}**.\n',
        Path('reasoning/code/numbers_2026-11-03_context.md').read_text(),
        '\nForecast intervals (start excluded, end included):\n', '| Horizon | Interval | Days | Days from anchor |','|---|---|---:|---:|']
    prev=anchor
    for k,t in enumerate(targets):
        md.append(f'| +{k+1} | {prev} to {t} | {(t-prev).days} | {leads[k]} |');prev=t
    md+=['\nThe bridge includes unreported days between anchor and issue date. Later intervals are seven days. Neither missing dates nor the unobserved 1 November endpoint are treated as zeros.\n',
         '| Weekly endpoints, newest first | Cases | Deaths |','|---|---:|---:|']
    for j in range(4):
        cells=[]
        for m in METRICS:
            e=fitted[m]['endpoints'];cells.append(f'{e[j]} − {e[j+1]} = {e[j]-e[j+1]}')
        md.append(f'| {anchor-timedelta(days=7*(j+1))} to {anchor-timedelta(days=7*j)} | '+ ' | '.join(cells)+' |')
    for m in METRICS:
        f=fitted[m];w=f['weeks']
        md.append(f'\n{m.capitalize()}: newest week versus previous = {w[0]}/{w[1]}−1 = {100*(w[0]/w[1]-1):.2f}%; latest fortnight versus previous = ({w[0]}+{w[1]})/({w[2]}+{w[3]})−1 = {100*((w[0]+w[1])/(w[2]+w[3])-1):.2f}%. L=(0.75×{w[0]}+0.25×{w[1]})/7={f["level"]:.6f} per day. Weekly log growth after shrinkage = {f["growth"]:.6f}.')
    md.append(f'\nReported cumulative death/case ratio is {fitted["deaths"]["anchor"]}/{fitted["cases"]["anchor"]}={100*fitted["deaths"]["anchor"]/fitted["cases"]["anchor"]:.2f}%; newest weekly increment ratio is {fitted["deaths"]["weeks"][0]}/{fitted["cases"]["weeks"][0]}={100*fitted["deaths"]["weeks"][0]/fitted["cases"]["weeks"][0]:.2f}%. Neither ratio estimates eventual fatality risk. Deaths have their own fitted level and growth; no fixed case-to-death ratio or reporting lag is imposed. Weekly growth is tempered by the longer window; no turning point is imposed.\n')
    md.append('The mounted prior forecast and its reasoning were read as a prior, not copied. Only its first target (1 November) has calendar-matured; its reference endpoint is absent, so no endpoint error, coverage or WIS is assigned. Partial comparisons follow:\n')
    for p in prior_comparison:
        md.append(f'- {p["metric"]}: {p["days_observed"]} of {p["days_total"]} days observed through {p["last_observed"]}: increase {p["observed_partial"]}; published full-interval median {p["prior_median"]}, 90% interval {p["prior_lo90"]}–{p["prior_hi90"]}. Reconstructing the documented prior deterministic center over those observed days gives {p["reconstructed_partial_center"]:.1f}; this is a trajectory check, not a published partial-interval forecast. Daily level changes {p["old_level"]:.6f} → {fitted[p["metric"]]["level"]:.6f}, and weekly log growth {p["old_growth"]:.6f} → {fitted[p["metric"]]["growth"]:.6f}.')
    md.append('\nThe update responds to slower recent increments, especially deaths, by reducing extrapolated growth. Partial observations are near or below the reconstructed prior centers; they do not justify a separate bias correction. Judgment floors and dependence are retained, with an additional week of retrospective outcomes for calibration.\n')
    md+=['Run `python reasoning/code/forecast_2026-11-03_numbers_full.py` from the repository root (standard library only). The generator produces CSV, this reasoning, and diagnostics, choosing the next common free `_vN` suffix on reruns. Evidence prose is `reasoning/code/numbers_2026-11-03_context.md`; diagnostics are `'+str(diagnostics)+'`.\n',
    'For newest-to-oldest complete weekly increments W0…W3, the calculation is:\n',
    '```text\nL = (0.75 W0 + 0.25 W1)/7\ng_short = log(W0/W1)\ng_long = 0.5 log((W0+W1)/(W2+W3))\ng = 0.5 (0.5 g_short + 0.5 g_long)\nH(d) = sum[u=1..d] (g/7) * 0.8**((u-1)/7)\nr(d) = L * exp(H(d) + additional_intervention_log_effect + additional_mobility_log_effect)\nB[k] = sum r(d) over forecast interval k\n```\n',
    'L is placed at the anchor without an extra midpoint correction. This is a damped statistical extrapolation of reported counts, not a mechanistic transmission model.\n',
    '| Metric | g_short | g_long | g | B1 | B2 | B3 | B4 |','|---|---:|---:|---:|---:|---:|---:|---:|']
    for m in METRICS:
        f=fitted[m];md.append('| '+m+' | '+' | '.join(f'{x:.6f}' for x in [f['short_growth'],f['long_growth'],f['growth']]+f['centers'])+' |')
    md+=['\nNamed judgment parameters (values are model choices, not inferred causal effects):\n','| Parameter | Value | Basis |','|---|---|---|']
    for k,v in PARAMS.items(): md.append(f'| {k} | {v} | {BASIS[k]} |')
    md+=['\nRetrospective origins are Saturdays starting 8 August, with the same 8/7/7/7-day structure. Only exactly observed endpoints are scored. At each origin, scale estimation uses only earlier-origin outcomes completed by that origin. All data nevertheless come from the current frozen vintage: this is not a historical release-vintage backtest.\n',
    'Log residual = log(observed interval increment / B[k]). Scale is the maximum of the elapsed-lead floor, 1.15×log-RMSE when at least four earlier completed residuals exist, and the preceding horizon scale. Floor = metric base + 0.08×max(0,(days_from_anchor−7)/7). Final fit uses all eligible residuals through the anchor.\n',
    '| Metric | Horizon | N | Log RMSE | Floor | Final log SD |','|---|---:|---:|---:|---:|---:|']
    for r in calibration:md.append(f'| {r["metric"]} | +{r["horizon"]} | {r["n"]} | {r["log_rmse"]:.4f} | {r["floor"]:.4f} | {r["scale"]:.4f} |')
    md+=['\nRetrospective new-count coverage (all nine levels and cumulative results are in diagnostics):\n','| Metric | Horizon | N | 50% coverage | 90% coverage | Mean WIS |','|---|---:|---:|---:|---:|---:|']
    for m in METRICS:
        for k in range(4):
            es=[e for e in evaluations if e['metric']==m and e['type']=='new' and e['horizon']==k+1];n=len(es)
            md.append(f'| {m} | +{k+1} | {n} | {100*sum(e["coverage"]["50"] for e in es)/n:.1f}% | {100*sum(e["coverage"]["90"] for e in es)/n:.1f}% | {sum(e["wis"] for e in es)/n:.3f} |')
    md+=['\nWIS = [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 over the nine central intervals. Interval score = upper−lower + (2/alpha)×max(lower−observed,0) + (2/alpha)×max(observed−upper,0), alpha=1−central width. Small overlapping final-vintage samples cannot establish exact calibration. These are calibration-informed nominal central intervals; empirical overcoverage is disclosed rather than presented as proof of exact coverage. Conservative floors allow for reporting/access disruptions absent from historical residuals.\n',
    'Each simulated joint path draws independent standard normals U, V_m, A_k and D_mk:\n',
    '```text\nZ_m = sqrt(0.60)*U + sqrt(0.40)*V_m\nE_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk\nshock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)\nnew_mk = floor(B_mk * exp(shock_mk) + 0.5)\ncumulative_mk = anchor_m + sum[j<=k] new_mj\n```\n',
    f'Within-metric cross-horizon log-shock correlation is 0.65; cross-metric same-interval correlation is 0.60; cross-metric different-interval correlation is 0.39. Death increments are capped only if necessary to keep cumulative deaths within cumulative cases; this activated {caps} times in {PARAMS["paths"]:,} paths. Rounding creates a discrete lognormal count distribution; additional Poisson variation is not separately layered on the empirical/judgment reporting uncertainty.\n',
    'For each marginal, sort all paths and take order statistic ceil(n×p) for p=.05,.10,…,.95. loX/hiX use (50−X/2)/(50+X/2) percentiles. All 304 CSV quantiles are computed from paths. Cumulative quantiles are calculated directly and generally do not add; the fixed-anchor first-interval identity is exact. The eight-day bridge increases total and relative uncertainty; later relative uncertainty rises with elapsed lead. Persistent shared shocks increase cumulative uncertainty as intervals accumulate.\n',
    '| Metric | Type | Sunday | Median | lo90 | hi90 |','|---|---|---|---:|---:|---:|']
    for r in rows:md.append(f'| {r["metric"]} | {r["type"]} | {r["horizon_date"]} | {r["median"]} | {r["lo90"]} | {r["hi90"]} |')
    md.append('\nValidation passed: exact header, 16 unique rows, all integer and nonnegative quantiles in order, correct Sundays and interval lengths, cumulative anchor floors and horizon monotonicity, exact first-horizon anchor shifts, and pathwise cumulative identities. Independent validation: `python reasoning/code/validate_2026-11-03_numbers_full.py '+str(output)+'`.\n')
    md.append('This forecasts reported confirmed counts only. It does not forecast spillover, ascertainment fractions, or the probability/timing of a curve-shape change. Uncertainty is conditional on the fixed anchors; exact tail calibration remains weakly identified.\n')
    md.append('Input and code SHA-256 hashes:\n'+'\n'.join(f'- `{p}`: `{h}`' for p,h in hashes.items()))
    reasoning.write_text('\n'.join(md)+'\n')
    print(json.dumps(dict(csv=str(output),reasoning=str(reasoning),diagnostics=str(diagnostics),anchor=str(anchor),anchors={m:fitted[m]['anchor'] for m in METRICS},death_caps=caps),indent=2))

if __name__=='__main__':main()
