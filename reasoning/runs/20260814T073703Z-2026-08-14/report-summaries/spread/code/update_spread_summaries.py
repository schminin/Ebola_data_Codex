import json
import os
from pathlib import Path

ROOT = Path('/work')
summary_path = ROOT / 'data/spread-summaries/spread_summary.json'
screened_path = ROOT / 'data/spread-summaries/screened_reports.json'
with summary_path.open(encoding='utf-8') as f:
    summary = json.load(f)
with screened_path.open(encoding='utf-8') as f:
    screened = json.load(f)
if not isinstance(summary, list) or not isinstance(screened, list):
    raise ValueError('Expected top-level JSON arrays.')

reports = {
    '2026-08-09_INSP_report.pdf': {'date_report': '2026-08-10', 'report_day': '2026-08-09', 'sitrep': '087'},
    '2026-08-10_INSP_report.pdf': {'date_report': '2026-08-11', 'report_day': '2026-08-10', 'sitrep': '088'},
    '2026-08-11_INSP_report.pdf': {'date_report': '2026-08-12', 'report_day': '2026-08-11', 'sitrep': '089'},
}
zone_meta = {
    'Bunia': ('Ituri', 'Bunia'), 'Nizi': ('Ituri', 'Nizi'), 'Fataki': ('Ituri', 'Fataki'),
    'Rwampara': ('Ituri', 'Rwampara'), 'Lita': ('Ituri', 'Lita'), 'Mangala': ('Ituri', 'Mangala'),
    'Nia-Nia': ('Ituri', 'Nia-Nia'), 'Tchomia': ('Ituri', 'Tchomia'), 'Aru': ('Ituri', 'Aru'),
    'Mongbwalu': ('Ituri', 'Mongbwalu'), 'Nyankunde': ('Ituri', 'Nyankunde'),
    'Beni': ('North Kivu', 'Beni'), 'Katwa': ('North Kivu', 'Katwa'), 'Butembo': ('North Kivu', 'Butembo'),
    'Wamba': ('Haut-Uélé', 'Wamba'), 'Isiro': ('Haut-Uélé', 'Isiro'), 'Bambu': ('Ituri', 'Bambu'),
    'Damas': ('Ituri', 'Damas'), 'Kilo': ('Ituri', 'Kilo'), 'Musienene': ('North Kivu', 'Musienene'),
}
daily = {
    '2026-08-09_INSP_report.pdf': {'Bunia': 12, 'Nizi': 9, 'Fataki': 9, 'Rwampara': 6, 'Lita': 6, 'Mangala': 6, 'Nia-Nia': 4, 'Tchomia': 2, 'Aru': 1, 'Mongbwalu': 1, 'Nyankunde': 1, 'Beni': 6, 'Katwa': 5, 'Butembo': 2, 'Wamba': 14, 'Isiro': 1},
    '2026-08-10_INSP_report.pdf': {'Bambu': 1, 'Bunia': 22, 'Fataki': 1, 'Mongbwalu': 10, 'Nia-Nia': 4, 'Nizi': 10, 'Rwampara': 5, 'Beni': 2, 'Butembo': 2, 'Katwa': 10},
    '2026-08-11_INSP_report.pdf': {'Bunia': 29, 'Damas': 2, 'Kilo': 1, 'Lita': 6, 'Mangala': 4, 'Mongbwalu': 3, 'Nia-Nia': 4, 'Nizi': 13, 'Nyankunde': 1, 'Rwampara': 35, 'Beni': 2, 'Butembo': 2, 'Katwa': 10, 'Musienene': 4, 'Isiro': 2, 'Wamba': 2},
}

revised_entries = set()
source_only_entries = set()
history_appended = 0

def find_entry(location, level, country, province):
    for i, entry in enumerate(summary):
        if entry['location'] == location and entry['location_level'] == level and entry['country'] == country and entry.get('province') == province:
            return i, entry
    raise ValueError(f'Missing expected entry: {location} ({province})')

def add_history(entry, file_name, report):
    global history_appended
    if not any(h.get('file_name') == file_name for h in entry['report_history']):
        entry['report_history'].append({'source': 'INSP', 'date_report': report['date_report'], 'file_name': file_name})
        history_appended += 1

def human_date(iso):
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    year, month, day = iso.split('-')
    return f'{int(day)} {months[int(month)-1]} {year}'

def update_zone(file_name, name, count):
    report = reports[file_name]
    province, printed_name = zone_meta[name]
    i, entry = find_entry(name, 'health_zone', 'DRC', province)
    changed = False
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        source_only_entries.add(i)
        changed = True
    if entry.get('last_confirmed_case_date') is None or entry['last_confirmed_case_date'] < report['report_day']:
        entry['last_confirmed_case_date'] = report['report_day']
        entry['status'] = 'active'
        noun = 'case' if count == 1 else 'cases'
        entry['spread_description'] += f" INSP SitRep N°{report['sitrep']}, for the reporting day of {human_date(report['report_day'])}, records {count} new confirmed {noun} in {printed_name} health zone, {province} Province; its most recent confirmed case date advances to {human_date(report['report_day'])} and the zone remains active."
        changed = True
    if changed:
        add_history(entry, file_name, report)
        revised_entries.add(i)

for file_name, zones in daily.items():
    for name, count in zones.items():
        update_zone(file_name, name, count)

for name, level, country, province, label, count in [
    ('DRC', 'country', 'DRC', None, 'DRC', 118),
    ('Ituri', 'province', 'DRC', 'Ituri', 'Ituri Province', 98),
    ('North Kivu', 'province', 'DRC', 'North Kivu', 'North Kivu Province', 18),
    ('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 'Haut-Uélé Province', 2),
]:
    i, entry = find_entry(name, level, country, province)
    changed = False
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        source_only_entries.add(i)
        changed = True
    if entry.get('last_confirmed_case_date') is None or entry['last_confirmed_case_date'] < '2026-08-11':
        entry['last_confirmed_case_date'] = '2026-08-11'
        entry['status'] = 'active'
        if level == 'country':
            text = "INSP SitRep N°089, for the reporting day of 11 August 2026, records 118 new confirmed cases in DRC (98 in Ituri, 18 in North Kivu and 2 in Haut-Uélé), advancing the country's most recent confirmed case date to 11 August 2026; the outbreak remains active."
        else:
            text = f'INSP SitRep N°089, for the reporting day of 11 August 2026, records {count} new confirmed cases in {label}, advancing its most recent confirmed case date to 11 August 2026; transmission remains active.'
        entry['spread_description'] += ' ' + text
        changed = True
    if changed:
        add_history(entry, '2026-08-11_INSP_report.pdf', reports['2026-08-11_INSP_report.pdf'])
        revised_entries.add(i)

for file_name in ['2026-08-08_INSP_report.pdf', '2026-08-09_INSP_report.pdf', '2026-08-10_INSP_report.pdf', '2026-08-11_INSP_report.pdf']:
    if not any(record.get('file_name') == file_name for record in screened):
        screened.append({'source': 'INSP', 'date_of_screening': '2026-08-14', 'file_name': file_name})

def atomic_write(path, value):
    temp = path.with_name(path.name + f'.tmp-{os.getpid()}')
    with temp.open('w', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(temp, path)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps({'revised_entries': len(revised_entries), 'source_only_entries': len(source_only_entries), 'history_appended': history_appended}))
