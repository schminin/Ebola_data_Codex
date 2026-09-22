import csv
import math
from pathlib import Path


ROOT = Path('/work')
FORECAST_DATE = '2026-09-22'
ANCHOR_DATE = '2026-08-23'
CURRENT_WEEK = '2026-09-20'
HORIZON_DATES = ['2026-09-27', '2026-10-04', '2026-10-11', '2026-10-18']
DAYS_FROM_ANCHOR = [35, 42, 49, 56]
COUNTRIES = ['Democratic Republic of the Congo', 'Uganda']
NEIGHBOURS = [
    'Republic of the Congo', 'Central African Republic', 'South Sudan',
    'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya'
]
SOURCE_COUNTRIES = 'Democratic Republic of the Congo;Uganda'


def write_csv(relative, fieldnames, rows):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def fmt_count(value):
    return str(int(round(value)))


def fmt_rate(value):
    return f'{value:.3f}'


def fmt_factor(value):
    return f'{value:.2f}'


def make_numbers():
    specs = {
        'Democratic Republic of the Congo': {
            'cases': {'anchor': 5584, 'new': [640, 660, 680, 700],
                      'lo50': [460, 450, 440, 430], 'hi50': [820, 870, 930, 1000],
                      'lo90': [320, 300, 285, 270], 'hi90': [1050, 1200, 1360, 1520]},
            'deaths': {'anchor': 2680, 'new': [335, 345, 355, 365],
                       'lo50': [220, 215, 210, 205], 'hi50': [440, 470, 500, 540],
                       'lo90': [140, 130, 120, 115], 'hi90': [600, 670, 750, 840]},
        },
        'Uganda': {
            'cases': {'anchor': 20, 'new': [0, 1, 1, 2],
                      'lo50': [0, 0, 0, 0], 'hi50': [1, 2, 2, 3],
                      'lo90': [0, 0, 0, 0], 'hi90': [4, 5, 7, 9]},
            'deaths': {'anchor': 2, 'new': [0, 0, 1, 1],
                       'lo50': [0, 0, 0, 0], 'hi50': [1, 1, 2, 2],
                       'lo90': [0, 0, 0, 0], 'hi90': [2, 3, 4, 6]},
        },
    }
    rows = []
    fields = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric',
              'type', 'horizon', 'horizon_date', 'median', 'lo50', 'hi50', 'lo90', 'hi90']
    for country in COUNTRIES:
        for metric in ['cases', 'deaths']:
            spec = specs[country][metric]
            cumulative = {key: [] for key in ['new', 'lo50', 'hi50', 'lo90', 'hi90']}
            for key in cumulative:
                running = spec['anchor']
                for value in spec[key]:
                    running += value
                    cumulative[key].append(running)
            for i, horizon in enumerate(range(1, 5)):
                common = {'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                          'days_from_anchor': DAYS_FROM_ANCHOR[i], 'country': country,
                          'metric': metric, 'horizon': f'+{horizon}',
                          'horizon_date': HORIZON_DATES[i]}
                rows.append({**common, 'type': 'new',
                             'median': fmt_count(spec['new'][i]),
                             'lo50': fmt_count(spec['lo50'][i]), 'hi50': fmt_count(spec['hi50'][i]),
                             'lo90': fmt_count(spec['lo90'][i]), 'hi90': fmt_count(spec['hi90'][i])})
                rows.append({**common, 'type': 'cumulative',
                             'median': fmt_count(cumulative['new'][i]),
                             'lo50': fmt_count(cumulative['lo50'][i]), 'hi50': fmt_count(cumulative['hi50'][i]),
                             'lo90': fmt_count(cumulative['lo90'][i]), 'hi90': fmt_count(cumulative['hi90'][i])})
    write_csv('forecasts/all/numbers/2026-09-22_full.csv', fields, rows)


