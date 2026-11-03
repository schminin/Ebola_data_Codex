"""Reported confirmed counts only. Run from repository root with NumPy available.

All subjective modeling settings are named in P; no forecast quantiles are input.
No current-outbreak web data, biological parameters, or operational content used.
"""
import csv
import datetime as dt
import hashlib
import json
from pathlib import Path
import platform
import numpy as np

P = {
    'forecast_date': '2026-11-03',
    'issue_time': '2026-11-03T00:50:55Z',
    'seed': 20261103,
    'n_paths': 250000,
    'calibration_paths': 20000,
    'validation_paths': 40000,
    'fit_weeks': 4,
    'fit_weights': [1, 2, 3, 4],
    'latest_week_log_level_weight': 0.75,
    'slope_retention': 0.30,
    'weekly_trend_damping': 0.80,
    'level_log_sd': 0.13,
    'slope_log_sd_per_week': 0.10,
    'process_log_sd_per_sqrt_week': 0.12,
    'daily_gamma_shape': 12.0,
    'cross_metric_correlation': 0.65,
    'extra_intervention_log_effect_per_week': 0.0,
    'scale_candidates': [0.75, 1.0, 1.25, 1.5, 2.0],
    'calibration_origins': ['2026-08-01', '2026-08-08', '2026-08-15', '2026-08-22'],
    'validation_origins': ['2026-09-26', '2026-10-03', '2026-10-10', '2026-10-17'],
    'quantile_method': 'inverted_cdf',
    'negative_training_increment_policy': 'reject_origin',
    'missing_endpoint_policy': 'omit_target_or_reject_fit_without_imputation',
    'death_cumulative_cap': True,
}
METRICS = ['cases', 'deaths']
LEVELS = list(range(10, 100, 10))
QNAMES = [f'lo{i}' for i in range(90, 0, -10)] + ['median'] + [f'hi{i}' for i in LEVELS]
PROBS = np.arange(1, 20) / 20
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric',
          'type', 'horizon', 'horizon_date'] + QNAMES
SOURCE = Path('data/processed/DRC_numerical_data_daily.csv')
SCRIPT = 'reasoning/code/numbers_forecast_2026_11_03.py'


def read_series():
    out = {}
    for r in csv.DictReader(SOURCE.open()):
        day = dt.date.fromisoformat(r['date'])
        if r['nom'] != 'DRC' or day > dt.date.fromisoformat(P['issue_time'][:10]):
            continue
        out[day] = np.array([float(r['national_cumulative_confirmed_' + m])
                             if r['national_cumulative_confirmed_' + m] else np.nan
                             for m in METRICS])
    return out


def fit(series, origin):
    dates = [origin - dt.timedelta(days=7*k) for k in range(P['fit_weeks'], -1, -1)]
    values = np.array([series.get(d, [np.nan, np.nan]) for d in dates])
    weekly = np.diff(values, axis=0)
    if not np.isfinite(weekly).all() or (weekly <= 0).any():
        raise ValueError('Missing/nonpositive weekly training increment at ' + str(origin))
    x = np.column_stack([np.ones(P['fit_weeks']), np.arange(1-P['fit_weeks'], 1)])
    sw = np.sqrt(np.array(P['fit_weights']))
    coef = np.linalg.lstsq(x * sw[:, None], np.log(weekly) * sw[:, None], rcond=None)[0]
    w = P['latest_week_log_level_weight']
    level = (1-w)*coef[0] + w*np.log(weekly[-1])
    growth = P['slope_retention']*coef[1]
    return dict(dates=[str(d) for d in dates], values=values.tolist(), weekly=weekly.tolist(),
                wls_level=np.exp(coef[0]).tolist(), level=np.exp(level).tolist(),
                raw_slope=coef[1].tolist(), growth=growth.tolist(), log_level=level.tolist())


