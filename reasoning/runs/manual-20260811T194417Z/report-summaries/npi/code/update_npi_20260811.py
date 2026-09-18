import json
import os
from pathlib import Path

base = Path('/work/data/npi-summaries')
summary_path = base / 'npi_summary.json'
screened_path = base / 'screened_reports.json'
file_name = '2026-08-08_bundibugyo_sitrep.pdf'
source = 'AfricaCDC'
report_date = '2026-08-09'
screening_date = '2026-08-11'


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
    os.replace(temp, path)


summary = read_array(summary_path)
screened = read_array(screened_path)
if any(record.get('file_name') == file_name for record in screened if isinstance(record, dict)):
    raise ValueError(f'{file_name} is already screened')

descriptions = {
    0: 'DRC response teams conducted alert management and investigation, active case finding, retrospective case and community-death reviews, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. On 8 August, contact follow-up reached 84.6% nationally (87.7% in Ituri, 80.2% in North Kivu, and 76.1% in Haut-Uele).',
    1: 'DRC operated points of entry and points of control in affected provinces to screen travellers, direct handwashing, provide prevention messages, detect alerts, isolate suspected cases, and refer validated alerts. On 8 August, teams screened 135,404 travellers and reported nine alerts; five living alerts in Ituri were validated, isolated, and referred.',
    2: 'Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones. On 8 August, DRC reported 722 patients in isolation or Ebola treatment centres; Ituri had 501 patients occupying 840 beds, with saturation in Rwampara, ISTM, Nizi, and Bambu, and Haut-Uele had no standard Ebola treatment-centre capacity in its six affected health zones.',
    3: 'DRC maintained decentralized diagnostic testing through mobile and point-of-care laboratory capacity across affected provinces. On 8 August, laboratories analysed 400 samples.',
    4: 'IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff briefings and supervision, hand hygiene, bio-cleaning, PPE use, and IPC supplies. On 8 August, Ituri opened 25 IPC rings and identified 85 sites; North Kivu supported 76 facilities and briefed 229 providers.',
    5: 'Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 8 August, Ituri teams decontaminated 39 sites, while North Kivu teams decontaminated seven locations where cases had stayed.',
    6: 'Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on safe and dignified burial procedures. On 8 August, the safe and dignified burial response remained constrained in Ituri, where 15 burials were postponed.',
    8: 'DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets, and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 8 August, activities reached 4,213 people through household visits in Ituri, briefed 17 community leaders and clarified 16 rumours in North Kivu, and reached 2,332 people across 749 households in Haut-Uele.',
}

revised = 0
histories = 0
for index, description in descriptions.items():
    entry = summary[index]
    if not isinstance(entry, dict) or not isinstance(entry.get('source'), list) or not isinstance(entry.get('report_history'), list):
        raise ValueError(f'Invalid expected NPI entry at index {index}')
    changed = False
    if source not in entry['source']:
        entry['source'].append(source)
        changed = True
    if entry.get('npi_description') != description:
        entry['npi_description'] = description
        changed = True
        revised += 1
    if changed and not any(record.get('file_name') == file_name for record in entry['report_history'] if isinstance(record, dict)):
        entry['report_history'].append({'source': source, 'date_report': report_date, 'file_name': file_name})
        histories += 1

atomic_write(summary_path, summary)
screened.append({'source': source, 'date_of_screening': screening_date, 'file_name': file_name})
atomic_write(screened_path, screened)
print(json.dumps({'new_entries': 0, 'additional_source_updates': 0, 'revised_entries': revised, 'appended_history_records': histories}))