def make_turning_points():
    regimes = {
        'Democratic Republic of the Congo': {
            'cases': [
                (.47, .53, .16, .13, .24), (.43, .57, .18, .16, .23),
                (.40, .60, .20, .19, .21), (.37, .63, .21, .22, .20)],
            'deaths': [
                (.52, .48, .15, .14, .19), (.48, .52, .17, .16, .19),
                (.45, .55, .19, .18, .18), (.42, .58, .20, .20, .18)],
        },
        'Uganda': {
            'cases': [
                (.72, .28, .16, .03, .09), (.67, .33, .18, .03, .12),
                (.62, .38, .19, .04, .15), (.58, .42, .19, .05, .18)],
            'deaths': [
                (.77, .23, .15, .02, .06), (.72, .28, .17, .02, .09),
                (.68, .32, .18, .03, .11), (.64, .36, .18, .03, .15)],
        },
    }
    events = ['continued_trend', 'any_substantial_change', 'plateau', 'peak_decline', 'reacceleration']
    rows = []
    fields = ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric',
              'event', 'horizon', 'horizon_date', 'probability']
    for country in COUNTRIES:
        for metric in ['cases', 'deaths']:
            for i, values in enumerate(regimes[country][metric]):
                for event, value in zip(events, values):
                    rows.append({
                        'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                        'days_from_anchor': DAYS_FROM_ANCHOR[i], 'country': country,
                        'metric': metric, 'event': event, 'horizon': f'+{i + 1}',
                        'horizon_date': HORIZON_DATES[i], 'probability': f'{value:.2f}'
                    })
    write_csv('forecasts/all/turning_points/2026-09-22_full.csv', fields, rows)


def make_spread():
    imported = {
        'Republic of the Congo': [.25, .35, .45, .55],
        'Central African Republic': [.33, .45, .57, .67],
        'South Sudan': [.54, .68, .79, .86],
        'Rwanda': [.39, .51, .62, .72],
        'Burundi': [.27, .37, .47, .58],
        'Tanzania': [.36, .48, .59, .68],
        'Zambia': [.24, .34, .44, .56],
        'Angola': [.14, .20, .27, .38],
        'Kenya': [.46, .59, .70, .82],
    }
    local = {
        'Republic of the Congo': [.040, .062, .090, .120],
        'Central African Republic': [.110, .160, .220, .290],
        'South Sudan': [.290, .400, .510, .620],
        'Rwanda': [.190, .280, .370, .450],
        'Burundi': [.120, .180, .250, .320],
        'Tanzania': [.180, .260, .350, .440],
        'Zambia': [.100, .150, .210, .280],
        'Angola': [.050, .075, .105, .140],
        'Kenya': [.260, .360, .470, .560],
    }
    rows = []
    fields = ['forecast_date', 'anchor_date', 'days_from_anchor', 'source_countries',
              'neighbour_country', 'event', 'horizon', 'horizon_date', 'probability']
    for event, values in [('imported_case', imported), ('local_transmission', local)]:
        any_values = []
        for i in range(4):
            probs = [values[country][i] for country in NEIGHBOURS]
            any_values.append(1 - math.prod(1 - p for p in probs))
        for i, horizon in enumerate(range(1, 5)):
            for country in NEIGHBOURS:
                rows.append({
                    'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                    'days_from_anchor': DAYS_FROM_ANCHOR[i], 'source_countries': SOURCE_COUNTRIES,
                    'neighbour_country': country, 'event': event, 'horizon': f'+{horizon}',
                    'horizon_date': HORIZON_DATES[i], 'probability': f'{values[country][i]:.3f}'
                })
            rows.append({
                'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                'days_from_anchor': DAYS_FROM_ANCHOR[i], 'source_countries': SOURCE_COUNTRIES,
                'neighbour_country': 'ANY_NEIGHBOUR', 'event': event, 'horizon': f'+{horizon}',
                'horizon_date': HORIZON_DATES[i], 'probability': f'{any_values[i]:.3f}'
            })
    write_csv('forecasts/all/spread/2026-09-22_full.csv', fields, rows)


