import csv
from datetime import date
from pathlib import Path
from math import prod

ROOT = Path('/work')
FD = '2026-08-03'
AD = '2026-08-01'
H_DATES = {1: '2026-08-09', 2: '2026-08-16', 3: '2026-08-23', 4: '2026-08-30'}
DAYS = {1: 8, 2: 15, 3: 22, 4: 29}
COUNTRIES = ['Democratic Republic of the Congo', 'Uganda']
ANCHOR = {
    'Democratic Republic of the Congo': {'cases': 3748, 'deaths': 1657},
    'Uganda': {'cases': 20, 'deaths': 2},
}

def outpath(section):
    p = ROOT / 'forecasts' / 'all' / section
    p.mkdir(parents=True, exist_ok=True)
    return p / f'{FD}_full.csv'

def write(path, fields, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def q(med, lo50, hi50, lo90, hi90):
    return {'median': med, 'lo50': lo50, 'hi50': hi50, 'lo90': lo90, 'hi90': hi90}

# Values are reported weekly incidence, not infection incidence. Cumulative
# uncertainty is calculated directly on the increment since the common anchor.
new = {
 'Democratic Republic of the Congo': {
  'cases': {1:q(560,470,665,340,820), 2:q(520,400,660,280,850), 3:q(490,350,660,210,900), 4:q(460,300,670,160,980)},
  'deaths': {1:q(245,205,290,145,355), 2:q(238,180,300,125,385), 3:q(224,160,305,95,415), 4:q(210,135,315,70,450)},
 },
 'Uganda': {
  'cases': {1:q(0,0,1,0,2), 2:q(0,0,1,0,3), 3:q(0,0,2,0,4), 4:q(0,0,2,0,5)},
  'deaths': {1:q(0,0,0,0,1), 2:q(0,0,1,0,1), 3:q(0,0,1,0,2), 4:q(0,0,1,0,2)},
 }
}
# Quantiles of the cumulative increment, chosen wider than individual weekly
# bands but never allowed to fall below the known anchor.
cum = {
 'Democratic Republic of the Congo': {
  'cases': {1:q(4308,4218,4413,4088,4568), 2:q(4828,4618,5078,4400,5350), 3:q(5318,4968,5738,4610,6250), 4:q(5778,5318,6448,4778,7238)},
  'deaths': {1:q(1902,1862,1947,1802,2012), 2:q(2140,2042,2242,1927,2392), 3:q(2364,2192,2557,2077,2807), 4:q(2574,2327,2832,2142,3257)},
 },
 'Uganda': {
  'cases': {1:q(20,20,21,20,22), 2:q(20,20,22,20,24), 3:q(20,20,23,20,26), 4:q(20,20,25,20,29)},
  'deaths': {1:q(2,2,2,2,3), 2:q(2,2,3,2,4), 3:q(2,2,3,2,5), 4:q(2,2,4,2,6)},
 }
}

def make_numbers():
    fields = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90']
    rows=[]
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            for typ, data in [('new',new[country][metric]),('cumulative',cum[country][metric])]:
                for h in range(1,5):
                    r={'forecast_date':FD,'anchor_date':AD,'days_from_anchor':DAYS[h], 'country':country,'metric':metric,'type':typ,'horizon':f'+{h}','horizon_date':H_DATES[h]}
                    r.update(data[h]); rows.append(r)
    write(outpath('numbers'), fields, rows)

# continued, plateau, decline, reacceleration. any is the sum of the final 3.
turn = {
 'Democratic Republic of the Congo': {
  'cases': {1:(.50,.20,.17,.13),2:(.39,.22,.24,.15),3:(.30,.23,.30,.17),4:(.22,.23,.35,.20)},
  'deaths':{1:(.54,.19,.16,.11),2:(.45,.21,.22,.12),3:(.36,.22,.28,.14),4:(.29,.22,.33,.16)},
 },
 'Uganda': {
  'cases': {1:(.54,.31,.04,.11),2:(.53,.29,.04,.14),3:(.51,.27,.04,.18),4:(.48,.24,.04,.24)},
  'deaths':{1:(.58,.29,.03,.10),2:(.57,.27,.03,.13),3:(.55,.25,.03,.17),4:(.51,.23,.03,.23)},
 }
}
def make_turning():
    fields=['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability']
    rows=[]
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            for h in range(1,5):
                con, pla, dec, rea = turn[country][metric][h]
                vals=[('continued_trend',con),('any_substantial_change',pla+dec+rea),('plateau',pla),('peak_decline',dec),('reacceleration',rea)]
                for event,p in vals:
                    rows.append({'forecast_date':FD,'anchor_date':AD,'days_from_anchor':DAYS[h],'country':country,'metric':metric,'event':event,'horizon':f'+{h}','horizon_date':H_DATES[h],'probability':f'{p:.2f}'})
    write(outpath('turning_points'),fields,rows)

SRC='Democratic Republic of the Congo;Uganda'
neighbour_import={
 'Republic of the Congo':[.018,.035,.055,.080], 'Central African Republic':[.030,.055,.090,.130],
 'South Sudan':[.120,.210,.310,.400], 'Rwanda':[.050,.100,.150,.220], 'Burundi':[.035,.070,.110,.160],
 'Tanzania':[.040,.080,.130,.190], 'Zambia':[.015,.030,.048,.070], 'Angola':[.012,.025,.040,.060], 'Kenya':[.060,.110,.170,.230]
}
neighbour_local={
 'Republic of the Congo':[.003,.007,.012,.020], 'Central African Republic':[.006,.013,.025,.040],
 'South Sudan':[.025,.050,.080,.120], 'Rwanda':[.010,.022,.038,.060], 'Burundi':[.007,.016,.028,.045],
 'Tanzania':[.008,.019,.033,.052], 'Zambia':[.003,.007,.012,.020], 'Angola':[.002,.005,.009,.015], 'Kenya':[.012,.027,.045,.070]
}
def make_spread():
    fields=['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability']
    rows=[]
    for event, vals in [('imported_case',neighbour_import),('local_transmission',neighbour_local)]:
        for country, ps in vals.items():
            for h,p in enumerate(ps,1):
                rows.append({'forecast_date':FD,'anchor_date':AD,'days_from_anchor':DAYS[h],'source_countries':SRC,'neighbour_country':country,'event':event,'horizon':f'+{h}','horizon_date':H_DATES[h],'probability':f'{p:.3f}'})
        for h in range(1,5):
            anyp=1-prod(1-v[h-1] for v in vals.values())
            rows.append({'forecast_date':FD,'anchor_date':AD,'days_from_anchor':DAYS[h],'source_countries':SRC,'neighbour_country':'ANY_NEIGHBOUR','event':event,'horizon':f'+{h}','horizon_date':H_DATES[h],'probability':f'{anyp:.3f}'})
    write(outpath('spread'),fields,rows)

# Quantiles use the same underlying reporting-rate distributions: rate values
# are ordered [lo90, lo50, median, hi50, hi90] for the rate, transformed rather
# than independently elicited for its complement and inverse.
rates={
 'Democratic Republic of the Congo': {
  'cases':[.12,.22,.30,.40,.58], 'deaths':[.18,.30,.40,.52,.70]},
 'Uganda': {'cases':[.40,.60,.75,.87,.95], 'deaths':[.48,.68,.80,.90,.97]}
}
def qrow(vals, decimals):
    # Values are in ascending probability order for reporting rate: p05,p25,p50,p75,p95.
    return [f'{x:.{decimals}f}' for x in (vals[2], vals[1], vals[3], vals[0], vals[4])]
def make_under():
    fields=['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90']
    rows=[]
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            r=rates[country][metric]
            quantities=[('reporting_rate',r,3),('underreporting_rate',[1-x for x in r[::-1]],3),('underreporting_factor',[1/x for x in r[::-1]],2)]
            for name,vals,dec in quantities:
                med,lo50,hi50,lo90,hi90=qrow(vals,dec)
                rows.append({'forecast_date':FD,'anchor_date':AD,'country':country,'metric':metric,'quantity':name,'median':med,'lo50':lo50,'hi50':hi50,'lo90':lo90,'hi90':hi90})
    write(outpath('underreporting'),fields,rows)

# Each vector is [lo90, lo50, median, hi50, hi90]. For every quantile column,
# u0 = sum(late 1..4) + residual 4 exactly; residuals are non-increasing.
late={
 'Democratic Republic of the Congo': {
  'cases': {'u':[.24,.34,.44,.56,.70], 'l1':[.07,.10,.13,.16,.20], 'l2':[.05,.07,.09,.12,.15], 'l3':[.03,.04,.06,.08,.10], 'l4':[.04,.05,.05,.05,.05]},
  'deaths':{'u':[.18,.28,.38,.50,.63], 'l1':[.05,.08,.11,.14,.18], 'l2':[.04,.06,.08,.11,.14], 'l3':[.02,.04,.05,.07,.09], 'l4':[.03,.03,.04,.04,.04]},
 },
 'Uganda': {
  'cases': {'u':[.03,.07,.12,.20,.32], 'l1':[.01,.02,.04,.07,.10], 'l2':[.01,.02,.03,.05,.08], 'l3':[.00,.01,.02,.03,.05], 'l4':[.005,.01,.01,.02,.04]},
  'deaths':{'u':[.02,.05,.09,.15,.25], 'l1':[.005,.015,.025,.04,.06], 'l2':[.005,.01,.02,.03,.05], 'l3':[.00,.005,.01,.02,.03], 'l4':[.005,.005,.01,.01,.02]},
 }
}
def tofields(v):
    # vector p05,p25,p50,p75,p95 -> CSV median,p25,p75,p05,p95
    return {'median':f'{v[2]:.3f}','lo50':f'{v[1]:.3f}','hi50':f'{v[3]:.3f}','lo90':f'{v[0]:.3f}','hi90':f'{v[4]:.3f}'}
def make_late():
    fields=['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']
    rows=[]
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            d=late[country][metric]
            r={'forecast_date':FD,'anchor_date':AD,'current_week_ending':'2026-08-02','country':country,'metric':metric,'quantity':'unreported_this_week','horizon':'0','horizon_week_ending':'2026-08-02'}
            r.update(tofields(d['u'])); rows.append(r)
            residual=d['u'][:]
            for h in range(1,5):
                lv=d[f'l{h}']
                r={'forecast_date':FD,'anchor_date':AD,'current_week_ending':'2026-08-02','country':country,'metric':metric,'quantity':'late_report_fraction','horizon':f'+{h}','horizon_week_ending':H_DATES[h]}
                r.update(tofields(lv)); rows.append(r)
                residual=[round(a-b,6) for a,b in zip(residual,lv)]
                r={'forecast_date':FD,'anchor_date':AD,'current_week_ending':'2026-08-02','country':country,'metric':metric,'quantity':'still_unreported_fraction','horizon':f'+{h}','horizon_week_ending':H_DATES[h]}
                r.update(tofields(residual)); rows.append(r)
    write(outpath('future_underreporting'),fields,rows)

def check():
    # Count/schema and main numerical identities. Raises on a bad artifact.
    for sec, expected in [('numbers',32),('turning_points',80),('spread',80),('underreporting',12),('future_underreporting',36)]:
        p=outpath(sec)
        with p.open() as f: rows=list(csv.DictReader(f))
        assert len(rows)==expected, (sec,len(rows))
    for sec in ['numbers','underreporting','future_underreporting']:
        with outpath(sec).open() as f:
            for r in csv.DictReader(f):
                v=[float(r[x]) for x in ['lo90','lo50','median','hi50','hi90']]
                assert v==sorted(v), (sec,r,v)
    with outpath('turning_points').open() as f:
        rows=list(csv.DictReader(f))
    for c in COUNTRIES:
      for m in ['cases','deaths']:
       for h in range(1,5):
        z={r['event']:float(r['probability']) for r in rows if r['country']==c and r['metric']==m and r['horizon']==f'+{h}'}
        assert round(z['continued_trend']+z['any_substantial_change'],2)==1
        assert round(z['any_substantial_change'],2)==round(z['plateau']+z['peak_decline']+z['reacceleration'],2)
    for h in range(1,5):
      for c in COUNTRIES:
       z={r['metric']:float(r['probability']) for r in rows if r['country']==c and r['horizon']==f'+{h}' and r['event']=='any_substantial_change'}
       assert z['deaths'] <= z['cases']
    with outpath('spread').open() as f: rows=list(csv.DictReader(f))
    for ev in ['imported_case','local_transmission']:
      for h in range(1,5):
       vals=[float(r['probability']) for r in rows if r['event']==ev and r['horizon']==f'+{h}' and r['neighbour_country']!='ANY_NEIGHBOUR']
       anyp=float(next(r['probability'] for r in rows if r['event']==ev and r['horizon']==f'+{h}' and r['neighbour_country']=='ANY_NEIGHBOUR'))
       assert max(vals)<=anyp<=sum(vals)
    for h in range(1,5):
       for n in neighbour_import:
        imp=float(next(r['probability'] for r in rows if r['event']=='imported_case' and r['horizon']==f'+{h}' and r['neighbour_country']==n))
        loc=float(next(r['probability'] for r in rows if r['event']=='local_transmission' and r['horizon']==f'+{h}' and r['neighbour_country']==n))
        assert loc<=imp
    with outpath('future_underreporting').open() as f: rows=list(csv.DictReader(f))
    for c in COUNTRIES:
      for m in ['cases','deaths']:
       u=next(r for r in rows if r['country']==c and r['metric']==m and r['quantity']=='unreported_this_week')
       finals=next(r for r in rows if r['country']==c and r['metric']==m and r['quantity']=='still_unreported_fraction' and r['horizon']=='+4')
       for col in ['lo90','lo50','median','hi50','hi90']:
        l=sum(float(r[col]) for r in rows if r['country']==c and r['metric']==m and r['quantity']=='late_report_fraction')
        assert abs(float(u[col])-l-float(finals[col]))<.0011

make_numbers(); make_turning(); make_spread(); make_under(); make_late(); check()
print('generated and validated')
