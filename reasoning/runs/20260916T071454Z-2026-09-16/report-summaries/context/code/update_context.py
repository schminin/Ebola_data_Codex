import json
import os
from pathlib import Path

root = Path('/work/data/context-summaries')
context_path = root / 'context_summary.json'
screened_path = root / 'screened_reports.json'

def read_array(path):
    with path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value

def atomic_write(path, value):
    temp = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temp.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    temp.replace(path)

def find(context, category, location, prefix):
    for record in context:
        if record['category'] == category and record['location'] == location and record['context_description'].startswith(prefix):
            return record
    raise ValueError(f'Missing expected factor: {category} / {location} / {prefix}')

def add_history(record, source, date_report, file_name):
    if not any(item.get('file_name') == file_name for item in record['report_history']):
        record['report_history'].append({'source': source, 'date_report': date_report, 'file_name': file_name})

def add_source(record, source):
    if source not in record['source']:
        record['source'].append(source)

def add_detail(record, text):
    if text not in record['context_description']:
        record['context_description'] += text

context = read_array(context_path)
screened = read_array(screened_path)
who_file = '2026-09-13_afro_who_reports.pdf'
insp_file = '2026-09-13_INSP_report.pdf'

record = find(context, 'risk_assessment', None, 'A regional preparedness and prioritisation framework')
add_detail(record, ' As of 13 September 2026, WHO reports that 10 of 11 high-priority countries completed repeat readiness assessments and that their average readiness score increased from 55% to 61%. The Democratic Republic of the Congo is classified as Priority 1A; Uganda, the Central African Republic, South Sudan, the Republic of the Congo, Burundi and Rwanda as Priority 1B; and Angola, Ethiopia, the United Republic of Tanzania, Kenya and Zambia as Priority 2.')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'funding_resources', 'Democratic Republic of the Congo', 'The supply pipeline is only partly delivered')
add_detail(record, ' As of 13 September 2026, 92% of the emergency supply pipeline by value was delivered or in transit, while 9% was not yet ready for shipment; the increase in the unready share from 7% in the preceding update leaves a residual risk of delayed availability of response supplies.')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'surveillance_data_quality', 'Democratic Republic of the Congo', 'Africa CDC identifies weak alert escalation')
add_detail(record, ' On 13 September 2026, INSP reported national contact follow-up of 78.6%, down from 88.0% the day before and below the 85% threshold; performance was especially low in Sud-Ubangi (41.0%), Haut-Uele (65.7%) and North Kivu (69.2%). WHO reports that the weekly average for 7–13 September also declined, from 86.9% to 85.6%, and remained below its 95% target.')
add_history(record, 'INSP', '2026-09-14', insp_file)
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Haut-Uele Province', 'Infection-prevention-and-control readiness is weak')
add_detail(record, ' On 13 September 2026, INSP additionally reported no community IPC-kit distribution, no triage units in health facilities, and slow daily data reporting from health zones, compounding facility IPC gaps.')
add_history(record, 'INSP', '2026-09-14', insp_file)

record = find(context, 'health_system', 'North Kivu Province', 'Suspected-patient treatment capacity in North Kivu')
add_detail(record, ' On 13 September 2026, occupancy remained severely above capacity at 145.6%; 45% of hospitalized patients were managed outside designated treatment centres and no beds were available in Butembo or Katwa.')
add_history(record, 'INSP', '2026-09-14', insp_file)
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Bas-Uele Province', 'Bas-Uele care and referral capacity remains inadequate')
add_source(record, 'AfroWHO')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'North Kivu Province', 'No decontamination of locations where confirmed cases had stayed')
add_source(record, 'AfroWHO')
add_detail(record, ' On 13 September 2026, WHO reported that only 22.4% of identified affected households in North Kivu had been decontaminated, confirming the continued infection-prevention coverage gap.')
add_history(record, 'INSP', '2026-09-14', insp_file)
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Ituri Province', 'The Nzebi, Frigo and Galay points of control were on strike')
add_source(record, 'AfroWHO')
add_detail(record, ' On 13 September 2026, unpaid providers at the Nzebi, Galay and Base Yedi points of control remained on strike, continuing to disrupt operations.')
add_history(record, 'INSP', '2026-09-14', insp_file)
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Tshopo Province', 'Infection-prevention capacity in Tshopo was constrained')
add_source(record, 'AfroWHO')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Bas-Uele Province', 'Infection-prevention capacity in Bas-Uele remained inadequate')
add_source(record, 'AfroWHO')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'health_system', 'Democratic Republic of the Congo', 'During 31 August–6 September 2026')
add_detail(record, ' During 7–13 September, the share of investigated suspected cases isolated and transferred within 24 hours fell further to 50.4%, alongside declines in alert verification and investigation, indicating persistent gaps in the alert-management and referral cascade.')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'community_behavior', 'Tshopo Province', 'Public denial of the outbreak')
add_source(record, 'AfroWHO')
add_detail(record, ' On 13 September 2026, a rumour that a US$300 payment was offered for every case or death alert fuelled an infodemic in Tshopo; it was reported resolved within 48 hours.')
add_history(record, 'INSP', '2026-09-14', insp_file)
add_history(record, 'AfroWHO', '2026-09-13', who_file)

record = find(context, 'community_behavior', 'Democratic Republic of the Congo', 'Deaths are overwhelmingly occurring in the community')
add_detail(record, ' In the week ending 13 September 2026, WHO reports that 68.0% of confirmed deaths still occurred in the community despite a decline from the prior week. It identifies delayed detection, notification, referral and transfer; geographic and transport barriers; care seeking outside formal facilities; and community acceptance or trust as possible barriers to timely care.')
add_history(record, 'AfroWHO', '2026-09-13', who_file)

context.append({
    'source': ['INSP'],
    'report_history': [{'source': 'INSP', 'date_report': '2026-09-14', 'file_name': insp_file}],
    'category': 'environment_other',
    'location': 'Bas-Uele Province',
    'starting_date': '2026-09-13',
    'end_date': None,
    'context_description': 'Roads to some health zones and health areas in Bas-Uele were impassable on 13 September 2026, and limited transport further constrained field access and support activities.'
})

for item in [
    {'source': 'INSP', 'date_of_screening': '2026-09-16', 'file_name': insp_file},
    {'source': 'AfroWHO', 'date_of_screening': '2026-09-16', 'file_name': who_file},
]:
    if not any(existing.get('file_name') == item['file_name'] for existing in screened):
        screened.append(item)

atomic_write(context_path, context)
atomic_write(screened_path, screened)
