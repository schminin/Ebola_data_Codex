import json
import os
from pathlib import Path

root = Path('/work')
summary_path = root / 'data/npi-summaries/npi_summary.json'
screened_path = root / 'data/npi-summaries/screened_reports.json'
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))
new_entries = added_sources = revised = histories = 0

reports = {
    'a25': {'source':'AfricaCDC', 'date_report':'2026-08-26', 'file_name':'2026-08-25_bundibugyo_sitrep.pdf'},
    'a26': {'source':'AfricaCDC', 'date_report':'2026-08-27', 'file_name':'2026-08-26_bundibugyo_sitrep.pdf'},
    'a27': {'source':'AfricaCDC', 'date_report':'2026-08-28', 'file_name':'2026-08-27_bundibugyo_sitrep.pdf'},
    'a28': {'source':'AfricaCDC', 'date_report':'2026-08-29', 'file_name':'2026-08-28_bundibugyo_sitrep.pdf'},
    'i29': {'source':'INSP', 'date_report':'2026-08-30', 'file_name':'2026-08-29_INSP_report.pdf'},
    'i30': {'source':'INSP', 'date_report':'2026-08-31', 'file_name':'2026-08-30_INSP_report.pdf'},
}

def update(index, report_keys, addition):
    global added_sources, revised, histories
    entry = summary[index]
    for key in report_keys:
        report = reports[key]
        if report['source'] not in entry['source']:
            entry['source'].append(report['source'])
            added_sources += 1
        if not any(h.get('file_name') == report['file_name'] for h in entry['report_history']):
            entry['report_history'].append(report)
            histories += 1
    if addition and addition not in entry['npi_description']:
        entry['npi_description'] += ' ' + addition
        revised += 1

update(3, ['a25','a26','a27','a28','i29','i30'], 'Contact tracing and daily contact follow-up continued across the affected provinces from 25 to 30 August 2026; reported national follow-up ranged from 82.3% to 87.3%, with persistent lower coverage in Bas-Uele and Haut-Uele.')
update(4, ['a25','a26','a27','a28','i29','i30'], 'Safe and dignified burial operations continued in Ituri from 25 to 30 August 2026, including 78 burials reported on 26 August, 77 on 27 August, 62 on 30 August and related community-engagement support for acceptance.')
update(13, ['a25','a26','a27','a28','i29','i30'], 'Point-of-entry and point-of-control operations continued nationally from 25 to 30 August 2026: 254,483 to 323,949 travellers were reported passing through sites per day, with 97.0% to 99.0% screened, 97.0% to 99.0% reported to have washed hands, and 96.6% to 99.2% sensitized.')
update(24, ['a25','a26','a27','a28','i29','i30'], 'Community engagement and sensitization continued in Ituri around recently confirmed cases from 25 to 30 August 2026, including household communication, community dialogue, educational talks, a mass session and a motorized caravan; teams also supported contact listing, household decontamination and acceptance of safe and dignified burials.')
update(69, ['a25','a26','a27','a28','i29','i30'], 'The IPC ring approach continued in Ituri from 25 to 30 August 2026, with rings opened around cases, affected households and health facilities decontaminated, and household hygiene or IPC kits provided on several reporting days.')
update(110, ['a27','i29','i30'], 'IPC follow-up and provider capacity-building continued in Tshopo: 158 providers were briefed on 27 August, 119 on 29 August, and 70 providers plus 64 hygienists received IPC training or briefing on 30 August 2026.')
update(112, ['i30'], 'Safe and dignified burial teams in Tshopo conducted nine burials on 30 August 2026.')
update(113, ['i29','i30'], 'Risk communication continued in Tshopo on 29 and 30 August 2026 through sensitization of internally displaced people and religious communities, community dialogue, radio and online messages, briefings, and rumour clarification.')
update(119, ['i29','i30'], 'IPC and safe-and-dignified-burial activities continued in Haut-Uele: basic IPC training for 50 Pawa providers was completed and two rings opened at Wamba on 29 August; on 30 August one ring was opened, four locations were decontaminated, and four safe and dignified burials were carried out.')
update(126, ['i30'], 'IPC inputs were received in the Bili, Titule and Bondo health zones of Bas-Uele on 30 August 2026.')
update(132, ['i29','i30'], 'Community sensitization continued in Haut-Uele on 29 and 30 August 2026 through mass sessions, educational talks, community dialogues and household visits, including intensified church outreach in affected health zones.')
update(140, ['i29','i30'], 'Risk communication and community engagement continued in North Kivu on 29 and 30 August 2026, including sensitization for response adherence, educational talks, household visits, mass sensitization, and rumour and community-incident resolution.')
update(142, ['a26','a27','a28','i30'], 'The IPC ring approach continued in North Kivu from 26 to 30 August 2026, with rings opened around cases and decontamination of households and health facilities; 16 of 20 health facilities were decontaminated on 30 August.')
update(143, ['a25'], 'On 25 August 2026, three IPC rings were opened in Buta, Viadana and Ganga, with two households in Ganga decontaminated and Buta General Referral Hospital assessed.')
update(145, ['a25'], 'On 25 August 2026, ten triage units were reported installed in health facilities in Makiso-Kisangani, Mangobo and Tshopo health zones.')
update(147, ['a25','i29','i30'], 'Community sensitization in Bas-Uele continued from 25 to 30 August 2026, including prevention and safe-burial messages for youth in Buta, local-language radio outreach, sensitization of civil society and community forces in Buta, and intensified outreach in Bondo and Ganga health zones.')
update(148, ['a25','a26','a27','a28','i30'], 'Safe and dignified burial operations continued in North Kivu from 25 to 30 August 2026, with 34, 43, 50 and 53 burials respectively reported on 25, 26, 27 and 30 August; four confirmed-case burials were also reported at Bundji cemetery on 28 August.')
update(150, ['a27'], 'Africa CDC also reported decontamination of the Polyclinique ART premises on 27 August 2026.')
update(151, ['a26'], 'Africa CDC also reported radio programmes on Ebola prevention in Buta and Bondo on 26 August 2026.')

