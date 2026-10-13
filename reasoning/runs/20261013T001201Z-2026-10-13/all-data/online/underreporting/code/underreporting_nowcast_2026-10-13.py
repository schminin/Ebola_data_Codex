"""Population-level permanent ascertainment synthesis; Python standard library only.

Run from /work: python reasoning/code/underreporting_nowcast_2026-10-13.py
No clinical or biological procedures. Named assumptions are documented in the
companion reasoning Markdown. Reruns allocate a new common output suffix.
"""
import bisect
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = '2026-10-13'
CUTOFF = '2026-10-13T00:38:29Z'
P = {
    'seed': 20261013,
    'draws': 400000,
    'who_factor_low': 3.0,
    'who_factor_high': 4.0,
    'persistent_gap_position': 1.0,
    'case_logit_sd': 0.65,
    'reported_community_share': 0.67,
    'community_share_concentration': 20.0,
    'community_capture_mean': 0.30,
    'community_capture_concentration': 7.0,
    'facility_capture_mean': 0.90,
    'facility_capture_concentration': 20.0,
    'cfr_median': 0.32,
    'cfr_log_sd': 0.30,
    'maturation_window_days': 28,
    'recent_outcomes_unrealized_min': 0.0,
    'recent_outcomes_unrealized_max': 0.75,
    'relative_delay_log_sd': 0.15,
}
COLS = {'cases': 'national_cumulative_confirmed_cases',
        'deaths': 'national_cumulative_confirmed_deaths'}
source = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
rows = [r for r in csv.DictReader(source.open())
        if r['nom'] == 'DRC' and r['date'] <= CUTOFF[:10]]
rows.sort(key=lambda r: r['date'])
anchor_date = max(r['date'] for r in rows if any(r[c] for c in COLS.values()))
def latest(metric, date):
    r = [r for r in rows if r['date'] <= date and r[COLS[metric]]][-1]
    return float(r[COLS[metric]]), r['date']
anchors = {m: latest(m, anchor_date)[0] for m in COLS}
anchor_value_dates = {m: latest(m, anchor_date)[1] for m in COLS}
observed_cfr = anchors['deaths'] / anchors['cases']
window_start = (dt.date.fromisoformat(anchor_date) -
                dt.timedelta(days=P['maturation_window_days'])).isoformat()
older_cases, older_date = latest('cases', window_start)
recent_fraction = (anchors['cases'] - older_cases) / anchors['cases']
case_center = 1 / (P['who_factor_low'] + P['persistent_gap_position'] *
                   (P['who_factor_high'] - P['who_factor_low']))
def logit(x):
    return math.log(x / (1-x))
def logistic(x):
    return 1 / (1 + math.exp(-x))
def beta(rng, mean, concentration):
    return rng.betavariate(mean * concentration, (1-mean) * concentration)
rng = random.Random(P['seed'])
draws = []
for _ in range(P['draws']):
    rc = logistic(rng.gauss(logit(case_center), P['case_logit_sd']))
    s = beta(rng, P['reported_community_share'], P['community_share_concentration'])
    community = beta(rng, P['community_capture_mean'], P['community_capture_concentration'])
    facility = beta(rng, P['facility_capture_mean'], P['facility_capture_concentration'])
    # s is a share among REPORTED deaths. The required mixture is harmonic.
    rd = 1 / (s / community + (1-s) / facility)
    maturity = 1 - recent_fraction * rng.uniform(
        P['recent_outcomes_unrealized_min'], P['recent_outcomes_unrealized_max'])
    relative_delay = math.exp(rng.gauss(0, P['relative_delay_log_sd']))
    # observed CFR = (d_D/d_C) * (r_D/r_C) * maturity * true eventual CFR.
    f = observed_cfr * rc / (rd * maturity * relative_delay)
    weight = (math.exp(-0.5 * (math.log(f/P['cfr_median']) /
                              P['cfr_log_sd'])**2) if f < 1 else 0.0)
    draws.append((rc, rd, weight, f, maturity, relative_delay))

def weighted_quantiles(values, weights, probs):
    pairs = sorted(zip(values, weights))
    total = sum(weights)
    cumulative, running = [], 0.0
    for v, w in pairs:
        running += w
        cumulative.append(running / total)
    return [pairs[min(bisect.bisect_left(cumulative, q),len(pairs)-1)][0]
            for q in probs]

qnames = ([f'lo{x}' for x in range(90, 0, -10)] + ['median'] +
          [f'hi{x}' for x in range(10, 100, 10)])
