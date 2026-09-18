import json
import os
from pathlib import Path

base = Path('/work/data/context-summaries')
summary_path = base / 'context_summary.json'
screened_path = base / 'screened_reports.json'

def read_array(file_path):
    with file_path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{file_path} must contain a JSON array')
    return value

def atomic_write(file_path, value):
    temporary = file_path.with_name(f'{file_path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temporary, file_path)

summary = read_array(summary_path)
screened = read_array(screened_path)
report = {
    'source': 'INSP',
    'date_report': '2026-09-01',
    'file_name': '2026-08-31_INSP_report.pdf',
}

def update(index, addition):
    entry = summary[index]
    if addition not in entry['context_description']:
        entry['context_description'] += addition
    if report['source'] not in entry['source']:
        entry['source'].append(report['source'])
    if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
        entry['report_history'].append(report.copy())

update(181, ' On 31 August 2026, national contact follow-up improved to 88.0%, above the 85% threshold, but Bas-Uele remained weak because of insufficient dedicated teams.')
update(156, ' On 31 August 2026, point-of-entry/control reporting completeness fell to 41% (7/17), leaving Tshopo point-of-entry surveillance partly unobserved.')
update(191, ' On 31 August 2026, overall North Kivu treatment-bed occupancy rose further to 128.6% (283 patients for 220 beds), worsening the capacity strain.')
update(96, ' On 31 August 2026, community resistance in Ituri included 20 refusals of isolation, nine bodies left unswabbed because of resistance, and resistance in Bambu, Fataki and Mandima.')
update(37, ' On 31 August 2026, two further escapes were recorded in Rwampara and Nizi, including one detainee left without a guard.')
update(176, ' On 31 August 2026, resistance around bodies persisted in Haut-Uele, where 10 of 24 health areas were mapped as areas of resistance.')
update(202, ' On 31 August 2026, Magambe point of control in Haut-Uele reported a high rate of refusals of screening and handwashing.')

def add(category, location, description):
    summary.append({
        'source': ['INSP'],
        'report_history': [report.copy()],
        'category': category,
        'location': location,
        'starting_date': '2026-08-31',
        'end_date': None,
        'context_description': description,
    })

add('health_system', 'Ituri Province', 'Insufficient decontamination teams in Fataki, Mangala and Nizi Health Zones constrained infection-prevention capacity on 31 August 2026.')
add('health_system', 'Ituri Province', 'The Nzebi, Frigo and Galay points of control were on strike because personnel had not been paid, disrupting point-of-control operations in Ituri on 31 August 2026.')
add('security_access', 'Ituri Province', 'The Pont Ituri point of control remained non-functional for security reasons on 31 August 2026, constraining response access and surveillance in Ituri.')
add('security_access', 'Ituri Province', 'Permanent security at the Mudzibala point of control was insufficient because uniformed personnel were not engaged, weakening site security on 31 August 2026.')
add('health_system', 'South Kivu Province', 'Kavimvira, Kalundu Port SNCC and Baraka points of entry lacked isolation facilities on 31 August 2026, limiting their capacity to manage suspect travellers safely.')

screening_records = [
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-29_bundibugyo_sitrep.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-30_bundibugyo_sitrep.pdf'},
    {'source': 'INSP', 'date_of_screening': '2026-09-02', 'file_name': '2026-08-31_INSP_report.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-09-02', 'file_name': '2026-09-01_bundibugyo_sitrep.pdf'},
]
seen_files = {item.get('file_name') for item in screened}
for item in screening_records:
    if item['file_name'] not in seen_files:
        screened.append(item)
        seen_files.add(item['file_name'])

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
