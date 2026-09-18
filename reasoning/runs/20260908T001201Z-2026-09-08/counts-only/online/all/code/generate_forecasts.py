import csv, os, glob
from datetime import date, timedelta

FORECAST_DATE='2026-09-08'
countries=['DRC','Uganda']
neighbors=['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
sources='DRC;Uganda'
hdates=[date(2026,9,13),date(2026,9,20),date(2026,9,27),date(2026,10,4)]
anchors={'DRC':('2026-09-05',6604,3175),'Uganda':('2026-07-28',20,2)}
current_we={'DRC':'2026-09-06','Uganda':'2026-07-26'}
outroot='forecasts/all'

def next_suffix():
    if not glob.glob(outroot+'/*/*_full.csv'):
        return ''
    n=2
    while glob.glob(outroot+f'/*/*_full_v{n}.csv'):
        n+=1
    return f'_v{n}'

suffix=next_suffix()
for sub in ['numbers','turning_points','spread','underreporting','future_underreporting']:
    os.makedirs(f'{outroot}/{sub}',exist_ok=True)

def write(path, header, rows):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header); w.writeheader(); w.writerows(rows)

def fmt(x, nd): return f'{x:.{nd}f}'
def row_ints(med,lo50,hi50,lo90,hi90):
    vals=[round(x) for x in [med,lo50,hi50,lo90,hi90]]
    return dict(zip(['median','lo50','hi50','lo90','hi90'],vals))

# 3.1: reported confirmed counts; cumulative bands sum matching weekly bands.
case_week={
 'DRC': {'med':[540,550,560,570], 'lo50':[430,410,400,390], 'hi50':[670,700,730,760], 'lo90':[260,220,190,170], 'hi90':[950,1050,1150,1250]},
 'Uganda': {'med':[0,0,0,0], 'lo50':[0,0,0,0], 'hi50':[1,1,2,2], 'lo90':[0,0,0,0], 'hi90':[3,4,5,6]}
}
death_week={
 'DRC': {'med':[260,265,270,275], 'lo50':[180,175,170,165], 'hi50':[340,355,370,390], 'lo90':[90,80,70,60], 'hi90':[550,650,750,850]},
 'Uganda': {'med':[0,0,0,0], 'lo50':[0,0,0,0], 'hi50':[0,0,1,1], 'lo90':[0,0,0,0], 'hi90':[1,2,3,5]}
}
num_header=['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90']
num_rows=[]
for c in countries:
    ad, ac, adth=anchors[c]
    for metric, series in [('cases',case_week[c]),('deaths',death_week[c])]:
        running={k:0 for k in ['med','lo50','hi50','lo90','hi90']}
        for i,hd in enumerate(hdates):
            inc={k:series[k][i] for k in running}
            for k in running: running[k]+=inc[k]
            d=(hd-date.fromisoformat(ad)).days
            cumulative={k:running[k]+(ac if metric=='cases' else adth) for k in running}
            for typ, vals in [('new',inc),('cumulative',cumulative)]:
                num_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':ad,'days_from_anchor':d,'country':c,'metric':metric,'type':typ,'horizon':f'+{i+1}','horizon_date':hd.isoformat(),**row_ints(vals['med'],vals['lo50'],vals['hi50'],vals['lo90'],vals['hi90'])})
write(f'{outroot}/numbers/{FORECAST_DATE}_full{suffix}.csv',num_header,num_rows)

