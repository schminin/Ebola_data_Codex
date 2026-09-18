import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path('/work')
FD = date(2026, 8, 12)
FDS = FD.isoformat()
HDS = [date(2026, 8, 16) + timedelta(days=7*i) for i in range(4)]
HS = ['+1', '+2', '+3', '+4']
NEIGH = ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
SRC = 'DRC;Uganda'

def read(p):
    with open(p, newline='') as f: return list(csv.DictReader(f))
def iv(x): return None if x in ('', None) else int(float(x))
def last(rows, keys):
    for r in sorted(rows, key=lambda x:x['date'], reverse=True):
        if all(iv(r.get(k)) is not None for k in keys): return r
def fmt(x, d=0): return str(int(round(x))) if d == 0 else f'{x:.{d}f}'
def path_for(d):
    d.mkdir(parents=True, exist_ok=True)
    p = d / f'{FDS}_full.csv'
    if p.exists():
        n = 2
        while (d / f'{FDS}_full_v{n}.csv').exists(): n += 1
        return d / f'{FDS}_full_v{n}.csv'
    return p
def write(d, header, rows):
    p = path_for(d)
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=header); w.writeheader(); w.writerows(rows)
    return p

drc = read(ROOT/'data/processed/DRC_numerical_data_daily.csv')
ug = read(ROOT/'data/processed/uganda/numerical_data_uganda_cases.csv')
ugv = read(ROOT/'data/processed/uganda/numerical_data_uganda_numerical_values.csv')
dr = last(drc, ['national_cumulative_confirmed_cases','national_cumulative_confirmed_deaths'])
ur = last(ugv, ['cumulative_confirmed_cases','cumulative_deaths'])
AD = {'DRC': date.fromisoformat(dr['date']), 'Uganda': date.fromisoformat(ur['date'])}
A = {'DRC': {'cases':iv(dr['national_cumulative_confirmed_cases']), 'deaths':iv(dr['national_cumulative_confirmed_deaths'])},
     'Uganda': {'cases':iv(ur['cumulative_confirmed_cases']), 'deaths':iv(ur['cumulative_deaths'])}}
COUNTRIES = ['DRC','Uganda']
DAY = {c:[(h-AD[c]).days for h in HDS] for c in COUNTRIES}
CW = {'DRC':date(2026,8,9), 'Uganda':date(2026,7,26)}

def shared(c,k):
    return {'forecast_date':FDS,'anchor_date':AD[c].isoformat(),'days_from_anchor':DAY[c][k],
            'horizon':HS[k],'horizon_date':HDS[k].isoformat()}

new = {
('DRC','cases'): {'median':[575,600,625,650],'lo50':[430,420,420,420],'hi50':[720,760,800,850],'lo90':[240,220,200,180],'hi90':[1100,1250,1400,1550]},
('DRC','deaths'):{'median':[265,275,285,295],'lo50':[190,180,175,170],'hi50':[360,390,420,450],'lo90':[90,80,70,60],'hi90':[600,700,800,900]},
('Uganda','cases'):{'median':[0,0,0,0],'lo50':[0,0,0,0],'hi50':[1,1,1,2],'lo90':[0,0,0,0],'hi90':[3,4,5,6]},
('Uganda','deaths'):{'median':[0,0,0,0],'lo50':[0,0,0,0],'hi50':[1,1,1,1],'lo90':[0,0,0,0],'hi90':[2,3,4,5]},}
qs = ['median','lo50','hi50','lo90','hi90']
num = []
for c in COUNTRIES:
  for m in ['cases','deaths']:
    run = dict((q,0) for q in qs)
    for k in range(4):
      vals = {q:new[c,m][q][k] for q in qs}
      num.append({**shared(c,k),'country':c,'metric':m,'type':'new',**{q:fmt(vals[q]) for q in qs}})
      for q in qs: run[q] += new[c,m][q][k]
      vals = {q:A[c][m]+run[q] for q in qs}
      num.append({**shared(c,k),'country':c,'metric':m,'type':'cumulative',**{q:fmt(vals[q]) for q in qs}})

