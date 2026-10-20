"""Reproducible DRC reporting-delay scenarios; Python standard library only.

Run from /work. Default writes a new jointly versioned CSV, reasoning and audit.
--validate CSV reproduces every cell without writing a new output version.
All elicited parameters are named below and documented in the evidence template.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import platform
import random
import statistics
from datetime import date, datetime, timedelta, timezone

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = date(2026, 10, 20)
ISSUE_TIME = datetime(2026, 10, 20, 0, 35, 36, tzinfo=timezone.utc)
WEEK_DAYS = 7
CURRENT_WEEK_ENDING = FORECAST_DATE - timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR = ROOT / 'prior_forecasts/future_underreporting/2026-10-13_full.csv'
TEMPLATE = Path(__file__).with_name('2026-10-20_reporting_delay_evidence.md')
N_SCENARIOS = 200000
SEEDS = {'cases': 20261020, 'deaths': 20261021}
PARAMETERS = {
    'cases': dict(routine_mean_days=5.5, slow_mean_days=24.0, slow_weight=0.34,
                  duration_log_sd=0.60, slow_excess_log_sd=0.42),
    'deaths': dict(routine_mean_days=9.0, slow_mean_days=34.0, slow_weight=0.46,
                   duration_log_sd=0.65, slow_excess_log_sd=0.47),
}
WEEKLY_PARAMETER_UPDATE = 0.0
WEIGHT_CONGESTION_LOGIT_LOADING = 0.65
WEIGHT_INDEPENDENT_LOGIT_SD = 0.45
OCCURRENCE_WEEK_LOG_GROWTH_MEAN = 0.0
OCCURRENCE_WEEK_LOG_GROWTH_SD = 0.35
DELAY_FAMILY = 'two_exponential_mixture'
DELAY_STATIONARY_FOR_COHORT = True
CONDITION_ON_EVENTUAL_REPORTING = True
CONTEXT_SCALE_ASSUMPTION = 'latest_full_week_report_throughput_as_stationary_cohort_scale'
SENSITIVITY_SPEED_FACTORS = (0.5, 1.0, 2.0)
MEDIAN_BALANCE_TOLERANCE = 0.05
PATH_TOLERANCE = 1e-12
INTEGRATION_TOLERANCE = 1e-7
INTEGRATION_BINS = 2800
QUANTILE_NAMES = ([f'lo{i}' for i in range(90, 0, -10)] + ['median']
                  + [f'hi{i}' for i in range(10, 100, 10)])
PROBABILITIES = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric',
          'quantity', 'horizon', 'horizon_week_ending'] + QUANTILE_NAMES


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def jfun(x):
    if abs(x) < 1e-7:
        return 1 - x / 2 + x*x / 6 - x*x*x / 24
    return -math.expm1(-x) / x


def survival(fast, slow, weight, growth):
    denom = jfun(growth)
    af = (1-weight) * jfun(WEEK_DAYS/fast + growth) / denom
    ass = weight * jfun(WEEK_DAYS/slow + growth) / denom
    return [af*math.exp(-WEEK_DAYS*k/fast) + ass*math.exp(-WEEK_DAYS*k/slow)
            for k in range(5)]


def quantile(sorted_values, probability):
    pos = (len(sorted_values)-1)*probability
    lower = int(pos)
    upper = min(lower+1, len(sorted_values)-1)
    return sorted_values[lower] + (pos-lower)*(sorted_values[upper]-sorted_values[lower])


def qvector(values):
    ordered = sorted(values)
    return [quantile(ordered, p) for p in PROBABILITIES]


def scenario_quantities(s):
    out = {('unreported_this_week', 0): s[0]}
    for k in range(1, 5):
        out['late_report_fraction', k] = s[k-1] - s[k]
        out['still_unreported_fraction', k] = s[k]
    return out


def simulate(metric):
    p = PARAMETERS[metric]
    rng = random.Random(SEEDS[metric])
    values = {key: [] for key in scenario_quantities([0]*5)}
    recovery = {k: [] for k in (1, 2, 4)}
    error = 0.0
    for _ in range(N_SCENARIOS):
        z, zt, zw, zg = [rng.gauss(0, 1) for _ in range(4)]
        common = math.exp(p['duration_log_sd']*z)
        fast = p['routine_mean_days']*common
        slow = fast + (p['slow_mean_days']-p['routine_mean_days'])*common*math.exp(p['slow_excess_log_sd']*zt)
        logit = math.log(p['slow_weight']/(1-p['slow_weight']))
        weight = 1/(1+math.exp(-(logit + WEIGHT_CONGESTION_LOGIT_LOADING*z + WEIGHT_INDEPENDENT_LOGIT_SD*zw)))
        growth = OCCURRENCE_WEEK_LOG_GROWTH_MEAN + OCCURRENCE_WEEK_LOG_GROWTH_SD*zg
        s = survival(fast, slow, weight, growth)
        quantities = scenario_quantities(s)
        assert all(0 <= v <= 1 for v in quantities.values())
        running = 0.0
        for k in range(1, 5):
            assert s[k] <= s[k-1] <= s[0]
            running += quantities['late_report_fraction', k]
            error = max(error, abs(s[k] - (s[0]-running)))
        for key, value in quantities.items():
            values[key].append(value)
        for k in recovery:
            recovery[k].append((s[0]-s[k])/s[0])
    assert error <= PATH_TOLERANCE
    quantiles = {key: qvector(v) for key, v in values.items()}
    med = {key: v[9] for key, v in quantiles.items()}
    median_errors = {k: med['unreported_this_week', 0]
                     - sum(med['late_report_fraction', r] for r in range(1, k+1))
                     - med['still_unreported_fraction', k] for k in range(1, 5)}
    assert max(map(abs, median_errors.values())) < MEDIAN_BALANCE_TOLERANCE
    for level in range(19):
        previous = quantiles['unreported_this_week', 0][level]
        for k in range(1, 5):
            current = quantiles['still_unreported_fraction', k][level]
            assert 0 <= current <= previous <= 1
            previous = current
    central = survival(p['routine_mean_days'], p['slow_mean_days'], p['slow_weight'], OCCURRENCE_WEEK_LOG_GROWTH_MEAN)
    sensitivity = {str(factor): survival(p['routine_mean_days']*factor,
                                       p['slow_mean_days']*factor,
                                       p['slow_weight'], OCCURRENCE_WEEK_LOG_GROWTH_MEAN)
                   for factor in SENSITIVITY_SPEED_FACTORS}
    return dict(quantiles=quantiles, max_path_identity_error=error,
                median_identity_errors=median_errors,
                recovery_quantiles={k: qvector(v) for k, v in recovery.items()},
                central_survival=central, sensitivity=sensitivity)


def independent_integration_check():
    """Midpoint quadrature checks analytic occurrence-week averaging independently."""
    error = 0.0
    for p in PARAMETERS.values():
        for g in (-0.7, 0.0, 0.7):
            ages = [(i+0.5)*WEEK_DAYS/INTEGRATION_BINS for i in range(INTEGRATION_BINS)]
            weights = [math.exp(-g*a/WEEK_DAYS) for a in ages]
            analytic = survival(p['routine_mean_days'], p['slow_mean_days'], p['slow_weight'], g)
            for k in range(5):
                integral = sum(w*((1-p['slow_weight'])*math.exp(-(a+WEEK_DAYS*k)/p['routine_mean_days'])
                                  + p['slow_weight']*math.exp(-(a+WEEK_DAYS*k)/p['slow_mean_days']))
                               for a, w in zip(ages, weights)) / sum(weights)
                error = max(error, abs(integral-analytic[k]))
    assert error < INTEGRATION_TOLERANCE
    return error


def inputs():
    with SERIES.open() as f:
        records = [r for r in csv.DictReader(f) if r['nom'] == 'DRC' and date.fromisoformat(r['date']) <= ISSUE_TIME.date()]
    columns = {m: 'national_cumulative_confirmed_'+m for m in PARAMETERS}
    anchor = max(r['date'] for r in records if any(r[c] for c in columns.values()))
    anchor_values = {m: int(max((r for r in records if r['date'] <= anchor and r[c]), key=lambda r: r['date'])[c])
                     for m, c in columns.items()}
    bydate = {r['date']: r for r in records}
    endpoints = [CURRENT_WEEK_ENDING - timedelta(days=7*k) for k in range(5, -1, -1)]
    weekly = []
    for end in endpoints:
        start = end-timedelta(days=7)
        weekly.append(dict(week_ending=str(end), **{m: int(bydate[str(end)][c])-int(bydate[str(start)][c])
                                                   for m,c in columns.items()}))
    daily = {m: [int(bydate[str(CURRENT_WEEK_ENDING-timedelta(days=i))][c])
                 - int(bydate[str(CURRENT_WEEK_ENDING-timedelta(days=i+1))][c])
                 for i in range(6,-1,-1)] for m,c in columns.items()}
    return anchor, anchor_values, weekly, daily


def csv_rows(anchor, results):
    rows = []
    for metric, result in results.items():
        for (quantity, k), quantiles in result['quantiles'].items():
            row = dict(forecast_date=str(FORECAST_DATE), anchor_date=anchor,
                       current_week_ending=str(CURRENT_WEEK_ENDING), country='DRC', metric=metric,
                       quantity=quantity, horizon=f'+{k}' if k else '0',
                       horizon_week_ending=str(CURRENT_WEEK_ENDING+timedelta(days=7*k)))
            row.update({name: f'{value:.3f}' for name, value in zip(QUANTILE_NAMES, quantiles)})
            rows.append(row)
    return rows


def validate_serialized(rows, fields):
    assert fields == HEADER and len(rows) == 18
    expected = {(m,q,str(k) if not k else f'+{k}') for m in PARAMETERS
                for q,k in scenario_quantities([0]*5)}
    assert {(r['metric'],r['quantity'],r['horizon']) for r in rows} == expected
    for row in rows:
        assert row['forecast_date'] == str(FORECAST_DATE)
        assert row['current_week_ending'] == str(CURRENT_WEEK_ENDING) and row['country'] == 'DRC'
        assert row['horizon_week_ending'] == str(CURRENT_WEEK_ENDING+timedelta(days=7*int(row['horizon'])))
        assert date.fromisoformat(row['horizon_week_ending']).weekday() == 6
        v = [float(row[q]) for q in QUANTILE_NAMES]
        assert 0 <= min(v) <= max(v) <= 1 and v == sorted(v)
        assert all(row[q] == f'{float(row[q]):.3f}' for q in QUANTILE_NAMES)
    for m in PARAMETERS:
        indexed = {(r['quantity'],int(r['horizon'])): r for r in rows if r['metric']==m}
        for q in QUANTILE_NAMES:
            residuals = [float(indexed['unreported_this_week',0][q])]
            residuals += [float(indexed['still_unreported_fraction',k][q]) for k in range(1,5)]
            assert residuals == sorted(residuals, reverse=True)
        for k in range(1,5):
            err = float(indexed['unreported_this_week',0]['median']) - sum(float(indexed['late_report_fraction',j]['median']) for j in range(1,k+1)) - float(indexed['still_unreported_fraction',k]['median'])
            assert abs(err) <= MEDIAN_BALANCE_TOLERANCE


def paths_for_new_version():
    n=1
    while True:
        suffix = '' if n==1 else f'_v{n}'
        files = [ROOT/f'forecasts/future_underreporting/{FORECAST_DATE}_full{suffix}.csv',
                 ROOT/f'reasoning/{FORECAST_DATE}_future-underreporting-full{suffix}.md',
                 ROOT/f'reasoning/{FORECAST_DATE}_reporting-delay-audit{suffix}.json']
        if not any(p.exists() for p in files):
            return files
        n += 1


def make_markdown(results, weekly, daily, csv_path, audit_path, integration_error):
    def q(m,kind,k): return results[m]['quantiles'][kind,k]
    lines = [TEMPLATE.read_text(),
             f'\nCSV: [{csv_path.name}](../{csv_path.relative_to(ROOT)}). Audit: [{audit_path.name}]({audit_path.name}).\n',
             '| Report week ending | Case additions | Death additions |', '|---|---:|---:|']
    lines += [f"| {w['week_ending']} | {w['cases']} | {w['deaths']} |" for w in weekly]
    lines += ['', '| Metric | Initially missing: median (90% interval) | Late +1 / +2 / +3 / +4 medians | Residual +2 | Residual +4: median (90% interval) |', '|---|---|---|---:|---|']
    for m in PARAMETERS:
        a=q(m,'unreported_this_week',0); b=q(m,'still_unreported_fraction',4)
        late=' / '.join(f"{q(m,'late_report_fraction',k)[9]:.3f}" for k in range(1,5))
        lines.append(f"| {m} | **{a[9]:.3f} ({a[0]:.3f}–{a[-1]:.3f})** | {late} | {q(m,'still_unreported_fraction',2)[9]:.3f} | {b[9]:.3f} ({b[0]:.3f}–{b[-1]:.3f}) |")
    lines += ['', 'The median share of initially missing reports recovered, computed **within each scenario before taking the median**, is:']
    for m,r in results.items():
        lines.append(f"- {m}: +1/+2/+4 = " + '/'.join(f"{r['recovery_quantiles'][k][9]:.3f}" for k in (1,2,4)) + '.')
    lines += ['', 'Coherent central-parameter PMFs `[on time,+1,+2,+3,+4,after +4]` (these are **not** marginal medians):']
    for m,r in results.items():
        s=r['central_survival']; pmf=[1-s[0]]+[s[k-1]-s[k] for k in range(1,5)]+[s[4]]
        lines.append(f"- {m}: `[{', '.join(f'{x:.6f}' for x in pmf)}]`.")
    lines += ['', '| Illustrative count scale | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |', '|---|---:|---:|---:|---:|---:|---:|']
    for m,r in results.items():
        s=r['central_survival']; n=weekly[-1][m]
        vals=[s[0]]+[s[k-1]-s[k] for k in range(1,5)]+[s[4]]
        lines.append(f'| {n} {m}-equivalents | '+' | '.join(f'{n*x:.1f}' for x in vals)+' |')
    lines += ['', '| Metric | Half means: S0 / S4 | Central: S0 / S4 | Double means: S0 / S4 |','|---|---|---|---|']
    for m,r in results.items():
        lines.append('| '+m+' | '+' | '.join(f"{r['sensitivity'][str(f)][0]:.3f} / {r['sensitivity'][str(f)][4]:.3f}" for f in SENSITIVITY_SPEED_FACTORS)+' |')
    lines += ['', f"All {2*N_SCENARIOS:,} joint scenarios pass the fraction bounds, survival ordering and accounting identities at every horizon. Maximum absolute scenario error: {max(r['max_path_identity_error'] for r in results.values()):.3g}. Independent midpoint quadrature maximum error: {integration_error:.3g} (tolerance {INTEGRATION_TOLERANCE:g}).",
              '', 'The serialized file passes the exact header, 18 unique rows, valid metric/quantity/horizon combinations, Sunday endpoints, three-decimal fractions, ascending quantile order, and non-increasing residuals at every quantile no larger than the initial missing fraction.']
    for m,r in results.items():
        lines.append(f"For {m}, the unrounded median identity discrepancies at +1/+2/+3/+4 are " + '/'.join(f'{r["median_identity_errors"][k]:.5f}' for k in range(1,5)) + f'; all are within the declared {MEDIAN_BALANCE_TOLERANCE:.2f} tolerance. No quantile was altered to force marginal additivity.')
    lines += ['', 'The `--validate` mode recomputes every fraction from the fixed seeds and verifies all 342 serialized cells, input/code/template/CSV hashes, the joint identities and analytic integration. The audit preserves every unrounded quantile for exact tracing.']
    return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--validate', type=Path)
    args=parser.parse_args()
    anchor, anchor_values, weekly, daily=inputs()
    assert anchor == '2026-10-18' and anchor_values == {'cases':9552,'deaths':4602}
    results={m:simulate(m) for m in PARAMETERS}
    integration_error=independent_integration_check()
    rows=csv_rows(anchor, results)
    validate_serialized(rows, HEADER)
    if args.validate:
        path=args.validate.resolve()
        with path.open() as f:
            reader=csv.DictReader(f); actual=list(reader); fields=reader.fieldnames
        validate_serialized(actual, fields)
        assert actual == rows, 'Reproduction mismatch'
        suffix=path.stem.split('_full',1)[1]
        audit=json.loads((ROOT/f'reasoning/{FORECAST_DATE}_reporting-delay-audit{suffix}.json').read_text())
        for filename, digest in audit['hashes'].items():
            assert sha(ROOT/filename)==digest, filename
        print(json.dumps(dict(validated=str(path.relative_to(ROOT)), rows=18, fraction_cells_reproduced=18*19,
                              scenarios=2*N_SCENARIOS, integration_error=integration_error)))
        return
    csv_path, md_path, audit_path=paths_for_new_version()
    for path in (csv_path,md_path,audit_path): path.parent.mkdir(parents=True,exist_ok=True)
    with csv_path.open('x', newline='') as f:
        writer=csv.DictWriter(f,fieldnames=HEADER,lineterminator='\n'); writer.writeheader(); writer.writerows(rows)
    with csv_path.open() as f:
        reader=csv.DictReader(f); actual=list(reader); fields=reader.fieldnames
    validate_serialized(actual, fields)
    assert actual==rows
    markdown=make_markdown(results,weekly,daily,csv_path,audit_path,integration_error)
    with md_path.open('x') as f: f.write(markdown)
    audit=dict(forecast_date=str(FORECAST_DATE), issue_time=ISSUE_TIME.isoformat(),
               anchor_date=anchor, anchor_values=anchor_values, current_week_ending=str(CURRENT_WEEK_ENDING),
               parameters=PARAMETERS, n_scenarios=N_SCENARIOS, seeds=SEEDS,
               named_assumptions={name: globals()[name] for name in [
                   'WEEKLY_PARAMETER_UPDATE','WEIGHT_CONGESTION_LOGIT_LOADING','WEIGHT_INDEPENDENT_LOGIT_SD',
                   'OCCURRENCE_WEEK_LOG_GROWTH_MEAN','OCCURRENCE_WEEK_LOG_GROWTH_SD','DELAY_FAMILY',
                   'DELAY_STATIONARY_FOR_COHORT','CONDITION_ON_EVENTUAL_REPORTING','CONTEXT_SCALE_ASSUMPTION',
                   'SENSITIVITY_SPEED_FACTORS','MEDIAN_BALANCE_TOLERANCE','PATH_TOLERANCE',
                   'INTEGRATION_TOLERANCE','INTEGRATION_BINS']},
               weekly_additions=weekly,daily_additions=daily,
               integration_error=integration_error,python_version=platform.python_version(),
               quantile_names=QUANTILE_NAMES,quantile_probabilities=PROBABILITIES,
               results={m:dict(r,quantiles={f'{q}|{k}':v for (q,k),v in r['quantiles'].items()}) for m,r in results.items()},
               hashes={str(p.relative_to(ROOT)):sha(p) for p in [SERIES,PRIOR,Path(__file__),TEMPLATE,csv_path,md_path]},
               validation='passed: path identities, quantile order, all-horizon quantile monotonicity, exact CSV schema and 18 rows')
    with audit_path.open('x') as f: json.dump(audit,f,indent=2); f.write('\n')
    print(json.dumps(dict(csv=str(csv_path.relative_to(ROOT)),reasoning=str(md_path.relative_to(ROOT)),
                          audit=str(audit_path.relative_to(ROOT)),headlines={m:results[m]['quantiles']['unreported_this_week',0][::9] for m in PARAMETERS})))


if __name__ == '__main__':
    main()
