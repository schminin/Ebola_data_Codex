import json
import os
from pathlib import Path

ROOT = Path('/work')
summary_path = ROOT / 'data/npi-summaries/npi_summary.json'
screened_path = ROOT / 'data/npi-summaries/screened_reports.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))

insp31 = {'source': 'INSP', 'date_report': '2026-09-01', 'file_name': '2026-08-31_INSP_report.pdf'}
cdc30 = {'source': 'AfricaCDC', 'date_report': '2026-08-31', 'file_name': '2026-08-30_bundibugyo_sitrep.pdf'}
cdc01 = {'source': 'AfricaCDC', 'date_report': '2026-09-01', 'file_name': '2026-09-01_bundibugyo_sitrep.pdf'}

description_updates = 0
source_updates = 0
history_appends = 0


def add_history(entry, history):
    global history_appends
    if any(item.get('file_name') == history['file_name'] for item in entry['report_history']):
        return
    entry['report_history'].append(history)
    history_appends += 1


def revise(index, sentence):
    global description_updates
    entry = summary[index]
    entry['npi_description'] += f' {sentence}'
    add_history(entry, insp31)
    description_updates += 1


def add_source(index, source, history):
    global source_updates
    entry = summary[index]
    if source not in entry['source']:
        entry['source'].append(source)
        source_updates += 1
    add_history(entry, history)


revise(4, 'On 31 August 2026, 71 safe and dignified burials were completed in Ituri from 93 burial alerts; 10 could not be completed.')
revise(13, 'On 31 August 2026, points of entry and control across the six affected provinces screened 98.5% of 276,254 travellers; 97.9% used handwashing facilities and 98.8% received sensitization.')
revise(24, 'On 31 August 2026, advocacy and prevention communication in Ituri involved Catholic parish and youth leaders in Nizi, traditional practitioners in Bunia, and village-level sensitization in Mungamba/Bamande.')
revise(69, 'On 31 August 2026, 16 of 30 IPC rings in Ituri were opened; 132 of 142 identified households and all 22 identified health facilities were decontaminated.')
revise(110, 'On 31 August 2026, 128 providers at 13 health facilities in Makiso-Kisangani, Mangobo, Tshopo, Kabondo and Lubunga health zones received briefings on implementing IPC measures.')
revise(113, 'On 31 August 2026, RCCE in Tshopo reached 1,038 people, resolved two refusals, clarified two rumours, and distributed prevention leaflets and posters.')
revise(139, 'On 31 August 2026, IPC teams supported 13 health facilities in five Tshopo health zones and decontaminated seven households, two latrines and two showers.')
revise(140, 'On 31 August 2026, North Kivu conducted 42 RCCE activities, including educational talks, household visits and mass sensitization; all eight identified rumours were clarified, five community incidents resolved, and traditional practitioners and school officials were briefed.')
revise(142, 'On 31 August 2026, 20 IPC rings were opened in North Kivu; 18 of 49 identified households and 47 of 56 health facilities were decontaminated.')
revise(143, 'On 31 August 2026, one of five IPC rings in Bas-Uele was opened and one of two identified health facilities was decontaminated; no household decontamination was reported.')
revise(147, 'On 31 August 2026, sensitization of civil-society actors in Bas-Uele began with FHI360 support.')
revise(148, 'On 31 August 2026, 48 safe and dignified burials were completed in North Kivu.')

add_source(153, 'AfricaCDC', cdc30)
add_source(110, 'AfricaCDC', cdc01)

screening_records = [
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-29_bundibugyo_sitrep.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-30_bundibugyo_sitrep.pdf'},
    {'source': 'INSP', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-31_INSP_report.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-09-01_bundibugyo_sitrep.pdf'},
]
for record in screening_records:
    if not any(item.get('file_name') == record['file_name'] for item in screened):
        screened.append(record)

for entry in summary:
    if len(set(entry['source'])) != len(entry['source']):
        raise ValueError('Duplicate source name found')
    files = [item.get('file_name') for item in entry['report_history'] if item.get('file_name')]
    if len(set(files)) != len(files):
        raise ValueError('Duplicate report-history file found')
screened_files = [item.get('file_name') for item in screened]
if len(set(screened_files)) != len(screened_files):
    raise ValueError('Duplicate screened-report file found')


def atomic_write(target, value):
    temp = target.with_name(f'{target.name}.tmp-{os.getpid()}')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, target)


atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps({
    'description_updates': description_updates,
    'source_updates': source_updates,
    'history_appends': history_appends,
    'total_npis': len(summary),
    'total_screened': len(screened),
}))
