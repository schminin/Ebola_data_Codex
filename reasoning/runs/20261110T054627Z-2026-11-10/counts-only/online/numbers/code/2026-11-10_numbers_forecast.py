"""Reproducible population-level forecast of reported confirmed DRC counts.

Standard library only. Run from /work; --check CSV recomputes without writing.
No external data are downloaded by this script. All counts originate in DATA.
"""
import argparse
import csv
import hashlib
import json
import math
import random
import statistics
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
META = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
FORECAST_DATE = date(2026, 11, 10)
CUTOFF = '2026-11-10T06:09:12Z'
JUDGMENTS = {
    'weekly_window_days': (7, 'Weekly aggregation reduces report-day noise.'),
    'trend_lookback_weeks': (3, 'Recent three disjoint weeks; retained from prior method.'),
    'trend_shrinkage': (0.75, 'Regularization toward zero; retained from prior method.'),
    'trend_half_life_weeks': (2.0, 'Statistical damping, not a biological duration.'),
    'last_week_center_offset_days': (3.0, 'Center of seven discrete days ending at anchor.'),
    'daily_variation_lookback_days': (28, 'Four reporting cycles; exact consecutive pairs only.'),
    'weekly_report_log_sd_floor': (0.10, 'Protects against smooth but incomplete or revised reporting.'),
    'level_log_sd': (0.10, 'Persistent level uncertainty, subsequently calibrated.'),
    'weekly_growth_log_sd': (0.10, 'Persistent trend uncertainty, subsequently calibrated.'),
    'process_log_sd_per_sqrt_week': (0.08, 'Accumulating future deviations, subsequently calibrated.'),
    'case_death_gaussian_correlation': (0.60, 'Shared aggregate reporting/path conditions; not a fatality relationship.'),
    'explicit_intervention_log_adjustment_per_week': (0.0, 'No identified additional national magnitude/timing within window.'),
    'prior_error_log_adjustment': (0.0, 'Mounted prior target unresolved; no fitted correction from partial outcome.'),
    'under_ascertainment_multiplier': (1.0, 'Forecast reported confirmed counts only.'),
    'backlog_or_right_edge_adjustment': (0.0, 'Aggregate series cannot identify size or timing of correction.'),
    'calibration_first_origin': ('2026-08-22', 'Keeps three-week fit and four-week variability window beyond July discontinuity.'),
    'calibration_origin_stride_days': (7, 'Saturday origins match present anchor weekday.'),
    'holdout_endpoint_weeks': (1, 'Latest observed Sunday reserved from scale selection.'),
    'calibration_scale_grid': ([1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4], 'Broadening grid retained from prior method.'),
    'coverage_floors': ({'50': 0.50, '80': 0.80, '90': 0.90}, 'Guard against undercoverage before minimum normalized WIS selection.'),
    'calibration_paths': (8000, 'Common random numbers across scales reduce selection noise.'),
    'final_paths': (120000, 'Monte Carlo size; empirical quantiles of coherent integer paths.'),
    'seed': (20261110, 'Fixed seed for this run.'),
    'missing_count_policy': ('exact_endpoints_only', 'No interpolation or treating gaps as zeros.'),
    'rounding': ('floor(x+0.5)', 'Integerization of continuous predictive count distribution.'),
    'quantile_method': ('inverse_empirical_CDF', 'Order statistic ceil(p*N)-1; exact translation at +1.'),
    'death_case_guard': ('cumulative_deaths_le_cumulative_cases', 'Logical cumulative constraint on each path.'),
}
P = {k: v[0] for k, v in JUDGMENTS.items()}
METRICS = ('cases', 'deaths')
QNAMES = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date'] + QNAMES


def load_data():
    series = {m: {} for m in METRICS}
    with DATA.open() as f:
        for row in csv.DictReader(f):
            d = date.fromisoformat(row['date'])
            if d > date.fromisoformat(CUTOFF[:10]):
                continue
            assert row['nom'] == 'DRC'
            for m in METRICS:
                v = row['national_cumulative_confirmed_' + m]
                if v.strip():
                    assert d not in series[m]
                    series[m][d] = int(v)
    return series


def A(t):
    decay = math.log(2) / P['trend_half_life_weeks']
    return P['last_week_center_offset_days']/7 + (1-math.exp(-decay*t/7))/decay


