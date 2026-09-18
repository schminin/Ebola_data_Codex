import json
import os
from pathlib import Path

root = Path('/work')
summary_path = root / 'data/spread-summaries/spread_summary.json'
screened_path = root / 'data/spread-summaries/screened_reports.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))
if not isinstance(summary, list) or not isinstance(screened, list):
    raise ValueError('Expected JSON arrays')

histories_added = []
changed = {}
additional_source_entries = 0
revised_existing_entries = 0
new_entries = 0

def iso(day):
    return f'2026-08-{day}'

def history_for(day):
    return {'source': 'INSP', 'date_report': iso(f'{int(day) + 1:02d}'), 'file_name': f'{iso(day)}_INSP_report.pdf'}

def find_entry(location, province, level='health_zone'):
    candidates = [x for x in summary if x['location'] == location and x['location_level'] == level and x['country'] == 'DRC' and x['province'] == province]
    if not candidates:
        raise ValueError(f'Missing entry: {location}, {province}, {level}')
    open_entries = [x for x in candidates if x['status'] != 'ended']
    return sorted(open_entries or candidates, key=lambda x: x['last_confirmed_case_date'] or '', reverse=True)[0]

def add_history(entry, history):
    if not any(x['file_name'] == history['file_name'] for x in entry['report_history']):
        entry['report_history'].append(history)
        histories_added.append({'location': entry['location'], 'file_name': history['file_name']})

def update(entry, day, kind):
    global revised_existing_entries
    date = iso(day)
    field_changed = False
    if not entry['last_confirmed_case_date'] or entry['last_confirmed_case_date'] < date:
        entry['last_confirmed_case_date'] = date
        field_changed = True
    if entry['status'] != 'active':
        entry['status'] = 'active'
        field_changed = True
    if field_changed:
        key = id(entry)
        if key not in changed:
            changed[key] = {'entry': entry, 'dates': [], 'kind': kind}
            revised_existing_entries += 1
        changed[key]['dates'].append(date)
        add_history(entry, history_for(day))

daily = {
    '16': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé', 'Tshopo'], 'zones': {
        'Ituri': ['Bunia', 'Damas', 'Fataki', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Nyankunde', 'Rwampara', 'Tchomia'],
        'North Kivu': ['Beni', 'Butembo', 'Kalunguta', 'Katwa', 'Vuhovi'], 'Haut-Uélé': ['Pawa'], 'Tshopo': ['Makiso-Kisangani']}},
    '17': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé'], 'zones': {
        'Ituri': ['Ariwara', 'Bambu', 'Bunia', 'Fataki', 'Gety', 'Komanda', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene', 'Oicha'], 'Haut-Uélé': ['Boma Mangbetu', 'Isiro']}},
    '18': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé', 'Bas-Uélé'], 'zones': {
        'Ituri': ['Bambu', 'Bunia', 'Fataki', 'Komanda', 'Lita', 'Lolwa', 'Mandima', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa'], 'Haut-Uélé': ['Isiro'], 'Bas-Uélé': []}},
    '19': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé'], 'zones': {
        'Ituri': ['Bunia', 'Mangala', 'Nia-Nia', 'Nizi', 'Rimba', 'Rwampara'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene'], 'Haut-Uélé': ['Isiro', 'Wamba']}},
    '20': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé'], 'zones': {
        'Ituri': ['Aungba', 'Bambu', 'Bunia', 'Damas', 'Komanda', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene'], 'Haut-Uélé': ['Boma Mangbetu', 'Gombari', 'Isiro', 'Wamba']}},
    '21': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé'], 'zones': {
        'Ituri': ['Bunia', 'Fataki', 'Komanda', 'Lita', 'Mandima', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Nyankunde', 'Rwampara', 'Tchomia'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Kyondo'], 'Haut-Uélé': ['Isiro']}},
    '22': {'provinces': ['Ituri', 'North Kivu', 'Haut-Uélé'], 'zones': {
        'Ituri': ['Bambu', 'Bunia', 'Komanda', 'Lita', 'Mandima', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
        'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Mabalako'], 'Haut-Uélé': ['Isiro']}}
}

for day, info in daily.items():
    update(find_entry('DRC', None, 'country'), day, 'country')
    for province in info['provinces']:
        update(find_entry(province, province, 'province'), day, 'province')
    for province, locations in info['zones'].items():
        for location in locations:
            update(find_entry(location, province), day, 'health_zone')

for details in changed.values():
    entry = details['entry']
    dates = sorted(set(details['dates']))
    level = {'country': 'nationally', 'province': 'in this province', 'health_zone': 'in this health zone'}[details['kind']]
    date_label = dates[0] if len(dates) == 1 else ', '.join(dates[:-1]) + ' and ' + dates[-1]
    entry['spread_description'] += f' INSP situation reports recorded new confirmed Ebola cases {level} on {date_label}; the most recent confirmed case date is {entry["last_confirmed_case_date"]} and the episode is active.'

def add_new_entry(location, province, day, description):
    global new_entries
    summary.append({
        'source': ['INSP'], 'report_history': [history_for(day)], 'location': location, 'location_level': 'health_zone',
        'country': 'DRC', 'province': province, 'first_case_date': iso(day), 'last_confirmed_case_date': iso(day),
        'status': 'active', 'spread_pathway': None, 'spread_description': description
    })
    new_entries += 1

add_new_entry('Viadana', 'Bas-Uélé', '18', 'Health zone in Bas-Uélé Province, DRC, newly affected on 18 August 2026. INSP reported one new confirmed Ebola case there that day; it was the second confirmed case recorded in Bas-Uélé Province. The report does not state how the disease reached the zone.')
add_new_entry('Mutwanga', 'North Kivu', '21', 'Health zone in North Kivu Province, DRC, newly affected on 21 August 2026. INSP reported one new confirmed Ebola case there that day. The report does not state how the disease reached the zone.')

mandima = find_entry('Mandima', 'Ituri')
if 'AfricaCDC' not in mandima['source']:
    mandima['source'].append('AfricaCDC')
    additional_source_entries += 1
    add_history(mandima, {'source': 'AfricaCDC', 'date_report': '2026-06-28', 'file_name': '2026-06-27_bundibugyo_sitrep.pdf'})

raw_files = ['2026-06-27_bundibugyo_sitrep.pdf', '2026-08-16_INSP_report.pdf', '2026-08-17_INSP_report.pdf', '2026-08-18_INSP_report.pdf', '2026-08-19_INSP_report.pdf', '2026-08-20_INSP_report.pdf', '2026-08-21_INSP_report.pdf', '2026-08-22_INSP_report.pdf']
screened_names = {x['file_name'] for x in screened}
for file_name in raw_files:
    if file_name not in screened_names:
        screened.append({'source': 'AfricaCDC' if 'bundibugyo' in file_name else 'INSP', 'date_of_screening': '2026-08-24', 'file_name': file_name})

def atomic_write(file_path, value):
    temp = file_path.with_name(file_path.name + f'.tmp-{os.getpid()}')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temp.replace(file_path)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps({'new_entries': new_entries, 'additional_source_entries': additional_source_entries, 'revised_existing_entries': revised_existing_entries, 'histories_added': len(histories_added), 'changed_locations': [x['entry']['location'] for x in changed.values()], 'history_records': histories_added}, ensure_ascii=False, indent=2))