def add_entry(source, report, location, starting_date, description):
    global new_entries
    summary.append({'source':[source], 'report_history':[report], 'location':location, 'starting_date':starting_date, 'end_date':None, 'npi_description':description})
    new_entries += 1

add_entry('INSP', reports['i29'], 'Bas-Uele', '2026-08-29', 'Local-language radio sensitization on Ebola prevention was conducted through RTF Likati in Bas-Uele on 29 August 2026.')
add_entry('INSP', reports['i30'], 'Tshopo', '2026-08-30', 'IPC decontamination was carried out at Polyclinique Millenaire, CSR Lombale and the internal-medicine ward of Bafwasende General Referral Hospital in Tshopo on 30 August 2026.')

for source, file_name in [('AfricaCDC','2026-08-25_bundibugyo_sitrep.pdf'), ('AfricaCDC','2026-08-26_bundibugyo_sitrep.pdf'), ('AfricaCDC','2026-08-27_bundibugyo_sitrep.pdf'), ('AfricaCDC','2026-08-28_bundibugyo_sitrep.pdf'), ('INSP','2026-08-29_INSP_report.pdf'), ('INSP','2026-08-30_INSP_report.pdf')]:
    if not any(r.get('file_name') == file_name for r in screened):
        screened.append({'source':source, 'date_of_screening':'2026-09-01', 'file_name':file_name})

valid_sources = {'AfricaCDC','AfroWHO','INSP'}
assert isinstance(summary, list) and isinstance(screened, list)
for entry in summary:
    assert len(entry['source']) == len(set(entry['source'])) and set(entry['source']) <= valid_sources
    names = [h.get('file_name') for h in entry['report_history']]
    assert len(names) == len(set(names))
names = [r.get('file_name') for r in screened]
assert len(names) == len(set(names))

def atomic_write(path, data):
    temporary = path.with_name(path.name + '.tmp-npi')
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temporary, path)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
print(json.dumps({'newEntries':new_entries, 'addedSources':added_sources, 'revised':revised, 'histories':histories, 'screenedAdded':6}))