def fit(series, origin, lengths):
    dates = [origin-timedelta(days=7*j) for j in range(P['trend_lookback_weeks'], -1, -1)]
    vals = [series[d] for d in dates]  # Missing endpoints fail, never imputed.
    weekly = [b-a for a, b in zip(vals, vals[1:])]
    assert min(weekly) > 0
    rate = weekly[-1]/P['weekly_window_days']
    growth = P['trend_shrinkage']*math.log(weekly[-1]/weekly[0])/(len(weekly)-1)
    daily = [series[d]-series[d-timedelta(days=1)]
             for d in sorted(series)
             if origin-timedelta(days=P['daily_variation_lookback_days']) < d <= origin
             and d-timedelta(days=1) in series]
    assert min(daily) >= 0
    cv = statistics.stdev(daily)/statistics.mean(daily)
    report_sd = max(P['weekly_report_log_sd_floor'], math.sqrt(math.log1p(cv*cv/7)))
    centers, mids = [], []
    left = 0
    for length in lengths:
        mids.append(left+(length+1)/2)
        centers.append(sum(rate*math.exp(growth*A(t)
            + P['explicit_intervention_log_adjustment_per_week']*t/7
            + P['prior_error_log_adjustment']) * P['under_ascertainment_multiplier']
            + P['backlog_or_right_edge_adjustment']
            for t in range(left+1, left+length+1)))
        left += length
    return dict(endpoint_dates=list(map(str, dates)), endpoint_values=vals,
                weekly_increments=weekly, rate=rate, growth=growth, daily_cv=cv,
                daily_pairs=len(daily), report_sd=report_sd, centers=centers, midpoints=mids)


def gaussian_components(rng, n):
    return [[rng.gauss(0, 1) for _ in range(10)] for _ in range(n)]


def simulate(fit_result, anchor, lengths, scale, normals):
    new = [[] for _ in lengths]
    cumulative = [[] for _ in lengths]
    for z in normals:
        walk, old_mid, running = 0.0, 0.0, anchor
        for h, (length, mid, center) in enumerate(zip(lengths, fit_result['midpoints'], fit_result['centers'])):
            walk += math.sqrt((mid-old_mid)/7)*z[2+h]
            old_mid = mid
            shock = (P['level_log_sd']*z[0] + P['weekly_growth_log_sd']*A(mid)*z[1]
                     + P['process_log_sd_per_sqrt_week']*walk
                     + fit_result['report_sd']*math.sqrt(7/length)*z[6+h])
            increment = math.floor(center*math.exp(scale*shock)+0.5)
            running += increment
            new[h].append(increment)
            cumulative[h].append(running)
    return {'new': new, 'cumulative': cumulative}


