"""Reproducible reported-count forecast; Python standard library only.

Run from /work: python reasoning/code/forecast_2026-11-10_numbers_full.py
Every discretionary numerical choice is declared in PARAMETERS with its rationale.
No network access; no operational biological inputs. Outputs are versioned together.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import platform
import random

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = dt.date(2026, 11, 10)
ISSUE_TIME = '2026-11-10T06:09:12Z'
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
SCRIPT = 'reasoning/code/forecast_2026-11-10_numbers_full.py'
CONTEXT = ROOT / 'reasoning/code/numbers_2026-11-10_context.md'
METRICS = ('cases', 'deaths')
PARAMETERS = {
    'history_weeks': (4, 'Four complete weeks balance recent dynamics and reporting noise.'),
    'week_days': (7, 'Calendar definition.'),
    'horizons': (4, 'Four Sundays required by the task.'),
    'latest_level_weight': (0.75, 'Retain responsive 75/25 recent-week smoothing from the prior, reassessed against new observations.'),
    'short_growth_weight': (0.5, 'Equal weight on weekly and fortnight growth contrasts.'),
    'growth_shrinkage': (0.5, 'Halve noisy growth extrapolation; slower reports need not imply a sustained decline.'),
    'weekly_growth_damping': (0.8, 'Damp the magnitude of projected growth without forcing a sign reversal.'),
    'log_sd_base': ({'cases': 0.25, 'deaths': 0.27}, 'Retain conservative prior reporting-risk floors, slightly higher for deaths; continued disruption discourages narrowing.'),
    'log_sd_per_extra_week': (0.08, 'Prior elapsed-lead uncertainty allowance; includes the extra bridge day.'),
    'residual_rmse_inflation': (1.15, 'Small-sample buffer above retrospective log RMSE.'),
    'minimum_calibration_outcomes': (4, 'Require four completed earlier outcomes before empirical scale estimation.'),
    'persistent_variance_fraction': (0.65, 'Shared reporting/access conditions create correlated uncertainty across horizons; judgment rather than fitted dependence.'),
    'cross_metric_shock_correlation': (0.6, 'Shared national conditions with separate case and death processes; not a fatality conversion.'),
    'additional_intervention_log_effect': (0.0, 'No identified additional national effect of pharmaceutical or other interventions beyond the observed trend.'),
    'additional_mobility_log_effect': (0.0, 'Stale, partial mobility data cannot identify a November national effect.'),
    'backtest_first_origin': ('2026-08-22', 'Saturday origins whose four-week fitting windows begin after the July reconciliation episode; stricter than the prior August 8 start.'),
    'paths': (200000, 'Monte Carlo precision for integer marginal quantiles.'),
    'backtest_paths': (20000, 'Simulation size for small retrospective validation samples.'),
    'seed': (20261110, 'Date-derived reproducible random stream, not tuned.'),
    'backtest_seed_offset': (1000, 'Separate historical simulation streams.'),
    'rounding': ('floor(x+0.5)', 'Discretise nonnegative simulated interval increments.'),
    'quantile_method': ('empirical inverse CDF', 'Integer order statistics preserve exact anchor translation.'),
    'enforce_deaths_within_cases': (True, 'Pathwise cumulative confirmed deaths cannot exceed cumulative confirmed cases.'),
}
P = {k: v[0] for k, v in PARAMETERS.items()}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + QCOLS
DAY = dt.timedelta(days=1)


def read_series():
    data = {m: {} for m in METRICS}
    for row in csv.DictReader(SOURCE.open()):
        day = dt.date.fromisoformat(row['date'])
        if row['nom'] != 'DRC' or day > FORECAST_DATE:
            continue
        for m in METRICS:
            value = row['national_cumulative_confirmed_' + m]
            if value.strip():
                assert day not in data[m]
                data[m][day] = int(value)
    return data


def horizons():
    first = FORECAST_DATE + DAY
    while first.weekday() != 6:
        first += DAY
    return [first + dt.timedelta(days=P['week_days'] * k) for k in range(P['horizons'])]


def fit(series, origin, ends):
    dates = [origin - dt.timedelta(days=P['week_days'] * k) for k in range(P['history_weeks'] + 1)]
    if any(d not in series for d in dates):
        return None
    weekly = [series[dates[k]] - series[dates[k+1]] for k in range(P['history_weeks'])]
    if min(weekly) <= 0:
        return None
    w = P['latest_level_weight']
    level = (w * weekly[0] + (1-w) * weekly[1]) / P['week_days']
    short = math.log(weekly[0]/weekly[1])
    long = math.log(sum(weekly[:2])/sum(weekly[2:])) / 2
    g = P['growth_shrinkage'] * (P['short_growth_weight']*short + (1-P['short_growth_weight'])*long)
    daily = []
    integrated = 0.0
    for day in range(1, max(ends)+1):
        integrated += g / P['week_days'] * P['weekly_growth_damping'] ** ((day-1)/P['week_days'])
        daily.append(level * math.exp(integrated + P['additional_intervention_log_effect'] + P['additional_mobility_log_effect']))
    starts = [0] + ends[:-1]
    base = [sum(daily[a:b]) for a,b in zip(starts,ends)]
    return {'weekly':weekly, 'endpoints':[{'date':str(d),'count':series[d]} for d in dates], 'level':level, 'g_short':short, 'g_long':long, 'g':g, 'base':base, 'daily':daily}


def calibration_records(data, anchor, ends):
    records=[]
    origin=dt.date.fromisoformat(P['backtest_first_origin'])
    while origin < anchor:
        fs = {m:fit(data[m],origin,ends) for m in METRICS}
        if all(fs.values()):
            for m in METRICS:
                for k,end in enumerate(ends):
                    start = origin + dt.timedelta(days=0 if k==0 else ends[k-1])
                    target = origin + dt.timedelta(days=end)
                    if target<=anchor and start in data[m] and target in data[m]:
                        actual=data[m][target]-data[m][start]
                        if actual>0:
                            records.append({'origin':str(origin),'target':str(target),'metric':m,'k':k,'actual_new':actual,'actual_cumulative':data[m][target],'base':fs[m]['base'][k],'log_error':math.log(actual/fs[m]['base'][k])})
        origin += dt.timedelta(days=P['week_days'])
    return records


def scales(records, at, ends):
    out={}
    audit=[]
    for m in METRICS:
        out[m]=[]
        for k,end in enumerate(ends):
            # Earlier forecast origins only, outcomes completed at this origin.
            errors=[r['log_error'] for r in records if r['metric']==m and r['k']==k and r['target']<=str(at) and r['origin']<str(at)]
            rmse=math.sqrt(sum(x*x for x in errors)/len(errors)) if errors else None
            floor=P['log_sd_base'][m]+P['log_sd_per_extra_week']*max(0,(end-P['week_days'])/P['week_days'])
            empirical=P['residual_rmse_inflation']*rmse if len(errors)>=P['minimum_calibration_outcomes'] else 0
            sd=max(floor,empirical,out[m][-1] if k else 0)
            out[m].append(sd)
            audit.append({'metric':m,'horizon':k+1,'n':len(errors),'rmse':rmse,'floor':floor,'sd':sd})
    return out,audit


def sample(fits, sd, anchors, paths, seed):
    rng=random.Random(seed)
    values={m:{t:[[] for _ in range(P['horizons'])] for t in ('new','cumulative')} for m in METRICS}
    rho=P['cross_metric_shock_correlation']; persistent=P['persistent_variance_fraction']
    c1,c2=math.sqrt(rho),math.sqrt(1-rho)
    p1,p2=math.sqrt(persistent),math.sqrt(1-persistent)
    capped=0
    for _ in range(paths):
        shared=rng.gauss(0,1)
        z={m:c1*shared+c2*rng.gauss(0,1) for m in METRICS}
        cumulative=anchors.copy()
        for k in range(P['horizons']):
            common=rng.gauss(0,1)
            increments={}
            for m in METRICS:
                e=c1*common+c2*rng.gauss(0,1)
                shock=sd[m][k]*(p1*z[m]+p2*e)
                increments[m]=math.floor(fits[m]['base'][k]*math.exp(shock)+0.5)
            if P['enforce_deaths_within_cases']:
                limit=cumulative['cases']+increments['cases']-cumulative['deaths']
                if increments['deaths']>limit:
                    increments['deaths']=max(0,limit);capped+=1
            for m in METRICS:
                cumulative[m]+=increments[m]
                values[m]['new'][k].append(increments[m])
                values[m]['cumulative'][k].append(cumulative[m])
            assert cumulative['deaths']<=cumulative['cases']
    quantiles={}
    for m in METRICS:
        quantiles[m]={}
        for t in ('new','cumulative'):
            quantiles[m][t]=[]
            for xs in values[m][t]:
                xs.sort()
                quantiles[m][t].append([xs[math.ceil(q*paths)-1] for q in PROBS])
    return quantiles,capped


def score(q,actual):
    coverage={}
    total=0.5*abs(actual-q[9])
    for width in range(10,100,10):
        lo=q[QCOLS.index('lo'+str(width))];hi=q[QCOLS.index('hi'+str(width))]
        alpha=1-width/100
        coverage[str(width)]=int(lo<=actual<=hi)
        interval=hi-lo+2/alpha*(max(lo-actual,0)+max(actual-hi,0))
        total+=alpha/2*interval
    return {'coverage':coverage,'wis':total/9.5,'median_error':q[9]-actual}


def validate(rows, anchors, anchor, dates):
    assert len(rows)==16 and len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
    for r in rows:
        assert list(r)==HEADER and r['country']=='DRC'
        k=int(r['horizon'][1:])-1
        assert r['forecast_date']==str(FORECAST_DATE) and r['anchor_date']==str(anchor)
        assert r['horizon_date']==str(dates[k]) and dates[k].weekday()==6 and dates[k]>FORECAST_DATE
        assert r['days_from_anchor']==(dates[k]-anchor).days
        q=[r[c] for c in QCOLS]
        assert all(isinstance(x,int) and x>=0 for x in q) and q==sorted(q)
    for m in METRICS:
        new=[r for r in rows if r['metric']==m and r['type']=='new']
        cum=[r for r in rows if r['metric']==m and r['type']=='cumulative']
        for c in QCOLS:
            assert cum[0][c]==anchors[m]+new[0][c]
            assert all(r[c]>=anchors[m] for r in cum)
            assert all(cum[k][c]<=cum[k+1][c] for k in range(3))
    assert all((dates[k]-dates[k-1]).days==7 for k in range(1,4))


def main():
    data=read_series()
    anchor=max(max(s) for s in data.values())
    anchor_dates={m:max(d for d in data[m] if d<=anchor) for m in METRICS}
    anchors={m:data[m][anchor_dates[m]] for m in METRICS}
    dates=horizons();ends=[(d-anchor).days for d in dates]
    fits={m:fit(data[m],anchor,ends) for m in METRICS}
    assert all(fits.values()) and all(d==anchor for d in anchor_dates.values())
    records=calibration_records(data,anchor,ends)
    sd,scale_audit=scales(records,anchor,ends)
    quantiles,capped=sample(fits,sd,anchors,P['paths'],P['seed'])
    rows=[]
    for m in METRICS:
        for t in ('new','cumulative'):
            for k,d in enumerate(dates):
                row=dict(zip(HEADER[:8],[str(FORECAST_DATE),str(anchor),ends[k],'DRC',m,t,'+'+str(k+1),str(d)]))
                row.update(zip(QCOLS,quantiles[m][t][k]));rows.append(row)
    validate(rows,anchors,anchor,dates)
    evaluations=[]
    for i,origin_str in enumerate(sorted(set(r['origin'] for r in records))):
        origin=dt.date.fromisoformat(origin_str)
        historical_fits={m:fit(data[m],origin,ends) for m in METRICS}
        historical_sd,_=scales(records,origin,ends)
        historical_q,_=sample(historical_fits,historical_sd,{m:data[m][origin] for m in METRICS},P['backtest_paths'],P['seed']+P['backtest_seed_offset']+i)
        for r in records:
            if r['origin']!=origin_str:continue
            for t in ('new','cumulative'):
                ev={k:r[k] for k in ['origin','target','metric','k']};ev['type']=t
                ev.update(score(historical_q[r['metric']][t][r['k']],r['actual_'+t]));evaluations.append(ev)
    summaries=[]
    for m in METRICS:
        for t in ('new','cumulative'):
            for k in range(P['horizons']):
                es=[e for e in evaluations if e['metric']==m and e['type']==t and e['k']==k]
                summaries.append({'metric':m,'type':t,'horizon':k+1,'n':len(es),'coverage':{str(w):sum(e['coverage'][str(w)] for e in es)/len(es) for w in range(10,100,10)},'mean_wis':sum(e['wis'] for e in es)/len(es)})
    prior=[]
    for path in sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv')):
        for r in csv.DictReader(path.open()):
            target=dt.date.fromisoformat(r['horizon_date'])
            if target>=FORECAST_DATE or r['country']!='DRC' or r['type']!='new':continue
            m=r['metric'];pa=dt.date.fromisoformat(r['anchor_date']);k=int(r['horizon'][1:])-1
            start=pa if k==0 else target-dt.timedelta(days=7)
            result={'file':str(path.relative_to(ROOT)),'metric':m,'target':str(target),'published_median':int(r['median']),'published_lo90':int(r['lo90']),'published_hi90':int(r['hi90'])}
            if target in data[m] and start in data[m]:
                actual=data[m][target]-data[m][start];result.update(status='scored',actual=actual,**score([int(r[c]) for c in QCOLS],actual))
            else:
                last=max(d for d in data[m] if start<=d<=target)
                observed=data[m][last]-data[m][start]
                prior_fit=fit(data[m],pa,[(target-pa).days+7*j for j in range(4)])
                partial_center=sum(prior_fit['daily'][(start-pa).days:(last-pa).days])
                result.update(status='endpoint unavailable; partial trajectory check only',observed_through=str(last),observed_days=(last-start).days,full_days=(target-start).days,partial_observed=observed,reconstructed_partial_center=partial_center,partial_difference_fraction=observed/partial_center-1,prior_level=prior_fit['level'],prior_growth=prior_fit['g'])
            prior.append(result)
    diagnostics={'issue_time':ISSUE_TIME,'python_version':platform.python_version(),'input_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'parameters':P,'anchor':str(anchor),'anchors':anchors,'horizon_dates':list(map(str,dates)),'ends':ends,'fits':fits,'scale_audit':scale_audit,'death_caps':capped,'calibration_records':records,'backtest_evaluations':evaluations,'backtest_summary':summaries,'prior_comparison':prior,'validation':'passed all path and marginal checks'}
    (ROOT/'forecasts/numbers').mkdir(parents=True,exist_ok=True)
    version=1
    while True:
        suffix='' if version==1 else '_v'+str(version)
        csv_path=ROOT/f'forecasts/numbers/{FORECAST_DATE}_full{suffix}.csv'
        md_path=ROOT/f'reasoning/{FORECAST_DATE}_numbers-forecast-full{suffix}.md'
        diag_path=ROOT/f'reasoning/{FORECAST_DATE}_numbers-diagnostics{suffix}.json'
        if not any(p.exists() for p in [csv_path,md_path,diag_path]):break
        version+=1
    text=CONTEXT.read_text()+ '\n\n'
    text+=f'CSV: `{csv_path.relative_to(ROOT)}`. Anchor: **{anchor}: {anchors["cases"]:,} confirmed cases and {anchors["deaths"]:,} confirmed deaths**. Both metric observations share this date.\n\n'
    text+='| Horizon | Interval (start excluded, end included) | Interval days | Days from anchor |\n|---|---|---:|---:|\n'
    for k,d in enumerate(dates):text+=f'| +{k+1} | {anchor if k==0 else dates[k-1]} to {d} | {ends[k] if k==0 else 7} | {ends[k]} |\n'
    text+='\nThe first interval includes days between the anchor and issue date. Those unreported days are forecast, not counted as zero.\n\n'
    text+='| Weekly interval, newest first | Cases | Deaths |\n|---|---:|---:|\n'
    for k in range(4):
        right=anchor-dt.timedelta(days=7*k);left=right-dt.timedelta(days=7)
        terms=[f'{data[m][right]} − {data[m][left]} = {fits[m]["weekly"][k]}' for m in METRICS]
        text+=f'| {left} to {right} | '+ ' | '.join(terms)+' |\n'
    text+='\n'
    for m in METRICS:
        f=fits[m];w=f['weekly']
        text+=f'{m.capitalize()}: newest week versus previous = {w[0]}/{w[1]}−1 = {100*(w[0]/w[1]-1):.2f}%; latest fortnight versus previous = ({w[0]}+{w[1]})/({w[2]}+{w[3]})−1 = {100*(sum(w[:2])/sum(w[2:])-1):.2f}%. L=(0.75×{w[0]}+0.25×{w[1]})/7={f["level"]:.6f} per day; damped weekly log-growth input g={f["g"]:.6f}.\n\n'
    text+=f'The cumulative reported death/case ratio is {anchors["deaths"]}/{anchors["cases"]}={anchors["deaths"]/anchors["cases"]:.2%}; the newest weekly increment ratio is {fits["deaths"]["weekly"][0]}/{fits["cases"]["weekly"][0]}={fits["deaths"]["weekly"][0]/fits["cases"]["weekly"][0]:.2%}. These ratios are not eventual fatality probabilities. Deaths have their own level and trend, with no fixed case-to-death multiplier or inferred delay.\n\n'
    text+='The mounted prior reasoning `reasoning/2026-11-03_numbers-forecast-full.md` and its CSV were read as a prior. Only the 8 November target has calendar-matured; the current frozen reference still lacks that endpoint. No endpoint accuracy or coverage is asserted.\n\n'
    for r in prior:
        text+=f'- {r["metric"]}: {r["observed_days"]}/{r["full_days"]} days observed through {r["observed_through"]}, increase {r["partial_observed"]}; full-interval published median {r["published_median"]}, 90% interval {r["published_lo90"]}–{r["published_hi90"]}. Reconstructing the prior documented center through the observed day gives {r["reconstructed_partial_center"]:.2f}, so observations are {abs(100*r["partial_difference_fraction"]):.2f}% below that center. This is a partial trajectory check, not scoring a published partial forecast. Level changes {r["prior_level"]:.6f} → {fits[r["metric"]]["level"]:.6f}; g changes {r["prior_growth"]:.6f} → {fits[r["metric"]]["g"]:.6f}.\n'
    text+='\nThe slower observations lower both fitted levels and growth. No separate bias adjustment is made from an incomplete endpoint. Prior uncertainty floors and dependence are retained because the small comparison does not justify narrowing them, especially with new response disruptions. Retrospective evaluation now starts on 22 August rather than 8 August so its entire four-week fit window follows the July reconciliation episode; this is a regime choice, not selection by forecast score.\n\n'
    text+=f'Reproduce with `python {SCRIPT}` (Python standard library only; run used {platform.python_version()}). The script creates the CSV, this reasoning and `{diag_path.relative_to(ROOT)}`, choosing the next common free `_vN` suffix on reruns. Evidence prose is `{CONTEXT.relative_to(ROOT)}`. Input SHA-256: `{diagnostics["input_sha256"]}`.\n\n'
    text+='For newest-to-oldest weekly increases W0…W3, the deterministic center is:\n\n```text\nL = (0.75 W0 + 0.25 W1) / 7\ng_short = log(W0/W1)\ng_long = 0.5 log((W0+W1)/(W2+W3))\ng = 0.5 (0.5 g_short + 0.5 g_long)\nH(d) = sum[u=1..d] (g/7) * 0.8**((u-1)/7)\nr(d) = L * exp(H(d) + additional_intervention_log_effect + additional_mobility_log_effect)\nB[k] = sum r(d) over interval k\n```\n\nL is placed at the anchor without a midpoint extrapolation. This is a statistical model of reported increments, not a mechanistic transmission model. The negative fitted trends reflect slower recent reported growth; no future sign change is imposed.\n\n'
    text+='| Metric | g_short | g_long | g | B1 | B2 | B3 | B4 |\n|---|---:|---:|---:|---:|---:|---:|---:|\n'
    for m,f in fits.items():text+='| '+m+' | '+' | '.join(f'{v:.6f}' for v in [f['g_short'],f['g_long'],f['g']]+f['base'])+' |\n'
    text+='\nAll judgment parameters are explicit in the code:\n\n| Parameter | Value | Basis |\n|---|---|---|\n'
    for name,(value,basis) in PARAMETERS.items():text+=f'| {name} | {value} | {basis} |\n'
    text+='\nThe distribution is calibration-informed rather than proven to have exact nominal coverage. Saturday retrospective origins use exactly the current 8/7/7/7-day interval structure. Only observed start/end dates and positive increments are eligible; no missing endpoint is interpolated. Historical fits use only observations dated at or before the origin; their scale estimates use only earlier-origin residuals whose outcomes are completed by that origin. Nevertheless, all observations are from the current frozen vintage: historical publication delay and later revisions cannot be reconstructed. Origins and horizons overlap, limiting effective sample size.\n\n'
    text+='For each metric and horizon, residual = log(observed interval increase / B[k]). Scale = max(elapsed-lead floor, 1.15×log RMSE when at least four completed earlier residuals exist, previous-horizon scale). Floor = metric base + 0.08×max(0,(days_from_anchor−7)/7). Final scales use eligible outcomes completed by the anchor. Floors preserve allowance for reporting disruptions that smooth historical residuals may miss.\n\n'
    text+='| Metric | Horizon | N | Log RMSE | Floor | Final log SD |\n|---|---:|---:|---:|---:|---:|\n'
    for r in scale_audit:text+=f'| {r["metric"]} | +{r["horizon"]} | {r["n"]} | {r["rmse"]:.4f} | {r["floor"]:.4f} | {r["sd"]:.4f} |\n'
    text+='\nRetrospective coverage and WIS; all nine interval coverages and each scored outcome are in diagnostics:\n\n| Metric | Type | Horizon | N | 50% coverage | 90% coverage | Mean WIS |\n|---|---|---:|---:|---:|---:|---:|\n'
    for r in summaries:text+=f'| {r["metric"]} | {r["type"]} | +{r["horizon"]} | {r["n"]} | {r["coverage"]["50"]:.1%} | {r["coverage"]["90"]:.1%} | {r["mean_wis"]:.3f} |\n'
    text+='\nWIS = [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 for nine central intervals; interval score = upper−lower + (2/alpha)×max(lower−observed,0) + (2/alpha)×max(observed−upper,0), alpha=1−central width. Empirical overcoverage is disclosed, not interpreted as exact calibration. Reported 10–90% intervals are nominal central probabilities of this predictive distribution; few overlapping final-vintage outcomes cannot establish nine coverage rates reliably.\n\n'
    text+='Each path draws mutually independent standard normals U, V_m, A_k, D_mk and constructs:\n\n```text\nZ_m = sqrt(0.60)*U + sqrt(0.40)*V_m\nE_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk\nshock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)\nnew_mk = floor(B_mk * exp(shock_mk) + 0.5)\ncumulative_mk = anchor_m + sum[j<=k] new_mj\n```\n\n'
    text+=f'Within-metric cross-horizon log-shock correlation is 0.65; cross-metric same-interval correlation is 0.60 and cross-metric different-interval correlation is 0.39, before the count cap. Death increments are capped only if cumulative deaths would exceed cumulative cases; this activated {capped} times in {P["paths"]:,} paths. The discretised lognormal is the observation distribution; a separate Poisson draw is not added because scale calibration already concerns observed-count variability.\n\n'
    text+='Marginal quantile q is sorted_values[ceil(q×N)−1] for q=.05,.10,…,.95. loX uses q=(50−X/2)/100 and hiX uses q=(50+X/2)/100. Rounding occurs on each interval path before accumulation, never by adding marginal quantiles. Persistent shocks carry uncertainty across horizons; elapsed-lead scale increases and cumulative uncertainty accumulates. The eight-day bridge has both a longer exposure and a higher scale than a seven-day first interval. Cumulative quantiles are non-decreasing; weekly interval widths need not be, because interval length and declining centers also matter.\n\n'
    text+='| Metric | Type | Horizon/date | Median | Central 90% |\n|---|---|---|---:|---:|\n'
    for r in rows:text+=f'| {r["metric"]} | {r["type"]} | {r["horizon"]} / {r["horizon_date"]} | {r["median"]} | {r["lo90"]}–{r["hi90"]} |\n'
    text+='\nAll required checks passed: exact header, 16 unique metric×type×horizon rows, nonnegative integer and ordered quantiles, correct Sundays and elapsed days, eight-day bridge then seven-day intervals, cumulative quantiles at least the anchor and non-decreasing, and exact +1 anchor translation at every quantile. Each simulated path uses the same increments for cumulative totals. All counts are reproducible from the code and reference-series hash. The model conditions on fixed anchors and nonnegative increments and does not represent future downward revisions. Forecasts concern reported confirmed counts only; no curve-shape-change, spillover or under-ascertainment forecast is produced.\n'
    with csv_path.open('x',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=HEADER);writer.writeheader();writer.writerows(rows)
    md_path.write_text(text)
    diag_path.write_text(json.dumps(diagnostics,indent=2)+'\n')
    with csv_path.open() as f:
        reread=list(csv.DictReader(f))
    for r in reread:
        for c in QCOLS+['days_from_anchor']:r[c]=int(r[c])
    validate(reread,anchors,anchor,dates)
    print(json.dumps({'csv':str(csv_path.relative_to(ROOT)),'reasoning':str(md_path.relative_to(ROOT)),'anchors':anchors,'anchor_date':str(anchor),'validation':'passed','summary':[{k:r[k] for k in ['metric','type','horizon_date','median','lo90','hi90']} for r in rows]},indent=2))


if __name__=='__main__':
    main()
