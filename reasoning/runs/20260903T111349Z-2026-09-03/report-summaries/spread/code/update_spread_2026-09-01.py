import json
import os
from pathlib import Path

root = Path('/work/data/spread-summaries')
summary_path = root / 'spread_summary.json'
screened_path = root / 'screened_reports.json'
file_name = '2026-09-01_INSP_report.pdf'
history = {'source': 'INSP', 'date_report': '2026-09-02', 'file_name': file_name}

zones = [
    ('Bunia', 'Ituri', 6, 1413), ('Fataki', 'Ituri', 1, 77),
    ('Komanda', 'Ituri', 5, 92), ('Lita', 'Ituri', 4, 224),
    ('Mangala', 'Ituri', 6, 263), ('Mongbwalu', 'Ituri', 3, 615),
    ('Nizi', 'Ituri', 6, 670), ('Rimba', 'Ituri', 1, 11),
    ('Rwampara', 'Ituri', 7, 964), ('Beni', 'North Kivu', 5, 146),
    ('Butembo', 'North Kivu', 6, 180), ('Katwa', 'North Kivu', 4, 408),
    ('Lubero', 'North Kivu', 1, 3), ('Mabalako', 'North Kivu', 1, 6),
    ('Manguredjipa', 'North Kivu', 1, 2), ('Masereka', 'North Kivu', 2, 11),
    ('Isiro', 'Haut-Uélé', 4, 85), ('Mangobo', 'Tshopo', 1, 3),
]
provinces = [
    ('Ituri', 39, 5104, '28/36'), ('North Kivu', 20, 888, '15/34'),
    ('Haut-Uélé', 4, 231, '6/13'), ('Tshopo', 1, 20, '7/23'),
]

def read_array(file_path):
    with file_path.open(encoding='utf-8') as stream:
        data = json.load(stream)
    if not isinstance(data, list):
        raise ValueError(f'{file_path} is not a JSON array')
    return data

def atomic_json(file_path, data):
    temporary = file_path.with_name(f'{file_path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    os.replace(temporary, file_path)

def find_one(entries, predicate, label):
    matches = [entry for entry in entries if predicate(entry)]
    if len(matches) != 1:
        raise ValueError(f'Expected one {label}; found {len(matches)}')
    return matches[0]

def case_phrase(number):
    return f'{number} new confirmed Ebola {"case" if number == 1 else "cases"}'

def advance(entry, description):
    source_added = 0
    if not isinstance(entry.get('source'), list):
        entry['source'] = []
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        source_added = 1
    if entry.get('last_confirmed_case_date') is None or entry['last_confirmed_case_date'] < '2026-09-01':
        entry['last_confirmed_case_date'] = '2026-09-01'
    entry['status'] = 'active'
    entry['spread_description'] = f"{entry['spread_description']} {description}"
    report_history = entry.setdefault('report_history', [])
    history_added = 0
    if not any(item.get('file_name') == file_name for item in report_history):
        report_history.append(dict(history))
        history_added = 1
    return source_added, history_added

summary = read_array(summary_path)
screened = read_array(screened_path)
if any(item.get('file_name') == file_name for item in screened):
    raise ValueError(f'{file_name} is already screened')
if any(any(item.get('file_name') == file_name for item in entry.get('report_history', [])) for entry in summary):
    raise ValueError(f'{file_name} is already in report history')

revised = sources_added = histories_added = 0
def update(entry, description):
    global revised, sources_added, histories_added
    source_added, history_added = advance(entry, description)
    revised += 1
    sources_added += source_added
    histories_added += history_added

update(
    find_one(summary, lambda entry: entry.get('location') == 'DRC' and entry.get('location_level') == 'country' and entry.get('country') == 'DRC', 'DRC country record'),
    'INSP SitRep 110, with data as of 1 September 2026, recorded 64 new confirmed Ebola cases nationwide, bringing the cumulative total to 6,250 across 60 affected health zones in six affected provinces. No newly affected health zone was reported in the previous 24 hours; the latest confirmed case date advances to 1 September 2026 and the outbreak remains active.'
)
for province, new_cases, cumulative, affected in provinces:
    update(
        find_one(summary, lambda entry, province=province: entry.get('location') == province and entry.get('location_level') == 'province' and entry.get('country') == 'DRC' and entry.get('province') == province, f'{province} province record'),
        f'INSP SitRep 110, with data as of 1 September 2026, recorded {case_phrase(new_cases)} in {province} Province during the previous 24 hours (cumulative {cumulative} confirmed cases; {affected} health zones affected). The latest confirmed case date advances to 1 September 2026 and the outbreak remains active.'
    )
for location, province, new_cases, cumulative in zones:
    update(
        find_one(summary, lambda entry, location=location, province=province: entry.get('location') == location and entry.get('location_level') == 'health_zone' and entry.get('country') == 'DRC' and entry.get('province') == province, f'{location} health-zone record in {province}'),
        f'INSP SitRep 110, with data as of 1 September 2026, recorded {case_phrase(new_cases)} in this health zone during the previous 24 hours, bringing its cumulative total to {cumulative} confirmed cases. The latest confirmed case date advances to 1 September 2026 and the outbreak remains active.'
    )

if revised != 23 or histories_added != 23:
    raise ValueError(f'Unexpected update totals: revised={revised}, histories={histories_added}')
screened.append({'source': 'INSP', 'date_of_screening': '2026-09-03', 'file_name': file_name})
atomic_json(summary_path, summary)
atomic_json(screened_path, screened)
print(json.dumps({
    'successfully_screened': 1,
    'new_location_entries': 0,
    'existing_entries_updated_with_additional_source': sources_added,
    'existing_entries_revised': revised,
    'report_history_appended_to_existing_entries': histories_added,
}))
