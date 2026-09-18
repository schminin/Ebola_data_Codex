import json
import os
import tempfile


SUMMARY_PATH = 'data/pharma-summaries/pharma_summary.json'
SCREENED_PATH = 'data/pharma-summaries/screened_reports.json'

with open(SUMMARY_PATH, encoding='utf-8') as handle:
    summary = json.load(handle)
with open(SCREENED_PATH, encoding='utf-8') as handle:
    screened = json.load(handle)

if not isinstance(summary, list) or not isinstance(screened, list):
    raise ValueError('Both destination files must be JSON arrays.')

counters = {
    'screenedAdded': 0,
    'historyAppended': 0,
    'descriptionDateUpdates': 0,
    'sourceUpdates': 0,
}


def one_entry(predicate, label):
    matches = [entry for entry in summary if predicate(entry)]
    if len(matches) != 1:
        raise ValueError(f'Expected one {label} entry; found {len(matches)}.')
    return matches[0]


def add_history(entry, history):
    if not any(item.get('file_name') == history['file_name'] for item in entry['report_history']):
        entry['report_history'].append(history)
        counters['historyAppended'] += 1


def ensure_source(entry, source):
    if source not in entry['source']:
        entry['source'].append(source)
        counters['sourceUpdates'] += 1


capacity = one_entry(
    lambda entry: entry['location'] == 'Ituri Province, DR Congo (affected health zones)'
    and entry['pharma_description'].startswith(
        'Establishment, rehabilitation and operationalization of Ebola Treatment Centres'
    ),
    'national treatment-capacity',
)
capacity_update = (
    ' Africa CDC reported as of 8 August 2026 that 722 patients were in isolation or CTEs nationally; '
    'Ituri CTE/CT occupancy was 501 patients for 840 beds (60.0%), with saturation in Rwampara, '
    'ISTM, Nizi and Bambu and no standard CTE in the six affected health zones of Haut-Uele. '
    'Africa CDC reported as of 9 August 2026 that 704 patients were in isolation or CTEs nationally; '
    'Ituri CTE/CT occupancy was 508 patients for 840 beds (61%), with saturation continuing in '
    'Rwampara, ISTM, Nizi and Bambu and no standard CTE in the six affected health zones of '
    'Haut-Uele; an 80-bed CTE at Kasenyi was inaugurated.'
)
if 'Africa CDC reported as of 8 August 2026 that 722 patients' not in capacity['pharma_description']:
    capacity['pharma_description'] += capacity_update
    counters['descriptionDateUpdates'] += 1
ensure_source(capacity, 'AfricaCDC')
add_history(capacity, {
    'source': 'AfricaCDC', 'date_report': '2026-08-09',
    'file_name': '2026-08-08_bundibugyo_sitrep.pdf',
})
add_history(capacity, {
    'source': 'AfricaCDC', 'date_report': '2026-08-10',
    'file_name': '2026-08-09_bundibugyo_sitrep.pdf',
})

kasenyi = one_entry(
    lambda entry: entry['location'] == 'Aru and Kasenyi health zones (Ituri Province, DR Congo), Uganda-DR Congo border'
    and entry['pharma_description'].startswith(
        'Planned establishment and operation of joint cross-border Ebola treatment facilities'
    ),
    'Kasenyi cross-border treatment-centre',
)
kasenyi_update = (
    ' Africa CDC reported that the 80-bed Kasenyi CTE was inaugurated as of 9 August 2026; '
    'status at reporting: opened and inaugurated.'
)
if 'the 80-bed Kasenyi CTE was inaugurated as of 9 August 2026' not in kasenyi['pharma_description']:
    kasenyi['pharma_description'] += kasenyi_update
    counters['descriptionDateUpdates'] += 1
ensure_source(kasenyi, 'AfricaCDC')
add_history(kasenyi, {
    'source': 'AfricaCDC', 'date_report': '2026-08-10',
    'file_name': '2026-08-09_bundibugyo_sitrep.pdf',
})

for record in [
    {'source': 'INSP', 'date_of_screening': '2026-08-12', 'file_name': '2026-05-19_INSP_report_2.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-08-12', 'file_name': '2026-08-08_bundibugyo_sitrep.pdf'},
    {'source': 'AfricaCDC', 'date_of_screening': '2026-08-12', 'file_name': '2026-08-09_bundibugyo_sitrep.pdf'},
]:
    if not any(item.get('file_name') == record['file_name'] for item in screened):
        screened.append(record)
        counters['screenedAdded'] += 1


def atomic_write(path, value):
    directory = os.path.dirname(path)
    descriptor, temporary = tempfile.mkstemp(prefix='.pharma-', suffix='.tmp', dir=directory, text=True)
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write('\n')
        os.replace(temporary, path)
    except Exception:
        os.unlink(temporary)
        raise


atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
print(json.dumps(counters))
