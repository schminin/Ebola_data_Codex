import json
import os
from pathlib import Path

ROOT = Path('/work')
SUMMARY_PATH = ROOT / 'data/spread-summaries/spread_summary.json'
SCREENED_PATH = ROOT / 'data/spread-summaries/screened_reports.json'
SCREEN_DATE = '2026-09-01'

with SUMMARY_PATH.open(encoding='utf-8') as fh:
    summary = json.load(fh)
with SCREENED_PATH.open(encoding='utf-8') as fh:
    screened = json.load(fh)
if not isinstance(summary, list) or not isinstance(screened, list):
    raise ValueError('Both output files must contain top-level JSON arrays')

new_entries = 0
source_updated = set()
revised_updated = set()
histories_appended = 0

def find_entry(location, level, province=None):
    matches = [r for r in summary if r.get('location') == location
               and r.get('location_level') == level
               and r.get('country') == 'DRC'
               and r.get('province') == province]
    if not matches:
        raise KeyError(f'Missing existing entry: {location!r}, {level!r}, {province!r}')
    # Vuhovi has an ended earlier episode and an active re-introduction.  A current
    # case must update the active episode, not reopen the closed one.
    active = [r for r in matches if r.get('status') != 'ended']
    return active[-1] if active else matches[-1]

def append_history(record, source, date_report, file_name):
    global histories_appended
    history = record.setdefault('report_history', [])
    if not any(item.get('file_name') == file_name for item in history):
        history.append({'source': source, 'date_report': date_report, 'file_name': file_name})
        histories_appended += 1

def update(location, level, province, source, date_report, file_name,
           last_case=None, first_case=None, status=None, description_append=None):
    record = find_entry(location, level, province)
    changed_source = False
    changed_revised = False
    if source not in record.setdefault('source', []):
        record['source'].append(source)
        changed_source = True
    if first_case and (record.get('first_case_date') is None or first_case < record['first_case_date']):
        record['first_case_date'] = first_case
        changed_revised = True
    if last_case and (record.get('last_confirmed_case_date') is None or last_case > record['last_confirmed_case_date']):
        record['last_confirmed_case_date'] = last_case
        changed_revised = True
    if status is not None and record.get('status') != status:
        record['status'] = status
        changed_revised = True
    if description_append and description_append not in record.get('spread_description', ''):
        record['spread_description'] = record.get('spread_description', '').rstrip() + ' ' + description_append
        changed_revised = True
    if changed_source:
        source_updated.add(id(record))
    if changed_revised:
        revised_updated.add(id(record))
    if changed_source or changed_revised:
        append_history(record, source, date_report, file_name)

# Africa CDC: the report dates are the reporting dates; the publication dates are
# used in report_history, while the confirmed-case dates remain the reporting dates.
africa_reports = [
    ('2026-08-25_bundibugyo_sitrep.pdf', '2026-08-26', '2026-08-25',
     [('DRC', 'country', None), ('Ituri', 'province', 'Ituri'), ('North Kivu', 'province', 'North Kivu'), ('Haut-Uélé', 'province', 'Haut-Uélé')]),
    ('2026-08-26_bundibugyo_sitrep.pdf', '2026-08-27', '2026-08-26',
     [('DRC', 'country', None), ('Ituri', 'province', 'Ituri'), ('North Kivu', 'province', 'North Kivu'), ('Haut-Uélé', 'province', 'Haut-Uélé'), ('Tshopo', 'province', 'Tshopo')]),
    ('2026-08-27_bundibugyo_sitrep.pdf', '2026-08-28', '2026-08-27',
     [('DRC', 'country', None), ('Ituri', 'province', 'Ituri'), ('North Kivu', 'province', 'North Kivu'), ('Haut-Uélé', 'province', 'Haut-Uélé'), ('Tshopo', 'province', 'Tshopo')]),
    ('2026-08-28_bundibugyo_sitrep.pdf', '2026-08-29', '2026-08-28',
     [('DRC', 'country', None), ('Ituri', 'province', 'Ituri'), ('North Kivu', 'province', 'North Kivu'), ('Haut-Uélé', 'province', 'Haut-Uélé')]),
]
for file_name, published, case_date, targets in africa_reports:
    for location, level, province in targets:
        update(location, level, province, 'AfricaCDC', published, file_name,
               last_case=case_date, status='active')

