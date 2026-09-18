import json
import os
from pathlib import Path

root = Path('/work')
summary_path = root / 'data/spread-summaries/spread_summary.json'
screened_path = root / 'data/spread-summaries/screened_reports.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))

stats = {
    'discovered': 3,
    'skipped': 0,
    'successfully_screened': 0,
    'could_not_process': 0,
    'new_location_entries': 0,
    'entries_updated_additional_source': set(),
    'entries_updated_revised_details': set(),
    'report_history_appended': 0,
    'failures': [],
}

def entry_key(entry):
    return '|'.join([entry['location'], entry['location_level'], entry.get('country') or '', entry.get('province') or ''])

def find_entry(location, level, country, province):
    matches = [entry for entry in summary if entry['location'] == location and entry['location_level'] == level and entry['country'] == country and (entry.get('province') or None) == (province or None)]
    if not matches:
        raise RuntimeError(f'No existing entry for {location} ({level}, {province or country})')
    open_matches = [entry for entry in matches if entry.get('status') != 'ended']
    candidates = open_matches or matches
    return max(candidates, key=lambda entry: entry.get('last_confirmed_case_date') or '')

def append_history(entry, report):
    if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
        entry['report_history'].append({'source': report['source'], 'date_report': report['date_report'], 'file_name': report['file_name']})
        stats['report_history_appended'] += 1

def add_source(entry, report):
    if report['source'] not in entry['source']:
        entry['source'].append(report['source'])
        stats['entries_updated_additional_source'].add(entry_key(entry))
        return True
    return False

def append_description(entry, sentence):
    if sentence not in entry['spread_description']:
        entry['spread_description'] += ' ' + sentence

def update_daily(location, level, province, count, report):
    entry = find_entry(location, level, 'DRC', province)
    was_silent = entry.get('status') == 'silent'
    if not entry.get('last_confirmed_case_date') or entry['last_confirmed_case_date'] < report['case_date']:
        entry['last_confirmed_case_date'] = report['case_date']
    entry['status'] = 'active'
    add_source(entry, report)
    append_history(entry, report)
    noun = 'this health zone' if level == 'health_zone' else ('this province' if level == 'province' else 'DRC nationally')
    count_text = f"{count} new confirmed Ebola {'case' if count == 1 else 'cases'}"
    resumed = ' This resumes the still-open episode, so its status returns to active.' if was_silent else ' The outbreak is active.'
    append_description(entry, f"INSP SitRep No. {report['number']} (reporting date {report['case_date']}; published {report['date_report']}) records {count_text} in {noun} during the preceding 24 hours. Its most recent confirmed case date advances to {report['case_date']}.{resumed}")
    stats['entries_updated_revised_details'].add(entry_key(entry))

who_report = {'source': 'AfroWHO', 'date_report': None, 'file_name': '2026-08-23_afro_who_reports.pdf'}
for location, province in [('Viadana', 'Bas-Uélé'), ('Mutwanga', 'North Kivu')]:
    entry = find_entry(location, 'health_zone', 'DRC', province)
    if add_source(entry, who_report):
        append_history(entry, who_report)
        append_description(entry, 'WHO Weekly External Situation Report 15 (data as of 23 August 2026) identifies this as one of the two most recently affected health zones; it does not provide a more precise case date or pathway.')

sep2 = {'source': 'INSP', 'number': '111', 'case_date': '2026-09-02', 'date_report': '2026-09-03', 'file_name': '2026-09-02_INSP_report.pdf'}
sep3 = {'source': 'INSP', 'number': '112', 'case_date': '2026-09-03', 'date_report': '2026-09-04', 'file_name': '2026-09-03_INSP_report.pdf'}

update_daily('DRC', 'country', None, 92, sep2)
for location, count in {'Ituri': 60, 'North Kivu': 25, 'Haut-Uélé': 5, 'Tshopo': 2}.items():
    update_daily(location, 'province', location, count, sep2)
for province, locations in {
    'Ituri': {'Bambu': 3, 'Bunia': 31, 'Lita': 1, 'Mangala': 8, 'Mongbwalu': 1, 'Nia-Nia': 2, 'Nizi': 5, 'Rwampara': 7, 'Tchomia': 2},
    'North Kivu': {'Beni': 5, 'Butembo': 6, 'Katwa': 8, 'Lubero': 1, 'Mabalako': 1, 'Masereka': 1, 'Musienene': 2, 'Oicha': 1},
    'Haut-Uélé': {'Isiro': 1, 'Pawa': 2, 'Rungu': 1, 'Wamba': 1},
    'Tshopo': {'Kabondo': 1, 'Makiso-Kisangani': 1},
}.items():
    for location, count in locations.items():
        update_daily(location, 'health_zone', province, count, sep2)

update_daily('DRC', 'country', None, 94, sep3)
for location, count in {'Ituri': 60, 'North Kivu': 25, 'Haut-Uélé': 9}.items():
    update_daily(location, 'province', location, count, sep3)
for province, locations in {
    'Ituri': {'Bambu': 2, 'Bunia': 11, 'Damas': 2, 'Komanda': 6, 'Lita': 6, 'Logo': 1, 'Mangala': 7, 'Mongbwalu': 7, 'Nia-Nia': 3, 'Nizi': 8, 'Rwampara': 6, 'Tchomia': 1},
    'North Kivu': {'Beni': 5, 'Butembo': 7, 'Kalunguta': 1, 'Katwa': 11, 'Masereka': 1},
    'Haut-Uélé': {'Boma Mangbetu': 2, 'Isiro': 3, 'Wamba': 4},
}.items():
    for location, count in locations.items():
        update_daily(location, 'health_zone', province, count, sep3)

for report in [who_report, sep2, sep3]:
    if not any(item.get('file_name') == report['file_name'] for item in screened):
        screened.append({'source': report['source'], 'date_of_screening': '2026-09-05', 'file_name': report['file_name']})
        stats['successfully_screened'] += 1
    else:
        stats['skipped'] += 1

def atomic_write(target, value):
    temp = target.with_name(target.name + f'.tmp-{os.getpid()}')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, target)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
stats['entries_updated_additional_source'] = len(stats['entries_updated_additional_source'])
stats['entries_updated_revised_details'] = len(stats['entries_updated_revised_details'])
(root / 'tmp/spread-2026-09-05/run_stats.json').write_text(json.dumps(stats, indent=2) + '\n', encoding='utf-8')