def quantiles(values):
    ordered = sorted(values)
    n = len(ordered)
    return {name: ordered[(k*n+19)//20-1] for k, name in enumerate(QNAMES, 1)}


def wis(q, observed):
    total = 0.5*abs(observed-q['median'])
    for central in range(10, 100, 10):
        alpha = 1-central/100
        lo, hi = q[f'lo{central}'], q[f'hi{central}']
        score = hi-lo + 2/alpha*max(lo-observed, 0) + 2/alpha*max(observed-hi, 0)
        total += alpha/2*score
    return total/9.5


def evaluate(series, origin, lengths, samples, end_limit, fit_result):
    scores = []
    start = origin
    for h, length in enumerate(lengths):
        end = start+timedelta(days=length)
        if end > end_limit:
            break
        for kind in ('new', 'cumulative'):
            if end not in series or (kind == 'new' and start not in series):
                continue
            actual = series[end]-(series[start] if kind == 'new' else 0)
            q = quantiles(samples[kind][h])
            score = wis(q, actual)
            scores.append(dict(origin=str(origin), horizon=h+1, type=kind,
                horizon_date=str(end), observed=actual, quantiles=q, wis=score,
                normalized_wis=score/fit_result['weekly_increments'][-1]))
        start = end
    return scores


def coverage(scores):
    return {str(c): sum(s['quantiles'][f'lo{c}'] <= s['observed'] <= s['quantiles'][f'hi{c}']
                        for s in scores)/len(scores) for c in range(10, 100, 10)}


def calibrate(series, anchor, lengths):
    common_sundays = [d for d in set(series['cases']) & set(series['deaths']) if d.weekday() == 6 and d <= anchor]
    holdout_end = max(common_sundays)
    training_end = holdout_end-timedelta(weeks=P['holdout_endpoint_weeks'])
    selected, audit = {}, {}
    for mi, metric in enumerate(METRICS):
        all_scores = {scale: [] for scale in P['calibration_scale_grid']}
        origin = date.fromisoformat(P['calibration_first_origin'])
        origins = []
        while origin+timedelta(days=lengths[0]) <= training_end:
            try:
                fitted = fit(series[metric], origin, lengths)
            except KeyError:
                origin += timedelta(days=P['calibration_origin_stride_days'])
                continue
            origins.append(str(origin))
            draws = gaussian_components(random.Random(P['seed']+origin.toordinal()+mi*100000), P['calibration_paths'])
            for scale in P['calibration_scale_grid']:
                samples = simulate(fitted, series[metric][origin], lengths, scale, draws)
                all_scores[scale].extend(evaluate(series[metric], origin, lengths, samples, training_end, fitted))
            origin += timedelta(days=P['calibration_origin_stride_days'])
        candidates = []
        for scale, scores in all_scores.items():
            cov = coverage(scores)
            candidates.append(dict(scale=scale, n=len(scores), coverage=cov,
                normalized_wis=statistics.mean(s['normalized_wis'] for s in scores),
                passes=all(cov[c] >= floor for c, floor in P['coverage_floors'].items())))
        passing = [c for c in candidates if c['passes']]
        chosen = min(passing, key=lambda c: c['normalized_wis']) if passing else candidates[-1]
        selected[metric] = chosen['scale']
        hold_origin = holdout_end-timedelta(days=lengths[0])
        fitted = fit(series[metric], hold_origin, lengths)
        normals = gaussian_components(random.Random(P['seed']+mi+999), P['calibration_paths'])
        samples = simulate(fitted, series[metric][hold_origin], lengths, selected[metric], normals)
        holdout = evaluate(series[metric], hold_origin, lengths, samples, holdout_end, fitted)
        per_horizon = {}
        for h in range(1, 5):
            scores = [s for s in all_scores[selected[metric]] if s['horizon'] == h]
            per_horizon[str(h)] = dict(n=len(scores), coverage=coverage(scores)) if scores else {'n': 0}
        audit[metric] = dict(training_end=str(training_end), holdout_end=str(holdout_end),
            origins=origins, candidates=candidates, selected_scale=selected[metric],
            selected_scores=all_scores[selected[metric]], per_horizon=per_horizon, holdout=holdout)
    return selected, audit


def compare_prior(series, anchor):
    result = []
    for path in sorted((ROOT/'prior_forecasts').glob('**/*full*.csv')):
        for row in csv.DictReader(path.open()):
            target = date.fromisoformat(row['horizon_date'])
            if target >= FORECAST_DATE or row['country'] != 'DRC':
                continue
            m = row['metric']
            prior_anchor = date.fromisoformat(row['anchor_date'])
            start = prior_anchor if row['horizon'] == '+1' else target-timedelta(days=7)
            obs_date = target if target in series[m] else max(d for d in series[m] if d <= min(target, anchor))
            if obs_date < start or start not in series[m]:
                continue
            observed = series[m][obs_date]-(series[m][start] if row['type'] == 'new' else 0)
            q = {k: int(row[k]) for k in QNAMES}
            result.append(dict(file=str(path.relative_to(ROOT)), metric=m, type=row['type'],
                target=str(target), observed_date=str(obs_date), exact=(obs_date == target), observed=observed,
                median=q['median'], difference=observed-q['median'], lo50=q['lo50'], hi50=q['hi50'],
                lo90=q['lo90'], hi90=q['hi90'], wis=wis(q, observed) if obs_date == target else None))
    return result


def validate(rows, anchors, anchor, targets, lengths):
    assert len(rows) == 16
    lookup = {(r['metric'], r['type'], r['horizon']): r for r in rows}
    assert len(lookup) == 16
    for m in METRICS:
        for kind in ('new', 'cumulative'):
            prior_q = [anchors[m]]*19
            for h, target in enumerate(targets, 1):
                row = lookup[m, kind, f'+{h}']
                assert list(row) == HEADER
                assert row['country'] == 'DRC' and row['forecast_date'] == str(FORECAST_DATE)
                assert row['anchor_date'] == str(anchor) and row['horizon_date'] == str(target)
                assert row['days_from_anchor'] == (target-anchor).days
                q = [row[k] for k in QNAMES]
                assert all(type(v) is int and v >= 0 for v in q)
                assert q == sorted(q)
                if kind == 'cumulative':
                    assert all(a <= b for a, b in zip(prior_q, q))
                    prior_q = q
                    if h == 1:
                        assert all(row[k] == anchors[m]+lookup[m, 'new', '+1'][k] for k in QNAMES)
    assert lengths[0] == (targets[0]-anchor).days and lengths[1:] == [7, 7, 7]
    assert all(t.weekday() == 6 and t > FORECAST_DATE for t in targets)


def forecast():
    series = load_data()
    anchor = max(set(series['cases']) | set(series['deaths']))
    latest = {m: max(d for d in series[m] if d <= anchor) for m in METRICS}
    anchors = {m: series[m][latest[m]] for m in METRICS}
    # Both are present in this frozen vintage. Do not silently interpolate a stale metric.
    assert all(d == anchor for d in latest.values())
    first = FORECAST_DATE+timedelta(days=(6-FORECAST_DATE.weekday()) % 7 or 7)
    targets = [first+timedelta(weeks=h) for h in range(4)]
    lengths = [(first-anchor).days, 7, 7, 7]
    selected, calibration = calibrate(series, anchor, lengths)
    fits = {m: fit(series[m], anchor, lengths) for m in METRICS}
    rng = random.Random(P['seed'])
    zc = gaussian_components(rng, P['final_paths'])
    independent = gaussian_components(rng, P['final_paths'])
    rho = P['case_death_gaussian_correlation']
    zd = [[rho*c+math.sqrt(1-rho*rho)*d for c, d in zip(z, v)] for z, v in zip(zc, independent)]
    paths = {m: simulate(fits[m], anchors[m], lengths, selected[m], z)
             for m, z in zip(METRICS, (zc, zd))}
    guard = 0
    for i in range(P['final_paths']):
        death_running = anchors['deaths']
        case_running = anchors['cases']
        for h in range(4):
            case_running += paths['cases']['new'][h][i]
            proposed = paths['deaths']['new'][h][i]
            actual = min(proposed, case_running-death_running)
            guard += actual != proposed
            paths['deaths']['new'][h][i] = actual
            death_running += actual
            paths['deaths']['cumulative'][h][i] = death_running
            assert paths['cases']['cumulative'][h][i] == case_running
            assert anchors['deaths'] <= death_running <= case_running and actual >= 0
    rows = []
    for m in METRICS:
        for kind in ('new', 'cumulative'):
            for h, target in enumerate(targets):
                row = dict(forecast_date=str(FORECAST_DATE), anchor_date=str(anchor),
                    days_from_anchor=(target-anchor).days, country='DRC', metric=m, type=kind,
                    horizon=f'+{h+1}', horizon_date=str(target))
                row.update(quantiles(paths[m][kind][h]))
                rows.append(row)
    validate(rows, anchors, anchor, targets, lengths)
    inputs = [DATA, META] + sorted((ROOT/'prior_forecasts').glob('**/*full*.csv')) + sorted((ROOT/'reasoning').glob('*_numbers-forecast-full.md'))
    # Only earlier reasoning is an input; generated rerun reports are not inputs.
    inputs = [p for p in inputs if p.parent.name != 'reasoning' or p.name[:10] < str(FORECAST_DATE)]
    audit = dict(forecast_date=str(FORECAST_DATE), cutoff=CUTOFF, anchor_date=str(anchor), anchors=anchors,
        targets=list(map(str, targets)), interval_lengths=lengths, parameters=P,
        parameter_basis={k: v[1] for k, v in JUDGMENTS.items()}, fitted=fits,
        selected_scales=selected, calibration=calibration, prior_comparison=compare_prior(series, anchor),
        death_guard_activations=guard, rows=rows, self_check='PASS',
        input_sha256={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
        script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    return rows, audit


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |', '| '+' | '.join(['---']*len(headers))+' |']
                     + ['| '+' | '.join(map(str, row))+' |' for row in rows])


def report(audit, csv_path, audit_path):
    a = audit
    fits = a['fitted']
    lines = [f"# DRC reported confirmed-count forecast — {FORECAST_DATE}",
        f"Forecast date: **{FORECAST_DATE}**. Frozen information cutoff: **{CUTOFF}**. "
        f"Anchor: **{a['anchor_date']}: {a['anchors']['cases']:,} confirmed cases and {a['anchors']['deaths']:,} confirmed deaths**. "
        'Both metrics are observed on that date.',
        f"CSV: [{csv_path.name}](../forecasts/numbers/{csv_path.name}). "
        'This forecasts population-level reported confirmed counts only. No unreported-infection multiplier, spillover outcome, or separate curve-shape outcome is produced.',
        '## Evidence, provenance and cutoff',
        'All current-outbreak numerical inputs are from [the frozen national series](../data/processed/DRC_numerical_data_daily.csv), '
        'columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. '
        'The latest supplied prior reasoning is [2026-11-03_numbers-forecast-full.md](2026-11-03_numbers-forecast-full.md); '
        'the mounted prior CSV is [2026-11-03_full.csv](../prior_forecasts/numbers/2026-11-03_full.csv). '
        'Its values are used for evaluation only. The previous executable is not mounted; this script independently implements and refits the documented statistical specification.',
        'Rows after the cutoff date are excluded. The pipeline guarantees the supplied data vintage was frozen at the issue time; '
        'the series itself has no row-level publication timestamps, so an independent intraday publication audit is impossible. '
        'No data after November 7 are present. Repository metadata has an old `checked_at` value (2026-07-17), inconsistent with its later entries; '
        'it is not used as a publication timestamp or to override the runtime contract.',
        '[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the November 7 anchor as an INSP fallback, '
        'report 177, dated November 7, 2026 (provenance URL: https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/; not fetched). '
        'It records October 30 deaths as 5,058 in the retained reference source versus a rejected parser value of 5,372; '
        'November 6 cases are 10,878 in the retained series versus parser value 10,879. '
        'This run uses 5,058 and 10,878, respectively. The prior reasoning described October 30 deaths as missing in its older vintage; '
        'the current reference now supplies them, so consecutive-day variability pairs can include that date. '
        'October 7–8 confirmed counts remain blank, and November 2 has no row. Missingness is never zero.',
        'Web research was bounded to statistical methods and separable high-level public-health context. '
        'Only the following pre-cutoff material enters the reasoning; access date is November 10, 2026. '
        'No web case/death figure enters the calculations, and operational biological or clinical material is excluded.',
        table(['Source; publication date', 'Use'], [
            ['[Hyndman & Athanasopoulos, Forecasting: Principles and Practice, 3rd ed.; 2021](https://otexts.com/fpp3/exponential-smoothing.html)', 'Conceptual justification for damping extrapolated trends; no numerical parameter imported.'],
            ['[Bracher et al.; 2021-02-12](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618)', 'Weighted interval score (WIS) and coverage assessment.'],
            ['[Africa CDC; 2026-09-17](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/)', 'High-level findings only: uneven geographic progress, no confirmed peak at that time, reporting completeness concerns, uncertain pharmaceutical protection.']]),
        'The September context is old and cannot establish November conditions. It supports retaining uncertainty, not a dated future turning point. '
        'Surveillance and broader response gains can already be reflected in the fitted reported-count trend. '
        'The evidence does not identify a separate national effect size or implementation date within these four horizons for either pharmaceutical or other interventions. '
        '`explicit_intervention_log_adjustment_per_week = 0` therefore means no additional identifiable adjustment, not proof of no intervention effect. '
        'No forecast reduction is attributed causally to an intervention.',
        '## Forecast frame and recent arithmetic',
        table(['Horizon', 'Sunday', 'Days from anchor', 'New interval, inclusive'], [
            [f'+{h+1}', d, (date.fromisoformat(d)-date.fromisoformat(a['anchor_date'])).days,
             f"{date.fromisoformat(a['anchor_date'] if h == 0 else a['targets'][h-1])+timedelta(days=1)} to {d} ({a['interval_lengths'][h]} days)"]
            for h, d in enumerate(a['targets'])]),
        table(['Date', 'Cumulative cases', 'Case weekly increase', 'Cumulative deaths', 'Death weekly increase'], [
            [d, fits['cases']['endpoint_values'][i], '—' if i == 0 else fits['cases']['weekly_increments'][i-1],
             fits['deaths']['endpoint_values'][i], '—' if i == 0 else fits['deaths']['weekly_increments'][i-1]]
            for i, d in enumerate(fits['cases']['endpoint_dates'])])]
    for m in METRICS:
        f = fits[m]
        w = f['weekly_increments']
        lines.append(f"**{m.title()}.** Weekly changes are {w[1]}/{w[0]}−1 = {(w[1]/w[0]-1)*100:.2f}% and "
            f"{w[2]}/{w[1]}−1 = {(w[2]/w[1]-1)*100:.2f}%. Starting daily rate `r = {w[-1]}/7 = {f['rate']:.8f}`. "
            f"Shrunken weekly log trend `g = 0.75 × log({w[-1]}/{w[0]}) / 2 = {f['growth']:.8f}`, "
            f"so `exp(g) = {math.exp(f['growth']):.6f}`. Daily CV is {f['daily_cv']:.6f} over {f['daily_pairs']} exact daily pairs; "
            f"weekly reporting log SD is {f['report_sd']:.6f}.")
    lines += [f"The cumulative death/case ratio is {a['anchors']['deaths']}/{a['anchors']['cases']} = "
        f"{a['anchors']['deaths']/a['anchors']['cases']:.2%}; the latest addition ratio is "
        f"{fits['deaths']['weekly_increments'][-1]}/{fits['cases']['weekly_increments'][-1]} = "
        f"{fits['deaths']['weekly_increments'][-1]/fits['cases']['weekly_increments'][-1]:.2%}. "
        'These are descriptive reporting ratios, not cohort fatality estimates. Deaths have their own fitted level and trend; no fixed fatality ratio or biological delay is imposed.',
        'Two consecutive reductions support a mildly declining extrapolation, damped toward a stable rate. '
        'They do not establish sustained national control or justify imposing a future turning point. '
        'Weekly endpoint differencing reduces day-to-day reporting artifacts. Aggregate data cannot distinguish changing surveillance coverage, '
        'reporting backlogs, reporting delay, right-edge incompleteness, and changes in underlying incidence. '
        'No identifiable backlog or right-edge correction is added. Forecast nonnegative increments deliberately exclude downward cumulative revisions, as required by the output contract.',
        '## Joint predictive distribution',
        'For each metric, set `r` and `g` as above. For day `t` after the anchor and interval length `L[h]`:',
        '```text\nlambda = log(2) / trend_half_life_weeks\nA(t) = 3/7 + (1-exp(-lambda*t/7))/lambda\nM[h] = sum_{t in interval h} r * exp(g*A(t) + delta*t/7 + bias)\ndelta = explicit_intervention_log_adjustment_per_week = 0\nbias = prior_error_log_adjustment = 0\n\ns_report = max(0.10, sqrt(log(1+daily_CV^2/7)))\nB[0] = 0\nB[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)\nshock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend\n           + 0.08*B[h] + s_report*sqrt(7/L[h])*E[h]\nnew[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)\ncumulative[h] = anchor + sum_{j=1}^h new[j]\n```',
        '`Normal(0,v)` denotes variance `v`. Interval midpoints `u = [4.5, 12, 19, 26]` days and lengths `L = [8, 7, 7, 7]`. '
        'This is a rounded continuous lognormal predictive model for large reported counts, not a person-level mechanistic model; '
        'there is no separate Poisson draw. Its variation is assessed against observed aggregate counts.',
        table(['Metric', 'M1 (8 days)', 'M2', 'M3', 'M4', 'Selected scale'], [
            [m]+[f'{v:.6f}' for v in fits[m]['centers']]+[a['selected_scales'][m]] for m in METRICS]),
        'There are 120,000 joint paths. Level and trend normals persist across horizons, the process walk accumulates, '
        'and interval reporting normals are independent across intervals. Corresponding case/death Gaussian components have correlation 0.60: '
        '`Z_death = 0.60*Z_case + sqrt(1-0.60^2)*Z_independent`. '
        'This models shared national reporting conditions while retaining separate case and death marginal dynamics. '
        f"A pathwise cumulative death/case guard activated {a['death_guard_activations']} times out of 480,000 path-intervals.",
        'Every quantile uses an inverse empirical CDF order statistic `ceil(k*N/20)-1`, for `k=1,...,19`, of integer samples. '
        'These correspond to 5th, 10th, ..., 95th percentiles. Each cumulative distribution is formed from pathwise sums before quantiling. '
        'Only at +1 must every cumulative quantile equal anchor plus its matching new quantile.',
        '## Retrospective calibration and independent endpoint holdout',
        f"Saturday origins begin {P['calibration_first_origin']}; fitting uses only dated values at or before each origin. "
        f"All four horizons use the current 8/7/7/7-day pattern. Scale selection uses exact endpoints through {a['calibration']['cases']['training_end']}; "
        f"the latest observed Sunday, {a['calibration']['cases']['holdout_end']}, is reserved. "
        'New and cumulative outcomes both enter; overlapping targets are dependent. This is a current-vintage retrospective check, '
        'not a reconstruction of information available at historical issue times. Publication delays and later revisions limit its calibration claims.',
        '```text\nIS_alpha = hi-lo + (2/alpha)*max(lo-y,0) + (2/alpha)*max(y-hi,0)\nWIS = [0.5*abs(y-median) + sum_{central=10,...,90}(alpha/2)*IS_alpha] / 9.5\nalpha = 1-central/100\nnormalized WIS = WIS / latest observed weekly addition at that origin\n```',
        'Select the smallest mean normalized WIS among grid candidates satisfying pooled 50%, 80%, and 90% coverage floors. '
        'If no candidate qualifies, use the widest candidate and disclose that failure. Common normal draws are reused across scales. '
        'Only the scale is calibrated; all other judgments remain documented below.',
        table(['Metric', 'Scale', 'Targets', '50% coverage', '80% coverage', '90% coverage', 'Normalized WIS', 'Pass'], [
            [m, ('**'+str(c['scale'])+'**') if c['scale'] == a['selected_scales'][m] else c['scale'], c['n'],
             *[f"{c['coverage'][str(x)]:.1%}" for x in (50, 80, 90)], f"{c['normalized_wis']:.6f}", c['passes']]
            for m in METRICS for c in a['calibration'][m]['candidates']])]
    for m in METRICS:
        chosen = next(c for c in a['calibration'][m]['candidates'] if c['scale'] == a['selected_scales'][m])
        lines.append(f"Selected-scale {m} coverage for central 10%, 20%, …, 90%: "
            + ', '.join(f"{chosen['coverage'][str(c)]:.1%}" for c in range(10, 100, 10))
            + '. These small, overlapping samples cannot establish nominal calibration at every interval and horizon.')
    lines += [table(['Metric', 'Horizon', 'Targets', '50% coverage', '80% coverage', '90% coverage'], [
        [m, '+'+h, d['n'], *[f"{d['coverage'][str(c)]:.1%}" for c in (50, 80, 90)]]
        for m in METRICS for h, d in a['calibration'][m]['per_horizon'].items() if d['n']]),
        table(['Metric', 'Held-out bridge', 'Observed new', 'Median', 'Central 50%', 'Central 90%', 'WIS'], [
            [m, f"{s['origin']} → {s['horizon_date']}", s['observed'], s['quantiles']['median'],
             f"{s['quantiles']['lo50']}–{s['quantiles']['hi50']}", f"{s['quantiles']['lo90']}–{s['quantiles']['hi90']}", f"{s['wis']:.3f}"]
            for m in METRICS for s in a['calibration'][m]['holdout'] if s['type'] == 'new']),
        '## Mounted prior comparison',
        'The prior November 3 forecast targets November 8 first. That Sunday has elapsed, but the frozen series ends November 7. '
        'No exact prior horizon can yet be scored. The following are partial observations only, not realized Sunday outcomes; '
        'no WIS or coverage success is claimed for them.',
        table(['Metric', 'Type', 'Prior target', 'Partial date', 'Partial observed', 'Prior median', 'Difference', 'Prior 50%', 'Prior 90%'], [
            [s['metric'], s['type'], s['target'], s['observed_date'], s['observed'], s['median'], s['difference'],
             f"{s['lo50']}–{s['hi50']}", f"{s['lo90']}–{s['hi90']}"] for s in a['prior_comparison']]),
        'Partial observations are below the prior medians, with one unobserved day remaining. This supports checking the latest lower fitted rates, '
        'but is not a resolved error from which to estimate bias. The new anchor and latest week lower both fitted rates and switch their estimated trends from positive to negative. '
        'The reporting-variation calculation now includes the restored October 30 death value. Calibration adds newly resolved targets, '
        'moves the holdout from October 25 to November 1, and reselects uncertainty scales. '
        f"Prior selected scales were 1.25 for both; current scales are {a['selected_scales']['cases']} for cases and {a['selected_scales']['deaths']} for deaths. "
        'No prior-error correction is added. Model structure and substantive regularization parameters are retained for continuity; previous forecast values are not copied.',
        '## Forecast results']
    lookup = {(r['metric'], r['type'], r['horizon']): r for r in a['rows']}
    summary = []
    for m in METRICS:
        for h in range(1, 5):
            n, c = lookup[m, 'new', f'+{h}'], lookup[m, 'cumulative', f'+{h}']
            summary.append([n['horizon_date'], m, n['median'], f"{n['lo90']}–{n['hi90']}", c['median'], f"{c['lo90']}–{c['hi90']}"])
    lines += [table(['Sunday', 'Metric', 'New median', 'New central 90%', 'Cumulative median', 'Cumulative central 90%'], summary)]
    for m in METRICS:
        widths = {kind: [lookup[m, kind, f'+{h}']['hi90']-lookup[m, kind, f'+{h}']['lo90'] for h in range(1, 5)] for kind in ('new', 'cumulative')}
        sum_medians = sum(lookup[m, 'new', f'+{h}']['median'] for h in range(1, 5))
        median_sum = lookup[m, 'cumulative', '+4']['median']-a['anchors'][m]
        lines.append(f"{m.title()} central 90% widths: new {widths['new']}; cumulative {widths['cumulative']}. "
            f"New medians sum to {sum_medians}; the +4 cumulative median minus anchor is {median_sum}. "
            'Their difference follows from quantiling dependent sums.')
    lines += ['The first new interval spans eight days, including the unobserved days between the anchor and issue date, '
        'so it is not directly comparable with a seven-day increment. Reporting noise averages over interval length; '
        'persistent trend uncertainty and the process walk widen future new intervals, while cumulative intervals retain all earlier uncertainties.',
        '## Named judgments and reproduction',
        table(['Parameter', 'Value', 'Basis'], [[k, '`'+json.dumps(v)+'`', basis] for k, (v, basis) in JUDGMENTS.items()]),
        'A defensible national estimate of intervention efficacy, future surveillance expansion, reporting-delay distribution, '
        'under-ascertainment, or death lag cannot be extracted from these aggregates. None is filled in from laboratory or clinical material. '
        'The intervals quantify uncertainty in reported totals under this statistical model; they do not guarantee nominal coverage under a major structural reporting change.',
        f"The full calculation and structural validator are [reasoning/code/{Path(__file__).name}](code/{Path(__file__).name}). "
        f"The [audit JSON](code/{audit_path.name}) contains parameters, fitted centers, calibration candidates and every selected-scale evaluation quantile, "
        'holdout results, prior comparison, input and code SHA-256 hashes, guard activations, and all CSV rows. '
        'The Python standard library is sufficient. Every forecast value is computed from the sample paths.',
        f"```bash\npython reasoning/code/{Path(__file__).name} --check forecasts/numbers/{csv_path.name}\n```",
        '**Self-check: PASS.** Exact requested header, 16 unique DRC rows, nonnegative integer and ordered quantiles, '
        'correct four Sundays, 8-day bridge followed by three 7-day intervals, cumulative quantiles at least the anchor and nondecreasing across horizons, '
        'and exact +1 anchor translation at every quantile. Simulation checks pathwise cumulative arithmetic and cumulative deaths ≤ cases. '
        'A rerun without `--check` writes the next free `_vN` suffix and preserves existing outputs.']
    return '\n\n'.join(lines)+'\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', type=Path)
    args = parser.parse_args()
    rows, audit = forecast()
    if args.check:
        with args.check.open() as f:
            reader = csv.DictReader(f)
            assert reader.fieldnames == HEADER
            actual = list(reader)
        assert actual == [{k: str(v) for k, v in row.items()} for row in rows]
        print(json.dumps({'self_check': 'PASS', 'recomputed_all_fields': True, 'csv': str(args.check)}))
        return
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        csv_path = ROOT/f'forecasts/numbers/{FORECAST_DATE}_full{suffix}.csv'
        md_path = ROOT/f'reasoning/{FORECAST_DATE}_numbers-forecast-full{suffix}.md'
        audit_path = ROOT/f'reasoning/code/{FORECAST_DATE}_numbers_forecast_audit{suffix}.json'
        if not any(p.exists() for p in (csv_path, md_path, audit_path)):
            break
        version += 1
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open('x', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    audit_path.write_text(json.dumps(audit, indent=2)+'\n')
    md_path.write_text(report(audit, csv_path, audit_path))
    print(json.dumps({'csv': str(csv_path), 'reasoning': str(md_path), 'anchor': audit['anchors'],
        'anchor_date': audit['anchor_date'], 'selected_scales': audit['selected_scales'],
        'self_check': audit['self_check'], 'guard_activations': audit['death_guard_activations']}))


if __name__ == '__main__':
    main()
