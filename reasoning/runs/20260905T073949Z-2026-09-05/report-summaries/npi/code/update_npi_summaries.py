import json
import os
from pathlib import Path

root = Path('/work/data/npi-summaries')
summary_path = root / 'npi_summary.json'
screened_path = root / 'screened_reports.json'

def read_array(path):
    with path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value

def atomic_write(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    temporary.replace(path)

summary = read_array(summary_path)
screened = read_array(screened_path)
summary_count = len(summary)
screened_count = len(screened)
edited = set()
history_appended = 0
source_additions = 0

def add_history(index, source, date_report, file_name):
    global history_appended
    entry = summary[index]
    if not any(item.get('file_name') == file_name for item in entry['report_history']):
        entry['report_history'].append({'source': source, 'date_report': date_report, 'file_name': file_name})
        history_appended += 1
    edited.add(index)

def add_source(index, source):
    global source_additions
    if source not in summary[index]['source']:
        summary[index]['source'].append(source)
        source_additions += 1
    edited.add(index)

def add_description(index, sentence):
    if sentence not in summary[index]['npi_description']:
        summary[index]['npi_description'] += ' ' + sentence
    edited.add(index)

insp02 = '2026-09-02_INSP_report.pdf'
insp03 = '2026-09-03_INSP_report.pdf'
who = '2026-08-23_afro_who_reports.pdf'

updates = [
    (0, 'On 2 September 2026, alert investigation continued across the six affected provinces: 2,585 of 2,610 alerts were verified, and all 433 validated suspected alerts were investigated. On 3 September 2026, 1,512 of 1,792 alerts were verified across five reporting provinces, and all 345 validated suspected alerts were investigated.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (3, 'On 2 September 2026, daily contact follow-up reached 17,910 of 20,711 contacts (86.5%) across the affected provinces; coverage was lowest in Tshopo (59.8%) and Bas-Uele (67.0%). On 3 September 2026, 21,678 of 24,497 contacts (88.5%) were followed up, with lower coverage in Tshopo (68.1%) and Bas-Uele (69.6%).', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (13, 'On 2 September 2026, traveller screening, handwashing and prevention sensitization continued at points of entry and control across the six affected provinces: 97.8% of 252,527 travellers were screened, 97.9% used handwashing facilities and 98.8% were sensitized. On 3 September 2026, these measures continued, with 98.1% of 255,169 travellers screened, 98.7% using handwashing facilities and 98.7% sensitized.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (24, 'On 2 September 2026, Ituri RCCE teams supported response activities around 52 community deaths in 10 health zones. On 3 September 2026, RCCE support around recent confirmed cases included a mass sensitization session at a bereavement in Nia-Nia health zone and engagement of the Bahema Banywagi chiefdom in Motumbi health area, Lita health zone.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (69, 'On 2 September 2026, Ituri opened 18 of 55 identified IPC rings, decontaminated 133 of 143 identified households and all 11 identified health facilities. On 3 September 2026, Ituri opened 20 rings around 27 cases, decontaminated 140 of 151 identified households and seven of nine identified health facilities, and provided 15 household IPC kits.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (113, 'On 2 September 2026, RCCE in Tshopo sensitized 3,634 people, distributed prevention materials, clarified two rumours and trained community leaders in the Lundi and Kenge health areas of Bafwasende health zone. On 3 September 2026, RCCE sensitized 1,049 people, clarified two rumours, collected two community-feedback items, distributed prevention materials and continued community-relay training.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (139, 'On 2 September 2026, IPC teams continued decontamination at PEKIS and supported 11 health facilities in five Tshopo health zones, briefing 116 providers on IPC measures. On 3 September 2026, community resistance prevented opening an IPC ring around the 20th case; five rooms at Kabondo General Referral Hospital were decontaminated, and IPC follow-up covered 13 health facilities in five health zones.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (145, 'On 3 September 2026, seven triage units were installed during IPC follow-up at health facilities in Makiso-Kisangani, Kabondo, Tshopo, Lubunga and Mangobo health zones; 46 of 79 facilities under surveillance had IPC kits and a triage circuit.', [('INSP', '2026-09-04', insp03)]),
    (147, 'On 2 September 2026, Bas-Uele sensitized 1,278 people in health facilities and among pregnant women, briefed 50 motorcycle-taxi representatives in Buta, conducted handwashing promotion activities in Buta and Bili health-zone schools, supported community-based surveillance in Monga health zone and broadcast an interactive prevention programme on Rubi radio in Buta. On 3 September 2026, 50 young people in Buta were briefed and a training session for 160 young people, civil-society members, media workers and motorcycle-taxi representatives was completed; prevention messaging also covered schools in Dingila, the Monga market and university, and community-based surveillance was intensified in Aketi health zone.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)]),
    (148, 'On 2 September 2026, safe-and-dignified-burial teams buried four confirmed cases at the Mankizo and Bundji cemeteries in North Kivu. On 3 September 2026, they buried two confirmed cases and one community death in North Kivu.', [('INSP', '2026-09-03', insp02), ('INSP', '2026-09-04', insp03)])
]

for index, description, histories in updates:
    add_description(index, description)
    for history in histories:
        add_history(index, *history)

add_source(140, 'AfroWHO')
add_description(140, 'WHO, in a report with data through 23 August 2026, also described expanded RCCE in North Kivu, including outreach to motorcycle-taxi associations and targeted household and community activities. On 2 September 2026, North Kivu RCCE conducted 6,033 household visits reaching 19,680 people, held 83 educational talks and resolved 11 of 15 captured feedback or misinformation items within 48 hours. On 3 September 2026, it conducted 5,980 household visits reaching 17,624 people, held 58 educational talks, ran three mass-communication activities and began school-based interventions in hotspot zones.')
add_history(140, 'AfroWHO', None, who)
add_history(140, 'INSP', '2026-09-03', insp02)
add_history(140, 'INSP', '2026-09-04', insp03)

summary.append({
    'source': ['INSP'],
    'report_history': [{'source': 'INSP', 'date_report': '2026-09-04', 'file_name': insp03}],
    'location': 'Bas-Uele',
    'starting_date': '2026-09-03',
    'end_date': None,
    'npi_description': 'A functional screening and triage system was established at Buta General Referral Hospital in Bas-Uele (3 September 2026).'
})

for record in [
    {'source': 'AfroWHO', 'date_of_screening': '2026-09-05', 'file_name': who},
    {'source': 'INSP', 'date_of_screening': '2026-09-05', 'file_name': insp02},
    {'source': 'INSP', 'date_of_screening': '2026-09-05', 'file_name': insp03}
]:
    if any(item.get('file_name') == record['file_name'] for item in screened):
        raise ValueError(f"Report already screened: {record['file_name']}")
    screened.append(record)

if len(summary) != summary_count + 1 or len(screened) != screened_count + 3:
    raise ValueError('Unexpected output record count')
if history_appended != 22 or source_additions != 1:
    raise ValueError(f'Unexpected update counts: history={history_appended}, source={source_additions}')

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps({'new_entries': 1, 'revised_entries': len(edited), 'source_additions': source_additions, 'appended_history_existing': history_appended, 'screened_added': 3}))
