import json
import os
from pathlib import Path

root = Path('/work')
screening_path = root / 'data/spread-summaries/screened_reports.json'
summary_path = root / 'data/spread-summaries/spread_summary.json'
screening = json.loads(screening_path.read_text(encoding='utf-8'))
summary = json.loads(summary_path.read_text(encoding='utf-8'))
if not isinstance(screening, list) or not isinstance(summary, list):
    raise ValueError('Expected both JSON files to contain arrays.')

reports = [
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-29_bundibugyo_sitrep.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-30_bundibugyo_sitrep.pdf'},
    {'source': 'INSP', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-31_INSP_report.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-09-01_bundibugyo_sitrep.pdf'},
]

updates = [
    ('DRC', 'country', 'DRC', None, 'DRC recorded 86 new confirmed Ebola cases on 31 August 2026; the outbreak remained active in six provinces and no new health zone was affected.'),
    ('Ituri', 'province', 'DRC', 'Ituri', 'Ituri Province recorded 49 new confirmed Ebola cases on 31 August 2026; it remained the epicentre and active.'),
    ('North Kivu', 'province', 'DRC', 'North Kivu', 'North Kivu Province recorded 32 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 'Haut-Uélé Province recorded 5 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Bambu', 'health_zone', 'DRC', 'Ituri', 'Bambu health zone in Ituri Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Bunia', 'health_zone', 'DRC', 'Ituri', 'Bunia health zone in Ituri Province recorded 10 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Drodro', 'health_zone', 'DRC', 'Ituri', 'Drodro health zone in Ituri Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'),
    ('Komanda', 'health_zone', 'DRC', 'Ituri', 'Komanda health zone in Ituri Province recorded 9 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Lita', 'health_zone', 'DRC', 'Ituri', 'Lita health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Mangala', 'health_zone', 'DRC', 'Ituri', 'Mangala health zone in Ituri Province recorded 11 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Mongbwalu', 'health_zone', 'DRC', 'Ituri', 'Mongbwalu health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Nia-Nia', 'health_zone', 'DRC', 'Ituri', 'Nia-Nia health zone in Ituri Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'),
    ('Nizi', 'health_zone', 'DRC', 'Ituri', 'Nizi health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Rwampara', 'health_zone', 'DRC', 'Ituri', 'Rwampara health zone in Ituri Province recorded 7 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Beni', 'health_zone', 'DRC', 'North Kivu', 'Beni health zone in North Kivu Province recorded 3 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Butembo', 'health_zone', 'DRC', 'North Kivu', 'Butembo health zone in North Kivu Province recorded 9 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Katwa', 'health_zone', 'DRC', 'North Kivu', 'Katwa health zone in North Kivu Province recorded 14 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Lubero', 'health_zone', 'DRC', 'North Kivu', 'Lubero health zone in North Kivu Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'),
    ('Musienene', 'health_zone', 'DRC', 'North Kivu', 'Musienene health zone in North Kivu Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Mutwanga', 'health_zone', 'DRC', 'North Kivu', 'Mutwanga health zone in North Kivu Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'),
    ('Pawa', 'health_zone', 'DRC', 'Haut-Uélé', 'Pawa health zone in Haut-Uélé Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'),
    ('Wamba', 'health_zone', 'DRC', 'Haut-Uélé', 'Wamba health zone in Haut-Uélé Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'),
]

history = {'source': 'INSP', 'date_report': '2026-09-01', 'file_name': '2026-08-31_INSP_report.pdf'}
for location, level, country, province, update_text in updates:
    matches = [item for item in summary if item.get('location') == location and item.get('location_level') == level and item.get('country') == country and item.get('province') == province]
    if len(matches) != 1:
        raise ValueError(f'Expected exactly one target for {location}, found {len(matches)}')
    entry = matches[0]
    if entry.get('status') == 'ended':
        raise ValueError(f'Closed episode unexpectedly selected: {location}')
    if entry.get('last_confirmed_case_date') and entry['last_confirmed_case_date'] > '2026-08-31':
        raise ValueError(f'Later case date already present for {location}')
    entry['last_confirmed_case_date'] = '2026-08-31'
    entry['status'] = 'active'
    if update_text not in entry.get('spread_description', ''):
        entry['spread_description'] = entry.get('spread_description', '') + ' ' + update_text
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
    if not any(item.get('file_name') == history['file_name'] for item in entry['report_history']):
        entry['report_history'].append(history)

for report in reports:
    if not any(item.get('file_name') == report['file_name'] for item in screening):
        screening.append(report)

for entry in summary:
    if len(entry.get('source', [])) != len(set(entry.get('source', []))):
        raise ValueError(f'Duplicate source for {entry.get("location")}')
    names = [item.get('file_name') for item in entry.get('report_history', []) if item.get('file_name')]
    if len(names) != len(set(names)):
        raise ValueError(f'Duplicate history file for {entry.get("location")}')
screening_names = [item.get('file_name') for item in screening]
if len(screening_names) != len(set(screening_names)):
    raise ValueError('Duplicate screening file name.')

def write_atomic(target, value):
    temporary = target.with_name(f'{target.name}.tmp-{os.getpid()}')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temporary, target)

write_atomic(summary_path, summary)
write_atomic(screening_path, screening)
print(json.dumps({'revised': len(updates), 'screened': len(reports)}))