probs = [i/20 for i in range(1,20)]
header = ['forecast_date','anchor_date','country','metric','quantity'] + qnames
weights = [d[2] for d in draws]
raw, output_rows = {}, []
for i, metric in enumerate(COLS):
    rq = weighted_quantiles([d[i] for d in draws], weights, probs)
    raw[metric] = {'reporting_rate': rq,
                   'underreporting_rate': [1-v for v in reversed(rq)],
                   'underreporting_factor': [1/v for v in reversed(rq)]}
    for quantity, vals in raw[metric].items():
        places = 2 if quantity == 'underreporting_factor' else 3
        output_rows.append([FORECAST_DATE,anchor_date,'DRC',metric,quantity] +
                           [f'{v:.{places}f}' for v in vals])

out_dir = ROOT / 'forecasts/underreporting'
out_dir.mkdir(parents=True, exist_ok=True)
reason_dir = ROOT / 'reasoning'
version = 1
while True:
    suffix = '' if version == 1 else f'_v{version}'
    out = out_dir / f'{FORECAST_DATE}_full{suffix}.csv'
    note = reason_dir / f'{FORECAST_DATE}_underreporting-full{suffix}.md'
    audit = reason_dir / 'code' / f'{FORECAST_DATE}_underreporting-audit{suffix}.json'
    if not any(p.exists() for p in [out,note,audit]):
        break
    version += 1
with out.open('w',newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(output_rows)

# Validate serialized fields, unrounded algebra, and compatibility after rounding.
with out.open() as f:
    reader = csv.reader(f)
    assert next(reader) == header
    written = list(reader)
assert len(header) == 24 and len(written) == 6
assert len({(r[3],r[4]) for r in written}) == 6
for r in written:
    assert r[:3] == [FORECAST_DATE,anchor_date,'DRC']
    v = [float(x) for x in r[5:]]
    assert v == sorted(v)
    assert all(0 < x <= 1 for x in v) if r[4]=='reporting_rate' else True
    assert all(0 <= x < 1 for x in v) if r[4]=='underreporting_rate' else True
    assert all(x >= 1 for x in v) if r[4]=='underreporting_factor' else True
for metric, quantities in raw.items():
    serial = {r[4]: [float(x) for x in r[5:]] for r in written if r[3]==metric}
    for j in range(19):
        r = quantities['reporting_rate'][18-j]
        assert abs(quantities['underreporting_rate'][j] - (1-r)) < 1e-12
        assert abs(quantities['underreporting_factor'][j] - 1/r) < 1e-12
        rr = serial['reporting_rate'][18-j]
        assert abs(serial['underreporting_rate'][j] - (1-rr)) <= 0.00100001
        # Reciprocal uncertainty must include rounding in BOTH rate and factor.
        ff = serial['underreporting_factor'][j]
        assert ff+0.00500001 >= 1/(rr+0.00050001)
        assert ff-0.00500001 <= 1/(rr-0.00050001)

diagnostics = {
    'forecast_date': FORECAST_DATE, 'cutoff': CUTOFF,
    'anchor_date': anchor_date, 'anchors': anchors,
    'anchor_value_dates': anchor_value_dates,
    'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
    'parameters': P, 'observed_cfr': observed_cfr,
    'recent_fraction': recent_fraction, 'older_cases': older_cases,
    'older_cases_date': older_date,
    'effective_sample_size': sum(weights)**2/sum(w*w for w in weights),
    'death_reporting_exceeds_case_probability':
        sum(d[2] for d in draws if d[1] > d[0])/sum(weights),
    'raw_quantiles': raw,
    'sensitivity': {},
    'cfr_quantiles': weighted_quantiles([d[3] for d in draws],weights,[.05,.5,.95]),
    'outputs': {'csv':str(out.relative_to(ROOT)), 'reasoning':str(note.relative_to(ROOT))},
    'validation': 'PASS: exact header; six rows; domains; ordering; all transforms; rounding',
}
for label, ws in [
    ('no_cfr_weighting', [1.0]*len(draws)),
    ('complete_outcome_maturation', [math.exp(-0.5*(math.log(
        observed_cfr*d[0]/(d[1]*d[5])/P['cfr_median'])/P['cfr_log_sd'])**2)
        if observed_cfr*d[0]/(d[1]*d[5]) < 1 else 0.0 for d in draws]),
    ('no_relative_delay_difference', [math.exp(-0.5*(math.log(
        observed_cfr*d[0]/(d[1]*d[4])/P['cfr_median'])/P['cfr_log_sd'])**2)
        if observed_cfr*d[0]/(d[1]*d[4]) < 1 else 0.0 for d in draws]),
]:
    diagnostics['sensitivity'][label] = {
        m: [1/x for x in reversed(weighted_quantiles([d[i] for d in draws],ws,[.05,.5,.95]))]
        for i,m in enumerate(COLS)}
audit.write_text(json.dumps(diagnostics,indent=2)+'\n')
print(json.dumps({k:v for k,v in diagnostics.items() if k!='raw_quantiles'},indent=2))
print('HEADLINES')
for m in COLS:
    print(m,{q:[vs[0],vs[9],vs[-1]] for q,vs in raw[m].items()})
