"""Reproducible, prior-informed population reporting-delay scenarios.

Run from /work with Python >=3.10; standard library only. No network calls.
All numerical output is simulated from named probability assumptions, never
read from an earlier forecast table. --validate-only PATH regenerates the CSV
in memory and checks every cell without writing files. Normal runs version all
deliverables together and never overwrite an earlier run.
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
import sys
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve()
DATA = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
META = ROOT / 'data/processed/DRC_numerical_data_daily_metadata.json'
PRIOR_MD = ROOT / 'reasoning/2026-11-03_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-11-03_full.csv'
FIELDS = ['forecast_date', 'anchor_date', 'current_week_ending', 'country',
          'metric', 'quantity', 'horizon', 'horizon_week_ending']
QFIELDS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = FIELDS + QFIELDS
PROBS = [i / 20 for i in range(1, 20)]
COLS = {m: 'national_cumulative_confirmed_' + m for m in ('cases', 'deaths')}

# Every modeling judgment is named here; its basis is explained in the report.
P = dict(draws=200000, sensitivity_draws=40000,
         seeds={'cases': 20261110, 'deaths': 20261111},
         hazard_logit_sd=0.50, shared_severity_loading=0.50,
         inherited_innovation_count=5, inherited_innovation_logit_sd=0.15,
         new_week_innovation_logit_sd=0.0,
         headline_center_shift=0.0, hazard_center_shift=0.0,
         sensitivity_extra_week_logit_sd=0.15,
         slow_headline_odds_multiplier=2.0, slow_hazard_odds_multiplier=0.5,
         fast_headline_odds_multiplier=0.5, fast_hazard_odds_multiplier=2.0,
         antithetic=True, quantile_method='linear at (n-1)*p', rounding_digits=3,
         week_days=7, within_week_timing='implicit week-average',
         cross_metric_dependence='independent simulations',
         count_context_assumption='stationary local incidence and reporting delays',
         uncertainty_target='population probability scenarios; no finite-N sampling',
         tail_extension='repeat positive H4 beyond week four',
         path_tolerance=1e-12, median_tolerance=0.035, rounding_allowance=0.003)


def quantile_sorted(v, p):
    x = (len(v) - 1) * p
    lo = int(x)
    return v[lo] + (x - lo) * (v[min(lo + 1, len(v) - 1)] - v[lo])


def logit(p):
    return math.log(p / (1 - p))


def expit(x):
    return 1 / (1 + math.exp(-x))


def simulate(metric, pars, n, extra=0.0, uodds=1.0, hodds=1.0):
    rng = random.Random(P['seeds'][metric])
    a = math.sqrt(P['inherited_innovation_count'] * P['inherited_innovation_logit_sd']**2
                  + P['new_week_innovation_logit_sd']**2 + extra**2)
    rho = P['shared_severity_loading']
    orth = math.sqrt(1 - rho**2)
    u0 = logit(pars['u']) + P['headline_center_shift'] + math.log(uodds)
    h0 = [logit(h) + P['hazard_center_shift'] + math.log(hodds) for h in pars['hazards']]
    vals = [[] for _ in range(9)]  # U,L1,L2,L3,L4,R1,R2,R3,R4
    recover = [[], []]
    err = 0.0
    for _ in range(n // 2):
        z = [rng.gauss(0, 1) for _ in range(5)]
        d = [rng.gauss(0, 1) for _ in range(5)]
        for sign in (1, -1):
            u = expit(u0 + sign * (pars['headline_logit_sd'] * z[0] + a * d[0]))
            residual = u
            late, remain = [], []
            for k in range(4):
                h = expit(h0[k] + sign * (P['hazard_logit_sd'] * (-rho * z[0] + orth * z[k+1]) + a * d[k+1]))
                late.append(residual * h)
                residual *= 1 - h
                remain.append(residual)
                err = max(err, abs(residual - (u - sum(late))))
            path = [u] + late + remain
            assert all(0 <= v <= 1 for v in path)
            assert all(b <= a0 for a0, b in zip([u] + remain, remain))
            err = max(err, abs(u - sum(late) - remain[-1]), abs(1-u+sum(late)+remain[-1]-1))
            for bucket, v in zip(vals, path):
                bucket.append(v)
            recover[0].append(1 - remain[1] / u)
            recover[1].append(1 - remain[3] / u)
    assert err < P['path_tolerance']
    qs = [[quantile_sorted(sorted_v, p) for p in PROBS]
          for sorted_v in (sorted(v) for v in vals)]
    med = [q[9] for q in qs]
    median_err = max(abs(med[5+k] - med[0] + sum(med[1:2+k])) for k in range(4))
    for q in qs:
        assert q == sorted(q)
    for j in range(19):
        r = [qs[0][j]] + [qs[k][j] for k in range(5, 9)]
        assert r == sorted(r, reverse=True)
    return dict(quantiles=qs, median=med, path_error=err, median_error=median_err,
                recovered_by_2_and_4=[quantile_sorted(sorted(v), 0.5) for v in recover],
                combined_innovation_sd=a)


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(headers) + ' |',
                      '| ' + ' | '.join(['---'] * len(headers)) + ' |'] +
                     ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows])


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--validate-only', type=Path)
    args = ap.parse_args()
    runtime = json.loads((ROOT / 'run-context.json').read_text())
    bundle = json.loads((ROOT / 'bundle-metadata.json').read_text())
    fd = date.fromisoformat(runtime['forecast_date'])
    cutoff = runtime['issue_time_utc']
    assert str(fd) == '2026-11-10' and cutoff == '2026-11-10T06:09:12Z'
    assert bundle['available_at'] <= cutoff
    sunday = fd - timedelta(days=(fd.weekday() + 1) % 7)
    records = [r for r in csv.DictReader(DATA.open()) if r['nom'] == 'DRC' and r['date'] <= cutoff[:10]]
    series = {m: {date.fromisoformat(r['date']): int(r[c]) for r in records if r[c]} for m, c in COLS.items()}
    anchor = max(max(s) for s in series.values())
    anchors = {m: s[max(d for d in s if d <= anchor)] for m, s in series.items()}
    anchor_metric_dates = {m: str(max(d for d in s if d <= anchor)) for m, s in series.items()}
    prior_text = PRIOR_MD.read_text()
    parameters = {}
    for m in COLS:
        match = re.search(r'^\| ' + m + r' \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \| (0\.\d+) \|$', prior_text, re.M)
        assert match, 'Mounted latent-parameter table missing'
        v = list(map(float, match.groups()))
        parameters[m] = dict(u=v[0], headline_logit_sd=v[1], hazards=v[2:])
    prior_rows = list(csv.DictReader(PRIOR_CSV.open()))
    prev_sunday = sunday - timedelta(days=7)
    prev_anchor = date.fromisoformat(prior_rows[0]['anchor_date'])
    assert prior_rows[0]['current_week_ending'] == str(prev_sunday)
    # Each observed difference is between two nonmissing dates; never fill gaps with zero.
    weekly, daily, flows, comparisons = [], [], {}, {}
    for k in range(9, -1, -1):
        end = prev_sunday - timedelta(days=7*k)
        start = end - timedelta(days=7)
        if all(start in s and end in s for s in series.values()):
            weekly.append([str(end)] + [s[end]-s[start] for s in series.values()])
    for m, s in series.items():
        pairs = list(zip(sorted(s), sorted(s)[1:]))
        assert all(s[b] >= s[a0] for a0, b in pairs)
        for a0, b in pairs:
            if b > prev_sunday:
                days = (b-a0).days
                daily.append([m, str(a0), str(b), days, s[b]-s[a0], (s[b]-s[a0])/days])
        days = (anchor-prev_sunday).days
        flow = s[anchor]-s[prev_sunday]
        prev_flow = s[anchor-timedelta(days=7)] - s[prev_sunday-timedelta(days=7)]
        complete = s[prev_sunday]-s[prev_sunday-timedelta(days=7)]
        flows[m] = dict(current=flow, days=days, previous_aligned=prev_flow,
                        relative_change=flow/prev_flow-1, last_complete=complete,
                        illustrative_N=flow/days*P['week_days'])
        comparisons[m] = dict(prior_anchor_current=s[prev_anchor],
                              newly_visible_sunday=s[prev_sunday]-s[prev_anchor],
                              growth_since_anchor=s[anchor]-s[prev_anchor],
                              prior_plus1_median=float(next(r['median'] for r in prior_rows if r['metric']==m and r['quantity']=='late_report_fraction' and r['horizon']=='+1')))
    # Verify all ten-date summaries explicitly printed in the prior, where available.
    matched_prior_weeks = 0
    for ds, cases, deaths in re.findall(r'^\| (2026-\d\d-\d\d) \| (\d+) \| (\d+) \|$', prior_text, re.M):
        end = date.fromisoformat(ds)
        start = end-timedelta(days=7)
        if all(start in s and end in s for s in series.values()):
            assert [int(cases), int(deaths)] == [s[end]-s[start] for s in series.values()]
            matched_prior_weeks += 1
    meta = json.loads(META.read_text())
    conflicts = []
    for item in meta['github_parser_conflicts']:
        for diff in item['differences']:
            if diff['column'] in COLS.values():
                m = next(m for m,c in COLS.items() if c == diff['column'])
                conflicts.append([item['date'], m, series[m][date.fromisoformat(item['date'])], diff['github_value'], diff['parser_value']])
    results = {m: simulate(m, parameters[m], P['draws']) for m in COLS}
    sensitivity = {}
    for name, extra, uo, ho in [
            ('extra_week_shock', P['sensitivity_extra_week_logit_sd'], 1, 1),
            ('slower_reporting', 0, P['slow_headline_odds_multiplier'], P['slow_hazard_odds_multiplier']),
            ('faster_reporting', 0, P['fast_headline_odds_multiplier'], P['fast_hazard_odds_multiplier'])]:
        sensitivity[name] = {m: simulate(m, parameters[m], P['sensitivity_draws'], extra, uo, ho) for m in COLS}
    rows = []
    for m, result in results.items():
        assert result['median_error'] < P['median_tolerance']
        for i, qs in enumerate(result['quantiles']):
            quantity = 'unreported_this_week' if i == 0 else ('late_report_fraction' if i <= 4 else 'still_unreported_fraction')
            k = 0 if i == 0 else (i if i <= 4 else i-4)
            row = dict(zip(FIELDS, [str(fd), str(anchor), str(sunday), 'DRC', m, quantity,
                                   '0' if k == 0 else f'+{k}', str(sunday+timedelta(days=7*k))]))
            row.update({f: f'{v:.3f}' for f,v in zip(QFIELDS, qs)})
            rows.append(row)
    assert len(rows) == 18 and len({(r['metric'],r['quantity'],r['horizon']) for r in rows}) == 18
    for row in rows:
        vals = [float(row[f]) for f in QFIELDS]
        assert vals == sorted(vals) and all(0 <= v <= 1 for v in vals)
        assert all(re.fullmatch(r'[01]\.\d{3}', row[f]) for f in QFIELDS)
        assert date.fromisoformat(row['horizon_week_ending']).weekday() == 6
    for m in COLS:
        rr = [r for r in rows if r['metric'] == m]
        assert len(rr) == 9
        for f in QFIELDS:
            residual = [float(rr[i][f]) for i in [0,5,6,7,8]]
            assert residual == sorted(residual, reverse=True)
        for k in range(4):
            assert abs(float(rr[5+k]['median'])-float(rr[0]['median'])+sum(float(r['median']) for r in rr[1:2+k])) < P['median_tolerance']+P['rounding_allowance']
    out = io.StringIO(newline='')
    writer = csv.DictWriter(out, fieldnames=HEADER, lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    content = out.getvalue()
    assert next(csv.reader(io.StringIO(content))) == HEADER
    if args.validate_only:
        assert args.validate_only.read_text() == content, 'Regenerated CSV differs'
        print('PASS: exact regeneration; 18 rows; all 342 fraction cells; dates, bounds, intervals, monotonicity and path identities.')
        return
    outdir = ROOT / 'forecasts/future_underreporting'
    outdir.mkdir(parents=True, exist_ok=True)
    v = 1
    while True:
        suffix = '' if v == 1 else f'_v{v}'
        csvpath = outdir / f'{fd}_full{suffix}.csv'
        mdpath = ROOT / f'reasoning/{fd}_future-underreporting-full{suffix}.md'
        auditpath = ROOT / f'reasoning/{fd}_future-underreporting-audit{suffix}.json'
        if not any(p.exists() for p in (csvpath, mdpath, auditpath)):
            break
        v += 1
    csvpath.write_text(content)
    audit = dict(runtime=runtime, bundle=bundle, parameters=P, latent_parameters=parameters,
                 anchor_date=str(anchor), anchors=anchors, anchor_metric_dates=anchor_metric_dates,
                 current_week_ending=str(sunday), weekly_increments=weekly, recent_increments=daily,
                 flows=flows, prior_comparison=comparisons, matched_prior_weekly_summaries=matched_prior_weeks,
                 metadata_conflicts=conflicts, results=results, sensitivities=sensitivity,
                 python_version=sys.version,
                 hashes={str(p.relative_to(ROOT)): sha(p) for p in [DATA,META,PRIOR_MD,PRIOR_CSV,SCRIPT,csvpath,ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/outdated_INSP_reports.csv']})
    auditpath.write_text(json.dumps(audit, indent=2)+'\n')
    report = render(fd, cutoff, sunday, anchor, anchors, parameters, weekly, daily, flows,
                    comparisons, matched_prior_weeks, conflicts, results, sensitivity,
                    csvpath, auditpath, series)
    mdpath.write_text(report)
    print(json.dumps({'csv':str(csvpath), 'reasoning':str(mdpath), 'audit':str(auditpath),
                      'headline':{m:{'median':r['quantiles'][0][9], 'lo90':r['quantiles'][0][0], 'hi90':r['quantiles'][0][-1],
                                      'late_medians':r['median'][1:5], 'remaining_plus4':r['median'][8],
                                      'recovered_by_2_and_4':r['recovered_by_2_and_4'], 'median_error':r['median_error']} for m,r in results.items()}},indent=2))


def render(fd, cutoff, sunday, anchor, anchors, pars, weekly, daily, flows, comparisons,
           matched, conflicts, results, sensitivity, csvpath, auditpath, series):
    relcsv = csvpath.relative_to(ROOT)
    relaudit = auditpath.relative_to(ROOT)
    horizon_dates = ', '.join(str(sunday+timedelta(days=7*k)) for k in range(1,5))
    sections = [f'''DRC reporting-delay / backfill nowcast — {fd}

This is an explicitly prior-informed scenario estimate for confirmed cases with symptom onset and confirmed deaths with date of death during **{sunday-timedelta(days=6)}–{sunday}**, conditional on eventual reporting. Never-reported events are excluded. The available aggregate report-date series does not identify occurrence-cohort delay; these are uncertainty intervals under stated assumptions, not a fitted or calibrated posterior.

Forecast date: **{fd}**. Frozen information cutoff: **{cutoff}**. Current week ending: **{sunday}**. Anchor: **{anchor}**, with **{anchors['cases']:,} cumulative confirmed cases and {anchors['deaths']:,} cumulative confirmed deaths**, both observed on that date. Horizon 0 targets reporting status at the end of Sunday, even though the series ends Saturday. Horizons +1 through +4 end **{horizon_dates}**. The death delay clock starts on date of death; it does not include time from onset to death.

Reproducibility and sources

- CSV: [{relcsv}](../{relcsv}).
- Generator and validator: [reasoning/code/{SCRIPT.name}](code/{SCRIPT.name}). Requires Python 3.10+ and the standard library only.
- Audit with unrounded quantiles, full named parameters, evidence calculations, sensitivity outputs and input/output SHA-256 hashes: [{relaudit.name}]({relaudit.name}).

```sh
python3 reasoning/code/{SCRIPT.name}
python3 reasoning/code/{SCRIPT.name} --validate-only {relcsv}
```

The generator selects the next common free `_vN` suffix for CSV, reasoning and audit on reruns. Validation writes nothing and compares every CSV cell against a fresh simulation. Mounted prior paths are pinned to 3 November so a rerun cannot use its own output as a prior.

All local inputs were accessed on **2026-11-10**. `run-context.json` supplies the date/cutoff; `bundle-metadata.json` declares availability at the frozen cutoff. Individual publication times are not present, so current-data inclusion relies on that bundle contract and dates no later than the cutoff. Metadata `checked_at` is stale (17 July 2026 despite later rows) and is not a publication timestamp.

1. `data/processed/DRC_numerical_data_daily.csv` is the sole authority for all current-outbreak counts, increments and illustrative count scales below. Only cumulative confirmed cases/deaths enter numerical calculations. It contains report-date totals, not onset/death-date cohorts or a revision triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json` is used only for source provenance and disagreements. Its GitHub summaries end 6 November; the reference extends to 7 November via the recorded fallback. Repository provenance includes [INSP report 177, dated 7 November 2026](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/); this URL was not fetched. Reference counts take precedence.
3. `data/processed/outdated_INSP_reports.csv` records document replacements, most recently a 1 October document replaced on 4 October at 14:35:43Z. It supplies no before/after counts or occurrence-cohort revisions.
4. `reasoning/2026-11-03_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-03_full.csv` are the latest mounted prior. Its original data vintage, code and audit are absent. Only latent parameters are imported as unvalidated judgments; forecast fraction cells are used solely for comparison.

Bounded web research, accessed **2026-11-10**, used the statistical summaries of two primary publications published before the cutoff:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/), DOI 10.1371/journal.pcbi.1007735. Its indexed abstract describes occurred-but-not-yet-reported events, delay distributions and time-varying reporting. The direct PubMed fetch returned an access stub; the indexed publication summary was the usable evidence.
- Bastos et al., first published **10 July 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://doi.org/10.1002/sim.8303), with [publication record](https://pubmed.ncbi.nlm.nih.gov/31292995/). Its statistical abstract motivates explicitly representing reporting delay and its uncertainty.

These sources motivate the framework, not numerical Ebola parameters. No current-outbreak web counts, operational biological or clinical instructions, or qualitative claims about current access/security were used. Other search results were not used as inputs. This is not a fitted implementation of either published method.

Observed reporting dynamics

Sunday-to-Sunday increments below are **mixed-cohort report flows**, not occurrence counts:
''', table(['Reporting week ending','Case additions','Death additions'],weekly)]
    for m in COLS:
        s = series[m]
        prev = sunday-timedelta(days=7)
        f = flows[m]
        sections.append(f"For {m}, latest complete reporting week: `{s[prev]} − {s[prev-timedelta(days=7)]} = {f['last_complete']}`. The target week's six observed days give `{s[anchor]} − {s[prev]} = {f['current']}`; the aligned preceding six-day flow is `{f['previous_aligned']}`, a change of `{f['current']}/{f['previous_aligned']} − 1 = {100*f['relative_change']:.1f}%`.")
    sections += [table(['Metric','From','To','Calendar days','Additions','Daily average'],
                        [r[:5]+[f'{r[5]:.1f}'] for r in daily]),
                 '''The 1→3 November interval spans two days because 2 November is absent; its full increment is not a one-day surge. The Sunday endpoint, 8 November, is absent, as is 9 November after the cohort week. Neither missing feed dates nor missing cumulative fields are treated as zero reports or converted into a measured missing-cohort fraction.''']
    for m in COLS:
        one = max((r for r in daily if r[0] == m and r[3] == 1), key=lambda r:r[4])
        s=series[m]
        jump=s[date(2026,7,22)]-s[date(2026,7,21)]
        week=s[date(2026,7,26)]-s[date(2026,7,19)]
        sections.append(f"For {m}, largest one-day current addition is {one[4]} on {one[2]}, `{one[4]}/{flows[m]['current']} = {100*one[4]/flows[m]['current']:.1f}%` of the six-day flow. Historical batching context: 22 July adds `{s[date(2026,7,22)]} − {s[date(2026,7,21)]} = {jump}`, versus `{s[date(2026,7,26)]} − {s[date(2026,7,19)]} = {week}` in its reporting week ({100*jump/week:.1f}%). The earlier spike permits a batching scenario but does not establish the age or size of a backlog.")
    sections += ['''There is no dominant new daily surge in these observed increments. Smooth flow cannot rule out backlog. All successive nonmissing cumulative values are nondecreasing; this does not demonstrate absence of vintage revisions. The repository contains no incomplete-epidemiological-week flag, occurrence-date curve, paired occurrence/report observations, backlog ages, or revision triangle. It cannot measure onset-to-report gaps, recent cohort right-truncation, the split between one-to-two-week catch-up and three-to-four-plus-week delays, or the relative death-attribution delay. It also cannot assess surveillance/testing scale-up, its simultaneous effects on newer and older reports, or access/security effects. Those are unmeasured uncertainties, not asserted events.

Same-date source disagreements recorded locally are shown below. The reference series is used throughout; this table does not substitute the other values into the forecast.''',
                 table(['Date','Metric','Reference series','GitHub metadata','Parser metadata'],conflicts),
                 '''The newly relevant 30 October death discrepancy (5,058 versus 5,372) is a source conflict, not a measured retroactive cohort addition. The reference value restores the previously blank death field and lies between the adjacent cumulative totals. The 6 November case discrepancy is one case. Earlier parser entries of 4 cases / 2 deaths have a scale incompatible with the cumulative series. None of these disagreements identifies reporting delay.

Comparison with the prior forecast''']
    sections.append(f"The prior targeted 26 October–1 November, with anchor 31 October at 10,467 cases and 5,103 deaths. Both anchor values and all **{matched}** completed weekly increments printed in its evidence table still agree with the current series. This is a comparison of documented summaries; no complete previous data vintage is mounted.")
    for m in COLS:
        c=comparisons[m]
        sections.append(f"For {m}, newly visible 1 November adds **{c['newly_visible_sunday']}** beyond the prior anchor; total growth from the prior anchor to the new anchor is **{c['growth_since_anchor']}**. The prior +1 reporting window, 2–8 November, currently contains **{flows[m]['current']}** reports through Saturday; its predicted incremental fraction was **{c['prior_plus1_median']:.3f}** of the earlier eventual cohort. These aggregate additions include other occurrence cohorts and cannot be used to score that predicted fraction.")
    sections += ['''The newly populated 30 October death value splits the previously observed 29→31 October increase of 77 into `5,058 − 5,026 = 32` and `5,103 − 5,058 = 45`; it adds no net reports to that two-day window. No evidence shows how much of either earlier occurrence cohort has filled in. Therefore there is no identified direction for updating the delay centers or hazards.

This run retains the prior's latent centers and its full existing uncertainty, but **stops automatic accumulation of an additional unobserved weekly shock**. The new-week shock is set to zero in the primary scenario; an extra 0.15 logit-SD is tested separately. This treats the inherited distribution as an exchangeable uncertain weekly reporting regime instead of assuming an indefinitely expanding random walk. This is a modeling judgment, not new empirical calibration. The week, anchors, coverage assessment, count scales and simulations are updated; prior forecast quantiles are not copied.

Joint delay model

Let U be the occurrence week's fraction not reported by its Sunday; let Hk be the conditional fraction arriving in week +k among those still missing at its start. Independently for each metric, draw independent standard normal Z0,…,Z4,D0,…,D4. Latent centers parsed from the prior reasoning are:''',
                 table(['Metric','u*','Base logit SD s','h1*','h2*','h3*','h4*'],[[m,pars[m]['u'],pars[m]['headline_logit_sd']]+pars[m]['hazards'] for m in COLS]),
                 '''```text
a = sqrt(5 × 0.15² + new_week_innovation_logit_sd²) = 0.3354101966
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(hk*) + hazard_center_shift
            + 0.50 × (−0.50 Z0 + sqrt(1−0.50²) Zk) + a Dk
R0 = U
Lk = R(k−1) × Hk
Rk = R(k−1) × (1−Hk), k = 1,…,4
```

Output quantities are U (`unreported_this_week`, 0), Lk (`late_report_fraction`, +k), and Rk (`still_unreported_fraction`, +k). Every path has `(1−U) + L1 + L2 + L3 + L4 + R4 = 1` and `Rk = U − sum(L1,…,Lk)`. All mass is conditional on eventual reporting: repeating each path's strictly positive H4 after +4 would make the remaining tail `R4(1−H4)^n` tend to zero. Thus R4 is very late reporting, never permanent nonreporting; no detailed schedule beyond +4 is claimed.

Named judgments and computational choices''',
                 table(['Parameter','Value and basis'],[
                     ['u, headline_logit_sd, hazards','Latent table above, inherited unvalidated judgments. Higher initial death missingness and a lower first hazard allow retrospective attribution; decreasing hazards allow a long tail. No numerical delay is estimated from cumulative increments.'],
                     ['headline_center_shift, hazard_center_shift','0, 0: new flows do not identify a directional delay update.'],
                     ['hazard_logit_sd, shared_severity_loading','0.50, 0.50: inherited conditional-hazard uncertainty and negative association between initial completeness and slow recovery via Z0. Dependence is assumed, not measured.'],
                     ['inherited_innovation_count, inherited_innovation_logit_sd','5, 0.15: exactly the full innovation variance in the mounted 3 November prior.'],
                     ['new_week_innovation_logit_sd','0: hold the prior uncertainty distribution fixed across weeks absent linked delay data; do not infer a penalty from missing feed days.'],
                     ['sensitivity_extra_week_logit_sd','0.15: test continued variance accumulation as a sensitivity only.'],
                     ['within_week_timing','Implicit week-average probabilities; no estimated daily occurrence profile.'],
                     ['cross_metric_dependence','Independent simulations; no joint case/death probability or case-fatality ratio is inferred.'],
                     ['uncertainty_target','Population-probability scenario uncertainty, not finite-cohort binomial variation. Unknown N precludes a justified sampling layer; intervals are not empirical coverage guarantees.'],
                     ['draws, seeds, antithetic','200,000 paths per metric; 20261110 cases, 20261111 deaths; 100,000 independent 10-normal vectors each paired with its negative.'],
                     ['quantile_method, rounding_digits','Linear interpolation at (n−1)p for p=0.05,0.10,…,0.95; 3 decimals. loX/hiX are percentiles 50−X/2 and 50+X/2.'],
                     ['week_days, count_context_assumption','7; stable local eventual incidence and delays, used only to scale six days of report flow to one illustrative week.'],
                     ['tail_extension','Positive H4 repeated beyond four weeks solely to show eventual completeness.'],
                     ['sensitivity_draws','40,000 paths per scenario and metric, same seeds and antithetic method.'],
                     ['slow_headline_odds_multiplier, slow_hazard_odds_multiplier','2, 0.5: structural slower-reporting stress.'],
                     ['fast_headline_odds_multiplier, fast_hazard_odds_multiplier','0.5, 2: structural faster-reporting stress.'],
                     ['path_tolerance, median_tolerance, rounding_allowance','1e−12; 0.035 absolute cohort fraction plus 0.003 rounding allowance for marginal-median checks. Inherited validation convention; no estimates adjusted to pass.']]),
                 '''The same-week completeness assumption may be optimistic for symptom-onset cohorts. Although deaths initially have more missingness and slower first-week recovery, their inherited later hazards exceed those of cases, producing a slightly smaller death tail at +4. That crossover is unverified, not evidence that death attribution is generally quicker. Sensitivities expose substantial dependence on the chosen delay regime.

Results

Brackets are central 90% intervals; the CSV also contains all central 10%,20%,…,80% intervals.''']
    def interval(q):
        return f'{q[9]:.3f} [{q[0]:.3f}, {q[-1]:.3f}]'
    sections += [table(['Metric','Unreported at 0','Late +1','Late +2','Late +3','Late +4','After +4'],
                       [[m]+[interval(results[m]['quantiles'][k]) for k in [0,1,2,3,4,8]] for m in COLS]),
                 table(['Metric','Still missing +1','Still missing +2','Still missing +3','Still missing +4','Initial missing recovered by +2','By +4'],
                       [[m]+[f'{results[m]["median"][k]:.3f}' for k in range(5,9)]+[f'{x:.3f}' for x in results[m]['recovered_by_2_and_4']] for m in COLS]),
                 '''Recovered shares are medians of the joint-path quantity `1−Rk/U`, not ratios of marginal medians. Marginal quantiles generally do not add; conservation holds on paths.

Implied counts for context

For an eventual cohort of size N, counts are `N×U`, `N×Lk`, `N×Rk`; interval endpoints scale by the same N. N is not observed. For illustration only, stable incidence and reporting delay would make weekly reported flow comparable to eventual occurrence flow. The following scales use recent six-day reports times `7/6`, without interpreting mixed-cohort reports as contemporaneous cohort reports or dividing them by `1−U`.''']
    for m in COLS:
        f=flows[m]
        sections.append(f"Illustrative {m} N: `({f['current']}/{f['days']})×7 = {f['illustrative_N']:.3f}`, {100*(f['illustrative_N']/f['last_complete']-1):.1f}% relative to the last complete reporting week's {f['last_complete']}. All inputs are differences of the reference cumulative series.")
    sections += [table(['Metric','Illustrative N','Initially missing','Late +1','Late +2','Late +3','Late +4','After +4'],
                       [[m, f'{flows[m]["illustrative_N"]:.3f}']+[f'{flows[m]["illustrative_N"]*results[m]["median"][k]:.1f}' for k in [0,1,2,3,4,8]] for m in COLS]),
                 '''These are conditional count illustrations, not measured missing counts or a four-week count forecast. Uncertainty in N is omitted. Using the last complete reporting week as the scale instead changes all illustrated counts proportionally and leaves every forecast fraction unchanged. Cumulative outbreak anchors are not cohort denominators.

Sensitivity analyses, not weighted into the primary distribution''',
                 table(['Scenario','Metric','Unreported median [90%]','After +4 median [90%]'],
                       [[name,m,interval(r['quantiles'][0]),interval(r['quantiles'][8])] for name,rs in sensitivity.items() for m,r in rs.items()]),
                 '''The extra-week scenario tests the prior practice of adding another unobserved innovation. Fast/slow stresses multiply the initial-missingness odds and all conditional arrival-hazard odds by the named factors, preserving conservation and dependence. Their large differences show that current aggregate data cannot choose a delay distribution. Main uncertainties are missing cohort linkage, time variation in reporting, the unobserved Sunday endpoint, within-week timing, retrospective death attribution and the long-delay tail.

Validation

The code checks 18 unique rows (nine per metric), the exact requested header, DRC country, anchor/week/horizon dates, Sunday horizons, three-decimal fractions in [0,1], ordered nested intervals, and residuals non-increasing and bounded by initial missingness at all 19 quantiles, before and after rounding. Every primary and sensitivity path satisfies both accounting identities. The validator regenerates and compares all 342 fraction cells.''',
                 table(['Metric','Maximum path identity error','Maximum marginal-median identity error'],
                       [[m,f'{r["path_error"]:.3g}',f'{r["median_error"]:.5f}'] for m,r in results.items()]),
                 '''The small marginal-median discrepancies arise from nonlinear quantities with different marginal rankings. No path loses mass, and no quantiles were independently edited to force accounting equality. This is a reporting-delay/backfill nowcast conditional on eventual reporting; the data cannot score the prior cohort's actual backfill or resolve never-reported events.''']
    return '\n\n'.join(sections)+'\n'


if __name__ == '__main__':
    main()
