"""Population-level reporting-delay scenarios; Python standard library only.

Run from the repository root. --validate-only CSV regenerates and compares all
values without writing. Default execution writes versioned CSV, audit and report.
No external data are fetched; no operational biological/clinical content is used.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import random
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
METADATA = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
# Freeze prior inputs so a same-date rerun cannot ingest its own output.
PRIOR_MD = ROOT / 'reasoning/2026-11-10_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-11-10_full.csv'
PARAM = {
    'draws': 200000, 'sensitivity_draws': 40000,
    'seeds': {'cases': 20261117, 'deaths': 20261118},
    'hazard_logit_sd': 0.50, 'shared_severity_loading': 0.50,
    'inherited_innovation_count': 5, 'inherited_innovation_logit_sd': 0.15,
    'new_week_innovation_logit_sd': 0.0,
    'headline_center_shift': 0.0, 'hazard_center_shift': 0.0,
    'slow_headline_odds_multiplier': 2.0, 'slow_hazard_odds_multiplier': 0.5,
    'fast_headline_odds_multiplier': 0.5, 'fast_hazard_odds_multiplier': 2.0,
    'death_tail_sensitivity': 'cap death hazards +3,+4 at case hazard centers',
    'week_days': 7, 'horizons': 4, 'rounding_digits': 3,
    'quantile_method': 'linear interpolation at (n-1)*p',
    'antithetic': True, 'path_tolerance': 1e-12,
    'median_approximation_tolerance': 0.04,
    'count_context_assumption': 'stable local eventual incidence and delay; six-day report flow times 7/6',
    'within_week_timing': 'implicit occurrence-week-average probabilities',
    'cross_metric_dependence': 'independent; no joint case/death inference',
    'uncertainty_target': 'uncertainty in cohort probabilities; no finite-cohort sampling layer',
    'tail_extension': 'repeat each positive H4 after +4; residual tends to zero',
}
QCOLS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric',
          'quantity', 'horizon', 'horizon_week_ending'] + QCOLS
KEYS = [('unreported_this_week', 0)] + [('late_report_fraction', k) for k in range(1, 5)] + [('still_unreported_fraction', k) for k in range(1, 5)]
WEB_SOURCES = [
    {'authors': 'McGough et al.', 'published': '2020-04-06',
     'url': 'https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735',
     'used': 'Statistical framework: time-varying reporting-delay uncertainty, not numerical Ebola parameters.'},
    {'authors': 'Bastos et al.', 'published': '2019-07-10',
     'url': 'https://doi.org/10.1002/sim.8303',
     'used': 'Occurrence-time by delay triangle and uncertainty in its missing cells; no numerical parameter transfer.'},
]


def quantiles(values):
    s = sorted(values)
    out = []
    for p in PROBS:
        x = (len(s) - 1) * p
        i = int(x)
        out.append(s[i] + (x-i) * (s[min(i+1, len(s)-1)] - s[i]))
    return out


def logit(p):
    return math.log(p / (1-p))


def logistic(x):
    return 1 / (1 + math.exp(-x))


def simulate(metric, latent, scenario='primary'):
    p = latent[metric]
    n = PARAM['draws'] if scenario == 'primary' else PARAM['sensitivity_draws']
    u_shift, h_shift = PARAM['headline_center_shift'], PARAM['hazard_center_shift']
    hs = p['hazards'][:]
    if scenario == 'slower_reporting':
        u_shift += math.log(PARAM['slow_headline_odds_multiplier'])
        h_shift += math.log(PARAM['slow_hazard_odds_multiplier'])
    if scenario == 'faster_reporting':
        u_shift += math.log(PARAM['fast_headline_odds_multiplier'])
        h_shift += math.log(PARAM['fast_hazard_odds_multiplier'])
    if scenario == 'persistent_death_tail' and metric == 'deaths':
        for k in (2, 3):
            hs[k] = min(hs[k], latent['cases']['hazards'][k])
    a = math.sqrt(PARAM['inherited_innovation_count'] * PARAM['inherited_innovation_logit_sd']**2
                  + PARAM['new_week_innovation_logit_sd']**2)
    rho = PARAM['shared_severity_loading']
    rng = random.Random(PARAM['seeds'][metric])
    values = [[] for _ in KEYS]
    recovered = {2: [], 4: []}
    max_error = 0.0
    for _ in range(n // 2):
        z = [rng.gauss(0, 1) for _ in range(10)]
        for sign in (1, -1):
            u = logistic(logit(p['u']) + u_shift + sign * (p['headline_logit_sd']*z[0] + a*z[5]))
            residual, late, remaining = u, [], []
            for k, center in enumerate(hs, 1):
                noise = PARAM['hazard_logit_sd'] * (-rho*z[0] + math.sqrt(1-rho*rho)*z[k]) + a*z[5+k]
                h = logistic(logit(center) + h_shift + sign*noise)
                late.append(residual*h)
                residual *= 1-h
                remaining.append(residual)
                err = abs(residual - (u - sum(late)))
                max_error = max(max_error, err)
                assert 0 <= residual <= u and err < PARAM['path_tolerance']
            error = abs(u-sum(late)-remaining[-1])
            max_error = max(max_error, error)
            assert error < PARAM['path_tolerance']
            for dest, x in zip(values, [u]+late+remaining):
                assert 0 <= x <= 1
                dest.append(x)
            for k in recovered:
                recovered[k].append(1-remaining[k-1]/u)
    qs = [quantiles(v) for v in values]
    for q in qs:
        assert q == sorted(q)
    for i in range(len(PROBS)):
        seq = [qs[0][i]] + [qs[k][i] for k in range(5, 9)]
        assert seq == sorted(seq, reverse=True)
    med = [q[9] for q in qs]
    median_error = max(abs(med[0]-sum(med[1:k+1])-med[4+k]) for k in range(1, 5))
    # Marginal quantiles need not conserve mass. This check is only approximate.
    if scenario == 'primary':
        assert median_error <= PARAM['median_approximation_tolerance']
    return {'quantiles': qs, 'recovered': {str(k): quantiles(v) for k, v in recovered.items()},
            'max_path_error': max_error, 'max_median_error': median_error}


def evidence(context):
    cutoff = context['issue_time_utc'][:10]
    forecast = date.fromisoformat(context['forecast_date'])
    week = forecast - timedelta(days=(forecast.weekday()+1) % 7)
    rows = {r['date']: r for r in csv.DictReader(SERIES.open()) if r['nom'] == 'DRC' and r['date'] <= cutoff}
    cols = {m: 'national_cumulative_confirmed_'+m for m in ('cases', 'deaths')}
    anchor = max(d for d, r in rows.items() if any(r[c] for c in cols.values()))
    series = {m: {d: int(r[c]) for d, r in rows.items() if r[c]} for m, c in cols.items()}
    def value(m, d):
        return series[m][str(d)]
    weekly = []
    end = date(2026, 8, 30)
    while end < week:
        start = end - timedelta(days=7)
        if all(str(start) in series[m] and str(end) in series[m] for m in cols):
            weekly.append([str(end)] + [value(m, end)-value(m, start) for m in cols])
        end += timedelta(days=7)
    ev = {'week': str(week), 'cohort_start': str(week-timedelta(days=6)), 'anchor': anchor,
          'weekly': weekly, 'metrics': {}, 'daily': []}
    prev_sunday = week-timedelta(days=7)
    observed_days = (date.fromisoformat(anchor)-prev_sunday).days
    assert observed_days == 6  # this frozen run's count-context scale
    for m in cols:
        obs_date = max(d for d in series[m] if d <= anchor)
        flow = value(m, anchor)-value(m, prev_sunday)
        prior_flow = value(m, date.fromisoformat(anchor)-timedelta(days=7))-value(m, prev_sunday-timedelta(days=7))
        full_flow = value(m, prev_sunday)-value(m, prev_sunday-timedelta(days=7))
        ds = sorted(d for d in series[m] if str(prev_sunday) <= d <= anchor)
        intervals = []
        for d1, d2 in zip(ds, ds[1:]):
            days = (date.fromisoformat(d2)-date.fromisoformat(d1)).days
            addition = value(m,d2)-value(m,d1)
            intervals.append([m,d1,d2,days,addition,addition/days])
        ev['daily'].extend(intervals)
        largest = max((r for r in intervals if r[3] == 1), key=lambda r: r[4])
        spike = value(m,'2026-07-22')-value(m,'2026-07-21')
        spike_week = value(m,'2026-07-26')-value(m,'2026-07-19')
        vals = [v for _,v in sorted(series[m].items())]
        ev['metrics'][m] = {'anchor_value': value(m,obs_date), 'anchor_observation_date': obs_date,
            'flow': flow, 'prior_six_day_flow': prior_flow, 'flow_change': flow/prior_flow-1,
            'last_complete_week_flow': full_flow, 'observed_days': observed_days,
            'context_N': flow*PARAM['week_days']/observed_days,
            'largest_one_day': largest, 'largest_share': largest[4]/flow,
            'historical_spike': spike, 'historical_spike_week': spike_week, 'historical_spike_share': spike/spike_week,
            'negative_increments': sum(b<a for a,b in zip(vals,vals[1:])),
            'new_sunday_addition': value(m,'2026-11-08')-value(m,'2026-11-07'),
            'growth_since_prior_anchor': value(m,anchor)-value(m,'2026-11-07')}
    prior_text = PRIOR_MD.read_text()
    # Compare every documented complete weekly total, not an unavailable full vintage.
    old_weeks = re.findall(r'^\| (2026-\d\d-\d\d) \| (\d+) \| (\d+) \|$', prior_text, re.M)
    current_weeks = {r[0]:r[1:] for r in weekly}
    ev['prior_week_comparisons'] = [
        {'week': d, 'old': [int(c),int(de)], 'current': current_weeks[d],
         'equal': [int(c),int(de)] == current_weeks[d]} for d,c,de in old_weeks]
    prior_anchor = re.search(r'Anchor: \*\*(\d{4}-\d{2}-\d{2})\*\*, with \*\*([\d,]+) cumulative confirmed cases and ([\d,]+) cumulative confirmed deaths', prior_text)
    assert prior_anchor
    ev['prior_anchor_comparison'] = {m: {'prior': int(prior_anchor.group(i).replace(',','')),
        'current': value(m,prior_anchor.group(1))} for m,i in [('cases',2),('deaths',3)]}
    meta = json.loads(METADATA.read_text())
    conflicts = []
    for r in meta['github_parser_conflicts']:
        for d in r['differences']:
            if d['column'] in cols.values():
                m = next(m for m,c in cols.items() if c == d['column'])
                conflicts.append([r['date'],m,rows[r['date']][cols[m]],d['github_value'],d['parser_value']])
    ev['source_conflicts'] = conflicts
    ev['metadata_checked_at'] = meta['checked_at']
    ev['latest_provenance_url'] = meta['insp_fallback']['post_url']
    ev['prior_forecast'] = list(csv.DictReader(PRIOR_CSV.open()))
    return ev


def make_rows(context, ev, sim):
    rows = []
    for m in ('cases', 'deaths'):
        for (quantity,k), qs in zip(KEYS, sim[m]['quantiles']):
            row = dict(zip(HEADER[:8], [context['forecast_date'],ev['anchor'],ev['week'],'DRC',m,quantity,
                '0' if k == 0 else f'+{k}',str(date.fromisoformat(ev['week'])+timedelta(days=7*k))]))
            row.update({q: f'{x:.3f}' for q,x in zip(QCOLS,qs)})
            rows.append(row)
    return rows


def validate(rows, context, ev):
    assert len(rows) == 18 and all(list(r) == HEADER for r in rows)
    assert len({(r['metric'],r['quantity'],r['horizon']) for r in rows}) == 18
    for m in ('cases', 'deaths'):
        rr = [r for r in rows if r['metric'] == m]
        assert [(r['quantity'],int(r['horizon'])) for r in rr] == KEYS
        for row in rr:
            assert row['country'] == 'DRC'
            assert row['forecast_date'] == context['forecast_date']
            assert row['anchor_date'] == ev['anchor'] and row['current_week_ending'] == ev['week']
            assert row['horizon'] == ('0' if row['quantity'] == 'unreported_this_week' else f"+{int(row['horizon'])}")
            hd = date.fromisoformat(row['horizon_week_ending'])
            assert hd == date.fromisoformat(ev['week'])+timedelta(days=7*int(row['horizon'])) and hd.weekday() == 6
            x = [float(row[q]) for q in QCOLS]
            assert x == sorted(x) and all(0 <= v <= 1 for v in x)
            assert all(re.fullmatch(r'[01]\.\d{3}',row[q]) for q in QCOLS)
        for q in QCOLS:
            v = [float(rr[i][q]) for i in (0,5,6,7,8)]
            assert v == sorted(v,reverse=True)
        med = [float(r['median']) for r in rr]
        assert max(abs(med[0]-sum(med[1:k+1])-med[4+k]) for k in range(1,5)) < PARAM['median_approximation_tolerance']


def table(headers, rows):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |'] +
                     ['| '+' | '.join(map(str,r))+' |' for r in rows])


def interval(q):
    return f'{q[9]:.3f} [{q[0]:.3f}, {q[-1]:.3f}]'


def report(context, ev, latent, sim, sensitivity, csv_path, audit_path):
    lines = [f"DRC reporting-delay / backfill nowcast — {context['forecast_date']}", '',
        f"This estimates fractions of eventually reported confirmed events in the **{ev['cohort_start']}–{ev['week']}** occurrence cohort: symptom-onset week for cases and date-of-death week for deaths. Never-reported events are excluded. These are prior-informed population-probability scenarios, not an empirically fitted or calibrated posterior; the available report-date totals do not identify occurrence-cohort reporting delays.", '',
        f"Forecast date **{context['forecast_date']}**; frozen issue time **{context['issue_time_utc']}**; current week ending **{ev['week']}**; anchor **{ev['anchor']}**, with **{ev['metrics']['cases']['anchor_value']:,} confirmed cases** and **{ev['metrics']['deaths']['anchor_value']:,} confirmed deaths**, both observed on that date. The anchors are cumulative outbreak totals, never cohort denominators. The missing Sunday endpoint does not change the target week. Horizon +1 through +4 ends 22 November, 29 November, 6 December and 13 December 2026, respectively.", '',
        'Reproducibility and provenance', '',
        f"CSV: [{csv_path.relative_to(ROOT)}](../{csv_path.relative_to(ROOT)}). Audit: [{audit_path.name}]({audit_path.name}). Generator and validator: [reasoning/code/build_future_underreporting_2026-11-17.py](code/build_future_underreporting_2026-11-17.py). Python 3.10+ standard library only.", '',
        '```sh\npython3 reasoning/code/build_future_underreporting_2026-11-17.py\npython3 reasoning/code/build_future_underreporting_2026-11-17.py --validate-only '+str(csv_path.relative_to(ROOT))+'\n```', '',
        'The generator preserves existing outputs by choosing the next common free `_vN` suffix for CSV, reasoning and audit. Validation regenerates all fractions without writing. The audit stores full parameters, unrounded quantiles, evidence arithmetic, sensitivity results, and input/output hashes. Mounted 10 November prior inputs are pinned to prevent a rerun ingesting its own results.', '',
        'Local sources, accessed 17 November 2026:', '',
        '- `run-context.json` and `bundle-metadata.json`: date, issue time, and frozen availability. All included series dates are no later than cutoff. Individual publication timestamps are unavailable; inclusion relies on the frozen bundle contract. The metadata `checked_at` is stale ('+ev['metadata_checked_at']+'), not a publication timestamp.',
        '- `data/processed/DRC_numerical_data_daily.csv`: sole numerical authority for current-outbreak figures. Only the two cumulative confirmed fields enter numerical evidence and count-context calculations. Other surveillance columns are not used as delay measurements.',
        '- `data/processed/DRC_numerical_data_daily_metadata.json`: source conflicts and provenance only. Its latest case/death summaries agree with the reference anchors. Latest recorded source: [INSP report 184, dated 14 November 2026]('+ev['latest_provenance_url']+'); this link and its document were not fetched.',
        '- `data/processed/outdated_INSP_reports.csv`: document replacement log, latest replacement 4 October 2026 at 14:35:43Z of a 1 October document. No before/after counts or occurrence-cohort revisions are provided.',
        '- `reasoning/2026-11-10_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-10_full.csv`: latest mounted prior reasoning and forecast, identified by directory listing. Its original data vintage, code and audit are absent. Latent assumptions are extracted from its parameter table; forecast quantiles are used only for comparison, never as new forecast values.', '',
        'Bounded web research used only statistical surveillance material published before the cutoff, accessed 17 November 2026:', '']
    for s in WEB_SOURCES:
        lines.append(f"- {s['authors']}, published {s['published']}: [{s['url']}]({s['url']}). {s['used']}")
    lines += ['', 'McGough’s indexed abstract and publisher page describe time-varying reporting delay. Bastos’s indexed abstract and mathematical description distinguish occurrence time from reporting delay. Direct PubMed opens returned access stubs, so publisher/indexed material was used. These sources motivate accounting and uncertainty only: no numerical Ebola delay estimate, current-outbreak web count, or operational biological/clinical material was used. This is not a fitted implementation of either paper.', '',
        'Observed reporting dynamics and truncation', '',
        'All additions below are mixed-cohort report flows, not occurrence counts. Sunday-to-Sunday increments:', '',
        table(['Week ending','Cases added','Deaths added'],ev['weekly']), '',
        table(['Metric','From','To','Days','Added','Daily average'],[[*r[:5],f'{r[5]:.1f}'] for r in ev['daily']]), '']
    for m in ('cases','deaths'):
        e=ev['metrics'][m]
        lines += [f"For {m}, 9–14 November adds `{e['anchor_value']} − {e['anchor_value']-e['flow']} = {e['flow']}` over six days, compared with {e['prior_six_day_flow']} over the aligned preceding six days: `{e['flow']}/{e['prior_six_day_flow']} − 1 = {e['flow_change']:.1%}`. The last complete reporting week adds {e['last_complete_week_flow']}. Largest current one-day addition: {e['largest_one_day'][4]} on {e['largest_one_day'][2]}, `{e['largest_one_day'][4]}/{e['flow']} = {e['largest_share']:.1%}` of the observed flow. Historical 22 July spike: {e['historical_spike']} additions out of {e['historical_spike_week']} that reporting week ({e['historical_spike_share']:.1%}).", '']
    lines += ['No observed day dominates the latest reporting flow; a historical spike permits batching as a scenario but does not measure backlog ages. All successive nonmissing confirmed cumulative values are nondecreasing. Smooth increments cannot rule out backlog, and monotone totals cannot rule out retrospective revisions.', '',
        'The feed lacks 15 and 16 November; the target week is observed only through Saturday. This is missing report coverage, not a measured missing-cohort fraction. There is no explicit incomplete-epidemiological-week flag, onset/date-of-death curve, paired occurrence/report dates, backlog-age distribution or reporting triangle. Thus the magnitude of cohort right-truncation, onset-to-report gaps, fast one-to-two-week catch-up versus a three-to-four-plus-week tail, and relative death-attribution delay cannot be estimated from these data. Surveillance/testing scale-up and access/security effects also cannot be assessed; no such changes are asserted. Within-week occurrence timing remains implicit in the weekly prior.', '',
        'Locally recorded source disagreements (reference values take precedence):', '',
        table(['Date','Metric','Reference','GitHub metadata','Parser metadata'],ev['source_conflicts']), '',
        'The 30 October death discrepancy and the one-case 6 November discrepancy are source conflicts, not identified retrospective cohort reports. Parser values of 4 cases / 2 deaths in early October are incompatible in scale with the cumulative series; 7–8 October confirmed fields remain blank in the reference and are not filled from those parser values.', '',
        'Prior forecast comparison and update', '',
        f"The prior cohort was 2–8 November, with anchor 7 November. Both documented anchor values still match the series, as do all {len(ev['prior_week_comparisons'])} complete weekly increments in its table. This checks the summaries available in the mounted reasoning; a full prior data vintage is unavailable, so it cannot establish absence of every revision.", '']
    for m in ('cases','deaths'):
        e=ev['metrics'][m]
        pr=next(r for r in ev['prior_forecast'] if r['metric']==m and r['quantity']=='late_report_fraction' and r['horizon']=='+1')
        lines += [f"For {m}, the newly visible 8 November endpoint adds {e['new_sunday_addition']} beyond the prior anchor; total growth from 7 to 14 November is {e['growth_since_prior_anchor']}. The prior +1 window, 9–15 November, currently contains {e['flow']} reports through Saturday. Its forecast was an incremental fraction of {pr['median']} [{pr['lo90']}, {pr['hi90']}] of the earlier eventual cohort. These aggregate reports mix cohorts, and the Sunday endpoint is still absent; they cannot score that fraction or show how much of the earlier cohort filled in.", '']
    lines += ['There is no identified directional delay update from these additions. I retain the prior latent centers and uncertainty as an exchangeable weekly reporting regime, including its decision not to accumulate another arbitrary weekly shock. No forecast cells are copied: this run independently simulates the joint distribution with new fixed seeds. Week, anchor, evidence comparisons and count scales are updated. The longer death-tail sensitivity below is added to expose the prior’s unverified crossover in later catch-up. Repeated weeks without cohort linkage do not increase confidence.', '',
        'Joint model and named judgments', '',
        'U is the fraction of the eventual occurrence cohort missing at its Sunday. Hk is the conditional fraction arriving during week +k among those still missing at the start of that week. For each metric, independent standard normals Z0,…,Z4,D0,…,D4 generate correlated initial missingness and weekly arrival hazards:', '',
        '```text\na = sqrt(5 * 0.15^2 + 0^2) = 0.3354101966\nlogit(U) = logit(u*) + headline_center_shift + s*Z0 + a*D0\nlogit(Hk) = logit(hk*) + hazard_center_shift\n            + 0.50*(-0.50*Z0 + sqrt(1-0.50^2)*Zk) + a*Dk\nR0 = U\nLk = R(k-1)*Hk\nRk = R(k-1)*(1-Hk), k=1,...,4\n```', '',
        table(['Metric','u*','s','h1*','h2*','h3*','h4*'],[[m,p['u'],p['headline_logit_sd'],*p['hazards']] for m,p in latent.items()]), '',
        'The table is parsed from the mounted prior’s latent-parameter table, not its result table. Its values are unvalidated epidemiological judgments. Higher death missingness and a slightly lower first hazard allow retrospective attribution. Falling conditional hazards leave a persistent tail. They are not numerical estimates from the aggregate series or the web papers. The prior’s relatively high same-week completeness may be optimistic for symptom-onset cohorts. Death hazards after +1 exceed case hazards, causing a smaller death tail at +4; that crossover is unverified and should not be interpreted as measured faster death attribution.', '',
        'Named parameters and computational choices are exactly:', '',
        '```json\n'+json.dumps(PARAM,indent=2)+'\n```', '',
        'Parameter rationale: zero center shifts and zero new-week shock reflect the lack of an identified delay change. The inherited five 0.15 logit-SD innovations preserve prior variance; they are not five newly observed shocks. Hazard SD 0.50 and severity loading 0.50 retain wide hazard uncertainty and assumed dependence: larger initial missingness tends to imply smaller subsequent arrival hazards. Metric independence avoids inventing a case/death joint relationship. The occurrence-week timing average is assumed, not estimated. The same positive H4 repeated after +4 ensures every remaining report eventually arrives, since `R4*(1−H4)^n → 0`; no schedule beyond +4 is claimed.', '',
        '200,000 paths per metric use 100,000 independent ten-normal vectors paired with their negatives. These are uncertainty intervals for population probabilities under the stated scenarios, without finite-cohort binomial variation or empirical coverage guarantees. Quantiles use linear interpolation at `(n−1)p`, p=0.05,0.10,…,0.95. Central loX/hiX are percentiles 50−X/2 and 50+X/2; only final CSV values are rounded to three decimals.', '',
        'The output mapping is `unreported_this_week = U`, `late_report_fraction(+k) = Lk`, and `still_unreported_fraction(+k) = Rk`. Every path obeys `U = L1+L2+L3+L4+R4` and `Rk = U−sum(L1,…,Lk)`. Because residuals decrease on every path, their quantiles also decrease. Marginal quantiles need not add; there is no independent editing or rescaling of quantiles.', '',
        'Results: median [central 90% interval]', '',
        table(['Metric','Unreported 0','Late +1','Late +2','Late +3','Late +4','After +4'],
              [[m]+[interval(sim[m]['quantiles'][i]) for i in (0,1,2,3,4,8)] for m in sim]), '',
        table(['Metric','Still missing +1','Still missing +2','Still missing +3','Still missing +4','Initial missing recovered by +2','By +4'],
              [[m]+[f"{sim[m]['quantiles'][i][9]:.3f}" for i in (5,6,7,8)]+[f"{sim[m]['recovered'][str(k)][9]:.3f}" for k in (2,4)] for m in sim]), '',
        'Recovered shares are quantiles of `1−Rk/U` on joint paths, not ratios of marginal medians. The CSV includes all central 10% through 90% intervals.', '',
        'Implied counts for context', '',
        'Actual eventual cohort sizes N are unknown. Any scenario’s implied counts are `N×U`, `N×Lk` and `N×Rk`. Only for scale, assume stable local eventual occurrence incidence and reporting delay, so six days of mixed-cohort report flow times 7/6 approximates a weekly eventual occurrence cohort. This does not divide report flows by same-week completeness, which would incorrectly treat all incoming reports as belonging to this occurrence week.', '']
    for m in sim:
        e=ev['metrics'][m]
        lines += [f"Illustrative {m} N = `{e['flow']} × 7/6 = {e['context_N']:.3f}`, compared with {e['last_complete_week_flow']} in the last complete reporting week. This scale is a judgment for context only, not an observed occurrence cohort or estimated number never reported.", '']
    lines += [table(['Metric','Illustrative N','Initially missing','Late +1','Late +2','Late +3','Late +4','After +4'],
        [[m,f"{ev['metrics'][m]['context_N']:.3f}"]+[f"{ev['metrics'][m]['context_N']*sim[m]['quantiles'][i][9]:.1f}" for i in (0,1,2,3,4,8)] for m in sim]), '',
        'Any interval endpoint scales by the same N. N uncertainty is omitted; a different cohort-size assumption rescales these illustrative counts but changes none of the CSV fractions. This is not a four-week count forecast.', '',
        'Structural sensitivity checks, not weighted into the primary distribution', '',
        table(['Scenario','Metric','Unreported 0 [90%]','After +4 [90%]'],
        [[s,m,interval(r['quantiles'][0]),interval(r['quantiles'][8])] for s,mm in sensitivity.items() for m,r in mm.items()]), '',
        'Faster/slower scenarios halve/double initial-missingness odds and respectively double/halve conditional arrival odds. The persistent-death-tail scenario caps death +3/+4 hazard centers at the case centers, retaining all other parameters. Each uses 40,000 antithetic paths and the same metric seeds. These are alternative structural assumptions, not observed changes; the data cannot choose among them. Main uncertainties are the missing occurrence/report linkage, optimistic possible same-week completeness, time-varying delays, within-week timing, retrospective death attribution and the long-delay tail.', '',
        'Validation', '',
        table(['Metric','Maximum path identity error','Maximum unrounded marginal-median discrepancy'],
              [[m,f"{sim[m]['max_path_error']:.3g}",f"{sim[m]['max_median_error']:.6f}"] for m in sim]), '',
        'All primary and sensitivity paths passed conservation and [0,1] checks. Output checks enforce the exact header, 18 unique rows, metric/quantity/horizon mapping, dates and Sunday endpoints, three-decimal fractions, nested intervals, and residual-quantile monotonicity and bounds. Marginal-median discrepancies are reported rather than concealed; the predeclared approximate check allows 0.04 of a cohort, while path conservation tolerance is 1e−12. The standalone validation mode regenerates all 342 fraction cells and compares them exactly. No cohort backfill is empirically scored, and no never-reported fraction is estimated.']
    return '\n'.join(lines)+'\n'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--validate-only',type=Path)
    args=parser.parse_args()
    context=json.loads((ROOT/'run-context.json').read_text())
    bundle=json.loads((ROOT/'bundle-metadata.json').read_text())
    assert context['forecast_date']=='2026-11-17'
    assert bundle['available_at'] <= context['issue_time_utc']
    # Exactly six numeric latent parameters, keeping result-table cells out.
    pattern=r'^\| (cases|deaths) \| '+r' \| '.join([r'([0-9.]+)']*6)+r' \|$'
    latent={}
    latent_section=PRIOR_MD.read_text().split('Latent centers parsed from the prior reasoning are:',1)[1].split('```text',1)[0]
    for row in re.findall(pattern,latent_section,re.M):
        m,*v=row
        nums=list(map(float,v))
        assert m not in latent
        latent[m]={'u':nums[0],'headline_logit_sd':nums[1],'hazards':nums[2:]}
    assert set(latent)=={'cases','deaths'}
    ev=evidence(context)
    sim={m:simulate(m,latent) for m in latent}
    rows=make_rows(context,ev,sim)
    validate(rows,context,ev)
    if args.validate_only:
        with args.validate_only.open() as f:
            reader=csv.DictReader(f)
            assert reader.fieldnames == HEADER
            actual=list(reader)
        validate(actual,context,ev)
        assert actual==rows, 'CSV differs from deterministic regeneration'
        print(json.dumps({'validated':str(args.validate_only),'rows':len(rows),'fraction_cells':len(rows)*len(QCOLS),
                          'path_errors':{m:sim[m]['max_path_error'] for m in sim}}))
        return
    sensitivity={s:{m:simulate(m,latent,s) for m in latent if s!='persistent_death_tail' or m=='deaths'}
                 for s in ('faster_reporting','slower_reporting','persistent_death_tail')}
    suffix=''
    v=1
    while True:
        csv_path=ROOT/f"forecasts/future_underreporting/{context['forecast_date']}_full{suffix}.csv"
        md_path=ROOT/f"reasoning/{context['forecast_date']}_future-underreporting-full{suffix}.md"
        audit_path=ROOT/f"reasoning/{context['forecast_date']}_future-underreporting-audit{suffix}.json"
        if not any(p.exists() for p in (csv_path,md_path,audit_path)):
            break
        v+=1
        suffix=f'_v{v}'
    buf=io.StringIO(newline='')
    writer=csv.DictWriter(buf,fieldnames=HEADER,lineterminator='\n')
    writer.writeheader();writer.writerows(rows)
    csv_text=buf.getvalue()
    sources=[SERIES,METADATA,PRIOR_MD,PRIOR_CSV,ROOT/'run-context.json',ROOT/'bundle-metadata.json',
             ROOT/'data/processed/outdated_INSP_reports.csv',Path(__file__)]
    audit={'context':context,'parameters':PARAM,'latent':latent,'evidence':ev,'simulation':sim,
           'sensitivities':sensitivity,'web_sources':WEB_SOURCES,'web_access_date':context['forecast_date'],
           'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
           'csv_sha256':hashlib.sha256(csv_text.encode()).hexdigest()}
    md_text=report(context,ev,latent,sim,sensitivity,csv_path,audit_path)
    csv_path.write_text(csv_text)
    md_path.write_text(md_text)
    audit_path.write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps({'csv':str(csv_path),'reasoning':str(md_path),'audit':str(audit_path),
        'results':{m:{'initial':sim[m]['quantiles'][0],'late_medians':[sim[m]['quantiles'][i][9] for i in (1,2,3,4)],
                      'tail':sim[m]['quantiles'][8],'recovered':{k:v[9] for k,v in sim[m]['recovered'].items()},
                      'median_identity_error':sim[m]['max_median_error']} for m in sim}},indent=2))


if __name__=='__main__':
    main()
