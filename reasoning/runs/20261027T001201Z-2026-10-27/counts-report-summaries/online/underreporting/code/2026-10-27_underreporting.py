"""DRC permanent ascertainment nowcast; standard-library-only, no network.

Run from /work. Inputs are frozen repository surveillance files. Output values
are computed by inverse beta CDF, not copied from the mounted prior CSV.
All elicited parameters are in PARAMETERS; process indicators are diagnostics,
not independent ascertainment denominators or a likelihood. See generated report.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

FORECAST_DATE = '2026-10-27'
CUTOFF = '2026-10-27T00:39:54Z'
PARAMETERS = {
    'cases': {'prior_mean': .41, 'net_evidence_update': 0.0, 'concentration': 9,
              'rationale': 'Improved contact follow-up and access support offset persistent upstream detection gaps, weaker investigation and refusal; no national eventual-disposition denominator.'},
    'deaths': {'prior_mean': .51, 'net_evidence_update': 0.0, 'concentration': 8,
               'rationale': 'Community-death share improved, but burial failures remain similar and community access gaps persist. No measured permanent-death ascertainment change.'},
}
SENSITIVITY = {'cohort_maturity': [1.0, .95, .90],
               'relative_late_completion': [.90, 1.0, 1.10],
               'historical_reported_cfr': [.30, .50],
               'center_shifts': [-.03, .03]}
LABELS = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ['forecast_date','anchor_date','country','metric','quantity'] + LABELS
SERIES = Path('data/processed/DRC_numerical_data_daily.csv')
PRIOR = Path('prior_forecasts/underreporting/2026-10-20_full.csv')
SOURCES = [
    {'url': 'https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606',
     'publication_date': '2026-06-08', 'retrieval_date': FORECAST_DATE,
     'used_finding': 'Historical reported Bundibugyo CFRs of 30% and 50% only; no current-outbreak web counts used.'},
    {'url': 'https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161',
     'publication_date': '2018-01-22', 'retrieval_date': FORECAST_DATE,
     'used_finding': 'Reporting varies across space/time; summarized reporting estimates 0.33-0.83. Context only, not a transported likelihood.'},
]

def betacf(a, b, x):
    """Continued fraction for regularized incomplete beta (modified Lentz)."""
    tiny = 1e-300
    qab, qap, qam = a+b, a+1, a-1
    c, d = 1.0, 1.0-qab*x/qap
    if abs(d) < tiny: d = tiny
    d = 1/d
    h = d
    for m in range(1, 501):
        m2 = 2*m
        aa = m*(b-m)*x/((qam+m2)*(a+m2))
        d = 1+aa*d
        if abs(d) < tiny: d = tiny
        c = 1+aa/c
        if abs(c) < tiny: c = tiny
        d = 1/d
        h *= d*c
        aa = -(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
        d = 1+aa*d
        if abs(d) < tiny: d = tiny
        c = 1+aa/c
        if abs(c) < tiny: c = tiny
        d = 1/d
        delta = d*c
        h *= delta
        if abs(delta-1) < 3e-14: return h
    raise RuntimeError('Beta continued fraction did not converge')

def cdf(x, a, b):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    bt = math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log1p(-x))
    if x < (a+1)/(a+b+2): return bt*betacf(a,b,x)/a
    return 1-bt*betacf(b,a,1-x)/b

def quantile(p,a,b):
    lo,hi=0.0,1.0
    for _ in range(80):
        mid=(lo+hi)/2
        if cdf(mid,a,b)<p: lo=mid
        else: hi=mid
    return (lo+hi)/2

def load_inputs():
    rows=[r for r in csv.DictReader(SERIES.open()) if r['date'] <= CUTOFF[:10] and r['nom']=='DRC']
    fields={'cases':'national_cumulative_confirmed_cases','deaths':'national_cumulative_confirmed_deaths'}
    anchor_date=max(r['date'] for r in rows if any(r[f] for f in fields.values()))
    anchor={}
    for metric,f in fields.items():
        r=max((r for r in rows if r['date']<=anchor_date and r[f]),key=lambda r:r['date'])
        anchor[metric]={'value':int(r[f]),'date':r['date']}
    latest=next(r for r in rows if r['date']==anchor_date)
    old=next(r for r in rows if r['date']=='2026-10-18')
    summaries={n:json.loads(Path(f'data/{n}-summaries/{n}_summary.json').read_text()) for n in ['context','npi','pharma','spread']}
    # Assert exact source strings for the decisive new process indicators.
    assert '32,697 of 37,552' in summaries['npi'][3]['npi_description']
    assert '61.1%' in summaries['context'][141]['context_description']
    assert '88.4%' in summaries['context'][181]['context_description']
    screen=json.loads(Path('data/context-summaries/screened_reports.json').read_text())
    who=next(e for e in screen if e['file_name']=='2026-10-19_afro_who_reports.pdf')
    assert who['date_of_screening'] < CUTOFF[:10]
    dates={n:max(h.get('date_report') or '' for e in d for h in e.get('report_history',[])) for n,d in summaries.items()}
    assert all(x < CUTOFF[:10] for x in dates.values())
    diagnostics={
        'confirmed_cfr': anchor['deaths']['value']/anchor['cases']['value'],
        'prior_cfr': int(old[fields['deaths']])/int(old[fields['cases']]),
        'reported_increments': {m:anchor[m]['value']-int(old[f]) for m,f in fields.items()},
        'recoveries':int(latest['national_cumulative_recovered_cases']),
        'suspected_isolation':int(latest['national_suspected_cases_in_isolation']),
        'followup_current':32697/37552, 'followup_prior':25164/32744,
        'followup_target': .95,
        'community_alerts_19_23_oct': [29.4,58.9,67.7,76.3,68.5],
        'burial_failure_current':(21+22+23+22)/(115+86+87+78),
        'burial_failure_prior':117/479,
        'community_death_share_current':.611, 'community_death_share_previous_week':.674,
        'summary_latest_publication_dates':dates,
        'who_availability_evidence':who,
    }
    for f in ['national_cumulative_suspected_cases','national_cumulative_suspected_deaths']:
        r=max((r for r in rows if r[f]),key=lambda r:r['date'])
        diagnostics[f]={'date':r['date'],'value':int(r[f])}
    return anchor_date,anchor,diagnostics

def output_paths():
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        paths=(Path(f'forecasts/underreporting/{FORECAST_DATE}_full{suffix}.csv'),
               Path(f'reasoning/{FORECAST_DATE}_underreporting-full{suffix}.md'),
               Path(f'reasoning/code/{FORECAST_DATE}_underreporting-audit{suffix}.json'))
        if not any(p.exists() for p in paths): return paths
        version+=1

def main():
    anchor_date,anchor,d=load_inputs()
    csv_path,md_path,audit_path=output_paths()
    rows=[]; distributions={}; result={}
    for metric,param in PARAMETERS.items():
        mu=param['prior_mean']+param['net_evidence_update']
        a,b=mu*param['concentration'],(1-mu)*param['concentration']
        q=[quantile(p,a,b) for p in PROBS]
        vals={'reporting_rate':q, 'underreporting_rate':[1-x for x in q[::-1]], 'underreporting_factor':[1/x for x in q[::-1]]}
        distributions[metric]={'alpha':a,'beta':b,'values':vals}
        for quantity,v in vals.items():
            assert all(x<=y for x,y in zip(v,v[1:]))
            assert all((0<x<=1 if quantity=='reporting_rate' else 0<=x<1 if quantity=='underreporting_rate' else x>=1) for x in v)
            places=2 if quantity=='underreporting_factor' else 3
            rows.append([FORECAST_DATE,anchor_date,'DRC',metric,quantity]+[f'{x:.{places}f}' for x in v])
        result[metric]={'rate':q[9], 'under':vals['underreporting_rate'], 'factor':vals['underreporting_factor'],
                        'anchor_scaled_total':[anchor[metric]['value']*x for x in vals['underreporting_factor']],
                        'center_sensitivity':[1/quantile(.5,(mu+s)*param['concentration'],(1-mu-s)*param['concentration']) for s in SENSITIVITY['center_shifts']]}
    assert len(rows)==6 and len(HEADER)==24
    with csv_path.open('x',newline='') as f:
        w=csv.writer(f);w.writerow(HEADER);w.writerows(rows)
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in [SERIES,PRIOR,Path('reasoning/2026-10-20_underreporting-full.md'),Path(__file__),*[Path(f'data/{n}-summaries/{n}_summary.json') for n in ['context','npi','pharma','spread']]]}
    cfr=d['confirmed_cfr']
    corrected=cfr*result['cases']['rate']/result['deaths']['rate']
    audit={'forecast_date':FORECAST_DATE,'cutoff':CUTOFF,'anchor_date':anchor_date,'anchor':anchor,'parameters':PARAMETERS,'sensitivity':SENSITIVITY,'diagnostics':d,'distributions':distributions,'results':result,'corrected_ratio_at_marginal_medians':corrected,'sources':SOURCES,'input_and_code_sha256':hashes,'csv_path':str(csv_path),'reasoning_path':str(md_path),'probabilities':PROBS,'labels':LABELS}
    audit_path.write_text(json.dumps(audit,indent=2)+'\n')
    md_path.write_text(make_report(audit,audit_path))
    print(json.dumps({'csv':str(csv_path),'reasoning':str(md_path),'audit':str(audit_path),'anchor':anchor,'factors':{m:[r['factor'][i] for i in [0,9,18]] for m,r in result.items()}},indent=2))

def make_report(a, audit_path):
    d=a['diagnostics'];r=a['results'];C=a['anchor']['cases']['value'];D=a['anchor']['deaths']['value']
    def pct(x):return f'{100*x:.2f}%'
    lines=[f'''# DRC permanent underreporting nowcast — {FORECAST_DATE}

Forecast date: **{FORECAST_DATE}**. Shared issue cutoff: **{CUTOFF}**, from the runtime contract. Anchor: **{a['anchor_date']}**, **{C:,} confirmed cases and {D:,} confirmed deaths**, both on that date. The latest eligible nonmissing cumulative confirmed field sets the common anchor; each metric uses its latest available value on or before it.

This estimates the fraction of true symptomatic BDBV cases with onset through the anchor, and attributable deaths occurring through the anchor, that are ever reported as confirmed. People never tested are included in the true denominator. Asymptomatic infections have no onset and are outside the case target. Later confirmations count as reported: pending reports and future fatal outcomes are not permanent omissions. This is a DRC present-state nowcast, with no forecast horizons.

The distributions are structured expert elicitation informed by surveillance, not an identified statistical fit. No representative true-case denominator, linked independent capture lists, final suspected-case dispositions, or event/report linkage is available. Central intervals express judgment and model uncertainty; coverage is not empirically calibrated.

## Reproduction and provenance

Run `python reasoning/code/2026-10-27_underreporting.py` from `/work`. The standard-library generator computes beta quantiles and transforms, selects the anchor, calculates diagnostics, and writes this report and the CSV; reruns choose the next free `_vN` suffix without overwriting. Run `python reasoning/code/2026-10-27_validate_underreporting.py <CSV> <audit JSON>` to validate the saved artifact independently.

- CSV: `{a['csv_path']}`.
- Generator: [2026-10-27_underreporting.py](code/2026-10-27_underreporting.py).
- Full-precision parameters, quantiles, evidence arithmetic, source URLs and hashes: [{audit_path.name}](code/{audit_path.name}).
- Validator: [2026-10-27_validate_underreporting.py](code/2026-10-27_validate_underreporting.py).

The sole source of national case/death/recovery/suspected figures is `data/processed/DRC_numerical_data_daily.csv`. Its metadata attributes the latest row to INSP SitRep 163, dated 24 October: [repository-recorded provenance URL](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/). Summary histories record publication on **25 October**, before cutoff. The metadata has stale July `checked_at` and 21 October component-cache dates, but explicitly records the 24 October fallback; these stale fields do not supersede the series. The prior reasoning notes a one-case parser discrepancy on 11 October; the series value 9,066 remains authoritative. Missing confirmed fields on 7–8 October are not zero counts or permanent loss.

Directory discovery found the cumulative context, NPI, pharma and spread `*_summary.json` files newer in content than September run logs. Their maximum nonnull report-history dates are {json.dumps(d['summary_latest_publication_dates'])}. Only population surveillance, access, and geography content was used; operational biological and clinical content was excluded. Below, entry indices are zero-based. Context entry 141's new WHO community-death share has a null publication date, but `data/context-summaries/screened_reports.json` records the 19 October WHO file as screened on **22 October**. That establishes availability before cutoff without inventing a publication date. New INSP observations through 24 October are published by 25 October. No after-cutoff evidence is used.

Mounted prior: `reasoning/2026-10-20_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-20_full.csv`. The scripts referenced inside that prior are not mounted; this run implements and validates its own computation.

External context, retrieved **27 October 2026**, limited to publications before cutoff:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical reported Bundibugyo CFRs of 30% and 50%. Only this historical benchmark is used; no current-outbreak web figures enter the model. These are reported-case CFRs, not measured true-population CFRs.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): substantial spatial/temporal reporting heterogeneity and summarized estimates spanning 0.33–0.83. This supports broad uncertainty and caution about transferring estimates. No biological methods are used and no historical reporting estimate is treated as a DRC likelihood.

## Evidence and arithmetic

Confirmed CFR = `{D}/{C}` = **{pct(d['confirmed_cfr'])}**, compared with **{pct(d['prior_cfr'])}** at the prior 18 October anchor; change **{100*(d['confirmed_cfr']-d['prior_cfr']):+.3f} percentage points**. Newly reported totals increased by **{d['reported_increments']['cases']} cases and {d['reported_increments']['deaths']} deaths**. These are reporting increments, not event incidence or linked-cohort outcomes. Recorded recoveries are **{d['recoveries']}**; `C−D−recoveries = {C-D-d['recoveries']}` ({pct((C-D-d['recoveries'])/C)}). Unresolved records do not identify future deaths; death/(death+recovery) is not used as true CFR.

| Signal, repository locator | Value / arithmetic | Direction, rough magnitude and use |
|---|---|---|
| Apparent CFR; processed series | {pct(d['confirmed_cfr'])}; with matched timing, historical 30–50% implies relative rates `r_case/r_death = .30/CFR to .50/CFR = {.30/d['confirmed_cfr']:.3f}–{.50/d['confirmed_cfr']:.3f}` | Weak support for more missed nonfatal cases, but compatible with several true CFRs and timing patterns. Cannot identify absolute reporting. Used as a coherence check, not a fitted denominator. |
| Contact follow-up; NPI 3, context 18 | `32697/37552 = {pct(d['followup_current'])}` on 24 October versus `25164/32744 = {pct(d['followup_prior'])}` on 18 October: +{100*(d['followup_current']-d['followup_prior']):.2f} points; still {100*(.95-d['followup_current']):.2f} points below 95% | Moderate favorable new case signal, attenuated by changing reporting provinces, incomplete listing, and local gaps including zero follow-up in Kayna and Manguredjipa. This is daily follow-up among listed contacts, not eventual case capture. |
| Contact listing; context 181 / prior evidence | Historical August benchmark about 8 contacts per detected case against 40–60 expected: `8/60–8/40 = 13.3–20.0%` | Strong baseline upstream gap; stale, already reflected in prior. Zero fresh decrement. Not the reporting rate of true cases. |
| Community alerts; context 134 | North Kivu 19–23 October: 29.4, 58.9, 67.7, 76.3, 68.5% of expected; unweighted mean `{sum(d['community_alerts_19_23_oct'])/5:.2f}%`; earlier 11–15 October mean 61.36% | Moderate persistent case-detection concern; little clear sustained change. Expected alerts include non-BDBV events. No national capture multiplier. |
| Investigation and activity reporting; context 181, 252 | Investigation 98.7% on 18 October (prior), 81.8% on 23 October, 88.4% on 24 October; latest 10/28 = 35.71% Ituri engagement-report completeness | Negative visibility signal; the 18→24 comparison falls 10.3 points but scope changes to four reporting provinces. Outstanding investigations and missing submissions may arrive later: zero automatic permanent-loss penalty. |
| Community deaths; context 141, screening metadata | 61.1% of confirmed deaths in 12–18 October, versus 67.4% preceding week: −6.3 points. Prior nowcast's latest available share was 67.0% for 28 September–4 October | Still a strong baseline warning for death capture, but favorable new composition evidence. These deaths are already confirmed, so 61.1% is not a missed-death fraction. Lower share need not mean better overall ascertainment. |
| Burial failures; NPI 4 | Explicit failure counts on 19, 20, 21, 24 October: `(21+22+23+22)/(115+86+87+78) = 88/366 = {pct(d['burial_failure_current'])}`; prior 117/479 = {pct(d['burial_failure_prior'])} | Strong persistent death ascertainment concern, no material worsening. These are alert episodes, potentially repeated/non-BDBV, not unique missed deaths. Exclude days without explicit failure counts. 19 October totals do not reconcile; no residual imputed as failure. |
| Deferred burials; NPI 4, 148; context 352 | Ituri separately deferred 10 and 13 requests on 20–21 October. North Kivu's 24 October deferred tally does not reconcile with requests/completions | Delay or data-quality signal only. Zero direct permanent-loss adjustment; no burial implementation detail used. |
| Refusal, distrust and access; context 37, 252, 338, 400, 405, 406 | Two of three suspected patients at selected Ituri control points refused transfer on 21 October; Bunia engagement strike on 20 October; threats on 22 October; hidden sick people subsequently identified on 23 October; refusal and a service suspension on 24 October | Moderate negative support for both metrics. Tiny selected refusal denominator cannot scale nationally. Recovered hidden cases are evidence of detection as well as barriers; confirmation status unknown. No quantitative mild-case fraction or final outcome of refusal. |
| Access counterweight; pharma 0 | 20/23 October summaries describe expanded support for free care in Ituri, published 21/24 October | Qualitatively favorable care-seeking/access signal; no measured reporting effect, so no distinct multiplier. |
| Geographic heterogeneity; spread 84, 87 | Ongoing Wapinda involvement and a renewed Mahagi episode reported 21 October/published 22 October; Wapinda introduction date remains inconsistent | Supports heterogeneity and wide intervals, not a national count adjustment. Other countries excluded. No independently extracted case count is added to the series. |
| Suspected cases and deaths; processed series | Latest suspected cumulative case field {d['national_cumulative_suspected_cases']['value']} on {d['national_cumulative_suspected_cases']['date']}; suspected death field {d['national_cumulative_suspected_deaths']['value']} on {d['national_cumulative_suspected_deaths']['date']}; suspected isolation field {d['suspected_isolation']} on anchor | Stale/nonmonotone suspected fields and missing final dispositions cannot enumerate true cases never confirmed. Pending suspected records are not counted as permanent loss. |

No available linked data quantify cases that were never tested, missed mild illness, permanently unreported unsafe burials, or final dispositions of abscondments/refusals. Already confirmed people remain confirmed even if later lost to care. Count harmonization and deferred activity are not loss by default. Process ratios have different, overlapping denominators: multiplying them or treating them as independent binomial samples would give false precision.

## One distribution per metric and judgment parameters

Use `r ~ Beta(alpha, beta)` where `mu = prior_mean + net_evidence_update`, `alpha = mu*k`, `beta = (1−mu)*k`. The prior is an elicited starting point, not a measured frequency. Fresh mixed evidence supports **no net center revision**, and does not supply an independent denominator with which to narrow uncertainty. The zero updates are explicit expert judgments, not fitted coefficients or claims of precisely offsetting numerical effects.

| Metric | prior_mean | net_evidence_update | concentration k | alpha | beta |
|---|---:|---:|---:|---:|---:|
| cases | 0.41 | 0.00 | 9 | 3.69 | 5.31 |
| deaths | 0.51 | 0.00 | 8 | 4.08 | 3.92 |

Cases retain the lower center because incomplete listing, community alert gaps and care-seeking barriers plausibly omit less severe illness. Deaths may be more visible and have dedicated reporting streams, supporting the higher center; inaccessible community deaths and refusal keep their uncertainty wide. This ordering is a central assumption, not guaranteed in each location or draw. Concentrations 9 and 8 are judgmental width controls, not effective sample sizes; they preserve broad uncertainty about absolute ascertainment. No joint case/death dependence is identified or asserted.

All numeric judgments are named in the generator's `PARAMETERS` and `SENSITIVITY`. Signal values are observations with locators, not fitted parameters. All additional signal-specific numerical adjustments are zero; correlated contextual concerns enter only the documented net update and retained width. No direct regression from process measures to permanent ascertainment is justified.

For each `p = .05,.10,…,.95`, compute `Q(p)` by inverse beta CDF. Then `reporting_rate(p)=Q(p)`, `underreporting_rate(p)=1−Q(1−p)`, and `underreporting_factor(p)=1/Q(1−p)`. These map to `lo90,…,lo10,median,hi10,…,hi90`. The same full-precision quantiles generate all three quantities; rates round to 3 decimals and factors to 2. The audit stores every unrounded value. No exported forecast value is hand-entered or read from the prior CSV.

## Results

| Metric | Reporting median | Never-reported share, median (90% interval) | Factor, median (90% interval) | Anchor-scaled total, median (90% interval) |
|---|---:|---:|---:|---:|''']
    for m,v in r.items():
        u,f,t=v['under'],v['factor'],v['anchor_scaled_total']
        lines.append(f"| {m} | {v['rate']:.6f} | {u[9]:.3f} ({u[0]:.3f}–{u[18]:.3f}) | {f[9]:.2f} ({f[0]:.2f}–{f[18]:.2f}) | {t[9]:,.0f} ({t[0]:,.0f}–{t[18]:,.0f}) |")
    lines.append(f'''
Anchor-scaled totals are `reported anchor/r`, illustrative **without adjustment for late reporting**, not full event-date corrected totals. If eventual confirmations of already-occurring events exceed currently reported anchors, an additional late-completion multiplier is needed from the separate late-reporting task. Future deaths are outside the death target. These counts are not in the CSV.

## CFR timing sensitivity, not a delay estimate

Let `L_c,L_d` be eventual/current reporting-completion multipliers for events already occurring through the anchor, and `m` the fraction of eventual fatal outcomes in the onset cohort already occurring by the anchor. An illustrative eventual cohort fatality ratio is `(D/C)*(r_c/r_d)*(L_d/L_c)/m`. This distinguishes unoccurred outcomes and late reports from never-reported events. Without linkage none of `m,L_c,L_d` is estimated here.

At the marginal median rates with balanced late completion, corrected `D/C` is **{pct(a['corrected_ratio_at_marginal_medians'])}**. Named maturity scenarios `m = 1,.95,.90` give **{', '.join(pct(a['corrected_ratio_at_marginal_medians']/m) for m in SENSITIVITY['cohort_maturity'])}**. Relative completion scenarios `L_d/L_c = .90,1,1.10` jointly expand this to **{pct(a['corrected_ratio_at_marginal_medians']*.90)}–{pct(a['corrected_ratio_at_marginal_medians']*1.10/.90)}**. These broad arithmetic scenarios are not biological timing parameters, estimated delay distributions, or adjustments to the CSV. They are broadly compatible with the WHO historical reported-CFR range, which weakly checks plausibility without identifying either absolute rate. The ratio of marginal medians is not a posterior median CFR. A different true CFR could materially alter the relative ascertainment judgment.

## Comparison with prior and sensitivity

The 20 October mounted forecast anchored 18 October at 9,552 cases/4,602 deaths, with factors **2.48 (1.47–6.03)** for cases and **1.96 (1.28–4.28)** for deaths. This run independently recomputes the same marginal distributions. New confirmed totals increased and apparent CFR remained close; this does not validate permanent-loss factors because no true denominator was observed. A later report cannot distinguish a previously unseen permanent omission from an expected late confirmation without event linkage.

New evidence since that issue: substantially better listed-contact follow-up with changing scope; a newly available lower community-death share; approximately stable explicit burial-failure frequency; weaker investigation coverage; persistent refusal, strike and access problems; and additional free-care support. The balance does not justify a directional revision to cumulative ascertainment or narrower intervals. Unlike the previous run, no further case decrement is applied; the same long-standing access gaps are not penalized again.

For named center shifts ±0.03 holding concentration fixed, case median factors become **{r['cases']['center_sensitivity'][0]:.2f}/{r['cases']['center_sensitivity'][1]:.2f}**, and death factors **{r['deaths']['center_sensitivity'][0]:.2f}/{r['deaths']['center_sensitivity'][1]:.2f}**. This is a local elicitation sensitivity, not an alternative forecast ensemble. Structural uncertainty can be larger, as different historical ascertainment studies concern different settings and denominators.

## Self-check and limitations

Dominant limitations are the unobserved denominator, unknown final dispositions, incomplete event/report linkage, heterogeneous provincial scope, repeated alert episodes, community access barriers and uncertain transportability of historical CFRs. The numerical centers depend strongly on expert judgment; surveillance ratios alone do not identify the share never confirmed.

The generator asserts the exact 24-column header, six rows, all domains, and quantile ordering. The separate validator checks all 114 values against inverse-beta results, numerically integrates the beta density as an independent quantile check, verifies transform coherence using rounding intervals, and records results in the audit. Required domains are reporting `(0,1]`, underreporting `[0,1)`, factors `≥1`; ordering is `lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90`. Bounds reverse under the two decreasing transforms. Country is DRC and no horizon columns appear. Every CSV value is traceable to the formula/code above. Every current-outbreak numeric input traces to the processed series or explicitly indexed in-repo population surveillance summary; every external numerical input has a URL/publication date above. Case/death differences and all judgment parameters are documented.
''')
    return '\n'.join(lines)

if __name__=='__main__': main()
