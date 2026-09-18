import json
import os

SUMMARY = '/work/data/npi-summaries/npi_summary.json'
SCREENED = '/work/data/npi-summaries/screened_reports.json'

def read_array(path):
    with open(path, encoding='utf-8') as f:
        value = json.load(f)
    if not isinstance(value, list):
        raise ValueError(f'{path} is not a JSON array')
    return value

summary = read_array(SUMMARY)
screened = read_array(SCREENED)

files = [
    {'file_name': '2026-09-09_bundibugyo_sitrep.pdf', 'source': 'AfricaCDC', 'date_report': '2026-09-10'},
    {'file_name': '2026-09-13_bundibugyo_sitrep.pdf', 'source': 'AfricaCDC', 'date_report': '2026-09-14'},
    {'file_name': '2026-09-14_INSP_report.pdf', 'source': 'INSP', 'date_report': '2026-09-15'},
    {'file_name': '2026-09-15_INSP_report.pdf', 'source': 'INSP', 'date_report': '2026-09-16'},
]
r14, r15 = files[2], files[3]
counts = {'newEntries': 0, 'additionalSource': 0, 'revised': 0, 'historyAppended': 0}

publication_dates = {r['file_name']: r['date_report'] for r in files}
for record in summary:
    for history in record.get('report_history', []):
        if history.get('file_name') in publication_dates:
            history['date_report'] = publication_dates[history['file_name']]

def add_history(record, report):
    history = record.setdefault('report_history', [])
    if not any(h.get('file_name') == report['file_name'] for h in history):
        history.append({'source': report['source'], 'date_report': report['date_report'], 'file_name': report['file_name']})
        counts['historyAppended'] += 1

def update(index, sentence, reports):
    record = summary[index]
    changed = False
    if sentence not in record['npi_description']:
        record['npi_description'] += ' ' + sentence
        changed = True
    sources = record.setdefault('source', [])
    for report in reports:
        if report['source'] not in sources:
            sources.append(report['source'])
            counts['additionalSource'] += 1
        add_history(record, report)
    if changed:
        counts['revised'] += 1

