import json
import os
from pathlib import Path

base = Path('/work/data/npi-summaries')
summary_path = base / 'npi_summary.json'
screened_path = base / 'screened_reports.json'
insp_file = '2026-09-13_INSP_report.pdf'
who_file = '2026-09-13_afro_who_reports.pdf'
insp_history = {'source': 'INSP', 'date_report': '2026-09-14', 'file_name': insp_file}
who_history = {'source': 'AfroWHO', 'date_report': None, 'file_name': who_file}

def read_array(file_path):
    with file_path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{file_path} is not a JSON array')
    return value

def add_update(records, index, history, sentence):
    entry = records[index]
    if history['source'] not in entry['source']:
        entry['source'].append(history['source'])
    if not any(item.get('file_name') == history['file_name'] for item in entry['report_history']):
        entry['report_history'].append(history.copy())
    if sentence not in entry['npi_description']:
        entry['npi_description'] += f' {sentence}'

def add_entry(records, location, description):
    records.append({
        'source': ['INSP'],
        'report_history': [insp_history.copy()],
        'location': location,
        'starting_date': '2026-09-13',
        'end_date': None,
        'npi_description': description,
    })

def atomic_write(file_path, value):
    temporary = file_path.with_name(f'{file_path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temporary, file_path)

records = read_array(summary_path)
screened = read_array(screened_path)

add_update(records, 0, insp_history, 'On 13 September 2026, alert verification and investigation continued across all seven affected provinces: 1,766 of 1,965 reported alerts were verified, all 351 validated suspected cases were investigated, and 189 were referred to transit or treatment centres.')
add_update(records, 0, who_history, 'WHO reported that from 7 to 13 September 2026, 11,366 of 13,709 reported alerts were verified and 2,720 of 2,845 validated suspected cases were investigated; 1,370 investigated suspected cases were isolated and referred within 24 hours.')
add_update(records, 3, insp_history, 'On 13 September 2026, daily contact follow-up continued for 21,935 of 27,905 contacts (78.6%) across the seven affected provinces.')
add_update(records, 3, who_history, 'WHO reported that contact tracing continued from 7 to 13 September 2026, with 27,905 contacts under follow-up as of 13 September and 21,935 (78.6%) seen.')
add_update(records, 4, insp_history, 'On 13 September 2026, 65 safe and dignified burials were completed from 77 burial alerts in Ituri.')
add_update(records, 4, who_history, 'WHO likewise reported 65 safe and dignified burials completed from 77 expected in Ituri on 13 September 2026.')
add_update(records, 5, who_history, 'WHO reported 26 active laboratories in the Democratic Republic of the Congo on 13 September 2026, with a reported combined public-health testing capacity of more than 4,700 samples per day and new laboratory capacity activated in Butembo health zone.')
add_update(records, 13, insp_history, 'On 13 September 2026, strategic points of entry and control remained functional: 252,583 travellers passed through them, 98.1% were screened, 98.0% used handwashing measures, and 98.8% received sensitization.')
add_update(records, 13, who_history, 'WHO reported that 252,583 travellers were recorded at points of entry and control on 13 September 2026, with 98.1% screened.')
add_update(records, 24, insp_history, 'On 13 September 2026, Ituri risk communication included 1,179 household visits reaching 13,969 people, 581 educational talks, 15 mass-sensitization actions, and 15 community debates.')
add_update(records, 69, insp_history, 'On 13 September 2026, Ituri opened 25 of 61 expected IPC rings, decontaminated 94 of 100 identified households and 10 of 12 health facilities, and provided 15 hygiene kits in Mongbwalu.')
add_update(records, 69, who_history, 'WHO reported that targeted IPC interventions around confirmed cases were initiated for 41.0% of expected case clusters in Ituri as of 13 September 2026.')
add_update(records, 110, insp_history, 'On 13 September 2026, IPC follow-up in Tshopo covered 13 health facilities in five health zones; 142 providers were briefed on standard precautions and 11 handwashing facilities were monitored.')
add_update(records, 112, insp_history, 'On 13 September 2026, three safe and dignified burials were completed in Tshopo.')
add_update(records, 113, insp_history, 'On 13 September 2026, Tshopo conducted 28 mass-sensitization activities in religious settings reaching 27,109 people, four educational talks, 476 household visits, interactive radio programmes and prevention-spot broadcasts.')
add_update(records, 119, insp_history, 'On 13 September 2026, Haut-Uele opened two of five expected IPC rings and decontaminated five of 10 identified households and one health facility in Isiro and Wamba health zones; safe and dignified burial activities also continued.')
add_update(records, 119, who_history, 'WHO reported that targeted IPC interventions around confirmed cases were initiated for 40.0% of expected case clusters in Haut-Uele as of 13 September 2026.')
add_update(records, 132, insp_history, 'On 13 September 2026, Haut-Uele conducted 25 educational talks, eight mass-sensitization activities in churches, and a community dialogue, reaching 3,979 people.')
add_update(records, 140, insp_history, 'On 13 September 2026, North Kivu risk communication reached 83,328 people through 19,231 household visits, alongside 62 educational talks and 19 mass-communication activities; targeted dialogue and prevention messaging were also conducted.')
add_update(records, 142, insp_history, 'On 13 September 2026, North Kivu opened 29 of 44 expected IPC rings, decontaminated 11 of 49 identified households and 23 of 31 health facilities.')
add_update(records, 142, who_history, 'WHO reported that only 22.4% of identified affected households in North Kivu had been decontaminated as of 13 September 2026.')
add_update(records, 143, insp_history, 'On 13 September 2026, one IPC ring was opened in Ganga health zone, Bas-Uele.')
add_update(records, 147, insp_history, 'On 13 September 2026, Bas-Uele briefed and sensitized 31 community relays in Buta, held a prevention discussion with religious leaders, conducted an Ebola-prevention poster campaign at Ligilibe mine, and established a community radio station in Buta.')
add_update(records, 148, insp_history, 'On 13 September 2026, 53 safe and dignified burials were completed in North Kivu.')
add_update(records, 148, who_history, 'WHO likewise reported 53 safe and dignified burials conducted in North Kivu on 13 September 2026.')
add_update(records, 158, insp_history, 'On 13 September 2026, contact follow-up was reported for 16 of 39 contacts (41.0%) in Sud Ubangi.')
add_update(records, 158, who_history, 'WHO also reported contact follow-up in Sud Ubangi at 16 of 39 contacts (41.0%) as of 13 September 2026.')

add_entry(records, 'Mongbwalu health zone (Ituri)', 'Provision of 15 hygiene kits in Mongbwalu as an infection-prevention-and-control measure (13 September 2026).')
add_entry(records, 'North Kivu', 'Installation of seven triage units at health facilities as an infection-prevention-and-control measure (13 September 2026).')
add_entry(records, 'Oicha health zone (North Kivu)', 'Supply of 240 litres of water to Oicha as infection-prevention-and-control and WASH support (13 September 2026).')
add_entry(records, 'Tshopo', 'Decontamination of an aircraft that transported a suspected case from Buta, Bas-Uele, as an infection-prevention-and-control measure (13 September 2026).')
add_entry(records, 'Sud Ubangi', 'Disinfection of health-facility premises visited by suspected cases, with IPC inputs deployed to Bulu health zone (13 September 2026).')

for entry in records:
    entry['source'] = list(dict.fromkeys(entry['source']))
    unique_history = []
    seen_files = set()
    for item in entry['report_history']:
        key = item['file_name'] if item['file_name'] is not None else f"null:{item['source']}:{item['date_report']}"
        if key not in seen_files:
            seen_files.add(key)
            unique_history.append(item)
    entry['report_history'] = unique_history

for source_record in [
    {'source': 'INSP', 'date_of_screening': '2026-09-16', 'file_name': insp_file},
    {'source': 'AfroWHO', 'date_of_screening': '2026-09-16', 'file_name': who_file},
]:
    if not any(item['file_name'] == source_record['file_name'] for item in screened):
        screened.append(source_record)

atomic_write(summary_path, records)
atomic_write(screened_path, screened)