reg = {
('DRC','cases'):{'continued_trend':[.52,.48,.43,.39],'plateau':[.17,.19,.23,.27],'peak_decline':[.13,.13,.15,.17],'reacceleration':[.18,.20,.19,.17]},
('DRC','deaths'):{'continued_trend':[.62,.59,.56,.52],'plateau':[.12,.14,.16,.18],'peak_decline':[.11,.12,.14,.16],'reacceleration':[.15,.15,.14,.14]},
('Uganda','cases'):{'continued_trend':[.80,.74,.70,.67],'plateau':[.10,.14,.17,.20],'peak_decline':[.03,.05,.06,.07],'reacceleration':[.07,.07,.07,.06]},
('Uganda','deaths'):{'continued_trend':[.84,.79,.75,.72],'plateau':[.08,.11,.14,.16],'peak_decline':[.02,.04,.05,.06],'reacceleration':[.06,.06,.06,.06]},}
tp = []
for c in COUNTRIES:
  for m in ['cases','deaths']:
    for k in range(4):
      r = reg[c,m]; anyp = round(r['plateau'][k]+r['peak_decline'][k]+r['reacceleration'][k],2)
      for e,p in [('continued_trend',r['continued_trend'][k]),('any_substantial_change',anyp),('plateau',r['plateau'][k]),('peak_decline',r['peak_decline'][k]),('reacceleration',r['reacceleration'][k])]:
        tp.append({**shared(c,k),'country':c,'metric':m,'event':e,'probability':f'{p:.2f}'})

imp = {'Republic of the Congo':[.009,.015,.021,.028],'Central African Republic':[.012,.019,.027,.036],'South Sudan':[.015,.024,.033,.044],'Rwanda':[.024,.036,.049,.064],'Burundi':[.022,.034,.047,.061],'Tanzania':[.018,.029,.041,.054],'Zambia':[.006,.010,.014,.019],'Angola':[.005,.008,.011,.015],'Kenya':[.010,.016,.022,.030]}
loc = {'Republic of the Congo':[.003,.005,.007,.010],'Central African Republic':[.004,.007,.010,.014],'South Sudan':[.005,.008,.012,.016],'Rwanda':[.009,.014,.020,.027],'Burundi':[.008,.013,.019,.025],'Tanzania':[.007,.011,.016,.021],'Zambia':[.002,.003,.005,.007],'Angola':[.002,.003,.004,.006],'Kenya':[.003,.005,.007,.010]}
sp = []
for e,mat in [('imported_case',imp),('local_transmission',loc)]:
  for k in range(4):
    vals = [mat[n][k] for n in NEIGH]; anyp = 1
    for p in vals: anyp *= 1-p
    for n in NEIGH+['ANY_NEIGHBOUR']:
      p = anyp if n=='ANY_NEIGHBOUR' else mat[n][k]
      sp.append({**shared('DRC',k),'source_countries':SRC,'neighbour_country':n,'event':e,'probability':f'{(1-anyp if n=="ANY_NEIGHBOUR" else p):.3f}'})

rates = {('DRC','cases'):[.58,.42,.72,.25,.86],('DRC','deaths'):[.67,.52,.80,.35,.91],('Uganda','cases'):[.80,.68,.90,.52,.97],('Uganda','deaths'):[.86,.76,.94,.62,.98]}
und = []
for c in COUNTRIES:
  for m in ['cases','deaths']:
    med,l50,h50,l90,h90 = rates[c,m]
    v = {'reporting_rate':[med,l50,h50,l90,h90], 'underreporting_rate':[1-med,1-h50,1-l50,1-h90,1-l90], 'underreporting_factor':[1/med,1/h50,1/l50,1/h90,1/l90]}
    for q,a in v.items():
      d = 3 if q!='underreporting_factor' else 2
      und.append({'forecast_date':FDS,'anchor_date':AD[c].isoformat(),'country':c,'metric':m,'quantity':q,**{x:fmt(a[i],d) for i,x in enumerate(qs)}})

