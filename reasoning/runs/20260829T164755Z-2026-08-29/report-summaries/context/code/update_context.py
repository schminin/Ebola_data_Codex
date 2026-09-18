import json
import os
from pathlib import Path

base = Path('/work/data/context-summaries')
context_path = base / 'context_summary.json'
screened_path = base / 'screened_reports.json'

def load_array(path):
    with path.open(encoding='utf-8') as file:
        value = json.load(file)
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value

def atomically_write(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as file:
        json.dump(value, file, ensure_ascii=False, indent=2)
        file.write('\n')
    os.replace(temporary, path)

context = load_array(context_path)
screened = load_array(screened_path)

reports = {
    'r26': {'source': 'INSP', 'date_report': '2026-08-27', 'file_name': '2026-08-26_INSP_report.pdf'},
    'r27': {'source': 'INSP', 'date_report': '2026-08-28', 'file_name': '2026-08-27_INSP_report.pdf'},
}

def add_history(entry, report):
    if report['source'] not in entry['source']:
        entry['source'].append(report['source'])
    if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
        entry['report_history'].append(report)

def require_entry(index, category, location):
    entry = context[index]
    if entry['category'] != category or entry['location'] != location:
        raise ValueError(f'Unexpected context entry at index {index}')
    return entry

entry = require_entry(138, 'security_access', 'Ituri Province')
entry['context_description'] += ' As of 26 August 2026, the Avakubi point of control remained non-functional for security reasons.'
add_history(entry, reports['r26'])

entry = require_entry(150, 'surveillance_data_quality', 'Haut-Uele Province')
entry['context_description'] += ' On 27 August 2026, point-of-entry/control reporting completeness was still low at 72.7% (8 of 11 reports), limiting surveillance visibility.'
add_history(entry, reports['r27'])

entry = require_entry(156, 'surveillance_data_quality', 'Tshopo Province')
entry['context_description'] += ' On 26 August, only 7 of 20 points of entry/control were active, although reporting completeness was 85.7%; on 27 August, completeness fell to 71.4% (5 of 7 reports), leaving point-of-entry surveillance partly unobserved.'
add_history(entry, reports['r26'])
add_history(entry, reports['r27'])

entry = require_entry(181, 'surveillance_data_quality', 'Democratic Republic of the Congo')
entry['context_description'] += ' On 26 August 2026, national contact follow-up was 82.3%, below the 85% threshold, with low performance in Haut-Uele (61.0%), Bas-Uele (56.2%) and North Kivu (80.5%); INSP again attributes the Bas-Uele and Haut-Uele shortfalls to insufficient dedicated teams. On 27 August, national follow-up rose to 87.3%, above threshold, but remained low in Bas-Uele (60.4%) and North Kivu and Haut-Uele (both 84.0%); insufficient dedicated teams continued to constrain Bas-Uele.'
add_history(entry, reports['r26'])
add_history(entry, reports['r27'])

entry = require_entry(191, 'health_system', 'North Kivu Province')
entry['context_description'] += ' On 26 August 2026, overall occupancy rose to 103.9% and suspected-patient beds were further over capacity (175 patients for 142 beds). On 27 August, overall occupancy rose again to 105.5%; suspected-patient capacity remained exceeded.'
add_history(entry, reports['r26'])
add_history(entry, reports['r27'])

entry = require_entry(197, 'health_system', 'Ituri Province')
entry['context_description'] += ' On 26 August 2026, the Bambu CTE for confirmed patients and the Kigonze centre for suspected patients were saturated.'
add_history(entry, reports['r26'])

context.append({
    'source': ['INSP'],
    'report_history': [reports['r26']],
    'category': 'health_system',
    'location': 'North Kivu Province',
    'starting_date': '2026-08-26',
    'end_date': None,
    'context_description': 'No decontamination of locations where confirmed cases had stayed was carried out, and decontamination teams were absent in newly affected health zones, limiting infection-prevention capacity.',
})

context.append({
    'source': ['INSP'],
    'report_history': [reports['r27']],
    'category': 'community_behavior',
    'location': 'Haut-Uele Province',
    'starting_date': '2026-08-27',
    'end_date': None,
    'context_description': 'Some travellers at points of entry/control refused screening and handwashing, weakening adherence to outbreak-control measures.',
})

for report in reports.values():
    if not any(item.get('file_name') == report['file_name'] for item in screened):
        screened.append({'source': report['source'], 'date_of_screening': '2026-08-29', 'file_name': report['file_name']})

atomically_write(context_path, context)
atomically_write(screened_path, screened)
