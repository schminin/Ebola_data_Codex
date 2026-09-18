import json
import os
from pathlib import Path

base = Path('/work/data/context-summaries')
context_path = base / 'context_summary.json'
screened_path = base / 'screened_reports.json'
file_name = '2026-09-05_INSP_report.pdf'
history = {'source': 'INSP', 'date_report': '2026-09-06', 'file_name': file_name}


def read_array(path):
    with path.open(encoding='utf-8') as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f'{path} is not a JSON array')
    return value


def atomic_write(path, value):
    temporary = path.with_name(f'{path.name}.tmp-{os.getpid()}')
    with temporary.open('w', encoding='utf-8') as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    os.replace(temporary, path)


context = read_array(context_path)
screened = read_array(screened_path)
if any(entry.get('file_name') == file_name for entry in screened):
    raise ValueError(f'{file_name} is already screened')

histories_appended = 0
revised_updates = 0
source_updates = 0


def update(index, addition):
    global histories_appended, revised_updates, source_updates
    entry = context[index]
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        source_updates += 1
    entry['source'] = list(dict.fromkeys(entry['source']))
    entry['context_description'] += f' {addition}'
    if not any(item.get('file_name') == file_name for item in entry['report_history']):
        entry['report_history'].append(history.copy())
        histories_appended += 1
    revised_updates += 1


update(7, 'On 5 September 2026, Mandima Health Zone had no IPC activities because inputs were unavailable.')
update(37, 'On 5 September 2026, Ituri recorded 19 refusals of isolation at treatment centres and 30 bodies that could not be swabbed because of community resistance in Nyankunde, Rwampara, Nia-Nia, Tchomia, Mangala, Mandima and Fataki.')
update(41, 'On 5 September 2026, refusals persisted at points of entry/control in Ituri (2,581 screening refusals and 2,998 handwashing refusals) and Haut-Uele (228 screening refusals), driven by rumours that water and thermoflash devices cause poisoning.')
update(100, 'On 5 September 2026, a confirmed body was removed from the Ndindi morgue in Beni and the population threatened to burn the morgue; in Katwa, people had contact with a confirmed body at the Rwahwa cemetery, with security alerted late in both incidents.')
update(150, 'On 5 September 2026, point-of-entry/control reporting completeness was 55.0% in Haut-Uele because Doko, Dusu, Apodo, Aungba and Gossamu did not transmit data owing to lack of connectivity.')
update(156, 'On 5 September 2026, only 18 of 30 planned points of control were active in Tshopo (60%), leaving surveillance coverage incomplete.')
update(181, 'On 5 September 2026, national contact follow-up was 85.7%, just above the 85% threshold, but remained low in North Kivu (83.5%), Bas-Uele (70.4%), Haut-Uele (70.1%) and Tshopo (69.6%); INSP continued to cite too few dedicated surveillance teams in Bas-Uele.')
update(191, 'On 5 September 2026, North Kivu treatment-bed occupancy rose to 115.0%, with patients still managed in non-standard facilities.')
update(195, 'On 5 September 2026, Bas-Uele still had no Ebola treatment/transit centre or ambulance, limiting isolation of cases.')
update(197, 'On 5 September 2026, suspected-patient capacity was saturated at the Nizi, Mambasa and Mandima centres in Ituri; expansion of Nizi and construction of Bambu remained under way.')
update(201, 'On 5 September 2026, only 6 of 21 identified households in North Kivu had been decontaminated, and IPC reporting was complete for only 7 of 15 health zones, confirming limited infection-prevention capacity.')
update(206, 'On 5 September 2026, Bas-Uele again did not report point-of-entry/control completeness indicators, preventing assessment of reporting performance.')
update(208, 'On 5 September 2026, ambulances at Bambu and Nizi were out of service, further limiting referral capacity in Ituri.')
update(209, 'On 5 September 2026, decontamination teams were also insufficient in Komanda, and Mandima had no IPC activities because inputs were unavailable; only 18 of 60 expected IPC rings (30.0%) were opened in Ituri.')
update(214, 'On 5 September 2026, Bas-Uele contact follow-up was still low at 70.4%, with the shortfall again attributed to insufficient dedicated surveillance teams.')
update(215, 'For the reporting period ending 5 September 2026, South Kivu did not submit alert data, further limiting assessment of current surveillance performance.')

context.extend([
    {
        'source': ['INSP'],
        'report_history': [history.copy()],
        'category': 'health_system',
        'location': 'Buta Health Zone',
        'starting_date': '2026-09-05',
        'end_date': None,
        'context_description': 'The waste-disposal area at Buta General Referral Hospital remained non-functional, constraining infection-prevention and healthcare-waste management capacity.'
    },
    {
        'source': ['INSP'],
        'report_history': [history.copy()],
        'category': 'health_system',
        'location': 'North Kivu Province',
        'starting_date': '2026-09-05',
        'end_date': None,
        'context_description': 'North Kivu had insufficient psychosocial-support staff and no mobility resources for psychosocial actors at provincial and health-zone levels, limiting support capacity.'
    }
])
screened.append({'source': 'INSP', 'date_of_screening': '2026-09-07', 'file_name': file_name})

atomic_write(context_path, context)
atomic_write(screened_path, screened)
print(json.dumps({'revisedUpdates': revised_updates, 'sourceUpdates': source_updates, 'historiesAppended': histories_appended, 'newEntries': 2}))