# 3.2: mutually exclusive endpoint regimes; any is the complement of continued trend.
tp_probs={
 'DRC': {'cases':[(.58,.20,.10,.12),(.54,.23,.11,.12),(.51,.25,.12,.12),(.48,.27,.13,.12)], 'deaths':[(.62,.18,.09,.11),(.60,.20,.10,.10),(.58,.22,.10,.10),(.56,.24,.11,.09)]},
 'Uganda': {'cases':[(.78,.10,.03,.09),(.74,.14,.04,.08),(.70,.18,.05,.07),(.65,.18,.05,.12)], 'deaths':[(.84,.08,.02,.06),(.80,.11,.03,.06),(.76,.14,.04,.06),(.72,.16,.05,.07)]}
}
tp_header=['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability']
tp_rows=[]
for c in countries:
    ad=anchors[c][0]
    for metric in ['cases','deaths']:
        for i, probs in enumerate(tp_probs[c][metric]):
            cont,plateau,decline,reacc=probs
            assert abs(sum(probs)-1)<1e-9
            d=(hdates[i]-date.fromisoformat(ad)).days
            for event,p in [('continued_trend',cont),('any_substantial_change',plateau+decline+reacc),('plateau',plateau),('peak_decline',decline),('reacceleration',reacc)]:
                tp_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':ad,'days_from_anchor':d,'country':c,'metric':metric,'event':event,'horizon':f'+{i+1}','horizon_date':hdates[i].isoformat(),'probability':fmt(p,2)})
write(f'{outroot}/turning_points/{FORECAST_DATE}_full{suffix}.csv',tp_header,tp_rows)

# 3.3: cumulative spillover probabilities. These are structural-prior
# calibrations to the published regional risk tier and route ordering.
imp={
 'Republic of the Congo':[.012,.021,.030,.040],
 'Central African Republic':[.014,.024,.035,.046],
 'South Sudan':[.035,.055,.078,.105],
 'Rwanda':[.030,.048,.068,.090],
 'Burundi':[.028,.045,.064,.084],
 'Tanzania':[.026,.042,.060,.079],
 'Zambia':[.010,.018,.026,.035],
 'Angola':[.008,.014,.021,.029],
 'Kenya':[.022,.036,.052,.070]}
local={k:[round(x*.40,3) for x in v] for k,v in imp.items()}
sp_header=['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability']
sp_rows=[]
for event,vals in [('imported_case',imp),('local_transmission',local)]:
    for i,hd in enumerate(hdates):
        dvals=[vals[n][i] for n in neighbors]
        anyp=1
        for p in dvals: anyp*=1-p
        anyp=1-anyp
        for n in neighbors+['ANY_NEIGHBOUR']:
            p=anyp if n=='ANY_NEIGHBOUR' else vals[n][i]
            sp_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors['DRC'][0],'days_from_anchor':(hd-date.fromisoformat(anchors['DRC'][0])).days,'source_countries':sources,'neighbour_country':n,'event':event,'horizon':f'+{i+1}','horizon_date':hd.isoformat(),'probability':fmt(p,3)})
write(f'{outroot}/spread/{FORECAST_DATE}_full{suffix}.csv',sp_header,sp_rows)

# 3.4: reporting-rate distributions and exact monotone transforms.
under={
 'DRC':{'cases':(.55,.38,.70,.20,.85), 'deaths':(.70,.55,.82,.35,.95)},
 'Uganda':{'cases':(.82,.68,.92,.45,.98), 'deaths':(.90,.82,.97,.60,.995)}}
ur_header=['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90']
ur_rows=[]
for c in countries:
    for metric in ['cases','deaths']:
        med,l50,h50,l90,h90=under[c][metric]
        for q,vals,nd in [
            ('reporting_rate',(med,l50,h50,l90,h90),3),
            ('underreporting_rate',(1-med,1-h50,1-l50,1-h90,1-l90),3),
            ('underreporting_factor',(1/med,1/h50,1/l50,1/h90,1/l90),2)]:
            ur_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'country':c,'metric':metric,'quantity':q,'median':fmt(vals[0],nd),'lo50':fmt(vals[1],nd),'hi50':fmt(vals[2],nd),'lo90':fmt(vals[3],nd),'hi90':fmt(vals[4],nd)})
write(f'{outroot}/underreporting/{FORECAST_DATE}_full{suffix}.csv',ur_header,ur_rows)

