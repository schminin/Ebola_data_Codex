import json
import os
from pathlib import Path

base = Path('/work/data/context-summaries')
summary_path = base / 'context_summary.json'
screened_path = base / 'screened_reports.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))
stats = {'added': 0, 'sourceAdded': 0, 'revised': 0, 'existingHistory': 0, 'screened': 0}
reports = {
    'who': {'source': 'AfroWHO', 'date_report': '2026-09-06', 'file_name': '2026-09-06_afro_who_reports.pdf'},
    'insp7': {'source': 'INSP', 'date_report': '2026-09-07', 'file_name': '2026-09-07_INSP_report.pdf'},
    'insp8': {'source': 'INSP', 'date_report': '2026-09-08', 'file_name': '2026-09-08_INSP_report.pdf'},
}

def get_entry(index, category, location):
    value = summary[index]
    if value['category'] != category or value['location'] != location:
        raise ValueError(f'unexpected entry at index {index}')
    return value

def add_history(value, report):
    if not any(h.get('file_name') == report['file_name'] for h in value['report_history']):
        value['report_history'].append(report.copy())
        stats['existingHistory'] += 1

def revise(index, category, location, report, addition, add_source=False):
    value = get_entry(index, category, location)
    changed = False
    if add_source and report['source'] not in value['source']:
        value['source'].append(report['source'])
        stats['sourceAdded'] += 1
        changed = True
    if addition not in value['context_description']:
        value['context_description'] += ' ' + addition
        changed = True
    add_history(value, report)
    if changed:
        stats['revised'] += 1

# WHO, 6 September 2026.
revise(8, 'funding_resources', 'Democratic Republic of the Congo', reports['who'], 'On 4 September 2026, the Government launched a revised 180-day multisectoral response plan estimated to require US$1.3 billion; WHO states that rapid resource mobilization is critical to deliver the planned scale-up.')
revise(17, 'surveillance_data_quality', 'Democratic Republic of the Congo', reports['who'], 'WHO cautioned on 6 September 2026 that the latest national trends should be interpreted cautiously because of reporting delays and retrospective data reconciliation.')
revise(18, 'surveillance_data_quality', 'Democratic Republic of the Congo', reports['who'], 'During 31 August–6 September 2026, daily contact follow-up improved to 86.9% from 84.6% in the preceding period but remained below the ≥95% target, leaving a persistent monitoring gap despite the high workload.')
revise(49, 'risk_assessment', 'Democratic Republic of the Congo', reports['who'], 'On 6 September 2026, WHO maintained the risk of further spread as very high within the Democratic Republic of the Congo and high for neighbouring land-bordering countries, citing sustained transmission, geographic expansion, high mortality, population mobility, insecurity and persistent response challenges.')
revise(73, 'funding_resources', 'Democratic Republic of the Congo', reports['who'], 'As of 6 September 2026, 93% of the emergency supply pipeline by value was delivered or in transit, but 7% was not yet ready for shipment; international suppliers accounted for about 83% of procurement value, making timely international shipment and onward distribution important constraints.')
revise(141, 'community_behavior', 'Democratic Republic of the Congo', reports['who'], 'In the week ending 6 September 2026, 75.0% of confirmed deaths occurred in the community, up from 56.6% two weeks earlier; WHO says the persistent high community mortality may reflect delayed detection, notification, referral or transfer, limited recognition of severity, geographic and transport barriers, care outside formal facilities, and acceptance or trust barriers.')
revise(160, 'health_system', 'Democratic Republic of the Congo', reports['who'], 'On 6 September 2026, WHO reported that IPC implementation remained uneven in intense or expanding transmission areas: only 30% of expected IPC rings were activated in Ituri and 33% in North Kivu, while household decontamination in North Kivu reached 29%, sustaining infection-prevention gaps.')
revise(206, 'surveillance_data_quality', 'Bas-Uele Province', reports['who'], 'WHO reported point-of-entry/control reporting completeness of 34.6% in Bas-Uele on 6 September 2026, continuing to limit visibility of surveillance performance.', True)
revise(220, 'health_system', 'Democratic Republic of the Congo', reports['who'], 'As of 6 September 2026, WHO continued to identify healthcare-worker infections as a major concern (167 confirmed infections and 47 deaths), signalling persistent healthcare-associated transmission risk and workforce depletion.')

# INSP, 7–8 September 2026.
revise(163, 'health_system', 'Haut-Uele Province', reports['insp7'], 'On 7 September 2026, the Pawa treatment centre lacked sanitation facilities and the Isiro centre lacked adequate space, water and reliable electricity, constraining safe care capacity.')
revise(163, 'health_system', 'Haut-Uele Province', reports['insp8'], 'On 8 September 2026, Haut-Uele treatment-bed occupancy had eased to 36.6%, but the reported facility constraints at Pawa and Isiro remained unresolved.')
revise(189, 'health_system', 'Haut-Uele Province', reports['insp7'], 'On 7 September 2026, only 8 of 30 health facilities under surveillance (26.7%) had a functional triage unit, while persistent unavailability of household kits limited support activities.')
revise(201, 'health_system', 'North Kivu Province', reports['insp7'], 'On 7 September 2026, only 13 of 26 identified households had been decontaminated, and teams still required activation and training in Biena, Masereka, Kyondo, Mabalako and Vuhovi Health Zones.')
revise(201, 'health_system', 'North Kivu Province', reports['insp8'], 'On 8 September 2026, the same 13 households had been decontaminated out of 47 identified, indicating that the coverage gap had widened as the number of identified households increased.')
revise(207, 'security_access', 'Ituri Province', reports['insp7'], 'Insecurity continued to prevent commissioning of the Avakubi point of control on 7 September 2026.')
revise(207, 'security_access', 'Ituri Province', reports['insp8'], 'The Avakubi point of control remained blocked by insecurity on 8 September 2026.')
revise(210, 'health_system', 'Ituri Province', reports['insp7'], 'On 7 September 2026, non-payment-related strikes also affected the Nzebi, Galay, Pluto and Bey points of control, disrupting their operations.')

summary.extend([
    {
        'source': ['AfroWHO'],
        'report_history': [reports['who'].copy()],
        'category': 'health_system',
        'location': 'Democratic Republic of the Congo',
        'starting_date': '2026-08-31',
        'end_date': None,
        'context_description': 'During 31 August–6 September 2026, all validated suspected cases were investigated, but only 53.2% were isolated and transferred to treatment centres, revealing a substantial gap between detection and referral or isolation.'
    },
    {
        'source': ['INSP'],
        'report_history': [reports['insp7'].copy()],
        'category': 'community_behavior',
        'location': 'Mangobo Health Zone',
        'starting_date': '2026-09-07',
        'end_date': None,
        'context_description': 'In Bethsaïda health area, rumours that the response is an “Ebola business” preceded an attack on response teams; in Matete health area, 11 contacts refused follow-up, limiting acceptance of outbreak-control activities.'
    }
])
stats['added'] = 2

for report in reports.values():
    if not any(item.get('file_name') == report['file_name'] for item in screened):
        screened.append({'source': report['source'], 'date_of_screening': '2026-09-09', 'file_name': report['file_name']})
        stats['screened'] += 1

def atomic_write(path, data):
    temp = path.with_name(path.name + f'.tmp-{os.getpid()}')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temp, path)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps(stats))