# Africa CDC explicitly says these two North Kivu health zones were newly affected
# on 26 August, supplying an exact first-arrival date absent from the earlier INSP entry.
for location in ('Biena', 'Manguredjipa'):
    update(location, 'health_zone', 'North Kivu', 'AfricaCDC', '2026-08-27',
           '2026-08-26_bundibugyo_sitrep.pdf', first_case='2026-08-26',
           last_case='2026-08-26', status='active',
           description_append=('Africa CDC independently reported this health zone as newly affected on 26 August 2026; '
                               'the report does not specify the pathway by which infection arrived.'))

def insp_update(file_name, published, case_date, provinces, zones):
    update('DRC', 'country', None, 'INSP', published, file_name,
           last_case=case_date, status='active')
    for province in provinces:
        update(province, 'province', province, 'INSP', published, file_name,
               last_case=case_date, status='active')
    for zone, province in zones:
        update(zone, 'health_zone', province, 'INSP', published, file_name,
               last_case=case_date, status='active')

# INSP Table 2 reports new confirmed cases by health zone.  Only rows with a
# non-zero new-case count are advanced; zero rows do not establish a later case.
insp_update('2026-08-29_INSP_report.pdf', '2026-08-30', '2026-08-29',
            ['Ituri', 'North Kivu', 'Haut-Uélé'], [
                ('Bambu', 'Ituri'), ('Bunia', 'Ituri'), ('Damas', 'Ituri'),
                ('Komanda', 'Ituri'), ('Lita', 'Ituri'), ('Mangala', 'Ituri'),
                ('Mongbwalu', 'Ituri'), ('Nia-Nia', 'Ituri'), ('Nizi', 'Ituri'),
                ('Rwampara', 'Ituri'), ('Tchomia', 'Ituri'),
                ('Beni', 'North Kivu'), ('Butembo', 'North Kivu'), ('Katwa', 'North Kivu'),
                ('Musienene', 'North Kivu'), ('Vuhovi', 'North Kivu'),
                ('Boma Mangbetu', 'Haut-Uélé'), ('Isiro', 'Haut-Uélé'), ('Pawa', 'Haut-Uélé'),
            ])
insp_update('2026-08-30_INSP_report.pdf', '2026-08-31', '2026-08-30',
            ['Ituri', 'North Kivu', 'Haut-Uélé', 'Bas-Uélé'], [
                ('Bambu', 'Ituri'), ('Bunia', 'Ituri'), ('Fataki', 'Ituri'),
                ('Komanda', 'Ituri'), ('Lolwa', 'Ituri'), ('Mangala', 'Ituri'),
                ('Mongbwalu', 'Ituri'), ('Nia-Nia', 'Ituri'), ('Nizi', 'Ituri'),
                ('Rwampara', 'Ituri'),
                ('Beni', 'North Kivu'), ('Butembo', 'North Kivu'), ('Katwa', 'North Kivu'),
                ('Mabalako', 'North Kivu'), ('Masereka', 'North Kivu'), ('Musienene', 'North Kivu'),
                ('Pawa', 'Haut-Uélé'), ('Wamba', 'Haut-Uélé'), ('Ganga', 'Bas-Uélé'),
            ])

new_file_names = [
    '2026-08-25_bundibugyo_sitrep.pdf', '2026-08-26_bundibugyo_sitrep.pdf',
    '2026-08-27_bundibugyo_sitrep.pdf', '2026-08-28_bundibugyo_sitrep.pdf',
    '2026-08-29_INSP_report.pdf', '2026-08-30_INSP_report.pdf',
]
if any(item.get('file_name') in new_file_names for item in screened):
    raise ValueError('A purportedly unscreened report is already in screened_reports.json')
for file_name in new_file_names:
    screened.append({
        'source': 'AfricaCDC' if 'bundibugyo' in file_name else 'INSP',
        'date_of_screening': SCREEN_DATE,
        'file_name': file_name,
    })

def atomic_json(path, data):
    tmp = path.with_name(path.name + '.tmp')
    with tmp.open('w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write('\n')
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)

atomic_json(SUMMARY_PATH, summary)
atomic_json(SCREENED_PATH, screened)
print(json.dumps({
    'new_location_entries': new_entries,
    'source_updates': len(source_updated),
    'revised_updates': len(revised_updated),
    'report_histories_appended': histories_appended,
}, sort_keys=True))