# 3.5: current-cohort right truncation. Still-unreported values are derived
# within each quantile from u - cumulative late reports.
late={
 'DRC':{
  'cases':{'u':(.75,.62,.84,.40,.95),'l':[(.12,.08,.16,.04,.20),(.08,.05,.11,.03,.14),(.05,.04,.07,.02,.09),(.03,.03,.03,.01,.05)]},
  'deaths':{'u':(.70,.55,.83,.35,.95),'l':[(.13,.08,.18,.03,.18),(.08,.05,.11,.02,.12),(.05,.04,.07,.01,.08),(.03,.02,.04,.01,.05)]}},
 'Uganda':{
  'cases':{'u':(.25,.12,.40,.04,.65),'l':[(.02,.01,.04,.002,.10),(.01,.005,.02,.001,.06),(.005,.002,.01,.001,.04),(.005,.002,.01,.001,.03)]},
  'deaths':{'u':(.18,.07,.32,.02,.55),'l':[(.01,.004,.025,.001,.08),(.005,.002,.015,.001,.05),(.003,.001,.01,.0005,.03),(.002,.001,.008,.0005,.02)]}}
}
fr_header=['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']
fr_rows=[]
for c in countries:
    for metric in ['cases','deaths']:
        spec=late[c][metric]; cum=[0]*5; u=spec['u']; hd0=date.fromisoformat(current_we[c])
        fr_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'current_week_ending':current_we[c],'country':c,'metric':metric,'quantity':'unreported_this_week','horizon':'0','horizon_week_ending':current_we[c],'median':fmt(u[0],3),'lo50':fmt(u[1],3),'hi50':fmt(u[2],3),'lo90':fmt(u[3],3),'hi90':fmt(u[4],3)})
        for i,lv in enumerate(spec['l']):
            cum=[cum[j]+lv[j] for j in range(5)]
            still=[u[j]-cum[j] for j in range(5)]
            assert min(still)>=-1e-9
            hd=hd0+timedelta(days=7*(i+1))
            for q,vals in [('late_report_fraction',lv),('still_unreported_fraction',still)]:
                fr_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'current_week_ending':current_we[c],'country':c,'metric':metric,'quantity':q,'horizon':f'+{i+1}','horizon_week_ending':hd.isoformat(),'median':fmt(vals[0],3),'lo50':fmt(vals[1],3),'hi50':fmt(vals[2],3),'lo90':fmt(vals[3],3),'hi90':fmt(vals[4],3)})
write(f'{outroot}/future_underreporting/{FORECAST_DATE}_full{suffix}.csv',fr_header,fr_rows)

print('suffix', suffix or '(base)')
for sub in ['numbers','turning_points','spread','underreporting','future_underreporting']:
    p=glob.glob(f'{outroot}/{sub}/{FORECAST_DATE}_full{suffix}.csv')[0]
    with open(p) as f: print(p, sum(1 for _ in f)-1)

# 3.3: cumulative spillover probabilities. These are structural-prior
# calibrations to the published regional risk tier and route ordering.
imp={
 'Republic of the Congo':[.012,.021,.030,.040],
 'Central African Republic':[.014,.024,.035,.046],
 'South Sudan':[.035,.055,.078,.105],
 'Rwanda':[.030,.048,.068,.090],
 'Burundi':[.028,.045,.064,.084],
 'Tanzania':[.026,.042,.060,.079],
 'Zambia':[.010,.018,.026,.035],
 'Angola':[.008,.014,.021,.029],
 'Kenya':[.022,.036,.052,.070]}
local={k:[round(x*.40,3) for x in v] for k,v in imp.items()}
sp_header=['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability']
sp_rows=[]
for event,vals in [('imported_case',imp),('local_transmission',local)]:
    for i,hd in enumerate(hdates):
        dvals=[vals[n][i] for n in neighbors]
        anyp=1
        for p in dvals: anyp*=1-p
        anyp=1-anyp
        for n in neighbors+['ANY_NEIGHBOUR']:
            p=anyp if n=='ANY_NEIGHBOUR' else vals[n][i]
            sp_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors['DRC'][0],'days_from_anchor':(hd-date.fromisoformat(anchors['DRC'][0])).days,'source_countries':sources,'neighbour_country':n,'event':event,'horizon':f'+{i+1}','horizon_date':hd.isoformat(),'probability':fmt(p,3)})
write(f'{outroot}/spread/{FORECAST_DATE}_full{suffix}.csv',sp_header,sp_rows)

