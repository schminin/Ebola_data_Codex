import json
import os
from pathlib import Path

ROOT = Path('/work')
SUMMARY = ROOT / 'data/npi-summaries/npi_summary.json'
SCREENED = ROOT / 'data/npi-summaries/screened_reports.json'

def read_array(path):
    with path.open(encoding='utf-8') as f:
        value = json.load(f)
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value

def atomic_write(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(temporary, path)

reports = {
    'who': ('AfroWHO', '2026-09-06', '2026-09-06_afro_who_reports.pdf'),
    'insp7': ('INSP', '2026-09-08', '2026-09-07_INSP_report.pdf'),
    'insp8': ('INSP', '2026-09-09', '2026-09-08_INSP_report.pdf'),
}

updates = {
3: [('who', 'WHO reported that contact tracing continued across affected and at-risk areas from 31 August to 6 September 2026: 21,120 of 24,312 contacts due for daily follow-up were seen (86.9%); on 6 September, 20,888 of 24,479 contacts under follow-up were seen.'), ('insp7', 'On 7 September 2026, daily contact follow-up covered 21,359 of 24,719 contacts (86.4%) across six provinces; coverage was 90.7% in Ituri, 87.3% in North Kivu, 70.4% in Bas-Uele, 69.5% in Tshopo and 67.7% in Haut-Uele.'), ('insp8', 'On 8 September 2026, daily contact follow-up covered 21,723 of 25,108 contacts (86.5%); coverage was 90.1% in Ituri, 84.3% in North Kivu, 71.1% in Bas-Uele, 83.2% in Tshopo and 76.9% in Haut-Uele.')],
4: [('who', 'WHO reported that safe and dignified burial activities continued; 71 such burials were conducted in Ituri during the latest reporting period, while community resistance impeded one burial in Kabondo, Tshopo.'), ('insp7', 'On 7 September 2026, 79 safe and dignified burials were completed in Ituri from 92 burial alerts.'), ('insp8', 'On 8 September 2026, 62 safe and dignified burials were completed in Ituri from 75 burial alerts.')],
8: [('who', 'WHO reported that IPC capacity continued to expand but remained uneven: more than 3,000 households and 900 health facilities had been decontaminated, 1,200 screening and triage points established, more than 1,000 IPC kits distributed, and IPC/WASH assessments and supportive supervision continued across facilities.')],
13: [('who', 'WHO reported that on 6 September 2026, 252,682 travellers passed through points of entry and control, of whom 98.1% were screened; reporting completeness was limited in Bas-Uele and South Kivu.'), ('insp7', 'On 7 September 2026, all strategic points of entry and control were reported functional across the six affected provinces; 253,549 travellers passed through them, with 98.5% screened, 99.1% using handwashing facilities and 99.25% receiving prevention sensitization.'), ('insp8', 'On 8 September 2026, all strategic points of entry and control were reported functional across the reporting provinces; 253,819 travellers passed through them, with 97.6% screened, 97.9% using handwashing facilities and 98.9% receiving prevention sensitization.')],
21: [('who', 'WHO reported reinforced screening and public-health measures at airports, high-risk border crossings, major ports and internal transit routes in the Democratic Republic of the Congo and Uganda, with cross-border surveillance, case finding and contact tracing strengthened along priority travel corridors.')],
24: [('who', 'WHO reported targeted community-engagement deployments to Niania, Mangala and Fataki in Ituri, including engagement with leaders of approximately 50 mining cooperatives to support early referral and reduce community deaths.'), ('insp7', 'On 7 September 2026, community engagement in Ituri included 17,258 household visits, 566 educational talks, 24 mass-sensitization activities and prevention briefings for civil-society actors that emphasized safe and dignified burials.'), ('insp8', 'On 8 September 2026, community engagement in Ituri included 11,962 household visits, 447 educational talks, 79 mass-sensitization activities and prevention sensitization for 2,300 pupils and 58 teachers in four schools in Rwampara health zone.')],
113: [('insp7', 'On 7 September 2026, Tshopo risk communication reached 4,270 people, including 2,880 pupils in four Kisangani schools; household visits, a community dialogue and a public parade were also conducted.'), ('insp8', 'On 8 September 2026, Tshopo risk communication reached 2,108 people through seven school-based mass activities in Mangobo health zone; radio broadcasts promoted barrier measures, and a community discussion was held in the Plateau médical neighbourhood.')],
119: [('who', 'WHO reported that in the latest reporting period three of three expected IPC rings were activated in Haut-Uele, household decontamination reached 16 of 16 identified households, and five safe and dignified burials were conducted.'), ('insp7', 'On 7 September 2026, all six expected IPC rings were opened in Haut-Uele; 27 of 30 identified households and all five identified health facilities were decontaminated, and four safe and dignified burials were completed.'), ('insp8', 'On 8 September 2026, all three expected IPC rings were opened in Haut-Uele; five of six identified households and both identified health facilities were decontaminated, and three safe and dignified burials were completed.')],
132: [('insp7', 'On 7 September 2026, Haut-Uele conducted province-wide risk communication through eight mass activities reaching 2,395 people, 76 household visits reaching 456 people and 60 educational talks reaching 433 people; advocacy was also undertaken to support media involvement in the response.')],
139: [('insp7', 'On 7 September 2026, two IPC rings were opened in Kabondo and Mangobo health zones; IPC support covered 14 health facilities in five Tshopo health zones, with 125 providers briefed on IPC measures.'), ('insp8', 'On 8 September 2026, one IPC ring was opened in Kabondo health zone and two rooms at Shukrani Medical Centre were decontaminated; IPC support covered 12 health facilities in five Tshopo health zones, with 128 providers briefed.')],
140: [('who', 'WHO reported that community-engagement teams were deployed to affected areas of North Kivu as part of increasingly targeted engagement for transmission hotspots and higher-risk populations.'), ('insp8', 'On 8 September 2026, North Kivu conducted 12,186 household visits reaching 48,797 people, 61 educational talks, 10 mass-communication activities and four community dialogues; a dialogue with 43 opinion leaders was held in Manguredjipa health zone.')],
142: [('who', 'WHO reported that IPC-ring implementation remained uneven in North Kivu during the latest reporting period, with 10 of 30 expected rings activated and household decontamination reaching 6 of 21 identified households.'), ('insp7', 'On 7 September 2026, North Kivu opened 31 of 34 expected IPC rings, decontaminated 13 of 26 identified households and 30 of 42 identified health facilities, and continued IPC/WASH training.'), ('insp8', 'On 8 September 2026, North Kivu opened 27 of 30 expected IPC rings and decontaminated 13 of 47 identified households; IPC/WASH training continued for health-zone management teams and began for frontline providers and hygienists.')],
145: [('insp8', 'On 8 September 2026, eight of 12 planned triage units were installed in Tshopo health facilities, and water was supplied to the Wanie-Rukula site as part of IPC/WASH support.')],
147: [('who', 'WHO reported targeted community engagement in Buta, Bas-Uele, as part of outreach to transmission hotspots and populations at higher risk.'), ('insp8', 'On 8 September 2026, community sensitization in Bas-Uele reached 1,132 people at Nzilo, the PK5 control point and EP Duembe school; advocacy was conducted with local religious, municipal and education authorities.')],
148: [('who', 'WHO reported that 37 safe and dignified burials were conducted in North Kivu during the latest reporting period.'), ('insp7', 'On 7 September 2026, 50 safe and dignified burials were completed in North Kivu.'), ('insp8', 'On 8 September 2026, 44 safe and dignified burials were completed in North Kivu.')],
}

summary = read_array(SUMMARY)
screened = read_array(SCREENED)
screened_names = {record['file_name'] for record in screened}
stats = {'discovered': 3, 'skipped': 0, 'screened': 0, 'failed': 0, 'newEntries': 0, 'addedSource': 0, 'revised': 0, 'historyExisting': 0}

for index, changes in updates.items():
    entry = summary[index]
    changed = False
    for report_key, sentence in changes:
        source, date_report, file_name = reports[report_key]
        if source not in entry['source']:
            entry['source'].append(source)
            stats['addedSource'] += 1
            changed = True
        if sentence not in entry['npi_description']:
            entry['npi_description'] += ' ' + sentence
            changed = True
        if not any(item.get('file_name') == file_name for item in entry['report_history']):
            entry['report_history'].append({'source': source, 'date_report': date_report, 'file_name': file_name})
            stats['historyExisting'] += 1
            changed = True
    entry['source'] = list(dict.fromkeys(entry['source']))
    if changed:
        stats['revised'] += 1

new_entry = {
    'source': ['INSP'],
    'report_history': [{'source': 'INSP', 'date_report': '2026-09-09', 'file_name': '2026-09-08_INSP_report.pdf'}],
    'location': 'Bas-Uele',
    'starting_date': '2026-09-08',
    'end_date': None,
    'npi_description': 'IPC and handwashing measures in Bas-Uele: 48 health-care providers in eight health facilities across four health zones and 67 detainees at Buta central prison were briefed on IPC; handwashing devices and IPC inputs were provided, and cleaning was conducted at the Ganga-Dingila health-zone office (8 September 2026).'
}
if not any(entry['location'] == new_entry['location'] and entry['npi_description'] == new_entry['npi_description'] for entry in summary):
    summary.append(new_entry)
    stats['newEntries'] += 1

for source, _, file_name in reports.values():
    if file_name in screened_names:
        stats['skipped'] += 1
    else:
        screened.append({'source': source, 'date_of_screening': '2026-09-09', 'file_name': file_name})
        screened_names.add(file_name)
        stats['screened'] += 1

for entry in summary:
    if not isinstance(entry.get('source'), list) or len(entry['source']) != len(set(entry['source'])):
        raise ValueError('Invalid or duplicate source array')
    seen = set()
    for history in entry.get('report_history', []):
        name = history.get('file_name')
        if name is not None and name in seen:
            raise ValueError(f'Duplicate history record: {name}')
        if name is not None:
            seen.add(name)
if len(screened) != len({record['file_name'] for record in screened}):
    raise ValueError('Duplicate screening record')

atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)
print(json.dumps(stats))
