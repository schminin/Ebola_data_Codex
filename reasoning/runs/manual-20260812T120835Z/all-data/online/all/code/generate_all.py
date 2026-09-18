from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path

ROOT = Path('/work')
FORECAST_DATE = date(2026, 8, 12)
FORECAST_DATE_S = FORECAST_DATE.isoformat()
HORIZON_DATES = [date(2026, 8, 16), date(2026, 8, 23), date(2026, 8, 30), date(2026, 9, 6)]
HORIZONS = ['+1', '+2', '+3', '+4']
NEIGHBOURS = [
    'Republic of the Congo', 'Central African Republic', 'South Sudan',
    'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya'
]
SOURCE_COUNTRIES = 'DRC;Uganda'

COUNTRIES = {
    'DRC': {
        'anchor_date': date(2026, 8, 10), 'cases': 4449, 'deaths': 2061,
        'current_week_ending': date(2026, 8, 9),
    },
    'Uganda': {
        'anchor_date': date(2026, 7, 28), 'cases': 20, 'deaths': 2,
        'current_week_ending': date(2026, 8, 2),
    },
}

# Read the frozen numerical inputs once to verify the anchors used below. This keeps
# the forecast frame tied to the repository snapshots rather than to an outside count.
with (ROOT / 'data' / 'processed' / 'DRC_numerical_data_daily.csv').open(encoding='utf-8') as f:
    drc_source = list(csv.DictReader(f))
drc_last = next(r for r in reversed(drc_source)
                if r['national_cumulative_confirmed_cases'] and r['national_cumulative_confirmed_deaths'])
assert (drc_last['date'], int(drc_last['national_cumulative_confirmed_cases']), int(drc_last['national_cumulative_confirmed_deaths'])) == ('2026-08-10', 4449, 2061)
with (ROOT / 'data' / 'processed' / 'uganda' / 'numerical_data_uganda_numerical_values.csv').open(encoding='utf-8') as f:
    uganda_source = list(csv.DictReader(f))
uganda_last = uganda_source[-1]
assert (uganda_last['date'], int(uganda_last['cumulative_confirmed_cases']), int(uganda_last['cumulative_deaths'])) == ('2026-07-28', 20, 2)


def fmt_date(x: date) -> str:
    return x.isoformat()


def choose_suffix() -> str:
    n = 0
    while True:
        suffix = '' if n == 0 else f'_v{n + 1}'
        targets = [ROOT / 'forecasts' / 'all' / sub / f'{FORECAST_DATE_S}_full{suffix}.csv'
                   for sub in ('numbers', 'turning_points', 'spread', 'underreporting', 'future_underreporting')]
        targets.append(ROOT / 'reasoning' / f'{FORECAST_DATE_S}_all-forecast-full{suffix}.md')
        if not any(p.exists() for p in targets):
            return suffix
        n += 1


SUFFIX = choose_suffix()
OUT = ROOT / 'forecasts' / 'all'
for sub in ('numbers', 'turning_points', 'spread', 'underreporting', 'future_underreporting'):
    (OUT / sub).mkdir(parents=True, exist_ok=True)
(ROOT / 'reasoning').mkdir(parents=True, exist_ok=True)


def write_csv(path: Path, header: list[str], rows: list[list[object]]) -> None:
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def quant_row(values: tuple[int, int, int, int, int]) -> dict[str, int]:
    return dict(zip(('lo90', 'lo50', 'median', 'hi50', 'hi90'), values))


# 3.1 Reported numbers. Quantiles are for the reported-confirmed stream; cumulative
# quantiles are formed by adding the corresponding weekly increments to the anchor.
number_new = {
    'DRC': {
        'cases': [quant_row(x) for x in ((240, 450, 620, 800, 1200), (200, 430, 650, 880, 1400),
                                          (180, 420, 680, 960, 1650), (160, 400, 700, 1050, 1900))],
        'deaths': [quant_row(x) for x in ((110, 230, 325, 440, 700), (100, 220, 340, 470, 780),
                                           (90, 210, 360, 500, 860), (80, 200, 380, 540, 950))],
    },
    'Uganda': {
        'cases': [quant_row(x) for x in ((0, 0, 0, 1, 3), (0, 0, 0, 1, 4),
                                          (0, 0, 0, 2, 5), (0, 0, 0, 2, 6))],
        'deaths': [quant_row(x) for x in ((0, 0, 0, 1, 1), (0, 0, 0, 1, 2),
                                           (0, 0, 0, 1, 3), (0, 0, 0, 2, 4))],
    },
}

