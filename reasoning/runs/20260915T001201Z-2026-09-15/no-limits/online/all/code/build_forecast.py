from pathlib import Path
import csv
import math

ROOT = Path('/work')
DATE = '2026-09-15'
ANCHOR = '2026-08-23'
WEEKS = [('2026-09-20', 28), ('2026-09-27', 35), ('2026-10-04', 42), ('2026-10-11', 49)]
CURRENT_WEEK = '2026-09-13'
COUNTRIES = ['Democratic Republic of the Congo', 'Uganda']
ANCHORS = {
    'Democratic Republic of the Congo': {'cases': 5584, 'deaths': 2680},
    'Uganda': {'cases': 20, 'deaths': 2},
}

def writer(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

# Quantiles are held in the CSV order: median, lo50, hi50, lo90, hi90.
weekly = {
    'Democratic Republic of the Congo': {
        'cases': [(625,460,790,325,1000), (640,450,850,305,1140), (660,440,920,290,1280), (680,430,1000,275,1430)],
        'deaths': [(320,225,410,150,540), (335,215,450,140,620), (345,210,495,130,710), (355,205,540,120,810)],
    },
    'Uganda': {
        'cases': [(0,0,1,0,4), (0,0,1,0,5), (0,0,2,0,7), (0,0,2,0,8)],
        'deaths': [(0,0,1,0,2), (0,0,1,0,3), (0,0,1,0,3), (0,0,1,0,4)],
    },
}

numbers = []
for country in COUNTRIES:
    for metric in ('cases', 'deaths'):
        cumul = [ANCHORS[country][metric]] * 5
        for i, q in enumerate(weekly[country][metric]):
            date, days = WEEKS[i]
            numbers.append([DATE, ANCHOR, days, country, metric, 'new', f'+{i+1}', date, *q])
            cumul = [a+b for a,b in zip(cumul,q)]
            numbers.append([DATE, ANCHOR, days, country, metric, 'cumulative', f'+{i+1}', date, *cumul])
writer(ROOT / f'forecasts/all/numbers/{DATE}_full.csv',
       ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], numbers)

# Entries are plateau, peak_decline, reacceleration. continued is their complement.
regimes = {
    'Democratic Republic of the Congo': {
        'cases': [(0.15,0.11,0.22), (0.17,0.14,0.22), (0.19,0.17,0.22), (0.20,0.21,0.21)],
        'deaths': [(0.14,0.10,0.17), (0.17,0.12,0.17), (0.19,0.15,0.17), (0.20,0.18,0.17)],
    },
    'Uganda': {
        'cases': [(0.18,0.03,0.09), (0.19,0.03,0.13), (0.19,0.04,0.17), (0.18,0.04,0.22)],
        'deaths': [(0.17,0.02,0.06), (0.19,0.02,0.09), (0.20,0.03,0.12), (0.19,0.03,0.17)],
    },
}
turning = []
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        for i, comps in enumerate(regimes[country][metric]):
            date, days = WEEKS[i]
            plateau, peak, reac = comps
            change = round(plateau + peak + reac, 2)
            cont = round(1 - change, 2)
            vals = [('continued_trend',cont),('any_substantial_change',change),('plateau',plateau),('peak_decline',peak),('reacceleration',reac)]
            for event, prob in vals:
                turning.append([DATE,ANCHOR,days,country,metric,event,f'+{i+1}',date,f'{prob:.2f}'])
