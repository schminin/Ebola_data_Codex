import json
import os
import tempfile

SUMMARY_PATH = '/work/data/npi-summaries/npi_summary.json'
SCREENED_PATH = '/work/data/npi-summaries/screened_reports.json'

REPORTS = {
    'r8': {'source': 'INSP', 'date_report': '2026-08-09', 'file_name': '2026-08-08_INSP_report.pdf'},
    'r9': {'source': 'INSP', 'date_report': '2026-08-10', 'file_name': '2026-08-09_INSP_report.pdf'},
    'r10': {'source': 'INSP', 'date_report': '2026-08-11', 'file_name': '2026-08-10_INSP_report.pdf'},
    'r11': {'source': 'INSP', 'date_report': '2026-08-12', 'file_name': '2026-08-11_INSP_report.pdf'},
}

UPDATES = [
    (3, ['r8', 'r9', 'r10', 'r11'], 'Contact follow-up continued across the five affected provinces on 8-11 August 2026 (84.6%, 86.7%, 82.7%, and 82.4% of listed contacts reached, respectively); in Ituri, contact listing around cases in Rwampara health zone was supported on 10 and 11 August.'),
    (4, ['r8', 'r9', 'r10'], 'Safe and dignified burial activities continued in Ituri on 8-10 August 2026, though community resistance delayed or prevented 15 burials on 8 August, 10 on 9 August, and 14 on 10 August.'),
    (7, ['r9'], 'The 80-bed Kasenyi Ebola treatment centre in Ituri was inaugurated on 9 August 2026.'),
    (13, ['r8', 'r9', 'r10', 'r11'], 'Traveller screening at points of entry and control continued on 8-11 August 2026 in Ituri, North Kivu, Haut-Uele and Tshopo, screening 106,546 to 216,357 travellers per day (97-99.7% coverage where reported). Operational coverage remained limited in Haut-Uele (10 of 38 priority sites) and Tshopo (6 of 19 sites).'),
    (17, ['r8', 'r9', 'r10', 'r11'], 'Environmental decontamination continued on 8-11 August 2026: 39 of 85 identified sites in Ituri were decontaminated on 8 August, 47 sites on 9 August, 55 sites on 10 August, and 80 of 83 sites on 11 August. In Tshopo, four households and two health facilities were decontaminated on 10 and 11 August.'),
    (24, ['r8', 'r9', 'r10', 'r11'], 'Risk communication and community outreach continued in Ituri on 8-11 August 2026, including market and household outreach, briefings of community relays, educational talks, mass sensitization and radio programming; reported reach ranged from 4,213 people through household visits on 8 August to 7,404 people through combined outreach activities on 11 August.'),
    (69, ['r8', 'r9', 'r10', 'r11'], 'The IPC ring approach around cases continued in Ituri on 8-11 August 2026, with 25, 20, 23 and 19 rings reported opened, respectively.'),
    (70, ['r8', 'r9', 'r10', 'r11'], 'Safe and dignified burial activities continued in North Kivu on 8-11 August 2026; reports recorded 36, 52, 54 and 31 safe-burial activities, respectively, with two failures attributed to community resistance on 11 August.'),
    (72, ['r8', 'r9', 'r10', 'r11'], 'IPC support in North Kivu continued on 8-11 August 2026, including accompaniment of health facilities and briefings of providers; on 11 August, 48 point-of-control providers in the Beni and Butembo pools were briefed on surveillance, IPC and risk communication. In South Kivu, 50 people deprived of liberty were trained on IPC in Nyangezi and Kadutu health zones on 11 August.'),
    (74, ['r8', 'r9', 'r10'], 'Risk communication and community engagement continued in North Kivu on 8-10 August 2026, including communication around confirmed cases, outreach to household heads, clarification of rumours, resolution of reported community incidents, and a guided visit to the Kitatumba Ebola treatment centre for 17 community leaders.'),
    (110, ['r10', 'r11'], 'IPC operations continued in four Tshopo health zones on 10 and 11 August 2026, including four IPC rings and decontamination of four households and two health facilities.'),
    (112, ['r10'], 'On 10 August 2026, a body at Kisangani health centre in Tshopo was prepared for safe and dignified burial.'),
    (113, ['r10', 'r11'], 'Risk communication and community engagement continued in Tshopo on 10 and 11 August 2026 through household visits, briefings of community and health-zone leaders, and sensitization activities; 771 people were reached through household visits on 10 August and 889 on 11 August.'),
    (119, ['r11'], 'On 11 August 2026, decontamination and safe and dignified burial activities in Wamba health zone were reported as disrupted after the zonal Red Cross suspension; triage compliance was checked at two facilities in Isiro.'),
    (130, ['r11'], 'On 11 August 2026, 61 contacts were discharged from cantonment sites in South Kivu.'),
    (132, ['r8', 'r9'], 'Community sensitization continued in Haut-Uele on 8 and 9 August 2026: 2,332 people were reached through household visits across Isiro, Wamba and Pawa on 8 August, and mass sensitization in Isiro and Wamba reached 8,602 people on 9 August.'),
]


def read_array(path):
    with open(path, encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value


def atomic_write(path, value):
    directory = os.path.dirname(path)
    fd, temporary = tempfile.mkstemp(dir=directory, prefix='.npi-update-', suffix='.json')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write('\n')
        os.replace(temporary, path)
    except BaseException:
        if os.path.exists(temporary):
            os.unlink(temporary)
        raise


summary = read_array(SUMMARY_PATH)
screened = read_array(SCREENED_PATH)
description_updates = source_additions = history_appends = 0

for index, report_keys, note in UPDATES:
    entry = summary[index]
    if not isinstance(entry.get('source'), list) or not isinstance(entry.get('report_history'), list):
        raise ValueError(f'Malformed NPI entry {index}')
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        entry['source'] = list(dict.fromkeys(entry['source']))
        source_additions += 1
    if note not in entry['npi_description']:
        entry['npi_description'] = f"{entry['npi_description'].rstrip()} {note}"
        description_updates += 1
    for key in report_keys:
        report = REPORTS[key]
        if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
            entry['report_history'].append(report)
            history_appends += 1

screened_appends = 0
for report in REPORTS.values():
    if not any(item.get('file_name') == report['file_name'] for item in screened):
        screened.append({'source': 'INSP', 'date_of_screening': '2026-08-14', 'file_name': report['file_name']})
        screened_appends += 1

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
print(json.dumps({
    'description_updates': description_updates,
    'source_additions': source_additions,
    'history_appends': history_appends,
    'screened_appends': screened_appends,
    'summary_length': len(summary),
    'screened_length': len(screened),
}))