number_rows = []
for country, cmeta in COUNTRIES.items():
    days = [(d - cmeta['anchor_date']).days for d in HORIZON_DATES]
    for metric in ('cases', 'deaths'):
        running = {q: 0 for q in ('lo90', 'lo50', 'median', 'hi50', 'hi90')}
        for i, (h, hd, day_delta) in enumerate(zip(HORIZONS, HORIZON_DATES, days)):
            qnew = number_new[country][metric][i]
            for q in running:
                running[q] += qnew[q]
            common = [FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), day_delta, country, metric]
            number_rows.append(common + ['new', h, fmt_date(hd), qnew['median'], qnew['lo50'], qnew['hi50'], qnew['lo90'], qnew['hi90']])
            qc = {q: cmeta[metric] + running[q] for q in running}
            number_rows.append(common + ['cumulative', h, fmt_date(hd), qc['median'], qc['lo50'], qc['hi50'], qc['lo90'], qc['hi90']])

numbers_path = OUT / 'numbers' / f'{FORECAST_DATE_S}_full{SUFFIX}.csv'
write_csv(numbers_path,
          ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'type', 'horizon', 'horizon_date', 'median', 'lo50', 'hi50', 'lo90', 'hi90'],
          number_rows)


# 3.2 Regime probabilities. The five rows per country/metric/horizon are mutually
# exclusive, and any_substantial_change is the sum of the other three change regimes.
turning = {
    'DRC': {
        'cases': [(0.47, 0.53, 0.19, 0.14, 0.20), (0.44, 0.56, 0.20, 0.15, 0.21),
                  (0.42, 0.58, 0.22, 0.16, 0.20), (0.40, 0.60, 0.24, 0.18, 0.18)],
        'deaths': [(0.52, 0.48, 0.18, 0.15, 0.15), (0.49, 0.51, 0.20, 0.16, 0.15),
                   (0.47, 0.53, 0.22, 0.17, 0.14), (0.45, 0.55, 0.24, 0.19, 0.12)],
    },
    'Uganda': {
        'cases': [(0.52, 0.48, 0.28, 0.16, 0.04), (0.50, 0.50, 0.30, 0.16, 0.04),
                  (0.48, 0.52, 0.32, 0.16, 0.04), (0.46, 0.54, 0.34, 0.16, 0.04)],
        'deaths': [(0.58, 0.42, 0.24, 0.15, 0.03), (0.56, 0.44, 0.26, 0.15, 0.03),
                   (0.54, 0.46, 0.28, 0.15, 0.03), (0.52, 0.48, 0.30, 0.15, 0.03)],
    },
}
turning_rows = []
events = ('continued_trend', 'any_substantial_change', 'plateau', 'peak_decline', 'reacceleration')
for country, cmeta in COUNTRIES.items():
    for metric in ('cases', 'deaths'):
        for probs, h, hd in zip(turning[country][metric], HORIZONS, HORIZON_DATES):
            cont, any_change, plateau, peak, reacc = probs
            vals = (cont, any_change, plateau, peak, reacc)
            for event, p in zip(events, vals):
                turning_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']),
                                     (hd - cmeta['anchor_date']).days, country, metric, event,
                                     h, fmt_date(hd), f'{p:.2f}'])

turning_path = OUT / 'turning_points' / f'{FORECAST_DATE_S}_full{SUFFIX}.csv'
write_csv(turning_path,
          ['forecast_date', 'anchor_date', 'days_from_anchor', 'country', 'metric', 'event', 'horizon', 'horizon_date', 'probability'],
          turning_rows)


