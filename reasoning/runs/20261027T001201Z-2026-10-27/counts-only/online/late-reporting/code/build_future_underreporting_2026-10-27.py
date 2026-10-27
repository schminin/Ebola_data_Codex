"""Counts-only, population-level reporting-delay scenarios; Python standard library.

Run from any directory. Default writes a new versioned CSV, reasoning, and audit.
--validate-only PATH deterministically regenerates all CSV cells without writing.
No biological/clinical implementation data, web calls, or external dependencies.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import re
from datetime import date, datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).relative_to(ROOT).as_posix()
INPUTS = {
    'series': 'data/processed/DRC_numerical_data_daily.csv',
    'metadata': 'data/processed/DRC_numerical_data_daily_metadata.json',
    'replacements': 'data/processed/outdated_INSP_reports.csv',
    'context': 'run-context.json',
    'bundle': 'bundle-metadata.json',
    'prior_reasoning': 'reasoning/2026-10-20_future-underreporting-full.md',
    'prior_csv': 'prior_forecasts/future_underreporting/2026-10-20_full.csv',
}
# Named judgments. Numerical delay centers/SDs are parsed from the mounted prior,
# rather than reconstructing distributions from its rounded forecast quantiles.
PARAMS = {
    'headline_center_shift': 0.0,
    'hazard_center_shift': 0.0,
    'hazard_logit_sd': 0.50,
    'shared_severity_loading': 0.50,
    'inherited_week_innovation_logit_sds': [0.15, 0.15, 0.15],
    'new_week_innovation_logit_sd': 0.15,
    'draws': 200000,
    'sensitivity_draws': 40000,
    'seeds': {'cases': 20261027, 'deaths': 20261028},
    'antithetic': True,
    'quantile_method': 'linear at (n-1)*p',
    'rounding_digits': 3,
    'week_days': 7,
    'within_week_timing': 'implicit in week-averaged initial missingness and hazards',
    'cross_metric_dependence': 'separate simulations; no cross-metric inference',
    'uncertainty_target': 'uncertain population fractions; no finite-cohort noise',
    'count_context_assumption': 'local stationarity; seven-day equivalent of latest six report days',
    'slow_headline_odds_multiplier': 2.0,
    'slow_hazard_odds_multiplier': 0.5,
    'fast_headline_odds_multiplier': 0.5,
    'fast_hazard_odds_multiplier': 2.0,
    'tail_extension': 'repeat each path positive H4 after week +4; eventual residual tends to zero',
    'path_tolerance': 1e-12,
    'median_tolerance': 0.035,
    'rounding_allowance': 0.003,
}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric',
          'quantity', 'horizon', 'horizon_week_ending'] + QCOLS
PROBS = [i / 20 for i in range(1, 20)]
METRICS = ('cases', 'deaths')
KEYS = [('unreported_this_week', 0)] + [('late_report_fraction', k) for k in range(1, 5)] + [('still_unreported_fraction', k) for k in range(1, 5)]


def read_json(key):
    return json.loads((ROOT / INPUTS[key]).read_text())


def logit(p):
    return math.log(p / (1 - p))


def expit(x):
    return 1 / (1 + math.exp(-x))


def quantiles(values):
    v = sorted(values)
    out = []
    for p in PROBS:
        pos = (len(v) - 1) * p
        j = int(pos)
        out.append(v[j] + (pos - j) * (v[min(j + 1, len(v) - 1)] - v[j]))
    return out


def evidence():
    context = read_json('context')
    cutoff = datetime.fromisoformat(context['issue_time_utc'].replace('Z', '+00:00'))
    assert context['forecast_date'] == '2026-10-27'
    assert context['issue_time_utc'] == '2026-10-27T00:39:54Z'
    assert datetime.fromisoformat(read_json('bundle')['available_at'].replace('Z', '+00:00')) <= cutoff
    fd = date.fromisoformat(context['forecast_date'])
    week = fd - timedelta(days=(fd.weekday() + 1) % 7)
    with (ROOT / INPUTS['series']).open() as f:
        raw = list(csv.DictReader(f))
    rows = {}
    for r in raw:
        dt = date.fromisoformat(r['date'])
        if r['nom'] == 'DRC' and dt <= cutoff.date():
            assert dt not in rows
            rows[dt] = {m: int(r['national_cumulative_confirmed_' + m]) if r['national_cumulative_confirmed_' + m] else None for m in METRICS}
    anchor = max(d for d, r in rows.items() if any(v is not None for v in r.values()))
    anchors = {}
    for m in METRICS:
        dates = sorted(d for d in rows if d <= anchor and rows[d][m] is not None)
        vals = [rows[d][m] for d in dates]
        assert all(a <= b for a, b in zip(vals, vals[1:]))
        anchors[m] = {'date': dates[-1].isoformat(), 'value': vals[-1]}
    def val(dt, m):
        return rows[date.fromisoformat(dt)][m]
    def diff(a, b, m):
        return val(b, m) - val(a, m)
    weekly = []
    for i in range(8, 0, -1):
        end = week - timedelta(days=7 * i)
        start = end - timedelta(days=7)
        weekly.append({'week_ending': str(end), **{m: rows[end][m] - rows[start][m] for m in METRICS}})
    days_covered = (anchor - (week - timedelta(days=7))).days
    assert days_covered == 6  # This script's evidence narrative is specific to this frozen run.
    daily = []
    for i in range(1, days_covered + 1):
        d = week - timedelta(days=7 - i)
        p = d - timedelta(days=1)
        daily.append({'date': str(d), **{m: rows[d][m] - rows[p][m] for m in METRICS}})
    dynamics = {}
    for m in METRICS:
        latest = diff('2026-10-18', '2026-10-24', m)
        previous_aligned = diff('2026-10-11', '2026-10-17', m)
        old_dump = diff('2026-07-21', '2026-07-22', m)
        old_week = diff('2026-07-19', '2026-07-26', m)
        dynamics[m] = {
            'latest_six_day_reports': latest,
            'previous_aligned_six_day_reports': previous_aligned,
            'aligned_change': latest / previous_aligned - 1,
            'latest_daily_mean': latest / days_covered,
            'max_daily_increment': max(x[m] for x in daily),
            'max_daily_share': max(x[m] for x in daily) / latest,
            'illustrative_eventual_cohort_N': latest * PARAMS['week_days'] / days_covered,
            'last_complete_week_reports': weekly[-1][m],
            'old_dump': old_dump, 'old_dump_week': old_week,
            'old_dump_share': old_dump / old_week,
            'oct6_to_oct9_reports': diff('2026-10-06', '2026-10-09', m),
            'prior_anchor_value': val('2026-10-18', m),
        }
    meta = read_json('metadata')
    conflicts = []
    for conflict in meta['github_parser_conflicts']:
        for item in conflict['differences']:
            for m in METRICS:
                if item['column'] == 'national_cumulative_confirmed_' + m:
                    conflicts.append({'date': conflict['date'], 'metric': m,
                                      'reference': val(conflict['date'], m),
                                      'github': item['github_value'], 'parser': item['parser_value']})
    prior_text = (ROOT / INPUTS['prior_reasoning']).read_text()
    params = {}
    for m in METRICS:
        match = re.search(r'^\| ' + m + r' \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|$', prior_text, re.M)
        assert match, 'Mounted prior latent parameter table missing'
        numbers = list(map(float, match.groups()))
        params[m] = {'u': numbers[0], 'headline_logit_sd': numbers[1], 'hazards': numbers[2:]}
    with (ROOT / INPUTS['prior_csv']).open() as f:
        prior = list(csv.DictReader(f))
    assert all(r['current_week_ending'] == '2026-10-18' for r in prior)
    return {'forecast_date': str(fd), 'cutoff': context['issue_time_utc'],
            'current_week_ending': str(week), 'anchor_date': str(anchor), 'anchors': anchors,
            'weekly': weekly, 'daily': daily, 'days_covered': days_covered,
            'dynamics': dynamics, 'conflicts': conflicts, 'prior_rows': prior,
            'delay_parameters': params,
            'missing_confirmed_dates': [str(d) for d in sorted(rows) if any(v is None for v in rows[d].values())]}


def simulate(metric, center, n, scenario='primary'):
    rng = random.Random(PARAMS['seeds'][metric])
    shocks = list(PARAMS['inherited_week_innovation_logit_sds'])
    if scenario != 'no_new_week_shock':
        shocks.append(PARAMS['new_week_innovation_logit_sd'])
    a = math.sqrt(sum(x*x for x in shocks))
    u_shift, h_shift = PARAMS['headline_center_shift'], PARAMS['hazard_center_shift']
    if scenario == 'slower_reporting':
        u_shift += math.log(PARAMS['slow_headline_odds_multiplier'])
        h_shift += math.log(PARAMS['slow_hazard_odds_multiplier'])
    elif scenario == 'faster_reporting':
        u_shift += math.log(PARAMS['fast_headline_odds_multiplier'])
        h_shift += math.log(PARAMS['fast_hazard_odds_multiplier'])
    values = {key: [] for key in KEYS}
    recovered = {k: [] for k in (1, 2, 4)}
    max_error = 0.0
    rho = PARAMS['shared_severity_loading']
    assert n % 2 == 0
    for _ in range(n // 2):
        z = [rng.gauss(0, 1) for _ in range(5)]
        d = [rng.gauss(0, 1) for _ in range(5)]
        for sign in (1, -1):
            u = expit(logit(center['u']) + u_shift + sign*(center['headline_logit_sd']*z[0] + a*d[0]))
            residual, late_sum = u, 0.0
            values[KEYS[0]].append(u)
            for k in range(1, 5):
                h = expit(logit(center['hazards'][k-1]) + h_shift + sign*(PARAMS['hazard_logit_sd']*(-rho*z[0] + math.sqrt(1-rho*rho)*z[k]) + a*d[k]))
                late = residual*h
                new_residual = residual*(1-h)
                assert 0 <= new_residual <= residual <= u <= 1
                assert 0 <= late <= 1
                residual = new_residual
                late_sum += late
                values[('late_report_fraction', k)].append(late)
                values[('still_unreported_fraction', k)].append(residual)
                err = abs(residual - (u-late_sum))
                max_error = max(max_error, err)
                assert err < PARAMS['path_tolerance']
                if k in recovered:
                    recovered[k].append(1-residual/u)
            err = abs((1-u) + late_sum + residual - 1)
            assert err < PARAMS['path_tolerance']
            max_error = max(max_error, err)
    q = {f'{kind}:{k}': quantiles(v) for (kind, k), v in values.items()}
    median_errors = []
    for k in range(1, 5):
        expected = q['unreported_this_week:0'][9] - sum(q[f'late_report_fraction:{j}'][9] for j in range(1, k+1))
        median_errors.append(abs(q[f'still_unreported_fraction:{k}'][9] - expected))
    if scenario == 'primary':
        assert max(median_errors) <= PARAMS['median_tolerance']
    return {'quantiles': q, 'recovered_shares': {str(k): quantiles(v) for k, v in recovered.items()},
            'max_path_identity_error': max_error, 'max_median_identity_error': max(median_errors),
            'innovation_logit_sd': a}


def build_rows(ev, results):
    rows = []
    week = date.fromisoformat(ev['current_week_ending'])
    for m in METRICS:
        for quantity, k in KEYS:
            q = results[m]['quantiles'][f'{quantity}:{k}']
            row = dict(zip(HEADER[:8], [ev['forecast_date'], ev['anchor_date'], str(week), 'DRC', m,
                                       quantity, '0' if k == 0 else f'+{k}', str(week + timedelta(days=7*k))]))
            row.update({c: f'{v:.3f}' for c, v in zip(QCOLS, q)})
            rows.append(row)
    return rows


def validate(rows, results):
    assert len(rows) == 18
    assert all(list(r) == HEADER for r in rows)
    assert len({(r['metric'], r['quantity'], r['horizon']) for r in rows}) == 18
    for r in rows:
        assert r['country'] == 'DRC'
        k = int(r['horizon'])
        assert (r['quantity'], k) in KEYS
        assert r['horizon_week_ending'] == str(date.fromisoformat(r['current_week_ending']) + timedelta(days=7*k))
        assert date.fromisoformat(r['current_week_ending']).weekday() == 6
        v = [float(r[c]) for c in QCOLS]
        assert all(0 <= x <= 1 for x in v)
        assert v == sorted(v)
        assert all(re.fullmatch(r'\d\.\d{3}', r[c]) for c in QCOLS)
    for m in METRICS:
        bykey = {(r['quantity'], int(r['horizon'])): [float(r[c]) for c in QCOLS] for r in rows if r['metric'] == m}
        assert len(bykey) == 9
        for table in (bykey, {key: results[m]['quantiles'][f'{key[0]}:{key[1]}'] for key in KEYS}):
            prev = table[('unreported_this_week', 0)]
            for k in range(1, 5):
                q = table[('still_unreported_fraction', k)]
                assert all(x <= y for x, y in zip(q, prev))
                assert q == sorted(q)
                prev = q
        for k in range(1, 5):
            err = abs(bykey[('unreported_this_week', 0)][9] - sum(bykey[('late_report_fraction', j)][9] for j in range(1, k+1)) - bykey[('still_unreported_fraction', k)][9])
            assert err <= PARAMS['median_tolerance'] + PARAMS['rounding_allowance']


def csv_text(rows):
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=HEADER, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |', '| ' + ' | '.join(['---']*len(headers)) + ' |'] + ['| ' + ' | '.join(map(str, row)) + ' |' for row in rows])


def render(ev, results, sensitivity, csv_path, audit_path):
    def med(m, kind, k):
        return results[m]['quantiles'][f'{kind}:{k}'][9]
    def interval(m, kind, k):
        q = results[m]['quantiles'][f'{kind}:{k}']
        return f'{q[9]:.3f} [{q[0]:.3f}, {q[-1]:.3f}]'
    weekly = table(['Week ending', 'Case reports', 'Death reports'], [[r['week_ending'], r['cases'], r['deaths']] for r in ev['weekly']])
    daily = table(['Report date', 'Case additions', 'Death additions'], [[r['date'], r['cases'], r['deaths']] for r in ev['daily']])
    conflicts = table(['Date', 'Metric', 'Reference', 'GitHub metadata', 'Parser metadata'], [[r[k] for k in ['date', 'metric', 'reference', 'github', 'parser']] for r in ev['conflicts']])
    centers = table(['Metric', 'u*', 'Baseline logit SD', 'h1*', 'h2*', 'h3*', 'h4*'], [[m, p['u'], p['headline_logit_sd'], *p['hazards']] for m, p in ev['delay_parameters'].items()])
    result_table = table(['Metric', 'Unreported at Sunday', 'Late +1', 'Late +2', 'Late +3', 'Late +4', 'After +4'], [[m, interval(m, 'unreported_this_week', 0), *[interval(m, 'late_report_fraction', k) for k in range(1, 5)], interval(m, 'still_unreported_fraction', 4)] for m in METRICS])
    residual_table = table(['Metric', 'Residual +1', 'Residual +2', 'Residual +3', 'Residual +4', 'Recovered by +2 / initial missing', 'Recovered by +4 / initial missing'], [[m, *[f'{med(m, "still_unreported_fraction", k):.3f}' for k in range(1, 5)], *[f'{results[m]["recovered_shares"][str(k)][9]:.3f}' for k in (2, 4)]] for m in METRICS])
    count_rows = []
    for m in METRICS:
        n = ev['dynamics'][m]['illustrative_eventual_cohort_N']
        count_rows.append([m, f'{n:.3f}', f'{n*med(m, "unreported_this_week", 0):.1f}', *[f'{n*med(m, "late_report_fraction", k):.1f}' for k in range(1, 5)], f'{n*med(m, "still_unreported_fraction", 4):.1f}'])
    count_table = table(['Metric', 'Illustrative N', 'Initially missing', 'Late +1', 'Late +2', 'Late +3', 'Late +4', 'After +4'], count_rows)
    sens_table = table(['Scenario', 'Metric', 'Median initially missing', 'Median after +4'], [[s, m, f'{r["quantiles"]["unreported_this_week:0"][9]:.3f}', f'{r["quantiles"]["still_unreported_fraction:4"][9]:.3f}'] for s, metrics in sensitivity.items() for m, r in metrics.items()])
    checks = table(['Metric', 'Max path identity error', 'Max unrounded median identity error'], [[m, f'{results[m]["max_path_identity_error"]:.3g}', f'{results[m]["max_median_identity_error"]:.5f}'] for m in METRICS])
    return f'''DRC reporting-delay / backfill nowcast — 27 October 2026

This estimates population fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **19–25 October 2026**. It is a prior-informed scenario estimate, not an empirically identified delay fit. The denominator excludes never-reported events; the tail beyond four weeks consists entirely of very late eventual reports.

Forecast date: **{ev['forecast_date']}**. Frozen issue cutoff: **{ev['cutoff']}**. Current week ending: **{ev['current_week_ending']}**. Anchor: **{ev['anchor_date']}**, with **{ev['anchors']['cases']['value']:,} cumulative confirmed cases** and **{ev['anchors']['deaths']['value']:,} cumulative confirmed deaths**, each last observed on that date. Horizon 0 describes status by the end of 25 October, including the unobserved Sunday; horizons +1…+4 end **1, 8, 15 and 22 November 2026**. These are week-boundary fractions, not status at the issue time.

Files and reproduction

- CSV: [{csv_path}](../{csv_path}).
- Code: [{SCRIPT}](../{SCRIPT}); all judgments are named in `PARAMS` and the parsed prior parameter table.
- Audit: [{audit_path}](../{audit_path}); includes unrounded quantiles, parameters, evidence arithmetic, sensitivities, input hashes and CSV hash.

```sh
python3 {SCRIPT}
python3 {SCRIPT} --validate-only {csv_path}
```

The standard-library script generates the values from a joint simulation, selects the next common free `_vN` suffix on reruns, and preserves existing outputs. Validation regenerates the distribution deterministically and compares every one of the 342 numerical fraction cells without writing. It uses the explicitly pinned mounted prior discovered for this run, so newly generated reasoning files do not silently alter reproducibility.

Sources and cutoff discipline

All repository sources were read on **27 October 2026**. `run-context.json` fixes the date/cutoff and `bundle-metadata.json` declares the frozen bundle available at that cutoff. The script filters out observation dates after the cutoff. Individual publication timestamps are absent: frozen-bundle availability, rather than the stale metadata `checked_at` of 17 July 2026, establishes inclusion. No post-cutoff web information is used.

1. `data/processed/DRC_numerical_data_daily.csv`: the sole reference for all current-outbreak counts, differences and count scales. Only DRC cumulative confirmed case/death columns enter this analysis; rows end on 24 October. This is a report-date cumulative series, not an occurrence-week reporting triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: local provenance and source conflicts only. Its GitHub summary stops on 21 October at 9,765 cases / 4,727 deaths; the reference has those same values on that date and extends via the fallback to 24 October at 9,964 / 4,841. This is a coverage difference, not a same-date disagreement. Local source references include the [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP report 163, dated 24 October 2026](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/). These URLs were **not fetched**: all outbreak figures come from local files.
3. `data/processed/outdated_INSP_reports.csv`: the latest logged replacement is the 1 October document, moved on 4 October at 14:35:43Z. Replacement records contain no numerical before/after cohort data and do not establish delay-age revisions.
4. `reasoning/2026-10-20_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-20_full.csv`: the newest mounted prior reasoning and forecast. The older vintages, prior audit and prior generating code are absent. The prior's parameters are treated as unvalidated judgments, not data observations.

Bounded web research, accessed **27 October 2026**, used only population-surveillance statistical summaries published before the cutoff:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/), DOI 10.1371/journal.pcbi.1007735: explicitly represent the reporting-delay distribution and incomplete surveillance. The indexed abstract was available; the direct PubMed open returned a limited page. No numerical outbreak parameters are taken from it.
- Bastos et al., first published **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://doi.org/10.1002/sim.8303): distinguish events that will eventually be reported from those never reported, and represent uncertainty in delayed reports. Only the indexed statistical abstract/introduction and reporting-triangle description were used.

These methodological sources motivate the estimand and uncertainty accounting, not the chosen numerical centers. This is not a fitted implementation of either paper. No operational biological/clinical material or web current-outbreak figures enter the analysis. There is no verified qualitative security/access or surveillance scale-up input for this run.

Reporting dynamics and arithmetic

Completed Sunday-to-Sunday cumulative differences are report-date additions mixing occurrence cohorts:

{weekly}

The latest complete reporting week adds `9,552 − 9,066 = 486` cases and `4,602 − 4,381 = 221` deaths. The target reporting week has only six observed days, 19–24 October:

{daily}

Its observed additions are `9,964 − 9,552 = 412` cases and `4,841 − 4,602 = 239` deaths. Over the same Monday–Saturday window one week earlier, they are `9,455 − 9,066 = 389` and `4,561 − 4,381 = 180`, giving **+5.9% cases / +32.8% deaths**. This aligned comparison is preferable to comparing six days with seven, but still confounds occurrence and reporting dynamics. More death reports could mean higher death occurrence or retrospective attribution; neither conclusion is identified.

Mean daily additions are `412/6 = 68.7` cases and `239/6 = 39.8` deaths. The largest case step is **88** on 24 October, **21.4%** of the six-day flow; the largest death step is **46** on 23 October, **19.2%**. There is no isolated dominant new dump in this window. The missing 25 October endpoint is a feed-coverage gap, not proof of a one-seventh unreported cohort or any particular delay increase. Dates 25–26 October have no rows; the latter is outside the target occurrence week. All six observed days are present, but completeness of report-date feed does not imply completeness of an onset/death cohort.

For historical batching context, 22 July adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. Relative to the week ending 26 July, `3,262 − 2,423 = 839` / `1,437 − 967 = 470`, that is **44.0% / 50.2%**. The step is compatible with batching, but its true backlog component and age distribution are unknown. It supports allowing a tail qualitatively, without converting it into a measured delay distribution.

Both confirmed fields are blank on 7–8 October. The 6→9 October step is `8,914 − 8,728 = 186` / `4,315 − 4,205 = 110`, spread across three calendar days, or **62.0 / 36.7 per day**. Treating it as a one-day dump would be incorrect. All nonmissing confirmed cumulative steps are nonnegative. Only a single data vintage is mounted, so revisions of older rows cannot be reconstructed reliably.

No incomplete-epi-week flag, onset curve, death-date curve, paired occurrence/report dates, backlog age distribution, or revision triangle is provided. Therefore the magnitude of occurrence-cohort right truncation, onset-versus-report gaps, and the balance between fast one-to-two-week catch-up and a three-to-four-plus-week drag cannot be estimated empirically here. Nor can the effects of surveillance/confirmation scale-up, insecure areas, or differential retrospective death attribution be assessed from these totals. Other surveillance stocks are not delay denominators and are not used.

The following same-date conflicts are recorded locally. The DRC reference always takes precedence:

{conflicts}

The October parser entries 4 cases / 2 deaths have incompatible field/scale and are not valid corrections to cumulative totals. The 11 October alternative differs by one case; adopting it would shift adjacent weekly additions in opposite directions without revealing report delay ages. These conflicts are source/parser disagreements, not observed occurrence-cohort backfill.

Prior comparison and update

The mounted 20 October forecast concerns **12–18 October** occurrences and anchors at 18 October, **9,552 / 4,602**. Those anchor values and all Sunday endpoints quoted for its recent weekly table still match the reference. This limited consistency check does not establish that every historical row is unchanged, because the full old vintage is absent.

Its +1 reporting week is 19–25 October: only six days are now visible, adding **412 / 239**. The prior predicted incremental +1 fractions **0.119 cases / 0.147 deaths**, and residual +1 fractions **0.156 / 0.215**. We cannot allocate any known portion of the 412 / 239 reports to its occurrence cohort or recover the eventual cohort denominator, so the previous prediction cannot be scored. Calling these additions observed backfill of that cohort would be unjustified.

The update retains the prior's latent centers and severity dependence because the new evidence identifies no direction for a delay change. It adds one independent **0.15 logit-SD** innovation to the three already present, modestly widening uncertainty for a new cohort week. The incomplete Sunday feed is acknowledged rather than used to mechanically increase initial missingness. The comparison changes the frame, count context and coverage assessment; it does not validate or narrow the prior. Numerical forecast rows are newly simulated rather than copied.

Joint distribution and mapping

For each metric let U denote the fraction unreported at the cohort Sunday, and Hk the conditional fraction reported during week +k among events still unreported at the preceding boundary. These are week-averaged probabilities: no unsupported within-week occurrence profile is imposed. Death delay starts at **date of death**; no onset-to-death duration is added.

The following latent parameter centers and baseline uncertainty are parsed from the prior's table:

{centers}

For independent standard normal variables Z0…Z4 and D0…D4, set `a = sqrt(4 × 0.15²) = 0.30`. For each metric:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(hk*) + hazard_center_shift
             + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + a Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk), k = 1,2,3,4
```

The CSV maps `unreported_this_week(0)=U`, `late_report_fraction(+k)=Lk`, and `still_unreported_fraction(+k)=Rk`. Every path has total report-week mass `(1−U, L1, L2, L3, L4, R4)` equal to one, `U = ΣLk + R4`, and `Rk = U−Σ(j≤k)Lj`. Repeating that path's positive H4 for weeks beyond +4 makes the residual tend to zero, so R4 is **eventually reported after four weeks**, not permanent nonreporting. This extension establishes completion; its detailed beyond-four-week schedule is not a forecast output.

Judgments and computational choices

| Named parameter | Value and basis |
| --- | --- |
| `u`, `headline_logit_sd`, `hazards` | Prior table above; unvalidated population-level judgments. Larger initial death missingness allows retrospective attribution, while early catch-up and declining hazards preserve a late tail. Aggregate data cannot estimate them. |
| `headline_center_shift`, `hazard_center_shift` | 0, 0: no identifiable direction of delay change in the new report flow. |
| `hazard_logit_sd` | 0.50, inherited uncertainty in each conditional reporting fraction. |
| `shared_severity_loading` | 0.50: initial missingness and subsequent slow reporting share a latent burden factor. Not an observed correlation. |
| `inherited_week_innovation_logit_sds` | [0.15, 0.15, 0.15], already present in the mounted prior. |
| `new_week_innovation_logit_sd` | 0.15: one modest cohort-week drift, implying approximately 0.78–1.28 central 90% odds multipliers. It is not a fit to missing feed days. |
| `within_week_timing` | Implicit in week-averaged U/Hk; no daily occurrence assumptions. |
| `cross_metric_dependence` | Separate simulations; no joint case/death inference. |
| `uncertainty_target` | Population probability uncertainty; eventual cohort size unknown, so no finite-cohort sampling noise is added. |
| `draws`, `seeds`, `antithetic` | 200,000 paths per metric; seeds 20261027 and 20261028; 100,000 independent normal vectors plus their negatives. |
| `quantile_method`, `rounding_digits` | Linear interpolation at `(n−1)p`, p=0.05,0.10,…,0.95; three decimals in CSV only. Thus lo10/hi10 are 45th/55th percentiles and lo90/hi90 are 5th/95th. |
| `week_days`, `count_context_assumption` | 7; locally stationary occurrence and stable delay permit the latest six-day report flow to illustrate an eventual weekly cohort scale. This does not update delay probabilities. |
| `tail_extension` | Repeat each positive pathwise H4 after +4; no never-reported mass. |
| `sensitivity_draws` | 40,000 antithetic paths per metric/scenario with the same seeds. |
| `slow_headline_odds_multiplier`, `slow_hazard_odds_multiplier` | 2 and 0.5; structural slower-reporting stress only. |
| `fast_headline_odds_multiplier`, `fast_hazard_odds_multiplier` | 0.5 and 2; structural faster-reporting stress only. |
| `path_tolerance`, `median_tolerance`, `rounding_allowance` | 1e−12 exact-path numerical tolerance; 0.035 absolute cohort fraction for approximate marginal-median accounting, plus 0.003 rounding allowance. Tolerances never alter output values. |

The inherited same-week case completeness may be optimistic for onset cohorts. Deaths have more initial missingness and a smaller first-week hazard, but larger later catch-up hazards than cases. Consequently the case residual can exceed the death residual by +4. This crossover is an explicit inherited judgment, not evidence that death attribution is generally faster. Structural sensitivity below shows why preserving the prior is not evidence of calibration.

Results and conditional count context

All displayed intervals are central 90%; the CSV supplies central 10%, 20%, …, 90% intervals.

{result_table}

{residual_table}

Recovered shares are medians of `1−Rk/U` on joint paths, not ratios of marginal medians. Marginal quantiles need not add, even though every path conserves mass.

The eventual cohort size N is unknown. For any N, conditional missing/late/residual counts equal `N×U`, `N×Lk`, `N×Rk`; interval endpoints scale likewise. For illustration only, local stationarity gives **N_cases = (412/6)×7 = 480.667** and **N_deaths = (239/6)×7 = 278.833**. These are seven-day report-flow equivalents mixing occurrence cohorts, not estimates obtained by assigning all current reports to this cohort. In particular, dividing report-date flow by `1−U` would be inappropriate. Compared with the last completed week 486 / 221, these equivalents are **−1.1% / +26.2%**, highlighting the weakness of local stationarity, especially for deaths.

Multiplying these illustrative scales by unrounded fraction medians yields:

{count_table}

These are conditional illustrations, not observed missing counts or a four-week total-count forecast; uncertainty in N is omitted. Using the last complete week's scale instead simply multiplies every case illustration by `486/480.667` and every death illustration by `221/278.833`, without changing the CSV fractions.

Structural sensitivities (not weighted into the primary distribution):

{sens_table}

`no_new_week_shock` retains the prior's three innovations. Faster/slower stresses alter initial missingness odds and every subsequent reporting-hazard odds by the named factors while preserving uncertainty widths and dependence. These uncertainty intervals are conditional on the scenario family; they are not an empirically calibrated posterior or a coverage guarantee. Missing occurrence/report linkage is the dominant limitation, followed by the unmeasured time-varying delay, retrospective death attribution and within-week timing.

Validation

The generator checks 18 unique rows, nine per metric; exact header; DRC only; Sunday horizons; three-decimal fractions in [0,1]; all interval endpoints ordered; and non-increasing residuals bounded by initial missingness at every reported quantile, both before and after rounding. It checks mass conservation and both requested identities on every primary and sensitivity path. Read-only deterministic validation compares the full generated CSV.

{checks}

Marginal-median discrepancies arise from nonlinear marginal summaries. Underlying paths lose no mass. The lack of cohort-level observations prevents assessing actual backfill of the mounted prior, estimating truncation magnitude from the new totals, or distinguishing rapid recovery from persistent reporting delays.
'''


def paths_for_output(fd):
    version = 1
    while True:
        suffix = '' if version == 1 else f'_v{version}'
        paths = [f'forecasts/future_underreporting/{fd}_full{suffix}.csv',
                 f'reasoning/{fd}_future-underreporting-full{suffix}.md',
                 f'reasoning/{fd}_future-underreporting-audit{suffix}.json']
        if not any((ROOT/p).exists() for p in paths):
            return paths
        version += 1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--validate-only')
    args = parser.parse_args()
    ev = evidence()
    results = {m: simulate(m, ev['delay_parameters'][m], PARAMS['draws']) for m in METRICS}
    rows = build_rows(ev, results)
    validate(rows, results)
    content = csv_text(rows)
    if args.validate_only:
        target = Path(args.validate_only)
        if not target.is_absolute():
            target = ROOT/target
        assert target.read_text() == content, 'Deterministic CSV mismatch'
        with target.open() as f:
            reader = csv.DictReader(f)
            assert reader.fieldnames == HEADER
            validate(list(reader), results)
        print(json.dumps({'validated': str(target), 'rows': len(rows), 'fraction_cells': len(rows)*len(QCOLS), 'all_checks_passed': True}))
        return
    sensitivity = {scenario: {m: simulate(m, ev['delay_parameters'][m], PARAMS['sensitivity_draws'], scenario) for m in METRICS} for scenario in ('no_new_week_shock', 'slower_reporting', 'faster_reporting')}
    csv_path, reason_path, audit_path = paths_for_output(ev['forecast_date'])
    reasoning = render(ev, results, sensitivity, csv_path, audit_path)
    hashes = {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in [*INPUTS.values(), SCRIPT]}
    audit = {'parameters': PARAMS, 'evidence': ev, 'results': results, 'sensitivity': sensitivity,
             'input_sha256': hashes, 'csv_sha256': hashlib.sha256(content.encode()).hexdigest(),
             'outputs': {'csv': csv_path, 'reasoning': reason_path, 'audit': audit_path},
             'validation': {'rows': len(rows), 'fraction_cells': len(rows)*len(QCOLS), 'all_checks_passed': True}}
    for p, text in [(csv_path, content), (reason_path, reasoning), (audit_path, json.dumps(audit, indent=2)+'\n')]:
        with (ROOT/p).open('x') as f:
            f.write(text)
    print(json.dumps({'outputs': audit['outputs'], 'validation': audit['validation'],
                      'summary': {m: {k: v for k, v in results[m]['quantiles'].items() if k in ('unreported_this_week:0', 'still_unreported_fraction:4')} for m in METRICS}}, indent=2))


if __name__ == '__main__':
    main()
