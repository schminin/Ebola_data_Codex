import json
import os
from pathlib import Path

ROOT = Path('/work')
SUMMARIES_PATH = ROOT / 'data/npi-summaries/npi_summary.json'
SCREENED_PATH = ROOT / 'data/npi-summaries/screened_reports.json'


def read_array(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, list):
        raise ValueError(f'{path} must contain a JSON array')
    return data


def atomic_write(path, data):
    temporary = path.with_name(f'{path.name}.{os.getpid()}.tmp')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temporary.replace(path)


summaries = read_array(SUMMARIES_PATH)
screened = read_array(SCREENED_PATH)
counts = {
    'new_entries': 0,
    'updated_additional_source': 0,
    'updated_description_or_dates': 0,
    'history_appended_existing': 0,
    'screened_appended': 0,
}


def history(source, date_report, file_name):
    return {'source': source, 'date_report': date_report, 'file_name': file_name}


def update_entry(index, source=None, report=None, append_description=None):
    entry = summaries[index]
    source_added = False
    description_changed = False
    if source and source not in entry['source']:
        entry['source'].append(source)
        source_added = True
        counts['updated_additional_source'] += 1
    if append_description and append_description not in entry['npi_description']:
        entry['npi_description'] += ' ' + append_description
        description_changed = True
        counts['updated_description_or_dates'] += 1
    if (source_added or description_changed) and report and not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
        entry['report_history'].append(report)
        counts['history_appended_existing'] += 1


who16 = history('AfroWHO', '2026-08-16', '2026-08-16_afro_who_reports.pdf')
update_entry(1, report=who16, append_description='WHO reported that active case finding, alert management and investigation, contact tracing, mortality surveillance, community-based surveillance, and surveillance at points of entry and control continued across affected and at-risk areas (16 August 2026).')
update_entry(3, report=history('AfricaCDC', '2026-08-15', '2026-08-14_bundibugyo_sitrep.pdf'), append_description='On 14 August 2026, daily contact follow-up reached 83.2% (13,987 of 16,802 listed contacts), below the operational threshold, with weaker performance in Haut-Uele (61.6%).')
update_entry(3, report=history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf'), append_description='On 15 August 2026, daily contact follow-up reached 85.3% (20,791 of 24,383 listed contacts); Haut-Uele remained weaker at 61.8%.')
update_entry(3, report=who16, append_description='WHO reported that 19,630 contacts were under follow-up on 16 August 2026, of whom 16,130 (82.2%) were seen; follow-up continued across affected and at-risk areas.')
update_entry(4, report=who16, append_description='WHO reported that safe and dignified burial capacity continued to expand across affected provinces, although timely coverage remained constrained by community resistance, insecurity, operational limitations and difficult access to some communities (16 August 2026).')
update_entry(8, report=who16, append_description='WHO reported that IPC capacity continued to be strengthened across affected areas through expanded IPC-ring interventions, decontamination capacity, supportive supervision and IPC supplies, although implementation remained uneven (16 August 2026).')
update_entry(13, report=who16, append_description='On 16 August 2026, 208,687 travellers were screened at points of entry and control (96.4% coverage); 94 of 107 designated points were operational, with particularly low functionality in Tshopo (35%).')
update_entry(113, source='AfroWHO', report=who16)
update_entry(117, source='AfricaCDC', report=history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'), append_description='On 12 August 2026, 200 taxi-moto association leaders in Butembo were briefed on RCCE and IPC.')
update_entry(117, report=history('AfricaCDC', '2026-08-13', '2026-08-13_bundibugyo_sitrep.pdf'), append_description='On 13 August 2026, 200 taxi-moto parking leaders in North Kivu were engaged on prevention measures.')
update_entry(117, report=history('AfricaCDC', '2026-08-15', '2026-08-14_bundibugyo_sitrep.pdf'), append_description='On 14 August 2026, 150 youth leaders and 50 taxi-moto parking leaders in North Kivu were engaged, with prevention-related rumours clarified.')
update_entry(119, source='AfricaCDC', report=history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'))
update_entry(139, source='AfricaCDC', report=history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'))

def add_entry(entry):
    summaries.append(entry)
    counts['new_entries'] += 1


add_entry({
    'source': ['AfricaCDC'],
    'report_history': [history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf')],
    'location': 'North Kivu',
    'starting_date': '2026-08-15',
    'end_date': None,
    'npi_description': 'Risk communication and community engagement in North Kivu: mass communication was conducted with the military community, and communication around 20 confirmed cases reached 113 household heads; 17 rumours were clarified (15 August 2026).',
})
add_entry({
    'source': ['AfricaCDC'],
    'report_history': [history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf')],
    'location': 'Tshopo',
    'starting_date': '2026-08-15',
    'end_date': None,
    'npi_description': 'A school-prevention work session was held in Tshopo province (15 August 2026).',
})

for source, file_name in [
    ('AfricaCDC', '2026-08-12_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-13_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-14_bundibugyo_sitrep.pdf'),
    ('AfricaCDC', '2026-08-15_bundibugyo_sitrep.pdf'),
    ('AfroWHO', '2026-08-16_afro_who_reports.pdf'),
]:
    if not any(record.get('file_name') == file_name for record in screened):
        screened.append({'source': source, 'date_of_screening': '2026-08-19', 'file_name': file_name})
        counts['screened_appended'] += 1

if counts['screened_appended'] != 5:
    raise ValueError(f"Expected 5 new screening records, found {counts['screened_appended']}")
atomic_write(SUMMARIES_PATH, summaries)
atomic_write(SCREENED_PATH, screened)
print(json.dumps(counts))
