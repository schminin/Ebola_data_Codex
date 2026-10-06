"""Population-level reporting-delay scenarios; standard-library-only, no network.

Run from /work. Creates a versioned CSV, reasoning Markdown and audit JSON.
--validate-only PATH regenerates and compares every CSV cell without writing.
All parameters are documented in the generated Markdown; no forecast cells are
hard-coded. Dates and all outbreak count arithmetic come from frozen inputs.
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
import statistics
from datetime import date, datetime, timedelta

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PRIOR_MD = ROOT / 'reasoning/2026-09-29_future-underreporting-full.md'
PRIOR_CSV = ROOT / 'prior_forecasts/future_underreporting/2026-09-29_full.csv'
PARAM = dict(draws=200000, sensitivity_draws=40000, seed_cases=20261006,
             seed_deaths=20261007, hazard_logit_sd=0.50,
             shared_severity_loading=0.50, new_week_headline_logit_sd=0.15,
             new_week_hazard_logit_sd=0.15, headline_center_shift=0.0,
             hazard_center_shift=0.0, scale_days=7,
             path_tolerance=1e-12, median_tolerance=0.03,
             slower_headline_odds_multiplier=2.0,
             slower_hazard_odds_multiplier=0.5)
QCOL = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [p/100 for p in range(5, 100, 5)]
HEADER = ['forecast_date','anchor_date','current_week_ending','country','metric',
          'quantity','horizon','horizon_week_ending'] + QCOL
KEYS = [('unreported_this_week',0)] + [('late_report_fraction',k) for k in range(1,5)] + [('still_unreported_fraction',k) for k in range(1,5)]


def logit(p):
    return math.log(p/(1-p))


def logistic(x):
    return 1/(1+math.exp(-x))


def quantiles(values):
    a = sorted(values)
    out = []
    for p in PROBS:
        x = (len(a)-1)*p
        i = int(x)
        out.append(a[i] + (x-i)*(a[min(i+1,len(a)-1)]-a[i]))
    return out


def prior_parameters():
    """Recover latent model, not hazards reconstructed from marginal medians.

    The mounted Markdown contains the only available latent parameter table.
    Re-deriving hazards from marginal CSV medians would create artificial drift.
    """
    out = {}
    for line in PRIOR_MD.read_text().splitlines():
        c = [x.strip() for x in line.strip('|').split('|')]
        if len(c) == 9 and c[0] in ('Cases','Deaths') and re.fullmatch(r'0\.\d+', c[1]):
            out[c[0].lower()] = dict(u=float(c[1]), sd=float(c[4]),
                                    hazards=[float(x) for x in c[5:9]])
    assert set(out) == {'cases','deaths'}
    return out


def simulate(p, metric, n, drift=True, slow=False):
    rng = random.Random(PARAM['seed_'+metric])
    values = {key: [] for key in KEYS}
    recovery2 = []
    err = 0.0
    loading = PARAM['shared_severity_loading']
    independent = math.sqrt(1-loading**2)
    ushift = PARAM['headline_center_shift'] + (math.log(PARAM['slower_headline_odds_multiplier']) if slow else 0)
    hshift = PARAM['hazard_center_shift'] + (math.log(PARAM['slower_hazard_odds_multiplier']) if slow else 0)
    for _ in range(n//2):
        z = [rng.gauss(0,1) for _ in range(10)]
        for sign in (1,-1):
            u = logistic(logit(p['u'])+ushift+sign*(p['sd']*z[0]+(PARAM['new_week_headline_logit_sd']*z[5] if drift else 0)))
            rem, total = u, 0.0
            values[('unreported_this_week',0)].append(u)
            for k in range(1,5):
                h = logistic(logit(p['hazards'][k-1])+hshift+sign*(PARAM['hazard_logit_sd']*(-loading*z[0]+independent*z[k])+(PARAM['new_week_hazard_logit_sd']*z[5+k] if drift else 0)))
                late = rem*h
                rem *= 1-h
                total += late
                values[('late_report_fraction',k)].append(late)
                values[('still_unreported_fraction',k)].append(rem)
                assert 0 <= late <= 1 and 0 <= rem <= u <= 1
                err = max(err, abs(rem-(u-total)))
                if k == 2:
                    recovery2.append(1-rem/u)
            err = max(err, abs(u-total-rem))
    assert err < PARAM['path_tolerance']
    q = {key: quantiles(v) for key,v in values.items()}
    median_errors = [q[('unreported_this_week',0)][9]-sum(q[('late_report_fraction',j)][9] for j in range(1,k+1))-q[('still_unreported_fraction',k)][9] for k in range(1,5)]
    for k in range(1,5):
        prev = q[('unreported_this_week',0)] if k == 1 else q[('still_unreported_fraction',k-1)]
        assert all(a <= b for a,b in zip(q[('still_unreported_fraction',k)],prev))
    return q, dict(max_path_error=err, median_accounting_errors=median_errors,
                   recovered_by_plus2=quantiles(recovery2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--validate-only', type=Path)
    args = ap.parse_args()
    runtime = json.loads((ROOT/'run-context.json').read_text())
    bundle = json.loads((ROOT/'bundle-metadata.json').read_text())
    cutoff = datetime.fromisoformat(runtime['issue_time_utc'].replace('Z','+00:00'))
    assert datetime.fromisoformat(bundle['available_at'].replace('Z','+00:00')) <= cutoff
    fdate = date.fromisoformat(runtime['forecast_date'])
    assert fdate == date(2026,10,6)
    week = fdate-timedelta(days=(fdate.weekday()+1)%7)
    data = [r for r in csv.DictReader(SERIES.open()) if r['nom']=='DRC' and date.fromisoformat(r['date']) <= cutoff.date()]
    data.sort(key=lambda r:r['date'])
    bydate = {r['date']:r for r in data}
    assert len(data) == len(bydate)
    cols = {m:'national_cumulative_confirmed_'+m for m in ('cases','deaths')}
    anchor = max(date.fromisoformat(r['date']) for r in data if any(r[c] for c in cols.values()))
    anchors = {m:int(next(r[c] for r in reversed(data) if r[c] and date.fromisoformat(r['date'])<=anchor)) for m,c in cols.items()}
    def val(d,m):
        return int(bydate[str(d)][cols[m]])
    def difference(a,b,m):
        return val(b,m)-val(a,m)
    evidence = {}
    previous_week = week-timedelta(days=7)
    prior_rows = list(csv.DictReader(PRIOR_CSV.open()))
    assert {r['current_week_ending'] for r in prior_rows} == {str(previous_week)}
    weekly_dates = [previous_week-timedelta(days=7*i) for i in reversed(range(5))]
    for m,c in cols.items():
        latest_days = [date.fromisoformat(r['date']) for r in data if previous_week < date.fromisoformat(r['date']) <= anchor]
        increments = [difference(d-timedelta(days=1),d,m) for d in latest_days]
        prior_anchor = date.fromisoformat(prior_rows[0]['anchor_date'])
        ev = dict(weekly={str(d):difference(d-timedelta(days=7),d,m) for d in weekly_dates},
                  daily_dates=list(map(str,latest_days)), daily_increments=increments,
                  partial=difference(previous_week,anchor,m), observed_days=(anchor-previous_week).days,
                  previous_anchor_value=val(prior_anchor,m), previous_week_endpoint=val(previous_week,m),
                  prior_new_sunday=difference(prior_anchor,previous_week,m),
                  since_prior_anchor=difference(prior_anchor,anchor,m),
                  historical_spike=difference(date(2026,7,21),date(2026,7,22),m),
                  historical_week=difference(date(2026,7,19),date(2026,7,26),m),
                  missing_fields=[r['date'] for r in data if not r[c]],
                  negative_steps=[b['date'] for a,b in zip(data,data[1:]) if a[c] and b[c] and int(b[c])<int(a[c])])
        ev['weekly_scale'] = ev['partial']*PARAM['scale_days']/ev['observed_days']
        ev['rate_ratio_previous_week'] = ev['weekly_scale']/ev['weekly'][str(previous_week)]
        ev['largest_day_over_mean'] = max(increments)/statistics.mean(increments)
        evidence[m] = ev
    latent = prior_parameters()
    results, checks, sensitivity = {}, {}, {}
    for m in cols:
        assert latent[m]['u'] == float(next(r['median'] for r in prior_rows if r['metric']==m and r['quantity']=='unreported_this_week'))
        results[m],checks[m] = simulate(latent[m],m,PARAM['draws'])
        assert max(map(abs,checks[m]['median_accounting_errors'])) < PARAM['median_tolerance']
        sensitivity[m] = {}
        for name,drift,slow in [('no_new_week_drift',False,False),('slower_reporting',True,True)]:
            qs,cs = simulate(latent[m],m,PARAM['sensitivity_draws'],drift,slow)
            sensitivity[m][name] = {f'{q}_{k}':v for (q,k),v in qs.items()}
    rows = []
    for m in cols:
        for quantity,k in KEYS:
            values = results[m][quantity,k]
            assert all(0<=x<=1 for x in values) and values == sorted(values)
            row = dict(zip(HEADER[:8],[str(fdate),str(anchor),str(week),'DRC',m,quantity,str(k) if k==0 else f'+{k}',str(week+timedelta(days=7*k))]))
            row.update({key:f'{v:.3f}' for key,v in zip(QCOL,values)})
            rows.append(row)
    assert len(rows)==18
    for m in cols:
        mr = [r for r in rows if r['metric']==m]
        for c in QCOL:
            remaining = [float(mr[0][c])]+[float(r[c]) for r in mr if r['quantity']=='still_unreported_fraction']
            assert remaining==sorted(remaining,reverse=True)
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf,fieldnames=HEADER,lineterminator='\n')
    writer.writeheader(); writer.writerows(rows)
    csvtext = buf.getvalue()
    if args.validate_only:
        assert args.validate_only.read_text() == csvtext, 'CSV differs from deterministic regeneration'
        print(json.dumps({'validated':str(args.validate_only),'rows':len(rows),'checks':checks},indent=2))
        return
    outdir = ROOT/'forecasts/future_underreporting'
    outdir.mkdir(parents=True,exist_ok=True)
    version = 1
    while True:
        suffix = '' if version==1 else f'_v{version}'
        csvpath = outdir/f'{fdate}_full{suffix}.csv'
        mdpath = ROOT/f'reasoning/{fdate}_future-underreporting-full{suffix}.md'
        auditpath = ROOT/f'reasoning/{fdate}_future-underreporting-audit{suffix}.json'
        if not any(p.exists() for p in (csvpath,mdpath,auditpath)):
            break
        version += 1
    def digest(p):
        return hashlib.sha256(p.read_bytes()).hexdigest()
    csvpath.write_text(csvtext)
    inputs = [SERIES,PRIOR_MD,PRIOR_CSV,ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',ROOT/'data/processed/outdated_INSP_reports.csv']
    audit = dict(runtime=runtime,anchor_date=str(anchor),anchor=anchors,current_week_ending=str(week),
                 parameters=PARAM,latent_prior=latent,evidence=evidence,validation=checks,
                 quantile_probabilities=dict(zip(QCOL,PROBS)),
                 results={m:{f'{q}_{k}':v for (q,k),v in qs.items()} for m,qs in results.items()},
                 sensitivity=sensitivity,hashes={str(p.relative_to(ROOT)):digest(p) for p in inputs+[Path(__file__),csvpath]})
    auditpath.write_text(json.dumps(audit,indent=2)+'\n')
    def med(m,q,k):
        return results[m][q,k][9]
    def interval(m,q,k):
        a=results[m][q,k]
        return f'{a[9]:.3f} [{a[0]:.3f}, {a[-1]:.3f}]'
    weekly_table='\n'.join(f'| {d} | {evidence["cases"]["weekly"][str(d)]} | {evidence["deaths"]["weekly"][str(d)]} |' for d in weekly_dates)
    result_table='\n'.join('| '+m+' | '+' | '.join([interval(m,'unreported_this_week',0)]+[interval(m,'late_report_fraction',k) for k in range(1,5)]+[interval(m,'still_unreported_fraction',4)])+' |' for m in cols)
    count_table='\n'.join('| '+m+f' | {evidence[m]["weekly_scale"]:.1f} | '+' | '.join(f'{evidence[m]["weekly_scale"]*med(m,q,k):.1f}' for q,k in [('unreported_this_week',0)]+[('late_report_fraction',k) for k in range(1,5)]+[('still_unreported_fraction',4)])+' |' for m in cols)
    latent_table='\n'.join(f'| {m} | {p["u"]:.6f} | {p["sd"]:.6f} | '+ ' | '.join(f'{x:.6f}' for x in p['hazards'])+' |' for m,p in latent.items())
    residual_text='; '.join(m+': '+ '/'.join(f'{med(m,"still_unreported_fraction",k):.3f}' for k in range(1,5)) for m in cols)
    sensitivity_text='\n'.join(f'- {m}: slower-reporting headline '+f'{sensitivity[m]["slower_reporting"]["unreported_this_week_0"][9]:.3f}, after-four-week residual {sensitivity[m]["slower_reporting"]["still_unreported_fraction_4"][9]:.3f}.' for m in cols)
    prior_diff='\n'.join(f'- {m}: 26 September {evidence[m]["previous_anchor_value"]:,}; 27 September {evidence[m]["previous_week_endpoint"]:,}; newly available Sunday +{evidence[m]["prior_new_sunday"]}; next five reporting days +{evidence[m]["partial"]}; total since the prior anchor +{evidence[m]["since_prior_anchor"]}.' for m in cols)
    md = f'''# DRC reporting-delay / backfill nowcast — {fdate}

This estimates reporting fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **28 September–4 October 2026**. Never-reported events are excluded, including from the beyond-four-week tail. This is an explicitly prior-informed scenario distribution: aggregate cumulative reports do not identify an occurrence-to-report delay distribution.

## Frame and reproducibility

Forecast date **{fdate}**, information cutoff **{runtime['issue_time_utc']}**, from `run-context.json`. The counts-only bundle was available at this shared issue time according to `bundle-metadata.json`. Only DRC rows dated on or before the cutoff are used. Individual source publication timestamps cannot be verified from the series; availability is taken from the frozen pipeline contract.

Latest Sunday: **{week}**. Anchor: **{anchor}**, **{anchors['cases']:,} cumulative confirmed cases**, **{anchors['deaths']:,} cumulative confirmed deaths**; both metrics are present that day in `data/processed/DRC_numerical_data_daily.csv`. Horizon 0 measures status at the target Sunday, two days after the anchor. The +1/+2/+3/+4 reporting weeks end **11/18/25 October and 1 November 2026**, respectively. The two unavailable feed days are not assumed to contain zero reports, nor automatically converted into 2/7 missing cohort members.

CSV: [{csvpath.name}](../forecasts/future_underreporting/{csvpath.name}). Code: [build_future_underreporting_2026-10-06.py](code/build_future_underreporting_2026-10-06.py). Audit: [{auditpath.name}]({auditpath.name}), containing unrounded quantiles, input/code/output SHA-256 hashes, evidence arithmetic, parameters, sensitivity results and path checks. Run from repository root:

```sh
python3 reasoning/code/build_future_underreporting_2026-10-06.py
python3 reasoning/code/build_future_underreporting_2026-10-06.py --validate-only forecasts/future_underreporting/{csvpath.name}
```

Generation writes the next free CSV/Markdown/audit suffix as a group; validation recomputes all cells without writing. Python standard library only; no web or changing inputs are fetched by the code. All 342 numerical forecast cells are computed from simulated paths, not manually assigned.

## Sources and safe scope

All current-outbreak counts below are computed from the reference CSV. Source metadata and the prior are used only as noted:

1. `data/processed/DRC_numerical_data_daily.csv`, frozen through 2 October, accessed 6 October 2026. Its cumulative confirmed columns supply every observed case/death count and every difference below.
2. `data/processed/DRC_numerical_data_daily_metadata.json`, accessed 6 October. Local provenance points to the [INRB-UMIE case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP sitrep 141, labelled 1 October 2026](https://insp.cd/sitrep-n141-mve-bdbv-01-10-2026/). These are locally recorded provenance URLs, not fetched outbreak inputs. The metadata `checked_at` remains 17 July despite later records; it is not a valid publication-time audit. Its latest metric summaries agree with the reference anchor.
3. `data/processed/outdated_INSP_reports.csv`, accessed 6 October. It indexes superseded reports, including the 1 October document replaced on **4 October at 14:35:43Z**. It contains no before/after numeric tables or cohort allocation. Replacement is evidence of reconciliation, not a measurable backlog release.
4. Newest mounted prior: [29 September reasoning](2026-09-29_future-underreporting-full.md) and `prior_forecasts/future_underreporting/2026-09-29_full.csv`, issued 29 September for the week ending 27 September. Its code, audit and earlier vintages are not mounted. The documented latent model is recovered from its parameter table; no earlier file is assumed available.

Web research was restricted to population-surveillance statistical methods. Both publications predate the cutoff and were accessed on **6 October 2026**:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), abstract and reporting-triangle section: organize eventual reports by occurrence week and reporting delay; recent occurrence rows are right-truncated. This motivates a joint delay distribution and sensitivity to changing delays. We do not fit NobBS without those data, or import its disease-specific delay estimates.
- Bastos et al., online **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://pubmed.ncbi.nlm.nih.gov/31292995/), population-surveillance abstract and reporting-triangle figure caption: delayed reporting can be modelled with explicit uncertainty. This is methodological context, not numerical evidence about this outbreak.

No web outbreak figures, current access/security claims, biological procedures or clinical instructions enter the analysis. No web numerical delay parameter is used; all delay parameter values below are judgments or the documented prior's judgments.

## Evidence arithmetic and interpretation

Sunday-ended report-date additions (not onset/death cohorts):

| Week ending | Cases | Deaths |
|---|---:|---:|
{weekly_table}

The latest complete report week is `8,116 − 7,733 = 383` cases and `3,924 − 3,732 = 192` deaths. The current five-day observation is `8,442 − 8,116 = 326` cases and `4,080 − 3,924 = 156` deaths. Daily additions during 28 September–2 October are **55, 53, 76, 76, 66 cases** and **30, 28, 36, 24, 38 deaths**. Their largest-day/mean ratios are **{evidence['cases']['largest_day_over_mean']:.3f}** and **{evidence['deaths']['largest_day_over_mean']:.3f}**, with no obvious one-day dump in these five observations.

Mechanical seven-day flow equivalents are `326 × 7/5 = 456.4` and `156 × 7/5 = 218.4`, **{100*evidence['cases']['rate_ratio_previous_week']:.1f}%** and **{100*evidence['deaths']['rate_ratio_previous_week']:.1f}%** of the previous full week's flow. Thus the smaller raw latest total is confounded by the missing weekend: it does not establish a further incidence decline or a larger delay. The rate increase could reflect changing occurrence, catch-up, or ascertainment; it does not select among them.

Historical batching-compatible spike: 22 July adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. The week ending 26 July adds `3,262 − 2,423 = 839` and `1,437 − 967 = 470`, so that day represents **44.0% / 50.2%** of the respective week. This supports retaining a possible long tail, but cannot establish the spike's actual age or how much was backlog. Routine daily additions do not establish rapid reporting from onset.

There are no negative cumulative steps and no missing confirmed-case or confirmed-death fields in the current reference rows. The prior reasoning described a missing 16 September death field; the present file contains **3,605**, between **3,577** and **3,639**, yielding increments **28** and **34** rather than the prior's combined **62**. That earlier missing-field statement is not propagated. Without its raw CSV vintage, we cannot distinguish a filled field from an earlier description error; this is not an occurrence-cohort revision.

Metadata disagreements are recorded, never substituted for the reference. On 1 October the parser has values **4 cases / 2 deaths**, versus retained cumulative **8,376 / 4,042**; the scale/field discrepancy prevents treating these as competing cumulative outbreak estimates or a negative revision. The locally recorded 8 August conflict is alternate **4,209 / 1,916** versus reference **4,294 / 1,960** (differences **85 / 44**), and 25 August alternate deaths **2,755** versus reference **2,744** (difference **11**). These cannot be converted into dated cohort backfill. No externally fetched outbreak count is used.

The permitted inputs contain no onset curve, death-date curve, incomplete-epi-week flag, paired occurrence/report dates, dated backlog inventory, or numerical revision triangle. They also do not quantify surveillance scale-up, confirmation/reporting throughput, or current access/security delays. Therefore neither the magnitude of occurrence right-truncation nor the fast versus persistent tail is identified. Other aggregate surveillance-stock columns are not used as delay denominators.

## Prior forecast comparison and changes

The previous forecast was anchored on 26 September and concerned 21–27 September occurrences. Its anchor agrees with the present series:

{prior_diff}

The prior's partial reporting week of **334 cases / 169 deaths** therefore completes to **383 / 192**. The prior +1 late medians were **0.120 cases / 0.148 deaths**; its +1 residual medians were **0.157 / 0.216**. Neither can be scored: subsequent totals mix multiple occurrence cohorts, the prior cohort's eventual denominator is unknown, and the +1 Sunday endpoint is itself absent. Assigning the new **326 / 156** reports to that cohort would be unjustified. The prior forecast remains unvalidated, not confirmed by this comparison.

No directional change in delay is identified. We retain the prior's *latent* headline centers, hazard centers and uncertainty, then add one week's modest, zero-mean process uncertainty. We do **not** reconstruct hazards from its marginal late medians, since quantiles do not add and doing so would create artificial weekly drift. Changes are the updated evidence and cohort, explicit new-week uncertainty, correction of the missing-field claim, source-conflict assessment, and a slower-reporting sensitivity. No repeated 1.5-fold inflation of the prior's already widened intervals is applied.

## Joint distribution and named judgments

`U` is the share still unreported at the end of the occurrence week. `Hk` is the conditional chance that a member still unreported at the previous boundary is reported in week +k. These are week-averaged population reporting fractions, not individual biological durations. No case-onset-to-death interval is included in death delays.

Prior latent values, read by code from the prior Markdown table (six-decimal precision available there):

| Metric | u* | headline logit SD | h*1 | h*2 | h*3 | h*4 |
|---|---:|---:|---:|---:|---:|---:|
{latent_table}

For independent standard normals `Z0..Z4, D0..D4`:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + 0.15 D0
logit(Hk) = logit(h*k) + hazard_center_shift
            + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + 0.15 Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk)
```

`unreported_this_week = U`; `late_report_fraction(+k) = Lk`; `still_unreported_fraction(+k) = Rk`. Thus every path has `U = sum(L1..L4) + R4` and `Rk = U − sum(L1..Lk)`. For mathematical completion after +4, repeat each sampled positive H4 indefinitely: residual mass tends to zero. All terminal tail members are eventually reported; the post-+4 schedule is otherwise unspecified.

| Named parameter / choice | Value and justification |
|---|---|
| `headline_center_shift`, `hazard_center_shift` | 0, 0: report-date totals do not identify a directional delay change. Centers retain an unvalidated weak prior, not a current-data likelihood. |
| Prior `u`, `sd`, `hazards` | Table above. Greater initial death backfill is a judgment about retrospective attribution. Early catch-up dominates but smaller conditional hazards among persistent late reports allow a long tail. These are not empirically estimated here. |
| `hazard_logit_sd` | 0.50, retained from the prior; broad hazard uncertainty. |
| `shared_severity_loading` | 0.50, retained judgment: more initial missingness tends to coincide with slower catch-up. Additional D shocks are independent. |
| `new_week_headline_logit_sd`, `new_week_hazard_logit_sd` | 0.15 each: modest one-week process variation, independently added to headline and each hazard. A 90% new-week odds multiplier spans about 0.78–1.28. This is judgment, not a measured deterioration or an adjustment of 2/7 for the publication gap. |
| Within-week timing | Absorbed into U and Hk as week-averaged distributions. No observed onset-day profile or weekday effect is available to estimate separately. |
| Cross-metric dependence | Separate simulations. No paired case/death total or cross-metric risk is estimated. |
| `draws`, seeds | 200,000 paths per metric: 100,000 independent normal vectors plus their negatives; seeds 20261006 cases and 20261007 deaths. Antithetic sampling stabilizes the central quantiles. |
| Quantiles | Sorted-sample linear interpolation at index `(n−1)p`; p = 0.05, 0.10, …, 0.95. `loX`/`hiX` are p = `(50∓X/2)/100`. Output rounds to three decimals. |
| `scale_days` | 7; solely for illustrative count scaling of five observed report days. |
| `sensitivity_draws` | 40,000 antithetic paths each, same seeds. Alternatives: zero new-week shocks; or headline odds ×2 and catch-up hazard odds ×0.5. |
| Check tolerances | 1e−12 for exact path identities; 0.03 maximum absolute median accounting difference. Tolerances do not alter quantiles. |

No incidence likelihood, permanent underreporting factor or finite-cohort binomial noise is applied. Cohort size is unidentified; intervals describe uncertainty in population fractions under the specified scenario model, not validated frequentist coverage or a fitted posterior. The case tail can exceed the death tail after +4 despite greater initial death missingness, because the inherited conditional hazards differ; no unobserved tail ordering is forced.

## Results, count context, and sensitivity

Fractions of the eventually reported occurrence cohort; brackets are central 90% intervals:

| Metric | Missing at week-end | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---|---|---|---|---|---|
{result_table}

Median residuals after +1/+2/+3/+4 are **{residual_text}**. Median pathwise shares of initially missing reports recovered by +2 are **{checks['cases']['recovered_by_plus2'][9]:.3f} cases** and **{checks['deaths']['recovered_by_plus2'][9]:.3f} deaths**. These are computed as `median(1−R2/U)`, not as a ratio of marginal medians.

The cohort denominators cannot be inferred from these cumulative data. For any eventual cohort size N, implied missing and late counts are `N×U`, `N×Lk`, and `N×Rk`. For scale context only, assume locally stationary occurrence and stable reporting, so the weekly report flow approximates eventual occurrence flow: `N_cases = 326×7/5 = 456.4`, `N_deaths = 156×7/5 = 218.4`. This assumption is questionable when flow is changing and does not fit or alter the fraction model. Do not divide current report increments by on-time completeness: reports include older cohorts.

Multiplying these fixed proxies by unrounded marginal fraction medians gives:

| Metric | Assumed N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|---:|
{count_table}

These conditional count illustrations are not observed cohort counts or a four-week incidence forecast. Their marginal medians need not add.

Without new-week process noise, the main latent model reproduces the prior distribution up to simulation and documented parameter rounding; full sensitivity quantiles are in the audit. To expose reliance on potentially optimistic same-week completeness, the slower-reporting scenario multiplies initially-missing odds by 2 and each catch-up-hazard odds by 0.5 (logit shifts +ln2 and −ln2). These are explicit stress assumptions, not outbreak evidence:

{sensitivity_text}

No probability weight is assigned to this stress scenario; the reported central intervals are conditional on the primary model and cannot encompass every unidentifiable structural alternative.

## Validation and uncertainty

The CSV contains exactly 18 rows, 9 per metric, the requested header, only DRC, correct horizons and Sunday dates, 19 ordered quantiles per row, and fractions within [0,1]. Every quantile of residual missingness decreases with horizon and is bounded by the corresponding headline quantile, including after rounding. Every underlying path satisfies both accounting identities; maximum error is **{max(checks[m]['max_path_error'] for m in cols):.2g}**.

Quantiles do not add. At +4 the unrounded median accounting discrepancies are **{checks['cases']['median_accounting_errors'][-1]:.5f} cases** and **{checks['deaths']['median_accounting_errors'][-1]:.5f} deaths** of the cohort, below the predeclared 0.03 tolerance. Rounded late-plus-tail medians sum to **{sum(float(r['median']) for r in rows if r['metric']=='cases' and (r['quantity']=='late_report_fraction' or (r['quantity']=='still_unreported_fraction' and r['horizon']=='+4'))):.3f} cases** versus headline **{med('cases','unreported_this_week',0):.3f}**, and **{sum(float(r['median']) for r in rows if r['metric']=='deaths' and (r['quantity']=='late_report_fraction' or (r['quantity']=='still_unreported_fraction' and r['horizon']=='+4'))):.3f} deaths** versus **{med('deaths','unreported_this_week',0):.3f}**. These differences reflect nonlinear marginal summaries and are not mass lost from the joint model.

The dominant limitation is lack of occurrence-by-reporting-date data. Neither latest-point right-truncation, onset-to-report gaps, the age of any backlog, changing surveillance scale, nor death-attribution lag can be quantified. The two-day feed gap and source replacement reinforce uncertainty but are not measured delay durations. The retained same-week reporting assumptions may be optimistic when anchored to symptom onset; observed totals cannot resolve this. This is a reporting-delay nowcast conditional on eventual confirmed reporting, excluding permanent underreporting throughout.
'''
    mdpath.write_text(md)
    print(json.dumps({'csv':str(csvpath),'reasoning':str(mdpath),'audit':str(auditpath),
                      'headline':{m:interval(m,'unreported_this_week',0) for m in cols},
                      'median_residuals':residual_text,'checks':checks},indent=2))


if __name__ == '__main__':
    main()
