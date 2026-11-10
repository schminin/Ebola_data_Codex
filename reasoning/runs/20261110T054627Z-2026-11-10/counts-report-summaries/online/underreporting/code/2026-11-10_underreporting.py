"""Population-level permanent ascertainment nowcast; Python standard library only.

Run from /work: python reasoning/code/2026-11-10_underreporting.py
No count forecast, event-date reconstruction, or estimated reporting-delay model.
Judgments are explicit in PARAMETERS; observed process indicators are not capture trials.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = "2026-11-10"
CUTOFF = "2026-11-10T06:09:12Z"
SERIES = "data/processed/DRC_numerical_data_daily.csv"
PRIOR_CSV = "prior_forecasts/underreporting/2026-11-03_full.csv"
PARAMETERS = {
    "case_definition": "All true symptomatic BDBV cases, onset through anchor; not asymptomatic infections",
    "cases": {"prior_mean": .41, "prior_concentration": 9., "concentration_change": -1.},
    "deaths": {"prior_mean": .51, "prior_concentration": 8., "concentration_change": -1.},
    "signal_mean_changes": {
        "cfr_timing_ambiguous": {"cases": 0., "deaths": 0.},
        "contact_followup_deterioration": {"cases": 0., "deaths": 0.},
        "community_death_and_burial_gaps": {"cases": 0., "deaths": 0.},
        "alerts_and_unresolved_suspects": {"cases": 0., "deaths": 0.},
        "access_trust_and_counterweights": {"cases": 0., "deaths": 0.},
        "harmonization_and_geographic_heterogeneity": {"cases": 0., "deaths": 0.},
    },
    "mean_change_rationale": "No linked true denominator or permanent final dispositions; overlapping process gaps cannot identify a cumulative national change. Zero shifts are a conservative carry-forward decision, not measured zero effects.",
    "width_change_rationale": "New sharp follow-up decline, suspended access and unreconciled burial measures increase structural uncertainty. Reduce each concentration by one; size is elicited, not a fitted sample-size change.",
    "metric_difference_rationale": "Less severe cases can escape all alert streams; deaths have greater visibility and dedicated alerts, but community access gaps leave broad death uncertainty. Ten-point mean advantage is judgmental.",
    "historical_reported_cfr": [.30, .50],
    "cohort_maturity_scenarios": [1., .95, .90],
    "relative_late_completion_scenarios": [.90, 1., 1.10],
    "mean_sensitivity_changes": [-.03, .03],
    "concentration_sensitivity_multiplier": .5,
    "illustrative_total_late_completion_multiplier": 1.,
    "timing_rationale": "Illustrative coherence scenarios only, not inferred timing parameters or bounds; historical reported CFR is not true-case CFR.",
}
WEB = [
    {"url": "https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606", "publication_date": "2026-06-08", "retrieval_date": FORECAST_DATE, "used": "Historical reported BDBV CFRs 30% and 50% only; no current-outbreak web counts."},
    {"url": "https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161", "publication_date": "2018-01-22", "retrieval_date": FORECAST_DATE, "used": "Published historical reporting estimates 0.33–0.83 and variation across place and time; plausibility context only, no pooled likelihood."},
]
# Only population-level observations are transcribed. Locators are zero-based JSON indices.
OBSERVATIONS = {
    "contact_prior": {"seen": 31621, "listed": 36517, "event_date": "2026-10-31", "source": "data/npi-summaries/npi_summary.json[3]"},
    "contact_recent": {"percent": [83.9, 82.7, 82.6, 75.4, 69.8], "event_dates": ["2026-11-03", "2026-11-04", "2026-11-05", "2026-11-06", "2026-11-07"], "source": "data/context-summaries/context_summary.json[18]", "latest_publication": "2026-11-08"},
    "community_deaths": {"previous_percent": 64.3, "latest_percent": 64.9, "day_percent": 87., "week_ending": "2026-11-01", "source": "data/context-summaries/context_summary.json[141]", "publication_as_recorded": "2026-11-01", "screened": "2026-11-09"},
    "burial_episodes_ituri": {"completed": [49,83,53,69], "requests": [73,115,90,102], "dates": ["2026-11-01", "2026-11-03", "2026-11-04", "2026-11-05"], "source": "data/npi-summaries/npi_summary.json[4]", "latest_publication": "2026-11-06", "who_week_percent": 92.5, "alternative_nov4_completed": 76, "alternative_nov4_requests": 79},
    "burial_failure_ituri": {"failed": 16, "requests": 72, "date": "2026-10-27", "source": "data/npi-summaries/npi_summary.json[4]"},
    "burial_nk_who": {"completed": 407, "requests": 510, "week_ending": "2026-11-01", "source": "data/npi-summaries/npi_summary.json[148]"},
    "alerts_nk": {"prior_percent": 78.5, "latest_percent": 87.2, "prior_date": "2026-10-31", "latest_date": "2026-11-03", "source": "data/context-summaries/context_summary.json[134]"},
    "national_alert_verification": {"percent": 92.3, "date": "2026-11-06", "source": "data/context-summaries/context_summary.json[181]"},
}
COLS = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + [f"lo{i}" for i in range(90, 0, -10)] + ["median"] + [f"hi{i}" for i in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]


def beta_cdf(x, a, b):
    """Regularized incomplete beta via the convergent continued fraction."""
    if x <= 0: return 0.
    if x >= 1: return 1.
    if x > (a + 1) / (a + b + 2):
        return 1 - beta_cdf(1 - x, b, a)
    qab, qap, qam = a + b, a + 1, a - 1
    tiny = 1e-300
    c, d = 1., 1 - qab * x / qap
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 501):
        aa = m * (b - m) * x / ((qam + 2*m) * (a + 2*m))
        d, c = 1 + aa*d, 1 + aa/c
        d = 1 / (d if abs(d) > tiny else tiny)
        c = c if abs(c) > tiny else tiny
        h *= d*c
        aa = -(a + m) * (qab + m) * x / ((a + 2*m) * (qap + 2*m))
        d, c = 1 + aa*d, 1 + aa/c
        d = 1 / (d if abs(d) > tiny else tiny)
        c = c if abs(c) > tiny else tiny
        delta = d*c
        h *= delta
        if abs(delta - 1) < 2e-14: break
    else:
        raise ArithmeticError("Beta fraction failed to converge")
    front = math.exp(math.lgamma(a+b) - math.lgamma(a) - math.lgamma(b) + a*math.log(x) + b*math.log1p(-x))
    return front*h/a


def beta_ppf(p, a, b):
    lo, hi = 0., 1.
    for _ in range(65):
        mid = (lo + hi)/2
        if beta_cdf(mid, a, b) < p: lo = mid
        else: hi = mid
    return (lo+hi)/2


def main():
    rows = list(csv.DictReader((ROOT / SERIES).open()))
    rows = sorted([r for r in rows if r['nom'] == 'DRC' and r['date'] <= CUTOFF[:10]], key=lambda r: r['date'])
    fields = {m: f"national_cumulative_confirmed_{m}" for m in ['cases','deaths']}
    anchor_date = max(r['date'] for r in rows if any(r[f] for f in fields.values()))
    anchors, anchor_dates = {}, {}
    for m, f in fields.items():
        last = [r for r in rows if r['date'] <= anchor_date and r[f]][-1]
        anchors[m], anchor_dates[m] = int(last[f]), last['date']
    latest = [r for r in rows if r['date'] == anchor_date][0]
    prior = list(csv.DictReader((ROOT / PRIOR_CSV).open()))
    prior_date = prior[0]['anchor_date']
    old = [r for r in rows if r['date'] == prior_date][0]
    c, d = anchors['cases'], anchors['deaths']
    c0, d0 = int(old[fields['cases']]), int(old[fields['deaths']])
    evidence = {
        "cfr": d/c, "prior_cfr": d0/c0, "cfr_change_pp": 100*(d/c-d0/c0),
        "prior_anchor_date": prior_date, "prior_counts": {"cases": c0, "deaths": d0},
        "increments": {"cases": c-c0, "deaths": d-d0},
        "new_report_share": {"cases": (c-c0)/c, "deaths": (d-d0)/d},
        "recovered": int(latest['national_cumulative_recovered_cases']),
        "contact_prior_rate": 31621/36517,
        "contact_latest_rate": OBSERVATIONS['contact_recent']['percent'][-1]/100,
        "contact_change_pp": OBSERVATIONS['contact_recent']['percent'][-1] - 100*31621/36517,
        "burial_ituri_episode_completion": sum(OBSERVATIONS['burial_episodes_ituri']['completed'])/sum(OBSERVATIONS['burial_episodes_ituri']['requests']),
        "burial_ituri_failure": 16/72, "burial_nk_week_completion": 407/510,
        "community_death_change_pp": 64.9-64.3,
        "nk_alert_change_pp": 87.2-78.5, "unverified_alert_percent": 100-92.3,
    }
    evidence['unresolved'] = c-d-evidence['recovered']
    evidence['unresolved_fraction'] = evidence['unresolved']/c
    for col in ['national_cumulative_suspected_cases','national_cumulative_suspected_deaths','national_suspected_cases_in_isolation','national_suspected_cases_under_investigation']:
        last = [r for r in rows if r['date'] <= anchor_date and r[col]][-1]
        evidence[col] = {"date": last['date'], "value": int(last[col])}
    summary_dates = {}
    for topic in ['context','npi','spread','pharma']:
        path = ROOT / f'data/{topic}-summaries/{topic}_summary.json'
        entries = json.loads(path.read_text())
        dates = [h['date_report'] for e in entries for h in e['report_history'] if h.get('date_report')]
        summary_dates[topic] = max(dates)
        assert max(dates) < CUTOFF[:10], "Same-day or future publication needs time-level review"
    assert anchor_date < CUTOFF[:10]
    outdir = ROOT / 'forecasts/underreporting'
    outdir.mkdir(parents=True, exist_ok=True)
    n = 1
    while True:
        suffix = '' if n == 1 else f'_v{n}'
        csv_path = outdir / f'{FORECAST_DATE}_full{suffix}.csv'
        report_path = ROOT / f'reasoning/{FORECAST_DATE}_underreporting-full{suffix}.md'
        audit_path = ROOT / f'reasoning/code/{FORECAST_DATE}_underreporting-audit{suffix}.json'
        if not any(p.exists() for p in [csv_path,report_path,audit_path]): break
        n += 1
    distributions, output_rows, sensitivity = {}, [], {}
    for metric in ['cases','deaths']:
        par = PARAMETERS[metric]
        mu = par['prior_mean'] + sum(s[metric] for s in PARAMETERS['signal_mean_changes'].values())
        k = par['prior_concentration'] + par['concentration_change']
        a,b = mu*k,(1-mu)*k
        q = [beta_ppf(p,a,b) for p in PROBS]
        values = {'reporting_rate': q, 'underreporting_rate': [1-x for x in q[::-1]], 'underreporting_factor': [1/x for x in q[::-1]]}
        distributions[metric] = {'mean':mu,'concentration':k,'alpha':a,'beta':b,'quantiles':values}
        for quantity,v in values.items():
            assert all(v[i] <= v[i+1] for i in range(18))
            assert all((0 < x <= 1 if quantity=='reporting_rate' else 0 <= x < 1 if quantity=='underreporting_rate' else x>=1) for x in v)
            prec = 2 if quantity=='underreporting_factor' else 3
            output_rows.append([FORECAST_DATE,anchor_date,'DRC',metric,quantity]+[f'{x:.{prec}f}' for x in v])
        factors = values['underreporting_factor']
        distributions[metric]['anchor_scaled_totals'] = {label: anchors[metric]*factors[i] for label,i in [('lo90',0),('median',9),('hi90',18)]}
        sensitivity[metric] = {
            'mean_perturbation_median_factors': [1/beta_ppf(.5,(mu+s)*k,(1-mu-s)*k) for s in PARAMETERS['mean_sensitivity_changes']],
            'half_concentration_factor90': [1/beta_ppf(p,a*.5,b*.5) for p in [.95,.05]],
            'previous_width_factor90': [1/beta_ppf(p,mu*par['prior_concentration'],(1-mu)*par['prior_concentration']) for p in [.95,.05]],
        }
    with csv_path.open('x',newline='') as fh:
        writer=csv.writer(fh); writer.writerow(COLS); writer.writerows(output_rows)
    rm = {m:distributions[m]['quantiles']['reporting_rate'][9] for m in distributions}
    base_cfr = d/c*rm['cases']/rm['deaths']
    timing = [{"maturity":m,"relative_late_completion":l,"implied_cohort_cfr":base_cfr*l/m} for m in PARAMETERS['cohort_maturity_scenarios'] for l in PARAMETERS['relative_late_completion_scenarios']]
    inputs = [SERIES,'data/processed/DRC_numerical_data_daily_metadata.json',PRIOR_CSV,'reasoning/2026-11-03_underreporting-full.md']
    inputs += [f'data/{t}-summaries/{f}.json' for t in ['context','npi','spread','pharma'] for f in [f'{t}_summary','screened_reports']]
    audit = {"forecast_date":FORECAST_DATE,"cutoff":CUTOFF,"anchor_date":anchor_date,"anchors":anchors,"metric_anchor_dates":anchor_dates,"parameters":PARAMETERS,"observations":OBSERVATIONS,"web_sources":WEB,"evidence":evidence,"summary_latest_publications":summary_dates,"probabilities":PROBS,"distributions":distributions,"timing_sensitivity":timing,"sensitivity":sensitivity,"csv_path":str(csv_path.relative_to(ROOT)),"report_path":str(report_path.relative_to(ROOT)),"input_sha256":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in inputs}}
    audit_path.write_text(json.dumps(audit,indent=2)+'\n')
    result_lines = []
    for m in ['cases','deaths']:
        v=distributions[m]['quantiles']; totals=distributions[m]['anchor_scaled_totals']
        cells=[m]+[f"{v[z][9]:.{2 if z=='underreporting_factor' else 3}f} ({v[z][0]:.{2 if z=='underreporting_factor' else 3}f}–{v[z][-1]:.{2 if z=='underreporting_factor' else 3}f})" for z in ['reporting_rate','underreporting_rate','underreporting_factor']]
        cells += [f"{totals['median']:,.0f} ({totals['lo90']:,.0f}–{totals['hi90']:,.0f})"]
        result_lines.append('| '+' | '.join(cells)+' |')
    replacements = {
        '@@CSV@@':str(csv_path.relative_to(ROOT)), '@@AUDIT@@':str(audit_path.relative_to(ROOT)),
        '@@RESULTS@@':'\n'.join(result_lines), '@@CFR@@':f'{100*d/c:.4f}', '@@PRIOR_CFR@@':f'{100*d0/c0:.4f}', '@@CFR_CHANGE@@':f'{evidence["cfr_change_pp"]:+.4f}',
        '@@UNRESOLVED@@':str(evidence['unresolved']), '@@UNRESOLVED_PCT@@':f'{100*evidence["unresolved_fraction"]:.2f}',
        '@@CONTACT_PRIOR@@':f'{100*evidence["contact_prior_rate"]:.2f}', '@@CONTACT_CHANGE@@':f'{evidence["contact_change_pp"]:.2f}',
        '@@BURIAL_POOL@@':f'{100*evidence["burial_ituri_episode_completion"]:.2f}',
        '@@CFR_RATIO_RANGE@@':'–'.join(f'{x/(d/c):.3f}' for x in PARAMETERS['historical_reported_cfr']),
        '@@TIMING_BALANCED@@':', '.join(f'{100*base_cfr/m:.2f}%' for m in PARAMETERS['cohort_maturity_scenarios']),
        '@@TIMING_RANGE@@':f'{100*min(x["implied_cohort_cfr"] for x in timing):.2f}–{100*max(x["implied_cohort_cfr"] for x in timing):.2f}%',
        '@@SENSITIVITY@@':'\n'.join(f"- {m}: mean −.03/+.03 gives median factors {v['mean_perturbation_median_factors'][0]:.2f}/{v['mean_perturbation_median_factors'][1]:.2f}; halving concentration gives a 90% factor interval {v['half_concentration_factor90'][0]:.2f}–{v['half_concentration_factor90'][1]:.2f}." for m,v in sensitivity.items()),
    }
    template=(ROOT/'reasoning/code/2026-11-10_underreporting_template.md').read_text()
    for key,value in replacements.items(): template=template.replace(key,value)
    assert '@@' not in template
    report_path.write_text(template)
    print(json.dumps({'csv':str(csv_path),'report':str(report_path),'audit':str(audit_path),'anchor':anchors,'anchor_date':anchor_date,'results':result_lines},indent=2))


if __name__ == '__main__': main()