late = {
('DRC','cases'):{'unreported_this_week':[[.780,.650,.880,.500,.950]],'late_report_fraction':[[.130,.090,.170,.040,.220],[.100,.060,.140,.030,.190],[.070,.040,.100,.020,.150],[.050,.030,.080,.015,.120]],'still_unreported_fraction':[[.650,.480,.790,.280,.910],[.550,.340,.730,.090,.880],[.480,.240,.690,0,.860],[.430,.160,.660,0,.845]]},
('DRC','deaths'):{'unreported_this_week':[[.740,.550,.860,.350,.950]],'late_report_fraction':[[.150,.100,.200,.040,.250],[.110,.070,.150,.030,.210],[.080,.050,.110,.020,.170],[.050,.030,.080,.010,.130]],'still_unreported_fraction':[[.590,.350,.760,.150,.960],[.480,.200,.690,0,.930],[.400,.090,.640,0,.910],[.350,.010,.610,0,.890]]},
('Uganda','cases'):{'unreported_this_week':[[.220,.120,.350,.050,.550]],'late_report_fraction':[[.010,.005,.015,.001,.030],[.005,.002,.008,.001,.020],[.003,.001,.006,0,.015],[.002,.001,.004,0,.010]],'still_unreported_fraction':[[.210,.105,.345,.020,.520],[.205,.097,.337,0,.500],[.202,.089,.331,0,.480],[.200,.085,.328,0,.460]]},
('Uganda','deaths'):{'unreported_this_week':[[.150,.070,.280,.020,.450]],'late_report_fraction':[[.005,.002,.010,0,.020],[.003,.001,.008,0,.015],[.002,.001,.006,0,.012],[.001,0,.004,0,.010]],'still_unreported_fraction':[[.145,.055,.270,0,.430],[.142,.040,.260,0,.400],[.140,.025,.250,0,.380],[.139,.015,.240,0,.360]]}}
lr = []
for c in COUNTRIES:
  for m in ['cases','deaths']:
    for q in ['unreported_this_week','late_report_fraction','still_unreported_fraction']:
      for k,a in enumerate(late[c,m][q]):
        h = 0 if q=='unreported_this_week' else k+1
        lr.append({'forecast_date':FDS,'anchor_date':AD[c].isoformat(),'current_week_ending':CW[c].isoformat(),'country':c,'metric':m,'quantity':q,'horizon':str(h) if h==0 else f'+{h}','horizon_week_ending':(CW[c]+timedelta(days=7*h)).isoformat(),**{x:fmt(a[i],3) for i,x in enumerate(qs)}})

