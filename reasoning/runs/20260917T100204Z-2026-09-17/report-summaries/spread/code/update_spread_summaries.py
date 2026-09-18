import json
import os
from pathlib import Path

ROOT = Path('/work')
SUMMARY_PATH = ROOT / 'data/spread-summaries/spread_summary.json'
SCREENED_PATH = ROOT / 'data/spread-summaries/screened_reports.json'


def read_array(file_path):
    with file_path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{file_path} must contain a JSON array')
    return value


def atomic_write(file_path, value):
    temporary = file_path.with_name(f'{file_path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temporary, file_path)


summary = read_array(SUMMARY_PATH)
screened = read_array(SCREENED_PATH)
reports = [
    {'source': 'AfricaCDC', 'file_name': '2026-09-09_bundibugyo_sitrep.pdf', 'date_report': '2026-09-10'},
    {'source': 'AfricaCDC', 'file_name': '2026-09-13_bundibugyo_sitrep.pdf', 'date_report': '2026-09-14'},
    {'source': 'INSP', 'file_name': '2026-09-14_INSP_report.pdf', 'date_report': '2026-09-15'},
    {'source': 'INSP', 'file_name': '2026-09-15_INSP_report.pdf', 'date_report': '2026-09-16'},
]

for report in reports:
    directory = 'africacdc_reports' if report['source'] == 'AfricaCDC' else 'INSP_reports'
    source_file = ROOT / 'data/raw' / directory / report['file_name']
    if not source_file.exists() or source_file.stat().st_size == 0:
        raise ValueError(f'Unreadable report: {source_file}')

if {report['file_name'] for report in reports} & {item['file_name'] for item in screened}:
    raise ValueError('A mounted report is already in the screening log; refusing to add a duplicate')

by_identity = {}
for position, entry in enumerate(summary):
    key = (entry['location'], entry['location_level'], entry['country'], entry.get('province'))
    by_identity.setdefault(key, []).append((position, entry))


def find(location, level, country, province):
    matches = by_identity.get((location, level, country, province), [])
    active_matches = [match for match in matches if match[1].get('status') != 'ended']
    if len(active_matches) == 1:
        return active_matches[0]
    if len(matches) != 1:
        raise ValueError(f'Expected one entry for {location} ({level}); found {len(matches)}')
    return matches[0]


history_appends = 0
source_added = set()
revised = set()


def update(location, level, country, province, report, fields, source=None):
    global history_appends
    position, entry = find(location, level, country, province)
    changed = False
    if source and source not in entry['source']:
        entry['source'].append(source)
        source_added.add(position)
        changed = True
    for field, value in fields.items():
        if entry.get(field) != value:
            entry[field] = value
            changed = True
    if changed:
        revised.add(position)
        if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
            entry['report_history'].append({
                'source': report['source'],
                'date_report': report['date_report'],
                'file_name': report['file_name'],
            })
            history_appends += 1


africa09, africa13, insp14, insp15 = reports
travel_pathway = ('The report associates the case with extensive travel through EVD-active Sud-Kivu, Ituri and Tshopo, '
                  'including public river transport and stays in multiple high-transmission zones; it does not explicitly '
                  'establish the infection route.')
update('Sud Ubangi', 'province', 'DRC', 'Sud Ubangi', africa09, {
    'spread_pathway': travel_pathway,
    'spread_description': ('Newly affected province in DRC. Bulu Health Zone reported a suspected Ebola case on 7 September '
                           '2026, later confirmed on 10 September. The 23-year-old patient had travelled extensively through '
                           'EVD-active Sud-Kivu, Ituri and Tshopo, using public river transport and staying in multiple '
                           'high-transmission zones; the report does not explicitly establish the infection route. Sud Ubangi remains active.')
}, source='AfricaCDC')
update('Bulu', 'health_zone', 'DRC', 'Sud Ubangi', africa09, {
    'spread_pathway': travel_pathway,
    'spread_description': ('Newly affected health zone in Sud Ubangi Province, DRC. Bulu reported a suspected Ebola case on 7 '
                           'September 2026, later confirmed on 10 September. The 23-year-old patient had travelled extensively '
                           'through EVD-active Sud-Kivu, Ituri and Tshopo, using public river transport and staying in multiple '
                           'high-transmission zones; the report does not explicitly establish the infection route. The health-zone outbreak is active.')
}, source='AfricaCDC')

# The 13 September Africa CDC brief has no location-specific detail newer than the existing entries.
assert africa13['file_name'] == '2026-09-13_bundibugyo_sitrep.pdf'


def date_updates(report, date, locations):
    for location, level, country, province in locations:
        update(location, level, country, province, report, {
            'last_confirmed_case_date': date,
            'status': 'active',
        })


date_updates(insp14, '2026-09-14', [
    ('DRC', 'country', 'DRC', None),
    ('Ituri', 'province', 'DRC', 'Ituri'),
    ('North Kivu', 'province', 'DRC', 'North Kivu'),
    ('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'),
    ('Bunia', 'health_zone', 'DRC', 'Ituri'), ('Komanda', 'health_zone', 'DRC', 'Ituri'),
    ('Lita', 'health_zone', 'DRC', 'Ituri'), ('Mandima', 'health_zone', 'DRC', 'Ituri'),
    ('Mangala', 'health_zone', 'DRC', 'Ituri'), ('Mongbwalu', 'health_zone', 'DRC', 'Ituri'),
    ('Nia-Nia', 'health_zone', 'DRC', 'Ituri'), ('Nizi', 'health_zone', 'DRC', 'Ituri'),
    ('Rwampara', 'health_zone', 'DRC', 'Ituri'), ('Tchomia', 'health_zone', 'DRC', 'Ituri'),
    ('Beni', 'health_zone', 'DRC', 'North Kivu'), ('Biena', 'health_zone', 'DRC', 'North Kivu'),
    ('Butembo', 'health_zone', 'DRC', 'North Kivu'), ('Kalunguta', 'health_zone', 'DRC', 'North Kivu'),
    ('Katwa', 'health_zone', 'DRC', 'North Kivu'), ('Manguredjipa', 'health_zone', 'DRC', 'North Kivu'),
    ('Masereka', 'health_zone', 'DRC', 'North Kivu'), ('Musienene', 'health_zone', 'DRC', 'North Kivu'),
    ('Vuhovi', 'health_zone', 'DRC', 'North Kivu'), ('Boma Mangbetu', 'health_zone', 'DRC', 'Haut-Uélé'),
    ('Isiro', 'health_zone', 'DRC', 'Haut-Uélé'), ('Pawa', 'health_zone', 'DRC', 'Haut-Uélé'),
    ('Wamba', 'health_zone', 'DRC', 'Haut-Uélé'),
])

date_updates(insp15, '2026-09-15', [
    ('DRC', 'country', 'DRC', None), ('Ituri', 'province', 'DRC', 'Ituri'),
    ('North Kivu', 'province', 'DRC', 'North Kivu'), ('Tshopo', 'province', 'DRC', 'Tshopo'),
    ('Bas-Uélé', 'province', 'DRC', 'Bas-Uélé'), ('Bunia', 'health_zone', 'DRC', 'Ituri'),
    ('Damas', 'health_zone', 'DRC', 'Ituri'), ('Fataki', 'health_zone', 'DRC', 'Ituri'),
    ('Mandima', 'health_zone', 'DRC', 'Ituri'), ('Mangala', 'health_zone', 'DRC', 'Ituri'),
    ('Mongbwalu', 'health_zone', 'DRC', 'Ituri'), ('Nia-Nia', 'health_zone', 'DRC', 'Ituri'),
    ('Nizi', 'health_zone', 'DRC', 'Ituri'), ('Rwampara', 'health_zone', 'DRC', 'Ituri'),
    ('Tchomia', 'health_zone', 'DRC', 'Ituri'), ('Beni', 'health_zone', 'DRC', 'North Kivu'),
    ('Butembo', 'health_zone', 'DRC', 'North Kivu'), ('Kalunguta', 'health_zone', 'DRC', 'North Kivu'),
    ('Masereka', 'health_zone', 'DRC', 'North Kivu'), ('Oicha', 'health_zone', 'DRC', 'North Kivu'),
    ('Vuhovi', 'health_zone', 'DRC', 'North Kivu'), ('Makiso-Kisangani', 'health_zone', 'DRC', 'Tshopo'),
    ('Viadana', 'health_zone', 'DRC', 'Bas-Uélé'),
])

for report in reports:
    screened.append({
        'source': report['source'],
        'date_of_screening': '2026-09-17',
        'file_name': report['file_name'],
    })

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
print(json.dumps({
    'discovered': len(reports),
    'screened': len(reports),
    'history_appends': history_appends,
    'source_added_entries': len(source_added),
    'revised_entries': len(revised),
    'screened_total': len(screened),
    'summary_total': len(summary),
}))