def make_underreporting():
    reporting = {
        ('Democratic Republic of the Congo', 'cases'): [.300, .200, .410, .110, .590],
        ('Democratic Republic of the Congo', 'deaths'): [.430, .300, .560, .180, .700],
        ('Uganda', 'cases'): [.820, .680, .900, .500, .965],
        ('Uganda', 'deaths'): [.860, .730, .930, .560, .975],
    }
    rows = []
    fields = ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity',
              'median', 'lo50', 'hi50', 'lo90', 'hi90']
    for (country, metric), q in reporting.items():
        labels = ['median', 'lo50', 'hi50', 'lo90', 'hi90']
        transforms = {
            'reporting_rate': q,
            'underreporting_rate': [1 - q[0], 1 - q[2], 1 - q[1], 1 - q[4], 1 - q[3]],
            'underreporting_factor': [1 / q[0], 1 / q[2], 1 / q[1], 1 / q[4], 1 / q[3]],
        }
        for quantity, values in transforms.items():
            formatter = fmt_factor if quantity == 'underreporting_factor' else fmt_rate
            rows.append({
                'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                'country': country, 'metric': metric, 'quantity': quantity,
                **{label: formatter(value) for label, value in zip(labels, values)}
            })
    write_csv('forecasts/all/underreporting/2026-09-22_full.csv', fields, rows)


def make_future_underreporting():
    # Each vector is [median, lo50, hi50, lo90, hi90]. Residuals are calculated
    # from the same quantile vectors so delay and residual rows remain coherent.
    specs = {
        ('Democratic Republic of the Congo', 'cases'): {
            'initial': [.460, .330, .590, .230, .720],
            'late': [[.130, .085, .175, .055, .225], [.100, .065, .135, .040, .180],
                     [.070, .045, .100, .025, .140], [.040, .025, .060, .015, .075]]},
        ('Democratic Republic of the Congo', 'deaths'): {
            'initial': [.400, .280, .510, .180, .640],
            'late': [[.110, .070, .160, .040, .200], [.085, .055, .120, .030, .170],
                     [.065, .040, .090, .020, .130], [.025, .020, .040, .010, .060]]},
        ('Uganda', 'cases'): {
            'initial': [.250, .150, .360, .070, .520],
            'late': [[.075, .045, .110, .015, .150], [.055, .030, .075, .010, .105],
                     [.040, .020, .055, .005, .080], [.025, .010, .040, .002, .050]]},
        ('Uganda', 'deaths'): {
            'initial': [.200, .110, .320, .045, .470],
            'late': [[.060, .035, .095, .010, .145], [.045, .025, .070, .007, .105],
                     [.030, .015, .050, .004, .075], [.020, .008, .035, .002, .055]]},
    }
    rows = []
    fields = ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric',
              'quantity', 'horizon', 'horizon_week_ending', 'median', 'lo50', 'hi50', 'lo90', 'hi90']
    for (country, metric), spec in specs.items():
        initial = spec['initial']
        rows.append({
            'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
            'current_week_ending': CURRENT_WEEK, 'country': country, 'metric': metric,
            'quantity': 'unreported_this_week', 'horizon': '0',
            'horizon_week_ending': CURRENT_WEEK,
            **{label: fmt_rate(value) for label, value in zip(['median', 'lo50', 'hi50', 'lo90', 'hi90'], initial)}
        })
        running = [0, 0, 0, 0, 0]
        for i, late in enumerate(spec['late']):
            running = [a + b for a, b in zip(running, late)]
            residual = [a - b for a, b in zip(initial, running)]
            for quantity, values in [('late_report_fraction', late), ('still_unreported_fraction', residual)]:
                rows.append({
                    'forecast_date': FORECAST_DATE, 'anchor_date': ANCHOR_DATE,
                    'current_week_ending': CURRENT_WEEK, 'country': country, 'metric': metric,
                    'quantity': quantity, 'horizon': f'+{i + 1}',
                    'horizon_week_ending': HORIZON_DATES[i],
                    **{label: fmt_rate(value) for label, value in zip(['median', 'lo50', 'hi50', 'lo90', 'hi90'], values)}
                })
    write_csv('forecasts/all/future_underreporting/2026-09-22_full.csv', fields, rows)


if __name__ == '__main__':
    make_numbers()
    make_turning_points()
    make_spread()
    make_underreporting()
    make_future_underreporting()