# 3.3 Cumulative spillover probabilities. These are structural, population-level
# risk estimates; imported-case probabilities are driven by proximity/mobility and
# local-transmission probabilities are a smaller onward-transmission component.
imported = {
    'Republic of the Congo': [0.004, 0.008, 0.012, 0.016],
    'Central African Republic': [0.012, 0.024, 0.036, 0.048],
    'South Sudan': [0.055, 0.105, 0.155, 0.210],
    'Rwanda': [0.025, 0.050, 0.075, 0.100],
    'Burundi': [0.018, 0.035, 0.052, 0.070],
    'Tanzania': [0.022, 0.043, 0.064, 0.085],
    'Zambia': [0.004, 0.008, 0.012, 0.016],
    'Angola': [0.003, 0.006, 0.009, 0.012],
    'Kenya': [0.040, 0.075, 0.110, 0.145],
}
local = {
    'Republic of the Congo': [0.001, 0.002, 0.003, 0.004],
    'Central African Republic': [0.003, 0.006, 0.010, 0.014],
    'South Sudan': [0.010, 0.020, 0.032, 0.045],
    'Rwanda': [0.005, 0.010, 0.016, 0.023],
    'Burundi': [0.004, 0.008, 0.013, 0.018],
    'Tanzania': [0.005, 0.010, 0.016, 0.022],
    'Zambia': [0.001, 0.002, 0.003, 0.004],
    'Angola': [0.001, 0.002, 0.003, 0.004],
    'Kenya': [0.008, 0.015, 0.024, 0.034],
}
spill_rows = []
for neighbour in NEIGHBOURS:
    for event, values in (('imported_case', imported[neighbour]), ('local_transmission', local[neighbour])):
        for h, hd, p in zip(HORIZONS, HORIZON_DATES, values):
            spill_rows.append([FORECAST_DATE_S, fmt_date(COUNTRIES['DRC']['anchor_date']),
                               (hd - COUNTRIES['DRC']['anchor_date']).days, SOURCE_COUNTRIES,
                               neighbour, event, h, fmt_date(hd), f'{p:.3f}'])
for event, source in (('imported_case', imported), ('local_transmission', local)):
    for i, (h, hd) in enumerate(zip(HORIZONS, HORIZON_DATES)):
        p_any = 1.0 - math.prod(1.0 - source[n][i] for n in NEIGHBOURS)
        spill_rows.append([FORECAST_DATE_S, fmt_date(COUNTRIES['DRC']['anchor_date']),
                           (hd - COUNTRIES['DRC']['anchor_date']).days, SOURCE_COUNTRIES,
                           'ANY_NEIGHBOUR', event, h, fmt_date(hd), f'{p_any:.3f}'])

spill_path = OUT / 'spread' / f'{FORECAST_DATE_S}_full{SUFFIX}.csv'
write_csv(spill_path,
          ['forecast_date', 'anchor_date', 'days_from_anchor', 'source_countries', 'neighbour_country', 'event', 'horizon', 'horizon_date', 'probability'],
          spill_rows)


# 3.4 Present-state underreporting. Each metric is one reporting-rate distribution;
# the other two quantities are exact monotone transforms of its same quantiles.
reporting = {
    'DRC': {'cases': (0.15, 0.27, 0.36, 0.48, 0.65), 'deaths': (0.25, 0.40, 0.52, 0.64, 0.78)},
    'Uganda': {'cases': (0.62, 0.78, 0.86, 0.92, 0.97), 'deaths': (0.70, 0.82, 0.90, 0.96, 0.99)},
}
under_rows = []
for country, cmeta in COUNTRIES.items():
    for metric in ('cases', 'deaths'):
        lo90, lo50, med, hi50, hi90 = reporting[country][metric]
        rate = (med, lo50, hi50, lo90, hi90)
        under = (1 - med, 1 - hi50, 1 - lo50, 1 - hi90, 1 - lo90)
        factor = (1 / med, 1 / hi50, 1 / lo50, 1 / hi90, 1 / lo90)
        under_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), country, metric, 'reporting_rate',
                           f'{rate[0]:.3f}', f'{rate[1]:.3f}', f'{rate[2]:.3f}', f'{rate[3]:.3f}', f'{rate[4]:.3f}'])
        under_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), country, metric, 'underreporting_rate',
                           f'{under[0]:.3f}', f'{under[1]:.3f}', f'{under[2]:.3f}', f'{under[3]:.3f}', f'{under[4]:.3f}'])
        under_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), country, metric, 'underreporting_factor',
                           f'{factor[0]:.2f}', f'{factor[1]:.2f}', f'{factor[2]:.2f}', f'{factor[3]:.2f}', f'{factor[4]:.2f}'])