update(0, 'On 14 September 2026, 2,022 alerts were recorded in six reporting provinces; 1,568 were verified, 413 validated as suspected alerts and 408 investigated, with 207 referred to transit or treatment centres. On 15 September 2026, 2,590 alerts were recorded across seven provinces; 1,963 were verified, all 423 validated suspected alerts were investigated, and 185 were referred to transit or treatment centres.', [r14, r15])
update(3, 'Contact follow-up was 89.3% (31,389/35,158) across reporting provinces on 14 September 2026 and 87.4% (28,065/32,094) on 15 September 2026; coverage remained lower in Tshopo, Bas-Uele and Sud Ubangi.', [r14, r15])
update(11, 'Isolation of suspected and confirmed cases continued, with 938 patients in isolation or treatment centres on 14 September 2026 and 930 on 15 September 2026.', [r14, r15])
update(13, 'On 14 September 2026, 260,546 travellers passed through points of entry and control, with 98.1% screened, 97.9% using handwashing measures and 99.0% receiving sensitization. On 15 September, 275,520 travellers passed through these sites, with 98.1% screened, 97.6% using handwashing measures and 99.1% receiving sensitization; the Butuhe control point in Kalunguta was activated and construction of control-point cabins continued at Kasitu and Mukulia.', [r14, r15])
update(17, 'Environmental decontamination and related IPC support continued across Ituri, North Kivu, Tshopo, Haut-Uele, Bas-Uele and Sud Ubangi on 14-15 September 2026, including health-facility and household decontamination and disinfection of premises visited by suspected cases.', [r14, r15])
update(24, 'On 14-15 September 2026, community engagement in Ituri continued through household visits, educational talks, mass sensitization, community-alert reporting and support for contact prelisting, household decontamination and safe burials.', [r14, r15])
update(69, 'On 14 September 2026, Ituri opened 21 of 57 expected IPC rings, decontaminated 74 of 74 identified households and 7 of 7 health facilities. On 15 September, 26 of 42 expected rings were open, 89 of 93 identified households and all 8 identified health facilities were decontaminated, and 33 hygiene kits were provided in Mongbwalu.', [r14, r15])
update(74, 'On 14-15 September 2026, North Kivu continued household visits, educational talks, mass communication, prevention messaging and community-alert reporting; communication in Mususa, Butembo, also addressed barrier measures and alert reporting.', [r14, r15])
update(113, 'On 14-15 September 2026, Tshopo continued household visits, radio broadcasts and community-alert engagement as part of risk communication and community engagement.', [r14, r15])
update(119, 'On 14 September 2026, Haut-Uele opened 2 of 5 expected IPC rings, decontaminated 5 of 10 identified households and 1 of 1 health facility. On 15 September, 6 of 9 expected rings were open, 26 of 32 households and all 6 identified health facilities were decontaminated, and safe and dignified burial activities continued.', [r14, r15])
update(132, 'On 14-15 September 2026, community sensitization in Haut-Uele continued through educational talks, mass activities, household visits, community dialogue and church-based outreach around recent cases.', [r14, r15])
update(139, 'On 14 September 2026, Tshopo decontaminated an aircraft that had transported a suspected case and continued IPC follow-up at health facilities. On 15 September, three households in Bafwandambo were identified for decontamination, 10 household IPC kits were provided, and health-care personnel and handwashing facilities were followed up.', [r14, r15])
update(142, 'On 14 September 2026, North Kivu opened 89 of 126 expected IPC rings, decontaminated 28 of 131 identified households and 70 of 93 health facilities. On 15 September, 15 of 27 expected rings were open, 10 of 21 households and 18 of 25 health facilities were decontaminated, and handwashing devices were provided to two schools, one mosque and one church in Katwa.', [r14, r15])
update(143, 'On 14 September 2026, one IPC ring was opened in Ganga. On 15 September, two expected rings were opened in Viadana, while the identified households and health facility had not yet been decontaminated; providers and hygienists were briefed in Bas-Uele.', [r14, r15])
update(147, 'On 14-15 September 2026, prevention communication in Bas-Uele continued through school sensitization, engagement with religious and community leaders, and community-actor briefings.', [r14, r15])
update(148, 'On 14 September 2026, security personnel accompanied safe-and-dignified-burial teams for the burial of a confirmed case in North Kivu; burial activities continued on 15 September.', [r14, r15])
update(161, 'By 15 September 2026, 11 triage units had been installed at North Kivu health facilities as an IPC measure.', [r15])
update(162, 'On 15 September 2026, 560 litres of water were supplied to Oicha as IPC and WASH support.', [r15])

prefix = 'Provision of handwashing devices to institutions in Katwa health zone'
if not any(r.get('npi_description', '').startswith(prefix) for r in summary):
    summary.append({
        'source': ['INSP'],
        'report_history': [{'source': 'INSP', 'date_report': '2026-09-15', 'file_name': r15['file_name']}],
        'location': 'Katwa health zone (North Kivu)',
        'starting_date': '2026-09-15',
        'end_date': None,
        'npi_description': prefix + ': 45 handwashing devices were provided to two schools, one mosque and one church on 15 September 2026 as an infection-prevention-and-control measure.',
    })
    counts['newEntries'] += 1

existing_names = {r.get('file_name') for r in screened}
for report in files:
    if report['file_name'] not in existing_names:
        screened.append({'source': report['source'], 'date_of_screening': '2026-09-17', 'file_name': report['file_name']})

def atomic_write(path, value, label):
    temp = os.path.join(os.path.dirname(path), f'.{label}.{os.getpid()}.tmp')
    with open(temp, 'w', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(temp, path)

atomic_write(SUMMARY, summary, 'npi_summary')
atomic_write(SCREENED, screened, 'screened_reports')

print(json.dumps({
    'files_discovered': len(files),
    'skipped_already_screened': sum(r['file_name'] in existing_names for r in files),
    'successfully_screened': sum(r['file_name'] not in existing_names for r in files),
    'could_not_be_processed': 0,
    **counts,
    'summary_length': len(summary),
    'screened_length': len(screened),
}, indent=2))
