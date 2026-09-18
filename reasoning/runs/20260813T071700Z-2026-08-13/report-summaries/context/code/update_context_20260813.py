import json
import os
from pathlib import Path

base = Path('/work/data/context-summaries')
context_path = base / 'context_summary.json'
screened_path = base / 'screened_reports.json'
file_name = '2026-07-10_bundibugyo_sitrep.pdf'
report = {
    'source': 'AfricaCDC',
    'date_report': '2026-08-11',
    'file_name': file_name,
}


def read_array(path):
    with path.open(encoding='utf-8') as fh:
        value = json.load(fh)
    if not isinstance(value, list):
        raise ValueError(f'{path} is not a JSON array')
    return value


def atomic_write(path, value):
    temp_path = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    try:
        with temp_path.open('w', encoding='utf-8') as fh:
            json.dump(value, fh, ensure_ascii=False, indent=2)
            fh.write('\n')
        os.replace(temp_path, path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


context = read_array(context_path)
screened = read_array(screened_path)
if any(isinstance(item, dict) and item.get('file_name') == file_name for item in screened):
    raise ValueError(f'Report is already screened: {file_name}')

source_additions = 0
revisions = 0
history_appended = 0


def update(index, category, location, description_append, add_source):
    global source_additions, revisions, history_appended
    item = context[index]
    if item.get('category') != category or item.get('location') != location:
        raise ValueError(f'Unexpected context entry at index {index}')
    if add_source and report['source'] not in item['source']:
        item['source'].append(report['source'])
        source_additions += 1
    if description_append:
        item['context_description'] += f' {description_append}'
        revisions += 1
    if not any(history.get('file_name') == file_name for history in item['report_history']):
        item['report_history'].append(report)
        history_appended += 1


update(62, 'health_system', 'Ituri Province',
       'For data as of 10 August 2026, Africa CDC reports 49.3% treatment-centre occupancy in Ituri (417 patients on 845 beds), but saturation continued at the Rwampara, ISTM and Nizi centres, indicating locally uneven care-capacity pressure.', False)
update(150, 'surveillance_data_quality', 'Haut-Uele Province',
       'Africa CDC reports that Haut-Uele transmitted no daily data for 10 August 2026, continuing the gap in provincial surveillance reporting.', False)
update(152, 'health_system', 'Tshopo Province', None, True)
update(160, 'health_system', 'Democratic Republic of the Congo',
       'For data as of 10 August 2026, Africa CDC reports that infection-prevention and control and safe-burial operations in Ituri, North Kivu and Tshopo remained constrained by incomplete reporting, partial decontamination and infection-control gaps.', True)
update(163, 'health_system', 'Haut-Uele Province',
       'Africa CDC reports for data as of 10 August 2026 that Haut-Uele still has no standard treatment-centre capacity in its six affected health zones.', False)
update(179, 'security_access', 'North Kivu Province', None, True)
update(181, 'surveillance_data_quality', 'Democratic Republic of the Congo',
       'For data as of 10 August 2026, the reported 82.7% follow-up rate covers only currently listed contacts: about eight contacts are listed per confirmed case versus an expected 40–60, so Africa CDC estimates actual contact-tracing coverage at only 12–18% and says the headline rate overestimates true coverage.', False)

screened.append({
    'source': 'AfricaCDC',
    'date_of_screening': '2026-08-13',
    'file_name': file_name,
})

atomic_write(context_path, context)
atomic_write(screened_path, screened)
print(json.dumps({
    'sourceAdditions': source_additions,
    'revisions': revisions,
    'historyAppended': history_appended,
    'screened': 1,
}))