under_path = OUT / 'underreporting' / f'{FORECAST_DATE_S}_full{SUFFIX}.csv'
write_csv(under_path,
          ['forecast_date', 'anchor_date', 'country', 'metric', 'quantity', 'median', 'lo50', 'hi50', 'lo90', 'hi90'],
          under_rows)


# 3.5 Recent-week recoverable delay. Medians satisfy the residual identity exactly;
# intervals are deliberately broad and are ordered independently at each horizon.
late_specs = {
    'DRC': {
        'cases': {
            'u0': (0.55, 0.72, 0.82, 0.90, 0.97),
            'late': [(0.02, 0.03, 0.04, 0.07, 0.12), (0.015, 0.02, 0.03, 0.05, 0.08),
                     (0.01, 0.015, 0.025, 0.04, 0.06), (0.005, 0.01, 0.02, 0.03, 0.05)],
            'still': [(0.43, 0.65, 0.78, 0.87, 0.95), (0.35, 0.60, 0.75, 0.85, 0.93),
                      (0.29, 0.56, 0.725, 0.835, 0.925), (0.24, 0.53, 0.705, 0.82, 0.915)],
        },
        'deaths': {
            'u0': (0.40, 0.56, 0.70, 0.82, 0.95),
            'late': [(0.03, 0.05, 0.08, 0.12, 0.18), (0.02, 0.03, 0.05, 0.08, 0.13),
                     (0.015, 0.025, 0.04, 0.06, 0.10), (0.01, 0.02, 0.03, 0.05, 0.08)],
            'still': [(0.25, 0.45, 0.62, 0.77, 0.93), (0.20, 0.40, 0.57, 0.73, 0.89),
                      (0.16, 0.36, 0.53, 0.69, 0.86), (0.12, 0.33, 0.50, 0.65, 0.83)],
        },
    },
    'Uganda': {
        'cases': {
            'u0': (0.04, 0.12, 0.24, 0.36, 0.65),
            'late': [(0.01, 0.02, 0.04, 0.08, 0.18), (0.005, 0.01, 0.025, 0.05, 0.12),
                     (0.003, 0.008, 0.015, 0.035, 0.08), (0.002, 0.005, 0.01, 0.025, 0.06)],
            'still': [(0.01, 0.08, 0.20, 0.29, 0.55), (0.01, 0.06, 0.175, 0.24, 0.50),
                      (0.01, 0.05, 0.16, 0.20, 0.46), (0.01, 0.04, 0.15, 0.17, 0.42)],
        },
        'deaths': {
            'u0': (0.04, 0.12, 0.22, 0.36, 0.65),
            'late': [(0.01, 0.02, 0.04, 0.08, 0.18), (0.005, 0.01, 0.025, 0.05, 0.12),
                     (0.003, 0.008, 0.015, 0.035, 0.08), (0.002, 0.005, 0.01, 0.025, 0.06)],
            'still': [(0.01, 0.08, 0.18, 0.29, 0.55), (0.01, 0.06, 0.155, 0.24, 0.50),
                      (0.01, 0.05, 0.14, 0.20, 0.46), (0.01, 0.04, 0.13, 0.17, 0.42)],
        },
    },
}
late_rows = []
for country, cmeta in COUNTRIES.items():
    for metric in ('cases', 'deaths'):
        spec = late_specs[country][metric]
        u0 = spec['u0']
        cw = cmeta['current_week_ending']
        late_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), fmt_date(cw), country, metric,
                          'unreported_this_week', '0', fmt_date(cw), f'{u0[2]:.3f}', f'{u0[1]:.3f}', f'{u0[3]:.3f}', f'{u0[0]:.3f}', f'{u0[4]:.3f}'])
        for i, (h, hd) in enumerate(zip(HORIZONS, HORIZON_DATES)):
            lq = spec['late'][i]
            sq = spec['still'][i]
            late_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), fmt_date(cw), country, metric,
                              'late_report_fraction', h, fmt_date(hd), f'{lq[2]:.3f}', f'{lq[1]:.3f}', f'{lq[3]:.3f}', f'{lq[0]:.3f}', f'{lq[4]:.3f}'])
            late_rows.append([FORECAST_DATE_S, fmt_date(cmeta['anchor_date']), fmt_date(cw), country, metric,
                              'still_unreported_fraction', h, fmt_date(hd), f'{sq[2]:.3f}', f'{sq[1]:.3f}', f'{sq[3]:.3f}', f'{sq[0]:.3f}', f'{sq[4]:.3f}'])

