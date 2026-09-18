import csv
import datetime as dt
import math
from pathlib import Path


ROOT = Path('/work')
FORECAST_DATE = dt.date(2026, 9, 8)
CURRENT_WEEK_ENDING = dt.date(2026, 9, 6)
HORIZON_DATES = [dt.date(2026, 9, 13), dt.date(2026, 9, 20), dt.date(2026, 9, 27), dt.date(2026, 10, 4)]
HORIZONS = ['+1', '+2', '+3', '+4']
COUNTRIES = ['DRC', 'Uganda']
NEIGHBOURS = [
    'Republic of the Congo', 'Central African Republic', 'South Sudan',
    'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya'
]


def read_csv(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f))


def date(s):
    return dt.date.fromisoformat(s)


def qrow(values, digits=0):
    return [round(float(x), digits) for x in values]


def fmt(x, digits):
    return f'{x:.{digits}f}'


def get_anchors():
    drc = read_csv(ROOT / 'data/processed/DRC_numerical_data_daily.csv')
    drc = sorted(drc, key=lambda r: r['date'])
    d = drc[-1]
    ug = read_csv(ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv')
    ug = sorted(ug, key=lambda r: r['date'])[-1]
    anchors = {
        'DRC': (date(d['date']), int(d['national_cumulative_confirmed_cases']), int(d['national_cumulative_confirmed_deaths'])),
        'Uganda': (date(ug['date']), int(ug['cumulative_confirmed_cases']), int(ug['cumulative_deaths'])),
    }
    assert anchors == {
        'DRC': (dt.date(2026, 9, 5), 6604, 3175),
        'Uganda': (dt.date(2026, 7, 28), 20, 2),
    }
    return anchors


ANCHORS = get_anchors()
SOURCE_ANCHOR_DATE = ANCHORS['DRC'][0]


def frame(country, horizon_index):
    anchor = ANCHORS[country][0]
    return [FORECAST_DATE.isoformat(), anchor.isoformat(), (HORIZON_DATES[horizon_index] - anchor).days,
            HORIZONS[horizon_index], HORIZON_DATES[horizon_index].isoformat()]


def choose_suffix():
    base = ROOT / 'forecasts/all/numbers/2026-09-08_full.csv'
    if not base.exists():
        return ''
    n = 2
    while (ROOT / f'forecasts/all/numbers/2026-09-08_full_v{n}.csv').exists():
        n += 1
    return f'_v{n}'


SUFFIX = choose_suffix()


def write_csv(relative, header, rows):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return path


def numbers():
    header = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90']
    paths = {}
    # Reported-confirmed weekly increments. DRC central path is a cautious plateau/decline;
    # Uganda is a contained, zero-median chain with protected upper tails.
    specs = {
        'DRC': {
            'cases': {
                'new': [[490,400,590,280,760],[480,370,600,230,820],[470,340,620,190,900],[460,310,650,160,980]],
                'cumulative': [[7094,7004,7194,6884,7364],[7574,7374,7794,7114,8184],[8044,7714,8414,7304,9084],[8504,8024,9064,7464,10064]],
            },
            'deaths': {
                'new': [[235,170,300,90,400],[230,165,300,80,420],[225,160,305,70,440],[220,155,310,60,460]],
                'cumulative': [[3410,3345,3475,3265,3575],[3640,3510,3775,3345,3995],[3865,3670,4080,3415,4435],[4085,3825,4390,3475,4895]],
            },
        },
        'Uganda': {
            'cases': {
                'new': [[0,0,1,0,2],[0,0,1,0,3],[0,0,1,0,3],[0,0,1,0,4]],
                'cumulative': [[20,20,21,20,22],[20,20,22,20,25],[20,20,23,20,28],[20,20,24,20,32]],
            },
            'deaths': {
                'new': [[0,0,1,0,1],[0,0,1,0,2],[0,0,1,0,3],[0,0,1,0,4]],
                'cumulative': [[2,2,3,2,3],[2,2,4,2,4],[2,2,5,2,5],[2,2,6,2,6]],
            },
        },
    }
    rows = []
    for country in COUNTRIES:
        for metric in ['cases', 'deaths']:
            for typ in ['new', 'cumulative']:
                for i, vals in enumerate(specs[country][metric][typ]):
                    f = frame(country, i)
                    rows.append(f[:3] + [country, metric, typ, f[3], f[4]] + [str(int(x)) for x in vals])
    # Exact cumulative-increment identity and nonnegative integer checks.
    for country in COUNTRIES:
        for metric, anchor_value in [('cases', ANCHORS[country][1]), ('deaths', ANCHORS[country][2])]:
            for i in range(4):
                cum = specs[country][metric]['cumulative'][i]
                assert cum[0] == anchor_value + sum(specs[country][metric]['new'][j][0] for j in range(i+1))
                for x in cum + specs[country][metric]['new'][i]:
                    assert x >= 0 and int(x) == x
    paths['numbers'] = write_csv(f'forecasts/all/numbers/2026-09-08_full{SUFFIX}.csv', header, rows)
    return paths['numbers']


def turning_points():
    header = ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability']
    regimes = ['continued_trend','plateau','peak_decline','reacceleration']
    specs = {
        'DRC': {
            'cases': [[.43,.24,.23,.10],[.36,.24,.29,.11],[.32,.22,.36,.10],[.34,.20,.37,.09]],
            'deaths': [[.52,.24,.16,.08],[.45,.25,.22,.08],[.41,.24,.28,.07],[.40,.23,.31,.06]],
        },
        'Uganda': {
            'cases': [[.82,.12,.03,.03],[.79,.14,.04,.03],[.81,.13,.03,.03],[.83,.11,.03,.03]],
            'deaths': [[.87,.08,.02,.03],[.85,.09,.03,.03],[.86,.08,.03,.03],[.88,.07,.02,.03]],
        },
    }
    rows = []
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            for i, vals in enumerate(specs[country][metric]):
                cont, plateau, peak, reacc = vals
                any_change = plateau + peak + reacc
                f = frame(country, i)
                event_values = {
                    'continued_trend': cont,
                    'any_substantial_change': any_change,
                    'plateau': plateau,
                    'peak_decline': peak,
                    'reacceleration': reacc,
                }
                assert abs(sum(vals)-1) < 1e-9
                assert abs(cont + any_change - 1) < 1e-9
                rows.extend([f[:3] + [country, metric, event, f[3], f[4], fmt(p,2)] for event,p in event_values.items()])
    # Death regime-change probability does not exceed the case probability at a horizon.
    for i in range(4):
        drc_case = sum(turning_value for turning_value in specs['DRC']['cases'][i][1:])
        drc_death = sum(turning_value for turning_value in specs['DRC']['deaths'][i][1:])
        ug_case = sum(turning_value for turning_value in specs['Uganda']['cases'][i][1:])
        ug_death = sum(turning_value for turning_value in specs['Uganda']['deaths'][i][1:])
        assert drc_death <= drc_case and ug_death <= ug_case
    paths = write_csv(f'forecasts/all/turning_points/2026-09-08_full{SUFFIX}.csv', header, rows)
    return paths


def spread():
    header = ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability']
    source_countries = 'DRC;Uganda'
    imported = {
        'Republic of the Congo': [.001,.002,.003,.005],
        'Central African Republic': [.002,.004,.007,.010],
        'South Sudan': [.006,.012,.019,.028],
        'Rwanda': [.005,.010,.016,.023],
        'Burundi': [.005,.010,.016,.022],
        'Tanzania': [.004,.008,.013,.018],
        'Zambia': [.001,.002,.003,.005],
        'Angola': [.001,.002,.003,.004],
        'Kenya': [.003,.006,.010,.015],
    }
    local = {
        'Republic of the Congo': [.001,.001,.002,.002],
        'Central African Republic': [.001,.002,.003,.004],
        'South Sudan': [.001,.003,.005,.007],
        'Rwanda': [.001,.002,.004,.005],
        'Burundi': [.001,.002,.004,.005],
        'Tanzania': [.001,.002,.003,.004],
        'Zambia': [.001,.001,.002,.002],
        'Angola': [.001,.001,.002,.002],
        'Kenya': [.001,.002,.003,.004],
    }
    rows = []
    any_by_event = {'imported_case': [], 'local_transmission': []}
    for i in range(4):
        f = [FORECAST_DATE.isoformat(), SOURCE_ANCHOR_DATE.isoformat(), (HORIZON_DATES[i]-SOURCE_ANCHOR_DATE).days, HORIZONS[i], HORIZON_DATES[i].isoformat()]
        for event, probs in [('imported_case', imported), ('local_transmission', local)]:
            for neighbour in NEIGHBOURS:
                rows.append(f[:3] + [source_countries, neighbour, event, f[3], f[4], fmt(probs[neighbour][i],3)])
            any_p = 1 - math.prod(1-p[i] for p in probs.values())
            any_by_event[event].append(any_p)
            rows.append(f[:3] + [source_countries, 'ANY_NEIGHBOUR', event, f[3], f[4], fmt(any_p,3)])
    for probs in [imported, local]:
        for i in range(4):
            vals = [p[i] for p in probs.values()]
            assert max(vals) <= any_by_event['imported_case' if probs is imported else 'local_transmission'][i] <= sum(vals)
        assert all(all(probs[n][i] <= probs[n][i+1] for i in range(3)) for n in NEIGHBOURS)
        key = 'imported_case' if probs is imported else 'local_transmission'
        assert all(any_by_event[key][i] <= any_by_event[key][i+1] for i in range(3))
    for neighbour in NEIGHBOURS:
        assert all(local[neighbour][i] <= imported[neighbour][i] for i in range(4))
    paths = write_csv(f'forecasts/all/spread/2026-09-08_full{SUFFIX}.csv', header, rows)
    return paths, any_by_event


def underreporting():
    header = ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90']
    # Rates are primary. Other quantities are exact quantile transforms of the same
    # distribution, with reversed quantiles where required.
    rate = {
        'DRC': {'cases':[.400,.300,.520,.160,.720], 'deaths':[.380,.280,.500,.180,.680]},
        'Uganda': {'cases':[.900,.840,.950,.650,.990], 'deaths':[.850,.700,.930,.450,.980]},
    }
    rows = []
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            med, lo50, hi50, lo90, hi90 = rate[country][metric]
            transforms = {
                'reporting_rate': [med,lo50,hi50,lo90,hi90],
                'underreporting_rate': [1-med,1-hi50,1-lo50,1-hi90,1-lo90],
                'underreporting_factor': [1/med,1/hi50,1/lo50,1/hi90,1/lo90],
            }
            for quantity, vals in transforms.items():
                digits = 3 if quantity != 'underreporting_factor' else 2
                row = [FORECAST_DATE.isoformat(), ANCHORS[country][0].isoformat(), country, metric, quantity]
                row += [fmt(vals[0],digits),fmt(vals[1],digits),fmt(vals[2],digits),fmt(vals[3],digits),fmt(vals[4],digits)]
                rows.append(row)
            assert all(0 < x <= 1 for x in [med,lo50,hi50,lo90,hi90])
    for row in rows:
        vals = list(map(float,row[5:]))
        assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
    # Permanent undercount is lower in Uganda than in DRC for both metrics.
    assert rate['Uganda']['cases'][0] > rate['DRC']['cases'][0]
    assert rate['Uganda']['deaths'][0] > rate['DRC']['deaths'][0]
    return write_csv(f'forecasts/all/underreporting/2026-09-08_full{SUFFIX}.csv', header, rows)


def future_underreporting():
    header = ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']
    # Each metric is represented by five coherent scenarios (q05, q25, median,
    # q75, q95). Residuals are computed from unreported_this_week minus all
    # incremental late reports, so the median identities are exact.
    scenarios = {
        'DRC': {
            'cases': {
                0: [.78,.68,.85,.60,.98],
                1: [.10,.06,.12,.05,.16],
                2: [.05,.03,.07,.03,.10],
                3: [.03,.02,.04,.02,.06],
                4: [.02,.01,.02,.01,.04],
            },
            'deaths': {
                0: [.82,.73,.89,.65,.99],
                1: [.10,.06,.12,.05,.15],
                2: [.05,.03,.07,.03,.10],
                3: [.03,.02,.04,.02,.06],
                4: [.02,.01,.02,.01,.04],
            },
        },
        'Uganda': {
            'cases': {
                0: [.13,.07,.20,.04,.32],
                1: [.02,.01,.03,.005,.04],
                2: [.01,.005,.02,.002,.02],
                3: [0,0,.01,0,.01],
                4: [0,0,.005,0,.01],
            },
            'deaths': {
                0: [.18,.10,.28,.05,.45],
                1: [.02,.01,.03,.005,.05],
                2: [.01,.005,.02,.002,.03],
                3: [0,0,.01,0,.01],
                4: [0,0,.005,0,.01],
            },
        },
    }
    rows = []
    for country in COUNTRIES:
        for metric in ['cases','deaths']:
            q = scenarios[country][metric]
            residual_by_horizon = []
            for j in range(5):
                residual_by_horizon.append([q[0][i] - sum(q[k][i] for k in range(1,j+1)) for i in range(5)])
            for j in range(5):
                assert all(0 <= x <= 1 for x in residual_by_horizon[j])
                assert residual_by_horizon[j][3] <= residual_by_horizon[j][1] <= residual_by_horizon[j][0] <= residual_by_horizon[j][2] <= residual_by_horizon[j][4]
            for i in range(5):
                assert all(residual_by_horizon[j][i] >= residual_by_horizon[j+1][i] for j in range(4))
            # Rows are emitted in contract order: horizon 0, then each late
            # increment followed by its cumulative residual.
            a = ANCHORS[country][0].isoformat()
            for quantity, h in [('unreported_this_week',0)]:
                vals = q[0]
                rows.append([FORECAST_DATE.isoformat(),a,CURRENT_WEEK_ENDING.isoformat(),country,metric,quantity,'0',CURRENT_WEEK_ENDING.isoformat(),fmt(vals[0],3),fmt(vals[1],3),fmt(vals[2],3),fmt(vals[3],3),fmt(vals[4],3)])
            for j in range(1,5):
                vals = q[j]
                late = vals
                rows.append([FORECAST_DATE.isoformat(),a,CURRENT_WEEK_ENDING.isoformat(),country,metric,'late_report_fraction',HORIZONS[j-1],HORIZON_DATES[j-1].isoformat(),fmt(late[0],3),fmt(late[1],3),fmt(late[2],3),fmt(late[3],3),fmt(late[4],3)])
                rv = residual_by_horizon[j]
                rows.append([FORECAST_DATE.isoformat(),a,CURRENT_WEEK_ENDING.isoformat(),country,metric,'still_unreported_fraction',HORIZONS[j-1],HORIZON_DATES[j-1].isoformat(),fmt(rv[0],3),fmt(rv[1],3),fmt(rv[2],3),fmt(rv[3],3),fmt(rv[4],3)])
            # Median identity and monotone residual identity.
            assert abs(q[0][0] - sum(q[j][0] for j in range(1,5)) - residual_by_horizon[4][0]) < 1e-12
    return write_csv(f'forecasts/all/future_underreporting/2026-09-08_full{SUFFIX}.csv', header, rows)


def main():
    paths = [numbers(), turning_points()]
    spread_path, any_by_event = spread()
    paths.append(spread_path)
    paths.extend([underreporting(), future_underreporting()])
    print('\\n'.join(str(p) for p in paths))
    print('ANY imported:', [fmt(x,3) for x in any_by_event['imported_case']])
    print('ANY local:', [fmt(x,3) for x in any_by_event['local_transmission']])
    print('Anchors:', {k:(v[0].isoformat(),v[1],v[2]) for k,v in ANCHORS.items()})


if __name__ == '__main__':
    main()
