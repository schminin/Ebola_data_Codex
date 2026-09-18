import json
import os
from pathlib import Path

ROOT = Path('/work')
CONTEXT_PATH = ROOT / 'data/context-summaries/context_summary.json'
SCREENED_PATH = ROOT / 'data/context-summaries/screened_reports.json'


def read_array(path):
    value = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(value, list):
        raise ValueError(f'{path} must contain a JSON array')
    return value


def write_atomic(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(temporary, path)


context = read_array(CONTEXT_PATH)
screened = read_array(SCREENED_PATH)


def history(source, date_report, file_name):
    return {'source': source, 'date_report': date_report, 'file_name': file_name}


def entry(index):
    try:
        return context[index]
    except IndexError as exc:
        raise ValueError(f'Missing expected context entry at index {index}') from exc


def add_history(record, item):
    if item['file_name'] not in [x.get('file_name') for x in record['report_history']]:
        record['report_history'].append(item)


def add_source(record, source):
    if source not in record['source']:
        record['source'].append(source)


def append_description(record, sentence):
    if sentence not in record['context_description']:
        record['context_description'] = record['context_description'].rstrip() + ' ' + sentence


# Existing factors: add a new source only where the INSP report independently confirms it.
for index, item in (
    (180, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf')),
    (181, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf')),
):
    add_source(entry(index), 'INSP')
    add_history(entry(index), item)

ipc_national = entry(160)
add_source(ipc_national, 'INSP')
add_history(ipc_national, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'))
append_description(ipc_national, 'On 8 August 2026, INSP reported incomplete IPC reporting in Ituri (10 of 29 health zones) and North Kivu (4 of 12), no IPC/burial data from Tshopo, and low facility scorecards in North Kivu, demonstrating a continuing risk of health-care-associated infection.')

ituri_capacity = entry(62)
add_history(ituri_capacity, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'))
append_description(ituri_capacity, 'On 11 August 2026, overall occupancy in Ituri had eased to 44.4% (375 of 845 beds), but confirmed-case capacity remained saturated at the Rwampara, Bambu and Nizi treatment centres; only 31 of 33 ambulances assigned to the response were available.')

nk_transport = entry(144)
add_history(nk_transport, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'))
append_description(nk_transport, 'On 11 August 2026, seven North Kivu health zones still had no ambulance and four had no treatment or transit centre, constraining referral and isolation of suspected patients.')

nk_community = entry(100)
add_history(nk_community, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'))
append_description(nk_community, 'On 11 August 2026, 2,100 travellers (2.9% of those screened) in North Kivu refused screening because they denied the disease or feared admission to an Ebola treatment centre, and community resistance caused two safe-and-dignified-burial failures at Kitovo and Butuhe.')

ituri_community = entry(96)
add_history(ituri_community, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'))
append_description(ituri_community, 'On 11 August 2026, refusal of safe and dignified burials caused 10 failures in Mangala and four in Komanda, further demonstrating resistance that obstructs response operations in Ituri.')

nk_security = entry(126)
add_history(nk_security, history('INSP', '2026-08-10', '2026-08-09_INSP_report.pdf'))
append_description(nk_security, 'On 9 August 2026, the Naissance Désirable health centre in the Butsili health area was threatened with arson by the population, requiring security protection.')

tshopo_surveillance = entry(156)
add_history(tshopo_surveillance, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'))
append_description(tshopo_surveillance, "On 11 August 2026, only 6 of Tshopo's 19 points of control were active (32%) and reporting completeness was 57%; a lack of transport for supervision was listed as a continuing constraint.")

# New, separate factors first stated in the newly screened reports.
context.extend([
    {
        'source': ['INSP'],
        'report_history': [
            history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'),
            history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'),
        ],
        'category': 'health_system',
        'location': 'Haut-Uele Province',
        'starting_date': '2026-08-08',
        'end_date': None,
        'context_description': 'Response capacity in Haut-Uele is constrained by stockouts of inputs, personal protective equipment and water, non-payment of providers, and insufficient mobility for safe-burial teams in Wamba, Pawa and Boma Mangbetu. By 11 August 2026, personal protective equipment was out of stock at Pawa and hygiene kits were unavailable across all affected health zones, impeding infection-prevention activities.',
    },
    {
        'source': ['INSP'],
        'report_history': [
            history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'),
            history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf'),
        ],
        'category': 'health_system',
        'location': 'North Kivu Province',
        'starting_date': '2026-08-08',
        'end_date': None,
        'context_description': 'Response actors in North Kivu are demotivated by non-payment lasting more than two months, and an impending strike by the psychosocial pillar was reported on 10 August 2026, risking disruption of response services.',
    },
    {
        'source': ['INSP'],
        'report_history': [history('INSP', '2026-08-10', '2026-08-09_INSP_report.pdf')],
        'category': 'security_access',
        'location': 'Isiro Health Zone',
        'starting_date': '2026-08-09',
        'end_date': None,
        'context_description': 'Armed resistance prevented joint response interventions at Isiro, Haut-Uele, limiting response-team access and continuity of operations.',
    },
    {
        'source': ['INSP'],
        'report_history': [history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf')],
        'category': 'security_access',
        'location': 'Mangala Health Zone',
        'starting_date': '2026-08-10',
        'end_date': None,
        'context_description': 'Insecurity, together with a stockout of protective suits, blocked 10 safe-and-dignified-burial operations in Mangala, Ituri, on 10 August 2026.',
    },
    {
        'source': ['INSP'],
        'report_history': [history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf')],
        'category': 'funding_resources',
        'location': 'Wamba Health Zone',
        'starting_date': '2026-08-11',
        'end_date': None,
        'context_description': 'The zonal suspension of the Red Cross paralysed decontamination and safe-and-dignified-burial activities in Wamba, Haut-Uele, on 11 August 2026.',
    },
    {
        'source': ['INSP'],
        'report_history': [history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf')],
        'category': 'community_behavior',
        'location': 'Tshopo Province',
        'starting_date': '2026-08-10',
        'end_date': None,
        'context_description': 'Refusal of specimen collection was listed among the persistent community challenges in Tshopo on 10 August 2026, with the stated potential to reduce adherence to the response.',
    },
])

screened_files = [
    '2026-08-08_INSP_report.pdf',
    '2026-08-09_INSP_report.pdf',
    '2026-08-10_INSP_report.pdf',
    '2026-08-11_INSP_report.pdf',
]
already_screened = {record['file_name'] for record in screened}
for file_name in screened_files:
    if file_name not in already_screened:
        screened.append({'source': 'INSP', 'date_of_screening': '2026-08-14', 'file_name': file_name})
        already_screened.add(file_name)

for record in context:
    if not isinstance(record.get('source'), list) or len(set(record['source'])) != len(record['source']):
        raise ValueError('Invalid or duplicate source array')
    if not isinstance(record.get('report_history'), list):
        raise ValueError('Invalid report_history')
    files = [item.get('file_name') for item in record['report_history'] if item.get('file_name')]
    if len(set(files)) != len(files):
        raise ValueError('Duplicate report-history file in an entry')
if len({record['file_name'] for record in screened}) != len(screened):
    raise ValueError('Duplicate screening record')

write_atomic(CONTEXT_PATH, context)
write_atomic(SCREENED_PATH, screened)