def simulate(fitted, anchor, endpoints, n, seed, scale):
    """Returns coherent N x four horizons x two metrics integer sample paths."""
    rng = np.random.default_rng(seed)
    rho = P['cross_metric_correlation']

    def shocks():
        z = rng.standard_normal((n, 2))
        z[:, 1] = rho*z[:, 0] + np.sqrt(1-rho*rho)*z[:, 1]
        return z

    zlevel, zslope = shocks(), shocks()
    walk = np.zeros((n, 2))
    new = np.zeros((n, len(endpoints), 2), dtype=np.int64)
    total = np.broadcast_to(np.array(anchor, dtype=np.int64), (n, 2)).copy()
    decay = -np.log(P['weekly_trend_damping'])
    level = np.array(fitted['log_level'])
    growth = np.array(fitted['growth'])
    capped = 0
    h = 0
    for d in range(1, endpoints[-1]+1):
        t = (d-0.5)/7
        H = -np.expm1(-decay*t)/decay
        walk += scale*P['process_log_sd_per_sqrt_week']/np.sqrt(7)*shocks()
        lograte = (level - np.log(7) + growth*H
                   + P['extra_intervention_log_effect_per_week']*t
                   + scale*P['level_log_sd']*zlevel
                   + scale*P['slope_log_sd_per_week']*H*zslope + walk)
        rate = np.exp(lograte)
        shape = P['daily_gamma_shape']/(scale*scale)
        counts = rng.poisson(rng.gamma(shape, rate/shape))
        if P['death_cumulative_cap']:
            allowance = total[:, 0] + counts[:, 0] - total[:, 1]
            capped += int(np.sum(counts[:, 1] > allowance))
            counts[:, 1] = np.minimum(counts[:, 1], allowance)
        total += counts
        new[:, h] += counts
        if d == endpoints[h]:
            h += 1
    cum = np.cumsum(new, axis=1) + np.array(anchor)[None, None, :]
    assert (new >= 0).all() and (cum[:, :, 1] <= cum[:, :, 0]).all()
    assert np.array_equal(cum, np.cumsum(new, axis=1)+np.array(anchor)[None, None, :])
    return new, cum, capped


def quantiles(paths):
    return np.quantile(paths, PROBS, axis=0, method=P['quantile_method']).astype(np.int64)


