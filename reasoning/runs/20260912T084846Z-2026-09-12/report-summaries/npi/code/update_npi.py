import json
import os
from pathlib import Path

BASE = Path('/work/data/npi-summaries')
SCREENING_PATH = BASE / 'screened_reports.json'
SUMMARY_PATH = BASE / 'npi_summary.json'
FILE_NAME = '2026-09-10_INSP_report.pdf'
REPORT = {'source': 'INSP', 'date_report': '2026-09-10', 'file_name': FILE_NAME}
SCREENING = {'source': 'INSP', 'date_of_screening': '2026-09-12', 'file_name': FILE_NAME}


def read_array(path):
    with path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{path} does not contain a JSON array')
    return value


def write_atomic(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temporary, path)


screened = read_array(SCREENING_PATH)
summary = read_array(SUMMARY_PATH)
if any(item.get('file_name') == FILE_NAME for item in screened if isinstance(item, dict)):
    raise ValueError('Report is already screened')

updates = {
    0: 'On 10 September 2026, alert investigation continued across five of the seven affected provinces: 2,254 alerts were reported, 1,846 (81.9%) verified, and all 429 validated suspected cases were investigated; 192 were transferred to transit or treatment centres.',
    3: 'On 10 September 2026, daily contact follow-up continued for 28,672 contacts across five reporting provinces, with 25,117 seen (87.6%): Ituri 90.0%, North Kivu 86.7%, Bas-Uele 77.6%, Haut-Uele 76.1% and Tshopo 72.9%. Contact listing around the first confirmed case was under way in South Ubangi.',
    4: 'On 10 September 2026, safe and dignified burial teams in Ituri completed 71 of 95 registered burial alerts (74.7%).',
    13: 'On 10 September 2026, all strategic points of entry and control were functional in Ituri, North Kivu, South Kivu, Tshopo and Haut-Uele. Of 180,107 travellers passing through them, 98.1% were screened, 98.0% used handwashing facilities and 99.3% received sensitization; Haut-Uele also received 84 thermal-screening devices to reinforce screening and surveillance at these points.',
    24: 'On 10 September 2026, Ituri conducted 24,627 household visits reaching 76,958 people, 1,499 educational talks reaching 19,657 people and 53 mass-sensitization activities reaching 3,468 people; a community dialogue was held with youth and church leaders in Shari health area, Rwampara health zone.',
    69: 'On 10 September 2026, Ituri opened 25 of 83 expected IPC rings, decontaminated 238 of 255 identified households and five of nine identified health facilities; no household IPC kits were provided.',
    110: 'On 10 September 2026, IPC follow-up in Tshopo covered 15 health facilities, and 159 providers were briefed.',
    113: 'On 10 September 2026, Tshopo conducted five mass-sensitization activities reaching 1,506 people across the five health zones of Kisangani, two educational talks reaching 80 people in Bafwasende and Mangobo, and 284 household visits reaching 1,589 people; three radio programmes and 12 prevention spots were broadcast.',
    119: 'On 10 September 2026, Haut-Uele opened all six expected IPC rings in Pawa health zone, decontaminated all seven identified households and both identified health facilities, and completed nine safe and dignified burials in Isiro, Wamba and Pawa.',
    132: 'On 10 September 2026, Haut-Uele conducted three mass-sensitization activities reaching 3,994 people, 103 educational talks reaching 525 people and 350 household visits reaching 2,329 people.',
    139: 'On 10 September 2026, in Bafwasende health zone, Tshopo decontaminated three rooms at Bafwandambo health centre and nine rooms in five households linked to the 23rd and 24th confirmed cases.',
    140: 'On 10 September 2026, North Kivu conducted 13,815 household visits reaching 48,370 people, 45 educational talks reaching 2,167 people and 21 mass-communication activities; prevention measures were followed up in three schools in Beni.',
    142: 'On 10 September 2026, North Kivu opened 28 of 30 expected IPC rings, decontaminated 10 of 27 identified households and 24 of 36 identified health facilities, and began training hygienists and safe-and-dignified-burial team members in Butembo and Musienene.',
    145: 'On 10 September 2026, Tshopo had installed eight of 15 expected triage units and supplied 500 litres of water to Wanie-Rukula as IPC/WASH support.',
    148: 'On 10 September 2026, safe and dignified burial teams in North Kivu completed 46 of 54 registered burial alerts (85.2%).',
}

added_sources = 0
updated = 0
histories_added = 0
for index, sentence in updates.items():
    entry = summary[index]
    if not isinstance(entry.get('source'), list):
        raise ValueError(f'Invalid source field at index {index}')
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        added_sources += 1
    if sentence not in entry['npi_description']:
        entry['npi_description'] += f' {sentence}'
        updated += 1
    if not isinstance(entry.get('report_history'), list):
        raise ValueError(f'Invalid report_history at index {index}')
    if not any(item.get('file_name') == FILE_NAME for item in entry['report_history'] if isinstance(item, dict)):
        entry['report_history'].append(REPORT.copy())
        histories_added += 1

summary.append({
    'source': ['INSP'],
    'report_history': [REPORT.copy()],
    'location': 'Musienene health zone (North Kivu)',
    'starting_date': '2026-09-10',
    'end_date': None,
    'npi_description': 'Two 3,000-litre water tanks were deployed at the Mususa point of control to construct two permanent handwashing facilities (10 September 2026).',
})
screened.append(SCREENING)
write_atomic(SUMMARY_PATH, summary)
write_atomic(SCREENING_PATH, screened)
print(json.dumps({'updated': updated, 'addedSources': added_sources, 'historiesAdded': histories_added, 'newEntries': 1, 'screened': 1}))
