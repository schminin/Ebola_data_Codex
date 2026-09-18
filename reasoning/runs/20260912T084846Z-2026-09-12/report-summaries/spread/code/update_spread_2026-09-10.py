import json
import os
from pathlib import Path


BASE = Path('/work/data/spread-summaries')
SUMMARY_PATH = BASE / 'spread_summary.json'
SCREENED_PATH = BASE / 'screened_reports.json'
FILE_NAME = '2026-09-10_INSP_report.pdf'
HISTORY = {'source': 'INSP', 'date_report': '2026-09-11', 'file_name': FILE_NAME}


def read_array(file_path):
    with file_path.open(encoding='utf-8') as stream:
        value = json.load(stream)
    if not isinstance(value, list):
        raise ValueError(f'{file_path} does not contain a JSON array')
    return value


def write_atomic(file_path, value):
    temporary = file_path.with_name(f'{file_path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    os.replace(temporary, file_path)


screened = read_array(SCREENED_PATH)
summary = read_array(SUMMARY_PATH)
if any(record.get('file_name') == FILE_NAME for record in screened):
    raise ValueError(f'{FILE_NAME} is already screened')

country = next((record for record in summary if record.get('location') == 'DRC' and record.get('location_level') == 'country' and record.get('country') == 'DRC' and record.get('province') is None), None)
if country is None:
    raise ValueError('The DRC country-level entry was not found')
if country.get('last_confirmed_case_date') != '2026-09-09':
    raise ValueError('Unexpected DRC last-confirmed-case date')
country['last_confirmed_case_date'] = '2026-09-10'
country['status'] = 'active'
country['spread_description'] += ' INSP SitRep No. 119, reporting 10 September 2026 and published 11 September 2026, recorded 80 new confirmed Ebola cases nationally (30 in Ituri, 43 in North Kivu, six in Haut-Uélé and one in the newly affected Sud Ubangi Province), bringing the outbreak to seven affected provinces and 62 affected health zones. The national latest confirmed case date advances to 10 September 2026 and the outbreak remains active.'
if not any(item.get('file_name') == FILE_NAME for item in country['report_history']):
    country['report_history'].append(HISTORY)

pathway = 'The confirmed patient had left South Kivu Province on 2026-07-10; the report does not explicitly establish this travel as the infection route.'
entries = [
    {
        'source': ['INSP'],
        'report_history': [HISTORY],
        'location': 'Sud Ubangi',
        'location_level': 'province',
        'country': 'DRC',
        'province': 'Sud Ubangi',
        'first_case_date': '2026-09-10',
        'last_confirmed_case_date': '2026-09-10',
        'status': 'active',
        'spread_pathway': pathway,
        'spread_description': 'Newly affected province in DRC. On 10 September 2026, Sud Ubangi was reached through Bulu Health Zone, which reported its first confirmed Ebola case, a community death. The case was a 23-year-old man who had left South Kivu Province on 10 July 2026; the report does not explicitly establish the travel as the infection route. The province is active.'
    },
    {
        'source': ['INSP'],
        'report_history': [HISTORY],
        'location': 'Bulu',
        'location_level': 'health_zone',
        'country': 'DRC',
        'province': 'Sud Ubangi',
        'first_case_date': '2026-09-10',
        'last_confirmed_case_date': '2026-09-10',
        'status': 'active',
        'spread_pathway': pathway,
        'spread_description': 'Newly affected health zone in Sud Ubangi Province, DRC. On 10 September 2026, Bulu notified one confirmed Ebola case, a community death, marking the first confirmed case in the health zone. The patient was a 23-year-old man who had left South Kivu Province on 10 July 2026; the report does not explicitly establish the travel as the infection route. The health-zone outbreak is active.'
    }
]

for entry in entries:
    duplicate = any(
        record.get('location') == entry['location']
        and record.get('location_level') == entry['location_level']
        and record.get('country') == entry['country']
        and record.get('province') == entry['province']
        for record in summary
    )
    if duplicate:
        raise ValueError(f"Duplicate candidate already exists: {entry['location']}")
    summary.append(entry)

screened.append({'source': 'INSP', 'date_of_screening': '2026-09-12', 'file_name': FILE_NAME})
write_atomic(SUMMARY_PATH, summary)
write_atomic(SCREENED_PATH, screened)
print(json.dumps({'new_entries': len(entries), 'updated_entries': 1, 'appended_history_existing': 1}))