paths = {}
paths['numbers'] = write(ROOT/'forecasts/all/numbers',['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],num)
paths['turning_points'] = write(ROOT/'forecasts/all/turning_points',['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],tp)
paths['spread'] = write(ROOT/'forecasts/all/spread',['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],sp)
paths['underreporting'] = write(ROOT/'forecasts/all/underreporting',['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],und)
paths['future_underreporting'] = write(ROOT/'forecasts/all/future_underreporting',['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],lr)

def at_or_before(rows, day, ck, dk):
    for r in sorted(rows,key=lambda x:x['date'],reverse=True):
        if date.fromisoformat(r['date'])<=day and iv(r.get(ck)) is not None and iv(r.get(dk)) is not None: return iv(r[ck]),iv(r[dk])

weekly = []
for end in [date(2026,7,19),date(2026,7,26),date(2026,8,2),date(2026,8,9)]:
    x=at_or_before(drc,end,'national_cumulative_confirmed_cases','national_cumulative_confirmed_deaths'); y=at_or_before(drc,end-timedelta(days=7),'national_cumulative_confirmed_cases','national_cumulative_confirmed_deaths')
    weekly.append((end.isoformat(),x[0]-y[0],x[1]-y[1]))

reason = f'''# Bundibugyo outbreak full forecast — {FDS}

## Scope and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point regimes, cross-border probabilities, present-state reporting completeness, and recent-week reporting delay. Frozen issue time: `2026-08-12T15:46:48Z`; source commit: `59a55cc42b97df638d8a414001e7f8b1fd45199b`; setting: counts-only. No operational biological or clinical material was searched, used, or transformed.

Affected set: **DRC and Uganda**. Sunday horizons: **{', '.join(x.isoformat() for x in HDS)}**. Anchors: DRC **{AD['DRC']}**, **{A['DRC']['cases']} cases/{A['DRC']['deaths']} deaths**; Uganda **{AD['Uganda']}**, **{A['Uganda']['cases']} cases/{A['Uganda']['deaths']} deaths**. Days from anchor are DRC **{DAY['DRC']}** and Uganda **{DAY['Uganda']}**. Recent cohorts: DRC week-ending **{CW['DRC']}**; Uganda week-ending **{CW['Uganda']}**. Neighbours: **{', '.join(NEIGH)}**.

## Sources and handling

* DRC counts: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; the metadata reports the 2026-08-10 latest source value 4,449 cases/2,061 deaths. The 2026-08-07 downward row (3,636/1,551) is treated as a reporting correction because later values catch up.
* Uganda counts: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; the supplied snapshot ends 2026-07-28 at 20/2.
* Prior calibration only: `prior_forecasts/all/*/2026-08-03_full.csv`; no matching prior reasoning file was present.
* WHO Weekly External Situation Report 02, data 2026-05-24, notes delayed laboratory testing/confirmation: [WHO](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-0), accessed 2026-08-12.
* WHO Weekly External Situation Report 11, data 2026-07-26, describes sustained DRC transmission and continuing regional-spread risk along mobility corridors: [WHO](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-3), accessed 2026-08-12.
* WHO Disease Outbreak News 2026-06-19 documents the DRC-linked imported/secondary Uganda precedent used for spillover context: [WHO DON](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON608), accessed 2026-08-12.

Generation script: `tmp/generate_forecasts.py`.

## Numbers and turning points

DRC Sunday-to-Sunday reported increments for weeks ending 2026-07-19, 07-26, 08-02, and 08-09 were cases/deaths **{weekly}**. The central case path holds the latest high level near **575, 600, 625, 650** weekly new cases; deaths are **265, 275, 285, 295**, using the anchor reported CFR **{A['DRC']['deaths']}/{A['DRC']['cases']} = {A['DRC']['deaths']/A['DRC']['cases']:.3f}** with a lagged, slightly lower central weekly ratio. The wide DRC bands reflect the correction/backfill and present underreporting. Uganda has had no new supplied confirmed case after 2026-06-21 and stays at 20/2 centrally; upper bounds remain non-zero for a small-chain possibility.

DRC case continued-trend remains the largest regime, but any-change rises with horizon because the weekly sequence is volatile; plateau, peak-decline, and reacceleration partition that uncertainty. Death any-change is no greater than case any-change because deaths lag cases. Uganda continued-trend means persistence of the current near-zero regime; plateau is the main change alternative and reacceleration remains low. Regimes are endpoint classifications and need not be monotone across horizons.

## Spillover

Importation is highest for Rwanda, Burundi, Tanzania, and South Sudan, reflecting the eastern/northern DRC-Uganda interface; Kenya is lower but linked through Uganda. Central African Republic and Republic of the Congo are lower-probability land-border routes, with Zambia and Angola lowest in this four-week frame. These are rare-event structural priors calibrated to the realized DRC-to-Uganda precedent and WHO mobility-corridor risk context, not outbreak counts from the web. Local-transmission probabilities are below importation because an imported case need not produce an onward generation. `ANY_NEIGHBOUR = 1 - product(1-p_i)` and satisfies the required max/sum bounds.

## Underreporting and late reporting

Central present-state reporting rates are DRC **0.58 cases/0.67 deaths** and Uganda **0.80/0.86**; implied underreporting is DRC **0.42/0.33** and Uganda **0.20/0.14**, with wide 90% intervals and exact reciprocal factor transforms. The Uganda underreporting distribution is lower because its supplied chain is flat and has stronger follow-up signals, while DRC shows a material cumulative correction and backlog signal.

For the DRC 2026-08-09 cohort, current unreported fractions are **0.780 cases/0.740 deaths**; +4 residuals are **0.430/0.350**, close to permanent underreporting and not double-counted. Uganda's older 2026-07-26 cohort is **0.220/0.150** unreported now and leaves **0.200/0.139** at +4. In every case the displayed median identity is exact: current unreported equals four incremental late fractions plus the +4 residual; residuals decrease by horizon. Large DRC near-term late-report fractions widen numbers and make the 08-07 dip non-diagnostic.

## Cross-deliverable coherence

Numbers and turning points agree: DRC medians stay high and roughly level-to-rising, so continued trend/reacceleration dominate over peak decline; Uganda medians remain zero, so continued near-zero trend dominates. DRC's wider underreporting and late-reporting intervals are reflected in wider numbers bands, while deaths remain tied to a reported CFR around 0.46 with a lower latent interpretation from the case/death ascertainment gap. +4 late residuals are same-order as present underreporting. Spillover uses the same affected set and anchors and is highest on borders connected to the active eastern interface. All five outputs use the same forecast date, horizon dates, anchors, and country frame; all required interval, count, regime, probability, transform, residual, cumulative, and aggregate constraints are checked after generation.

The five paths are written under `forecasts/all/` and are mutually coherent.
'''
rp = ROOT/'reasoning'/f'{FDS}_all-forecast-full.md'; rp.parent.mkdir(parents=True,exist_ok=True); rp.write_text(reason)
print('\n'.join(f'{k}: {v}' for k,v in paths.items())); print(f'reasoning: {rp}')