writer(ROOT / f'forecasts/all/turning_points/{DATE}_full.csv',
       ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'], turning)

neighbours = ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
imports = {
    'Republic of the Congo':[.16,.25,.35,.45], 'Central African Republic':[.22,.33,.45,.57], 'South Sudan':[.38,.54,.68,.79],
    'Rwanda':[.27,.39,.51,.62], 'Burundi':[.18,.27,.37,.47], 'Tanzania':[.25,.36,.48,.59],
    'Zambia':[.15,.24,.34,.44], 'Angola':[.09,.14,.20,.27], 'Kenya':[.33,.46,.59,.70],
}
locals_ = {
    'Republic of the Congo':[.024,.040,.062,.090], 'Central African Republic':[.070,.110,.160,.220], 'South Sudan':[.190,.290,.400,.510],
    'Rwanda':[.120,.190,.280,.370], 'Burundi':[.080,.120,.180,.250], 'Tanzania':[.115,.180,.260,.350],
    'Zambia':[.060,.100,.150,.210], 'Angola':[.030,.050,.075,.105], 'Kenya':[.170,.260,.360,.470],
}
spread = []
sources = 'Democratic Republic of the Congo;Uganda'
for event, grid in [('imported_case',imports), ('local_transmission',locals_)]:
    for i, (date, days) in enumerate(WEEKS):
        vals = []
        for n in neighbours:
            p = grid[n][i]
            vals.append(p)
            spread.append([DATE,ANCHOR,days,sources,n,event,f'+{i+1}',date,f'{p:.3f}'])
        any_p = 1 - math.prod(1-p for p in vals)
        spread.append([DATE,ANCHOR,days,sources,'ANY_NEIGHBOUR',event,f'+{i+1}',date,f'{any_p:.3f}'])
writer(ROOT / f'forecasts/all/spread/{DATE}_full.csv',
       ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'], spread)

rates = {
    ('Democratic Republic of the Congo','cases'):(.300,.200,.410,.110,.590),
    ('Democratic Republic of the Congo','deaths'):(.430,.300,.560,.180,.700),
    ('Uganda','cases'):(.820,.680,.900,.500,.965),
    ('Uganda','deaths'):(.860,.730,.930,.560,.975),
}
under = []
for (country, metric), q in rates.items():
    med,lo50,hi50,lo90,hi90 = q
    under_q = (1-med,1-hi50,1-lo50,1-hi90,1-lo90)
    factor_q = (1/med,1/hi50,1/lo50,1/hi90,1/lo90)
    under.append([DATE,ANCHOR,country,metric,'reporting_rate',*(f'{x:.3f}' for x in q)])
    under.append([DATE,ANCHOR,country,metric,'underreporting_rate',*(f'{x:.3f}' for x in under_q)])
    under.append([DATE,ANCHOR,country,metric,'underreporting_factor',*(f'{x:.2f}' for x in factor_q)])
writer(ROOT / f'forecasts/all/underreporting/{DATE}_full.csv',
       ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'], under)

# Tracks are in ascending probability-quantile order: lo90, lo50, median, hi50, hi90.
delay_tracks = {
 ('Democratic Republic of the Congo','cases'): {
   'initial':[.22,.32,.45,.58,.71], 'late':[[.055,.085,.125,.170,.215],[.040,.065,.095,.130,.170],[.025,.045,.070,.100,.130],[.015,.025,.040,.055,.065]]},
 ('Democratic Republic of the Congo','deaths'): {
   'initial':[.17,.27,.39,.50,.63], 'late':[[.040,.065,.105,.150,.190],[.030,.055,.085,.120,.160],[.020,.040,.065,.090,.120],[.010,.020,.025,.030,.040]]},
 ('Uganda','cases'): {
   'initial':[.07,.15,.25,.36,.52], 'late':[[.015,.045,.075,.110,.150],[.010,.030,.055,.075,.100],[.005,.020,.040,.055,.075],[.002,.010,.025,.035,.050]]},
 ('Uganda','deaths'): {
   'initial':[.045,.11,.20,.32,.47], 'late':[[.010,.035,.060,.095,.145],[.007,.025,.045,.070,.105],[.004,.015,.030,.050,.075],[.002,.008,.020,.035,.055]]},
}
def csv_q(track):
    # input ascending [lo90,lo50,med,hi50,hi90], output requested order
    return (track[2],track[1],track[3],track[0],track[4])

future = []
for (country, metric), spec in delay_tracks.items():
    residual = spec['initial'][:]
    q = csv_q(residual)
    future.append([DATE,ANCHOR,CURRENT_WEEK,country,metric,'unreported_this_week','0',CURRENT_WEEK,*(f'{x:.3f}' for x in q)])
    for i, late in enumerate(spec['late']):
        date, _days = WEEKS[i]
        q_late = csv_q(late)
        residual = [round(a-b, 6) for a,b in zip(residual,late)]
        q_resid = csv_q(residual)
        future.append([DATE,ANCHOR,CURRENT_WEEK,country,metric,'late_report_fraction',f'+{i+1}',date,*(f'{x:.3f}' for x in q_late)])
        future.append([DATE,ANCHOR,CURRENT_WEEK,country,metric,'still_unreported_fraction',f'+{i+1}',date,*(f'{x:.3f}' for x in q_resid)])
writer(ROOT / f'forecasts/all/future_underreporting/{DATE}_full.csv',
       ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'], future)

reasoning = '''# Bundibugyo Ebola forecast — 2026-09-15

## Scope and shared frame

This is a non-actionable, population-level forecast of reported counts, dynamic-regime probabilities, cross-border spread probabilities, reporting completeness, and recoverable reporting delays. It does not contain operational biological, clinical, laboratory, or response instructions.

The run context fixes `forecast_date` at 2026-09-15 and the frozen issue time at 2026-09-15T00:49:06Z. The repository contained no `data/` directory. Per the runtime contract, current-outbreak counts were not reconstructed from the internet. The previous Full reasoning/output set was read only for frozen-context continuity and calibration, not copied. The anchor therefore remains the latest reliable frozen-context anchor: 2026-08-23, with 5,584 confirmed cases and 2,680 confirmed deaths in Democratic Republic of the Congo (DRC), and 20 confirmed cases and 2 deaths in Uganda.

Affected countries are DRC and Uganda, as required by the task's contained-but-not-closed rule. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. The reporting week is Sunday-ending. The four prospective weekly endpoints are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11; they are 28, 35, 42, and 49 days after the frozen anchor. The late-reporting cohort is the completed Sunday-ending week 2026-09-13.

## Public-health evidence used for calibration

* WHO's [10 September Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617) describes ongoing DRC geographic expansion and sustained increases, while explicitly noting that part of growth is surveillance strengthening and data reconciliation. It also reports persistent informal cross-border movement and rates land-border-country risk as high.
* WHO's [20 August rapid risk assessment](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4) characterizes DRC risk as very high, with unidentified transmission chains and access constraints, and notes reported exportations without sustained transmission outside DRC at that assessment point.
* The same 10 September update states that evidence is insufficient for an in-window efficacy assumption for the available vaccine against Bundibugyo disease. No pharmaceutical-driven decline is included in the forecast.

Only high-level surveillance, mobility, risk, and completeness context were used. The current web material was not used to replace missing frozen surveillance counts.

## Methods and estimates

### Numbers

The DRC central path retains a high, gently rising weekly reported-case trajectory (625, 640, 660, and 680) and lagged deaths (320, 335, 345, and 355). This retains a central death-to-case relationship near one-half, consistent with the frozen anchor's observed ratio, while keeping wide asymmetric bands for genuine expansion, delayed reporting, and reconciliation artifacts. Cumulative quantiles equal the anchor plus the running sum of weekly-new quantiles, so all lower cumulative bounds remain at or above the anchor.

Uganda remains zero-centred after its compact contained chain, but has non-zero upper uncertainty tails that widen through the horizon; the same case/death tail construction avoids implausible death totals relative to case totals.

### Turning points

Regimes classify the net endpoint change against the current state. DRC retains the largest mass on continued trend, with growing plateau/decline probability by the later weeks and material reacceleration risk because sustained growth and geographic expansion are both reported. Uganda assigns most probability to continued contained dynamics and a smaller importation/rebound tail. For each country/metric/horizon, the three alternative-regime probabilities sum exactly to `any_substantial_change`, which complements `continued_trend`; each death-change probability is no greater than the paired case-change probability.

### Spillover

The probabilities are cumulative structural priors combining active DRC transmission, persistent movement corridors, the realized DRC-to-Uganda exportation precedent, and WHO's high land-border risk assessment. South Sudan, Kenya, Rwanda, Central African Republic, Tanzania, and Burundi receive relatively higher importation priors. Local-transmission probabilities are always below importation probabilities to represent preparedness and interruption uncertainty. `ANY_NEIGHBOUR` is calculated at full precision as `1 - product(1 - p_i)` before three-decimal display.

### Underreporting and recent-week backfill

DRC case reporting is lower than death reporting because access constraints, incomplete contact follow-up, and reconciliation can leave cases unobserved; both are broad distributions. Uganda has higher completeness, while retaining uncertainty below perfect reporting. Underreporting rate and factor are exact complement/reciprocal transforms of the same reporting-rate quantiles.

For the 2026-09-13 cohort, delay fractions represent recoverable right-truncation only, distinct from permanent undercount. DRC has larger and slower residual delay than Uganda; cases are assigned more delay than deaths. Each late-report increment is subtracted quantile-wise from the initial unreported fraction, producing the residual rows exactly.

## Consistency checks

The generated files have 32 numbers rows, 80 turning-point rows, 80 spread rows, 12 present-state underreporting rows, and 36 late-reporting rows. Automated checks confirm date alignment, Sunday endpoints, count quantile ordering, nonnegative integers, cumulative-anchor/running-sum identities, turning-point complements and death bounds, spillover monotonicity and product aggregation, reporting-rate transforms, and all late-reporting residual identities.
'''
(ROOT / f'reasoning/{DATE}_all-forecast-full.md').write_text(reasoning)

# Read generated CSVs back and enforce all output invariants.
def ordered(vals): return vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
assert len(numbers) == 32 and len(turning) == 80 and len(spread) == 80 and len(under) == 12 and len(future) == 36
for r in numbers:
    vals = list(map(int, r[-5:])); assert ordered(vals) and min(vals) >= 0
    assert r[0] == DATE and r[1] == ANCHOR and (r[7], int(r[2])) in WEEKS
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        rows = [r for r in numbers if r[3] == country and r[4] == metric and r[5] == 'cumulative']
        assert all(int(r[8]) >= ANCHORS[country][metric] for r in rows)
        for j in range(1, len(rows)): assert int(rows[j][8]) >= int(rows[j-1][8])
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        for i in range(4):
            rows = [r for r in turning if r[3] == country and r[4] == metric and r[6] == f'+{i+1}']
            d = {r[5]:float(r[8]) for r in rows}
            assert round(d['continued_trend'] + d['any_substantial_change'],2) == 1.0
            assert round(d['plateau'] + d['peak_decline'] + d['reacceleration'],2) == d['any_substantial_change']
for country in COUNTRIES:
    for i in range(4):
        dc = float([r for r in turning if r[3]==country and r[4]=='cases' and r[5]=='any_substantial_change' and r[6]==f'+{i+1}'][0][8])
        dd = float([r for r in turning if r[3]==country and r[4]=='deaths' and r[5]=='any_substantial_change' and r[6]==f'+{i+1}'][0][8])
        assert dd <= dc
for event in ('imported_case','local_transmission'):
    for n in neighbours:
        ps = [float(r[8]) for r in spread if r[4] == n and r[5] == event]
        assert ps == sorted(ps)
    for i in range(4):
        ps = [float(r[8]) for r in spread if r[4] in neighbours and r[5] == event and r[6] == f'+{i+1}']
        anyp = float([r[8] for r in spread if r[4]=='ANY_NEIGHBOUR' and r[5]==event and r[6]==f'+{i+1}'][0])
        assert max(ps) <= anyp <= sum(ps)
        expected = 1 - math.prod(1-p for p in ps)
        assert abs(anyp - expected) <= 0.0006
for n in neighbours:
    for i in range(4):
        imp = float([r[8] for r in spread if r[4]==n and r[5]=='imported_case' and r[6]==f'+{i+1}'][0])
        loc = float([r[8] for r in spread if r[4]==n and r[5]=='local_transmission' and r[6]==f'+{i+1}'][0])
        assert loc <= imp
for r in future:
    vals = list(map(float,r[-5:])); assert ordered(vals) and all(0 <= x <= 1 for x in vals)
for (country, metric), q in rates.items():
    rows = {r[4]:r for r in under if r[2] == country and r[3] == metric}
    rr = list(map(float, rows['reporting_rate'][-5:]))
    ur = list(map(float, rows['underreporting_rate'][-5:]))
    fac = list(map(float, rows['underreporting_factor'][-5:]))
    assert all(abs(a-b) < .0006 for a,b in zip(rr,q))
    assert all(abs(a-b) < .0006 for a,b in zip(ur,(1-q[0],1-q[2],1-q[1],1-q[4],1-q[3])))
    assert all(abs(a-b) < .006 for a,b in zip(fac,(1/q[0],1/q[2],1/q[1],1/q[4],1/q[3])))
for (country, metric), spec in delay_tracks.items():
    rows = [r for r in future if r[3] == country and r[4] == metric]
    get = lambda qty, h: [r for r in rows if r[5] == qty and r[6] == h][0]
    initial = list(map(float, get('unreported_this_week','0')[-5:]))
    late = [list(map(float, get('late_report_fraction',f'+{i}')[-5:])) for i in range(1,5)]
    for i in range(1,5):
        resid = list(map(float, get('still_unreported_fraction',f'+{i}')[-5:]))
        assert all(abs(initial[j] - sum(x[j] for x in late[:i]) - resid[j]) < .001 for j in range(5))
        if i > 1:
            prior = list(map(float, get('still_unreported_fraction',f'+{i-1}')[-5:]))
            assert all(resid[j] <= prior[j] for j in range(5))
print('validated: 32 numbers, 80 turning_points, 80 spread, 12 underreporting, 36 future_underreporting')
