import json
import os

ROOT = '/work'
SCREENED_PATH = f'{ROOT}/data/pharma-summaries/screened_reports.json'
SUMMARY_PATH = f'{ROOT}/data/pharma-summaries/pharma_summary.json'
INPUT_FILES = [
    ('AfricaCDC', '2026-08-17_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-18_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-19_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-20_bundibugyo_sitrep.pdf'),
    ('INSP', '2026-08-23_INSP_report.pdf'),
    ('INSP', '2026-08-24_INSP_report.pdf'),
]

def read_array(file_name):
    with open(file_name, encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{file_name} is not a JSON array')
    return value

def atomic_write(file_name, value):
    temp_name = f'{file_name}.tmp-{os.getpid()}'
    with open(temp_name, 'w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temp_name, file_name)

def add_history(record, history):
    if not any(item.get('file_name') == history['file_name'] for item in record['report_history']):
        record['report_history'].append(history)

def add_source(record, source):
    if source not in record['source']:
        record['source'].append(source)

screened = read_array(SCREENED_PATH)
summary = read_array(SUMMARY_PATH)
screened_names = {item.get('file_name') for item in screened}
for _, file_name in INPUT_FILES:
    if file_name in screened_names:
        raise ValueError(f'already screened: {file_name}')

kits = summary[52]
if not kits['pharma_description'].startswith('Delivery of case-management (PECH) kits'):
    raise ValueError('expected Ituri case-management-kit record was not found')
add_source(kits, 'AfricaCDC')
kits['location'] = 'Ituri Province (Fataki and Lolwa health zones; Nia-Nia health zone; the CTE of Lita; and the CTEs of Rwampara and Mongbwalu)'
kits['pharma_description'] += ' Africa CDC reported for 17 August 2026 (published 18 August 2026) delivery of PECH kits to Fataki, Ituri Province; status at reporting: delivered. Africa CDC reported for 18 August 2026 (published 19 August 2026) delivery of 856 kg of PECH kits to Lolwa, Ituri Province; status at reporting: delivered.'
add_history(kits, {'source': 'AfricaCDC', 'date_report': '2026-08-18', 'file_name': '2026-08-17_bundibugyo_sitrep.pdf'})
add_history(kits, {'source': 'AfricaCDC', 'date_report': '2026-08-19', 'file_name': '2026-08-18_bundibugyo_sitrep.pdf'})

vaccine = summary[67]
if not vaccine['pharma_description'].startswith('Launch of the compassionate Ebola vaccination process using Ervebo'):
    raise ValueError('expected Ervebo campaign record was not found')
vaccine['pharma_description'] += ' INSP reported for 23 August 2026 (published 24 August 2026) that provincial trainers and health-zone teams in Tshopo were trained on Ebola vaccination, and that 18 actors in Buta health zone, Bas-Uele Province, were briefed in preparation for vaccination of people at higher risk; status at reporting: preparatory training and briefing under way.'
add_history(vaccine, {'source': 'INSP', 'date_report': '2026-08-24', 'file_name': '2026-08-23_INSP_report.pdf'})

summary.append({
    'source': ['AfricaCDC'],
    'report_history': [
        {'source': 'AfricaCDC', 'date_report': '2026-08-21', 'file_name': '2026-08-20_bundibugyo_sitrep.pdf'},
    ],
    'location': 'Tshopo Province',
    'starting_date': '2026-08-20',
    'end_date': None,
    'pharma_description': 'Delivery of 1,100 kg of medical-care inputs to Tshopo Province for Ebola clinical care, reported by Africa CDC for 20 August 2026 (published 21 August 2026); status at reporting: received.',
})

for source, file_name in INPUT_FILES:
    screened.append({'source': source, 'date_of_screening': '2026-08-26', 'file_name': file_name})

for record in summary:
    if not isinstance(record.get('source'), list) or len(record['source']) != len(set(record['source'])):
        raise ValueError('invalid or duplicate source array')
    if not isinstance(record.get('report_history'), list):
        raise ValueError('invalid report_history')

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