def wis(q, y):
    score = 0.5*abs(y-q[9])
    for central in LEVELS:
        alpha = 1-central/100
        lo, hi = q[9-central//10], q[9+central//10]
        interval_score = hi-lo + 2/alpha*max(lo-y, 0) + 2/alpha*max(y-hi, 0)
        score += alpha/2*interval_score
    return float(score/(len(LEVELS)+0.5))


def hindcast(series, origins, scale, n):
    records = []
    endpoints = [8, 15, 22, 29]  # Exactly matches current Saturday-to-Sunday geometry.
    for origin_string in origins:
        origin = dt.date.fromisoformat(origin_string)
        f = fit(series, origin)
        new, cum, _ = simulate(f, series[origin], endpoints, n,
                               P['seed']+origin.toordinal(), scale)
        predictions = {'new': quantiles(new), 'cumulative': quantiles(cum)}
        for h, end in enumerate(endpoints):
            target = origin+dt.timedelta(days=end)
            previous = origin if h == 0 else origin+dt.timedelta(days=endpoints[h-1])
            for m, metric in enumerate(METRICS):
                actual = series.get(target, [np.nan]*2)[m]
                for kind in ['new', 'cumulative']:
                    y = actual if kind == 'cumulative' else actual-series.get(previous, [np.nan]*2)[m]
                    if not np.isfinite(y) or y < 0:
                        continue
                    q = predictions[kind][:, h, m]
                    exposure = end if kind == 'cumulative' else (target-previous).days
                    normalizer = f['weekly'][-1][m]*exposure/7
                    records.append(dict(origin=origin_string, target=str(target), metric=metric,
                                        type=kind, horizon=h+1, observed=int(y), median=int(q[9]),
                                        normalized_wis=wis(q, y)/normalizer,
                                        covered={str(c): bool(q[9-c//10] <= y <= q[9+c//10])
                                                 for c in LEVELS}))
    return records


def summarize(records):
    return {'n': len(records),
            'mean_normalized_wis': float(np.mean([r['normalized_wis'] for r in records])),
            'coverage': {str(c): float(np.mean([r['covered'][str(c)] for r in records]))
                         for c in LEVELS}}


def validate(rows, anchor, anchor_date, targets):
    assert len(rows) == 16
    seen = set()
    for r in rows:
        assert list(r) == HEADER
        key = (r['metric'], r['type'], r['horizon'])
        assert key not in seen
        seen.add(key)
        assert r['forecast_date'] == P['forecast_date'] and r['country'] == 'DRC'
        assert r['anchor_date'] == str(anchor_date)
        h = int(r['horizon'][1:])-1
        assert r['horizon_date'] == str(targets[h])
        assert r['days_from_anchor'] == (targets[h]-anchor_date).days
        q = [r[k] for k in QNAMES]
        assert all(isinstance(v, int) and v >= 0 for v in q)
        assert all(a <= b for a, b in zip(q, q[1:]))
    for m, metric in enumerate(METRICS):
        c = [r for r in rows if r['metric'] == metric and r['type'] == 'cumulative']
        n = [r for r in rows if r['metric'] == metric and r['type'] == 'new']
        for k in QNAMES:
            assert c[0][k] == int(anchor[m])+n[0][k]
            assert all(r[k] >= anchor[m] for r in c)
            assert all(a[k] <= b[k] for a,b in zip(c,c[1:]))


def main():
    series = read_series()
    anchor_date = max(d for d,v in series.items() if np.isfinite(v).any())
    anchor = [int(series[max(d for d,v in series.items() if d <= anchor_date and np.isfinite(v[m]))][m])
              for m in range(2)]
    forecast_date = dt.date.fromisoformat(P['forecast_date'])
    first = forecast_date + dt.timedelta(days=(6-forecast_date.weekday())%7 or 7)
    targets = [first+dt.timedelta(days=7*h) for h in range(4)]
    endpoints = [(t-anchor_date).days for t in targets]
    f = fit(series, anchor_date)
    tuning = {}
    for scale in P['scale_candidates']:
        tuning[str(scale)] = summarize(hindcast(series, P['calibration_origins'], scale, P['calibration_paths']))
    selected = min(P['scale_candidates'], key=lambda s:tuning[str(s)]['mean_normalized_wis'])
    holdout = hindcast(series, P['validation_origins'], selected, P['validation_paths'])
    new, cum, capped = simulate(f, anchor, endpoints, P['n_paths'], P['seed'], selected)
    rows = []
    for m, metric in enumerate(METRICS):
        for kind, samples in [('new', new), ('cumulative', cum)]:
            qq = quantiles(samples)
            for h in range(4):
                row = dict(zip(HEADER[:8], [P['forecast_date'], str(anchor_date), endpoints[h],
                                          'DRC', metric, kind, '+'+str(h+1), str(targets[h])]))
                row.update({key:int(qq[i,h,m]) for i,key in enumerate(QNAMES)})
                rows.append(row)
    validate(rows, anchor, anchor_date, targets)
    version = 1
    while True:
        suffix = '' if version == 1 else '_v'+str(version)
        output = Path(f'forecasts/numbers/{P["forecast_date"]}_full{suffix}.csv')
        reasoning = Path(f'reasoning/{P["forecast_date"]}_numbers-forecast-full{suffix}.md')
        diagnostic = Path(f'reasoning/code/{P["forecast_date"]}_numbers-diagnostics{suffix}.json')
        if not any(p.exists() for p in [output, reasoning, diagnostic]):
            break
        version += 1
    with output.open('x', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    source_paths = [SOURCE, Path('data/processed/DRC_numerical_data_daily_metadata.json')]
    source_paths += [Path(f'data/{x}-summaries/{x}_summary.json') for x in ['context','spread','npi','pharma']]
    source_paths += [Path('reasoning/2026-10-27_numbers-forecast-full.md'), Path('prior_forecasts/numbers/2026-10-27_full.csv')]
    diagnostics = dict(parameters=P, python=platform.python_version(), numpy=np.__version__,
                       source_sha256={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths},
                       fit=f, anchor_date=str(anchor_date), anchor=anchor, endpoints=endpoints,
                       calibration=tuning, selected_scale=selected,
                       validation=summarize(holdout),
                       validation_by_metric={m:summarize([r for r in holdout if r['metric']==m]) for m in METRICS},
                       validation_by_type={t:summarize([r for r in holdout if r['type']==t]) for t in ['new','cumulative']},
                       validation_records=holdout, capped_path_days=capped,
                       paths_sha256=hashlib.sha256(new.tobytes()).hexdigest(),
                       output=str(output), structural_validation='passed')
    diagnostic.write_text(json.dumps(diagnostics, indent=2)+'\n')
    reasoning.write_text(report(rows, f, diagnostics, output, diagnostic))
    print(json.dumps({'csv':str(output), 'reasoning':str(reasoning), 'diagnostics':str(diagnostic),
                      'fit':f, 'selected_scale':selected, 'calibration':tuning,
                      'validation':diagnostics['validation'], 'validation_by_metric':diagnostics['validation_by_metric'],
                      'summary':[{k:r[k] for k in ['metric','type','horizon_date','lo90','median','hi90']} for r in rows]}, indent=2))


def report(rows, f, d, output, diagnostic):
    weekly_table = '\n'.join(f"| {f['dates'][i+1]} | {int(f['values'][i+1][0])} − {int(f['values'][i][0])} = {int(w[0])} | {int(f['values'][i+1][1])} − {int(f['values'][i][1])} = {int(w[1])} |" for i,w in enumerate(f['weekly']))
    fit_table = '\n'.join(f"| {m} | {f['wls_level'][i]:.6f} | {f['level'][i]:.6f} | {f['raw_slope'][i]:.6f} | {f['growth'][i]:.6f} |" for i,m in enumerate(METRICS))
    forecast_table = '\n'.join('| '+' | '.join([r['metric'],r['type'],r['horizon_date'],str(r['median']),f"{r['lo90']}–{r['hi90']}"])+' |' for r in rows)
    calibration_table = '\n'.join(f"| {s} | {v['mean_normalized_wis']:.6f} | {v['coverage']['50']:.1%} | {v['coverage']['90']:.1%} |" for s,v in d['calibration'].items())
    coverage_table = '\n'.join(f"| {c}% | {d['validation']['coverage'][str(c)]:.1%} |" for c in LEVELS)
    params = json.dumps(P, indent=2)
    return f'''# DRC reported confirmed-count forecast — {P['forecast_date']}

CSV: `{output}`. Generator: `{SCRIPT}`. Full numerical diagnostics, input hashes, software versions and historical scoring records: `{diagnostic}`. Independent structural checker: `reasoning/code/validate_numbers_forecast_2026_11_03.py`.

The forecast date is **2026-11-03** and the shared information cutoff is **2026-11-03T00:50:55Z**, both taken from the pipeline contract. This artifact forecasts national reported confirmed case and death counts only. It does not forecast infections, under-ascertainment, spillover, or a curve-shape change.

## Sources and cutoff

The sole input for all current-outbreak case/death figures and every model fit is `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. National confirmed totals are not replaced by probable/suspected totals or by figures from qualitative summaries. The metadata file is `data/processed/DRC_numerical_data_daily_metadata.json`. It attributes the last observation to [INSP SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/) (activity date 31 October; publication 1 November 2026, as recorded by local report histories). This URL is repository provenance, not a fetched source. The metadata's `checked_at` predates its own observations and is unsuitable as the information cutoff; the frozen contract and report publication dates govern.

Directory discovery found the current consolidated `context_summary.json`, `spread_summary.json`, `npi_summary.json` and `pharma_summary.json` under their respective `data/*-summaries/` directories. Their newest dated report-history entries are **2026-11-01**. September run logs are older. Only separable population-level reporting, access, response and coverage statements were used; no operational biological or clinical material was used or reproduced. All selected publication dates precede the issue time; undated claims are not used for intervention effects.

Relevant local evidence, using zero-based entry indices for traceability:

- `data/context-summaries/context_summary.json`, entries 18–19, and `data/npi-summaries/npi_summary.json`, entry 3: for 31 October, contact follow-up was 86.6% across six reporting provinces and entry/control-point reporting completeness was 87.1% across the five provinces tabulated. These are different denominators and are not used as ascertainment multipliers. Source: INSP SitRep 170, published 1 November, URL above.
- Context entry 241 reports disruption at a North Kivu control point and a continuing closure elsewhere, attributed to the local Africa CDC summary published 1 November; context entry 451 records a rumour in Bunia that the response had ended, explicitly denied by the report. Source for the latter: [INSP SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), activity 30 October, published 31 October. The Africa CDC item is used only through the repository; its local history identifies `2026-11-01_bundibugyo_sitrep.pdf`, with no URL supplied in that history.
- Spread entry 59 records continuing reported activity in Kalunguta in the 31 October daily table; this supports ongoing national reporting, without importing local case counts into the fit. NPI entry 265 records continuing community outreach in North Kivu. Both cite SitRep 170, published 1 November.
- `data/pharma-summaries/pharma_summary.json`, entries 66 and 164, reports ongoing vaccination and partial, uneven coverage, with product identification absent in the selected reports. These are population-level coverage findings (SitReps 169–170, published 31 October–1 November), not evidence of a quantified nationwide effect on these confirmed-count targets. Possible benefits are neither assumed absent nor assigned an unsupported magnitude or onset. Effects already visible in reports enter the fitted trend; the separate effect parameter is zero. Low/high paths allow the net trajectory to improve or worsen.

For bounded forecasting-method background only, I consulted Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, third edition (2021), [damped trend methods](https://otexts.com/fpp3/exponential-smoothing.html) and [rolling-origin evaluation and distributional scores](https://otexts.com/fpp3/toolbox.html), accessed 2026-11-03. These support damping uncertain extrapolations and testing forecasts using past-only fitting. They supply no outbreak figures or parameter values. The model below is a custom reported-count simulation, not a claim to reproduce the textbook ETS model. Only longstanding methods published before the cutoff are used.

## Anchor, dates and reporting artifacts

The common anchor is **2026-10-31: 10,467 confirmed cases and 5,103 confirmed deaths**. Both metrics are observed that day; there is no metric-specific stale anchor. The first four Sundays strictly after 3 November are:

| Horizon | Target | Days from anchor | New-count interval |
|---|---|---:|---|
| +1 | 2026-11-08 | 8 | 1–8 November, 8-day bridge |
| +2 | 2026-11-15 | 15 | 9–15 November, 7 days |
| +3 | 2026-11-22 | 22 | 16–22 November, 7 days |
| +4 | 2026-11-29 | 29 | 23–29 November, 7 days |

Missing confirmed values on 7–8 October remain missing, not zero. The 30 October confirmed-death field is also missing in the reference series. Its metadata records a conflicting fallback death value of **5,372**, versus the reference's **5,026 on 29 October** and **5,103 on 31 October**. Substituting the metadata value would create a jump and reversal unsupported by the prescribed series. I retain the missing field, fit fixed-week differences with observed endpoints, and anchor on 5,103. The metadata also records older parser/source disagreements; none overrides the reference CSV. No daily backlog allocation, reporting-delay distribution or completeness adjustment is identifiable here. Historical report vintages are unavailable, which limits retrospective calibration.

## Growth and death arithmetic

Four complete seven-day increments ending at the anchor are fitted:

| Week end | Confirmed cases | Confirmed deaths |
|---|---|---|
{weekly_table}

Cases changed from 509 to 503 in the latest week, **−1.18%**; deaths changed from 280 to 262, **−6.43%**. The four-week totals are **1,923 cases and 989 deaths** (10,467−8,544 and 5,103−4,114). The death/case increment ratio is 262/503 = **0.521** in the latest week and 989/1,923 = **0.514** over four weeks. These are reporting ratios, not an individual fatality probability. A longer upward tendency and a one-week easing coexist; neither warrants a forced turning point.

Deaths have their own level and trend. There is no fixed CFR multiplier, assumed individual outcome delay or imported biological parameter. The cumulative death/case ratio 5,103/10,467 = **0.488** is descriptive and not a model input. Available aggregate data cannot identify a reliable lag-adjusted CFR.

For each metric, weighted least squares fits `log(W_j) = a + b*x_j` to the four weekly increments with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. The forecast log weekly level is `A=0.25*a+0.75*log(W_latest)` and retained slope is `g=0.30*b`. The fitted values are:

| Metric | exp(a) | exp(A) | Raw b per week | Retained g per week |
|---|---:|---:|---:|---:|
{fit_table}

At day `d=1,...,29` after the anchor, `t=(d−0.5)/7`, `lambda=−log(0.80)`, and `H(t)=(1−exp(−lambda*t))/lambda`. The daily rate on each path is:

```
log(rate[m,d]) = A[m] - log(7) + g[m]*H(t)
                + extra_intervention_log_effect_per_week*t
                + s*0.13*Zlevel[m] + s*0.10*H(t)*Zslope[m]
                + Walk[m,d]
Walk daily increment = s*0.12/sqrt(7) * Zwalk[m,d]
shape = 12 / s**2
daily intensity ~ Gamma(shape, scale=rate/shape)
daily reported increment ~ Poisson(daily intensity)
```

Level, slope and walk families are independent, but each has cases/deaths correlation 0.65. Shocks are standard normal. The level and slope draws persist across horizons; walk shocks accumulate. Conditional Gamma and Poisson draws are independent by day and metric. The selected uncertainty multiplier is **s={d['selected_scale']}**. The slope damping reduces unsupported long-term extrapolation, without imposing a sign change. Rates are lognormal across paths; `rate` is a conditional count mean, not an assertion that its deterministic value equals the marginal count median.

Each day's death increment is capped only if necessary to keep cumulative confirmed deaths no greater than cumulative confirmed cases. This cap applied to **{d['capped_path_days']} path-days** in the delivered simulation. Non-negative daily counts are aggregated into 8/7/7/7-day increments. Every path obeys `cumulative[h]=anchor+sum(new[0:h+1])`; no marginal quantiles are added to form later cumulative quantiles.

## Calibration, assumptions and limitations

The base structure is informed by, but independently refitted from, the prior reasoning. All base uncertainty settings are explicit judgments: log-level SD 0.13 protects against uncertain recent reporting; slope SD 0.10 and process SD 0.12 allow divergent reported trends; daily Gamma shape 12 permits extra-Poisson variation; correlation 0.65 encodes shared epidemic/reporting pressures. Four-week recency, weights 1–4, latest-week blend 0.75, trend retention 0.30 and damping 0.80 stabilize a thin series. These constants are not estimated biological quantities. The coefficient of any separately added intervention effect is zero because coverage/effect/timing data are insufficient, not because interventions cannot work.

Uncertainty is empirically tuned by a **single common multiplier** on level, slope, process and Gamma extra-Poisson noise, selected by minimum mean normalized weighted interval score (WIS). Candidate multipliers are 0.75, 1, 1.25, 1.5 and 2. The minimum 0.75 is a judgmental uncertainty floor: the smooth processed series should not eliminate plausible future reporting variation. For each candidate, historical origins 1, 8, 15 and 22 August use only the preceding four weekly increments for their level/trend. Their targets use exactly the current 8/15/22/29-day geometry and all end by 20 September. Missing endpoints are omitted, never imputed. The model uses 20,000 paths per origin. Thus this is retrospective tuning on the current frozen series, not historical real-time validation.

For each scored row, WIS is `(0.5*abs(y−median)+sum(alpha/2*IS_alpha))/9.5`, where `alpha=1−central_width`, and `IS_alpha=(hi−lo)+(2/alpha)*max(lo−y,0)+(2/alpha)*max(y−hi,0)`. Its normalizer is the fitted origin's latest weekly increment times interval exposure/7 (total exposure for cumulative). This gives comparable weight to metrics and horizons; new and cumulative are both scored and are explicitly dependent observations. No current target outcome is used in tuning.

| Multiplier | Mean normalized WIS | Calibration 50% coverage | Calibration 90% coverage |
|---|---:|---:|---:|
{calibration_table}

A fixed selected scale is then assessed at later origins 26 September–17 October, using 40,000 paths per origin and all available target endpoints through 31 October. The earliest validation target is 4 October, after the final calibration target on 20 September. These records are disclosed in the diagnostics. No adjustment is made using their scores. There are **{d['validation']['n']} metric/type/horizon scores**, with repeated and overlapping validation outcomes; they must not be interpreted as independent coverage trials. Nominal versus observed coverage across those records is:

| Nominal central interval | Later-origin observed coverage |
|---|---:|
{coverage_table}

The reported intervals are quantiles of an empirically tuned predictive distribution, but exact 10%–90% calibration is not established: there are few independent epidemic weeks, overlapping outcomes, no report-vintage archive and unresolved reporting artifacts. The code and coverage table make deviations visible rather than asserting calibration guarantees. The current missing death report and heterogeneous response favor retaining the declared uncertainty floor. There is insufficient evidence for a defensible separate backlog, intervention-effect, onset-date, or mortality-delay model.

Persistent level/slope shocks generate dependence across all four intervals; cumulative intervals widen as uncertainty accumulates. Weekly-increment intervals generally widen in relative terms with horizon. The +1 bridge includes eight days and unobserved days between anchor and issue time, so its raw width/median need not be smaller than +2's seven-day width/median. All 19 marginal quantiles are computed with the inverse empirical CDF at 5%,10%,...,95%. Thus central 10% is 45%–55%, central 90% is 5%–95%. Integer order statistics preserve ordering and +1 anchor translation.

## Mounted prior comparison

Read `reasoning/2026-10-27_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-10-27_full.csv`. The prior anchor was 24 October (9,964 cases, 4,841 deaths) and its first target was 1 November. That horizon has passed in calendar time, but the frozen series ends on 31 October, so **no complete prior target can yet be scored**. The observed partial increase through 31 October is **503 cases and 262 deaths over seven of the prior bridge's eight days**. The prior's full eight-day median was 582 cases / 321 deaths, with central 90% intervals 420–802 / 230–444. Partial counts being inside those intervals is not evidence of coverage, nor a valid error score.

The latest week's death increase eased from 280 to 262, so the newly fitted death level and slope replace the prior's 277.335/week level and 0.030337/week retained slope. The case fit similarly updates from a 507.350/week level and 0.013460/week slope. No ad hoc bias correction is based on the incomplete prior target. A new explicit historical WIS scale selection and later-origin coverage assessment replace an untested assertion about interval widths; the base process structure remains interpretable alongside the prior.

## Forecast output and reproducibility

| Metric | Type | Sunday | Median | Central 90% |
|---|---|---|---:|---:|
{forecast_table}

The full CSV contains all nine central intervals. Every number is computed from the generator; none is typed as a forecast input. Reproduce from repository root (NumPy was installed only under `tmp/python_deps`):

```sh
PYTHONPATH=tmp/python_deps python {SCRIPT}
python reasoning/code/validate_numbers_forecast_2026_11_03.py {output}
```

The generator selects the next free `_vN` suffix on reruns for the CSV, Markdown and diagnostics, preserving earlier artifacts. Repeating the same inputs, parameters, NumPy version and seed regenerates the same numerical values. There are 250,000 final joint paths with seed 20261103. The diagnostics retain the full parameter dictionary, input SHA-256 hashes, software versions, fit arithmetic, scoring records, and a hash of the final new-count paths.

Named parameters (the generator is authoritative):

```json
{params}
```

Structural checks enforce the exact requested header, 16 unique rows, DRC only, confirmed metrics, four correct Sundays, days from anchor, non-negative integer and ordered quantiles, non-decreasing cumulative quantiles above each anchor, and exact +1 anchor translation. Path-level checks enforce non-negative increments and cumulative accounting. The independent checker also reopens the saved CSV and verifies the calendar and anchor against the input series.
'''


if __name__ == '__main__':
    main()