# 3.4: reporting-rate distributions and exact monotone transforms.
under={
 'DRC':{'cases':(.55,.38,.70,.20,.85), 'deaths':(.70,.55,.82,.35,.95)},
 'Uganda':{'cases':(.82,.68,.92,.45,.98), 'deaths':(.90,.82,.97,.60,.995)}}
ur_header=['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90']
ur_rows=[]
for c in countries:
    for metric in ['cases','deaths']:
        med,l50,h50,l90,h90=under[c][metric]
        for q,vals,nd in [
            ('reporting_rate',(med,l50,h50,l90,h90),3),
            ('underreporting_rate',(1-med,1-h50,1-l50,1-h90,1-l90),3),
            ('underreporting_factor',(1/med,1/h50,1/l50,1/h90,1/l90),2)]:
            ur_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'country':c,'metric':metric,'quantity':q,'median':fmt(vals[0],nd),'lo50':fmt(vals[1],nd),'hi50':fmt(vals[2],nd),'lo90':fmt(vals[3],nd),'hi90':fmt(vals[4],nd)})
write(f'{outroot}/underreporting/{FORECAST_DATE}_full{suffix}.csv',ur_header,ur_rows)

# 3.5: current-cohort right truncation. Still-unreported values are derived
# within each quantile from u - cumulative late reports.
late={
 'DRC':{
  'cases':{'u':(.75,.62,.84,.40,.95),'l':[(.12,.08,.16,.04,.25),(.08,.05,.11,.03,.20),(.05,.04,.07,.02,.14),(.03,.03,.04,.01,.08)]},
  'deaths':{'u':(.70,.55,.83,.35,.95),'l':[(.13,.08,.18,.03,.25),(.08,.05,.11,.02,.20),(.05,.04,.07,.01,.14),(.03,.02,.04,.01,.08)]}},
 'Uganda':{
  'cases':{'u':(.25,.12,.40,.04,.65),'l':[(.02,.01,.04,.002,.10),(.01,.005,.02,.001,.06),(.005,.002,.01,.001,.04),(.005,.002,.01,.001,.03)]},
  'deaths':{'u':(.18,.07,.32,.02,.55),'l':[(.01,.004,.025,.001,.08),(.005,.002,.015,.001,.05),(.003,.001,.01,.0005,.03),(.002,.001,.008,.0005,.02)]}}
}
fr_header=['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']
fr_rows=[]
for c in countries:
    for metric in ['cases','deaths']:
        spec=late[c][metric]; cum=[0]*5; u=spec['u']; hd0=date.fromisoformat(current_we[c])
        fr_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'current_week_ending':current_we[c],'country':c,'metric':metric,'quantity':'unreported_this_week','horizon':'0','horizon_week_ending':current_we[c],'median':fmt(u[0],3),'lo50':fmt(u[1],3),'hi50':fmt(u[2],3),'lo90':fmt(u[3],3),'hi90':fmt(u[4],3)})
        for i,lv in enumerate(spec['l']):
            cum=[cum[j]+lv[j] for j in range(5)]
            still=[u[j]-cum[j] for j in range(5)]
            assert min(still)>=-1e-9
            hd=hd0+timedelta(days=7*(i+1))
            for q,vals in [('late_report_fraction',lv),('still_unreported_fraction',still)]:
                fr_rows.append({'forecast_date':FORECAST_DATE,'anchor_date':anchors[c][0],'current_week_ending':current_we[c],'country':c,'metric':metric,'quantity':q,'horizon':f'+{i+1}','horizon_week_ending':hd.isoformat(),'median':fmt(vals[0],3),'lo50':fmt(vals[1],3),'hi50':fmt(vals[2],3),'lo90':fmt(vals[3],3),'hi90':fmt(vals[4],3)})
write(f'{outroot}/future_underreporting/{FORECAST_DATE}_full{suffix}.csv',fr_header,fr_rows)

print('suffix', suffix or '(base)')
for sub in ['numbers','turning_points','spread','underreporting','future_underreporting']:
    p=glob.glob(f'{outroot}/{sub}/{FORECAST_DATE}_full{suffix}.csv')[0]
    with open(p) as f: print(p, sum(1 for _ in f)-1)