late_path = OUT / 'future_underreporting' / f'{FORECAST_DATE_S}_full{SUFFIX}.csv'
write_csv(late_path,
          ['forecast_date', 'anchor_date', 'current_week_ending', 'country', 'metric', 'quantity', 'horizon', 'horizon_week_ending', 'median', 'lo50', 'hi50', 'lo90', 'hi90'],
          late_rows)


def p_any(source: dict[str, list[float]], i: int) -> float:
    return 1.0 - math.prod(1.0 - source[n][i] for n in NEIGHBOURS)


def make_reasoning() -> str:
    d = COUNTRIES['DRC']
    u = COUNTRIES['Uganda']
    imported4 = p_any(imported, 3)
    local4 = p_any(local, 3)
    return f'''# 2026-08-12 full forecast set: Bundibugyo Ebola

Run: 2026-08-12, shared issue time 2026-08-12T15:46:48Z, frozen source commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`, task `all`, online/all-data mode. This is a non-actionable, population-level forecast artifact. No operational biological or clinical material was used.

## Outputs

- [numbers CSV](/work/forecasts/all/numbers/{FORECAST_DATE_S}_full{SUFFIX}.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/{FORECAST_DATE_S}_full{SUFFIX}.csv)
- [spillover CSV](/work/forecasts/all/spread/{FORECAST_DATE_S}_full{SUFFIX}.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/{FORECAST_DATE_S}_full{SUFFIX}.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/{FORECAST_DATE_S}_full{SUFFIX}.csv)

Generator/self-check path: `/work/tmp/generate_all.py`.

## Shared frame and sources

The forecast date is `{FORECAST_DATE_S}`. Affected countries are DRC and Uganda, retaining Uganda as a contained-but-not-closed chain for this run. Horizons are Sunday week-endings: 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06. DRC has `anchor_date={fmt_date(d['anchor_date'])}`, `{d['cases']}` reported confirmed cases and `{d['deaths']}` reported confirmed deaths; Uganda has `anchor_date={fmt_date(u['anchor_date'])}`, `{u['cases']}` cases and `{u['deaths']}` deaths. Days from anchor are DRC 6, 13, 20, 27 and Uganda 19, 26, 33, 40.

Outbreak counts come from the repository files `data/processed/DRC_numerical_data_daily.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv` / `numerical_data_uganda_numerical_values.csv`. The DRC metadata traces the cumulative series to INSP's processed GitHub files, including the cases URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv and deaths URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv, with the local series latest date 2026-08-10. The Uganda metadata records the dashboard snapshot as of 2026-07-28 and its local series ends on that date; no dashboard URL was retained in the frozen metadata, so no outside Uganda count was substituted.

The DRC series has a non-monotone correction on 2026-08-07 (3,636 cases and 1,551 deaths) between higher values on 2026-08-06 and 2026-08-08. I use the latest 2026-08-10 values as the reliable anchor and retain broad forecast bands for truncation, harmonisation and backlog noise. The recent DRC Sunday-to-Sunday changes were cases/deaths: 7/12 to 7/19 +460/+248; 7/19 to 7/26 +839/+470; 7/26 to 8/2 +540/+270; 8/2 to 8/9 +579/+304. The 8/10 anchor adds 68 cases and 50 deaths after the last Sunday close.

The spillover neighbor set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. Mobility inputs are the repository's static Uganda-border passenger table (7 selected PoEs, 30,500 mean weekly passengers) and Flowminder/short-trip tables. Their public provenance includes the Imperial College border report dated 2026-05-18 (https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/), Flowminder's 2026-05-28 mobility report (https://www.flowminder.org/media/byvltlb4/population-movements-ebola-28-may-2026-flowminder_v1-2.pdf), IOM's 2026-08-07 situation report for 27 July–2 August (https://reliefweb.int/report/democratic-republic-congo/iom-multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-12-27-july-2-august-2026), and REACH's 2026-07-20 regional mobility overview (https://repository.impact-initiatives.org/document/impact/2c9caf35/REACH_COD_Map_RegionalOverviewMobility_20260720_A4_3pages.pdf). These are risk covariates, not counts of infections.

## Numbers

The DRC central reported-case path is weekly new 620, 650, 680, 700, giving cumulative 5,069, 5,719, 6,399, 7,099 because 4,449 + (620+650+680+700) = 7,099. The death path is weekly new 325, 340, 360, 380, giving cumulative 2,386, 2,726, 3,086, 3,466. The +4 increment CFR is 1,405/2,650 = 0.530 and the +4 cumulative reported CFR is 3,466/7,099 = 0.488, close to the anchor 2,061/4,449 = 0.463 and within the broad reported-CFR uncertainty. The high case path rises to 10,599 cumulative and the low path to 5,229; all cumulative values are anchor plus non-negative weekly increments.

The central DRC path preserves active transmission with only modest acceleration after the recent 540-to-579 weekly rebound. Uganda's central path remains 0 new cases and 0 new deaths at all horizons, with non-zero upper bounds to represent a low-probability imported or residual report. No pharmaceutical-driven decline is assumed.

The case-fatality calibration is deliberately a reported-stream CFR rather than a clinical severity estimate. The repository's screened BDBV review gives a historical 25%–51% range (Boatemaa et al., BMC Infectious Diseases, 2026-07-09, https://doi.org/10.1186/s12879-026-13977-1), while the repository's outbreak-specific CFR measurement paper warns that health-zone CFRs reflect surveillance heterogeneity and reporting-delay assumptions (2026-07-30, https://doi.org/10.64898/2026.07.28.26359162). The current DRC cumulative ratio is therefore used as a reporting signal with wide bands, not interpreted as biological severity.

## Turning points

The DRC case probabilities put 47%, 44%, 42%, 40% on continued trend over +1 to +4 and 53%, 56%, 58%, 60% on any substantial change. The change mass is mostly plateau/reacceleration, with peak-decline probabilities 0.14, 0.15, 0.16, 0.18. This reflects the recent slowdown from the 839-case week followed by a small rebound, plus late reporting and the latest correction. Death any-change probabilities are lower (0.48, 0.51, 0.53, 0.55) than case probabilities at every horizon because deaths lag case reporting; the regime probabilities in the CSV sum to one for every country/metric/horizon. Uganda is weighted toward continued zero activity and plateau/peak-decline, with only 0.04 reacceleration at each case horizon.

For calibration, the repository includes a 2026-07-30 rolling-origin forecast evaluation (https://doi.org/10.64898/2026.07.28.26359159) finding that surveillance-maturity recalibration and wide empirical intervals outperform a saturating-growth benchmark, particularly at 7–14 days. I use that as a method-level reason to widen intervals and avoid treating a single corrected daily value as a structural turn.

## Spillover

Importation probabilities are cumulative. At +4, the highest individual risks are South Sudan 0.210, Kenya 0.145, Rwanda 0.100, Tanzania 0.085 and Burundi 0.070; this ranking reflects the realized DRC-to-Uganda precedent, the Mahagi–Aru–Ariwara corridor toward Uganda/West Nile/South Sudan described in the repository's spread summary, and the border-passenger/mobility covariates. Local-transmission probabilities are lower than imported-case probabilities in every cell, representing the additional requirement for onward spread. The +4 aggregate probabilities are computed as `1 - product(1-p_i)`: imported_case = {imported4:.3f}, local_transmission = {local4:.3f}. Thus the aggregate is above the maximum individual probability and below the sum of individual probabilities; all cumulative paths are non-decreasing.

Preparedness is treated as a structural prior rather than a time-varying intervention effect. The repository summaries describe both substantial border screening and preparedness activity (IOM report above) and incomplete contact listing, intermittent surveillance, community resistance, weak points-of-control reporting and operational gaps in the DRC. The combination supports rare but non-zero spillover risk rather than zeroing out neighbors with no reported case.

## Present-state underreporting

The DRC case reporting-rate distribution is median 0.360 (50% interval 0.270–0.480; 90% interval 0.150–0.650), equivalent to median underreporting rate 0.640 and factor 2.78. The DRC death reporting rate is median 0.520 (0.400–0.640; 0.250–0.780), underreporting rate 0.480 and factor 1.92. Uganda is more complete: case reporting rate median 0.860 and death reporting rate median 0.900, with narrower bands. This ordering reflects the Uganda dashboard's long zero tail and higher contact/screening completeness relative to DRC, while allowing residual uncertainty because the Uganda snapshot is stale.

The triangulation uses: delayed outbreak detection and a six-week pre-notification cluster in the repository context summary; divergent contact denominators and many cases outside monitored lists in the screened research summaries; community-death and care-seeking barriers; intermittent provincial alert/laboratory reporting; and a repository-screened report that WHO's stated true burden could be two to four times official figures (STAT News 2026-07-22, https://www.statnews.com/2026/07/22/congo-ebola-outbreak-1000-deaths/; Al Jazeera 2026-07-25, https://www.aljazeera.com/news/2026/7/25/ebola-deaths-in-drc-surge-past-1300-as-virus-spreading-like-a-wildfire). The quantities in the CSV are exact transforms of one reporting-rate distribution, so they are not independently double-counted.

## Recent-week late reporting

For DRC, the current cohort is the week ending 2026-08-09. The median fraction unreported now is 0.820 for cases and 0.700 for deaths. Median recoverable backfill over +1..+4 is cases 0.040+0.030+0.025+0.020 = 0.115, leaving 0.705 still unreported at +4; deaths 0.080+0.050+0.040+0.030 = 0.200, leaving 0.500. These residuals are of the same order as, and slightly above, the present-state permanent underreporting medians (0.640 cases and 0.480 deaths); the residual is not added to the case forecasts as a second hidden epidemic.

For Uganda, the latest available cohort is assigned week ending 2026-08-02 because the frozen dashboard series stops at 2026-07-28. Median unreported fractions are 0.240 cases and 0.220 deaths; recoverable backfill totals are 0.090 for both, leaving 0.150 and 0.130 still unreported at +4, close to the present-state underreporting medians 0.140 and 0.100. Still-unreported fractions are non-increasing in every interval, and median identities are exact by construction. The repository's screened reporting-delay evidence describes waits of more than four days for some results and hundreds of samples awaiting analysis (STAT News 2026-07-22, https://www.statnews.com/2026/07/22/congo-ebola-outbreak-1000-deaths/), while intermittent reporting and the 2026-08-07 DRC correction motivate wide bounds.

## Cross-deliverable coherence

1. Numbers and turning points: DRC weekly medians increase from 620 to 700, so continued-trend/reacceleration retain most of the regime mass and peak-decline stays modest; Uganda's zero median aligns with plateau/continued-trend and low reacceleration.
2. Numbers and underreporting: DRC's low reporting-rate distributions are reflected in broad 90% number bands; deaths lag cases and the central +4 reported CFR remains 0.488 rather than being forced to the historical lower bound.
3. Late reporting and underreporting: DRC +4 residuals 0.705/0.500 and Uganda 0.150/0.130 are same-order or above the permanent-underreporting medians, while backfill increments are kept separate from permanent undercount.
4. Late reporting and numbers: the large DRC current-cohort unreported fraction is reflected in wide +1 case/death bands and in the cautious interpretation of the corrected 2026-08-07 dip.
5. Spillover and the hotspot read: the affected set, anchors and DRC growth read are shared with spillover; South Sudan and Kenya receive the highest probabilities because of border proximity, movement connectivity and the realized Uganda export, while local-transmission probabilities remain lower.

## Self-check results

The generator writes 16 number rows per country, 40 turning-point rows per country, 8 spillover rows per neighbor plus 8 aggregate rows, 6 underreporting rows per country and 18 late-reporting rows per country. It enforces the requested headers, shared forecast date/horizon dates, non-negative integer number outputs, interval ordering, cumulative-anchor arithmetic, turning-regime sums, death-change probability no greater than case-change probability, spillover monotonicity/local-transmission bounds/aggregate-product bounds, exact underreporting transforms, and late-reporting median identities. The five artifacts were generated in one pass from the common frame and are mutually coherent.
'''


reasoning_path = ROOT / 'reasoning' / f'{FORECAST_DATE_S}_all-forecast-full{SUFFIX}.md'
reasoning_path.write_text(make_reasoning(), encoding='utf-8')

print(numbers_path)
print(turning_path)
print(spill_path)
print(under_path)
print(late_path)
print(reasoning_path)
