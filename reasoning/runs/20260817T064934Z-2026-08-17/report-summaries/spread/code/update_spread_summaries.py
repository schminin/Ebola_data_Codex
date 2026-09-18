import json
import os

ROOT = '/work'
SUMMARY_PATH = f'{ROOT}/data/spread-summaries/spread_summary.json'
SCREENED_PATH = f'{ROOT}/data/spread-summaries/screened_reports.json'
with open(SUMMARY_PATH, encoding='utf-8') as f:
    summary = json.load(f)
with open(SCREENED_PATH, encoding='utf-8') as f:
    screened = json.load(f)
if not isinstance(summary, list) or not isinstance(screened, list):
    raise ValueError('Expected JSON arrays.')

revised = source_added = histories = 0

def touch(criteria, report, date=None, status=None, note=None):
    global revised, source_added, histories
    matches = [e for e in summary if all(e.get(k) == v for k, v in criteria.items())]
    if len(matches) != 1:
        raise ValueError(f'Expected one entry for {criteria}, found {len(matches)}')
    entry = matches[0]
    changed = False
    if 'INSP' not in entry['source']:
        entry['source'].append('INSP')
        source_added += 1
        changed = True
    if date and (not entry.get('last_confirmed_case_date') or date > entry['last_confirmed_case_date']):
        entry['last_confirmed_case_date'] = date
        changed = True
    if status and entry.get('status') != status:
        entry['status'] = status
        changed = True
    if note and note not in entry['spread_description']:
        entry['spread_description'] += ' ' + note
        changed = True
    if not changed:
        raise ValueError(f'No update applied for {criteria}')
    if not any(h.get('file_name') == report['file_name'] for h in entry['report_history']):
        entry['report_history'].append(report)
        histories += 1
    revised += 1

def hz(location, province, **extra):
    return {'location': location, 'location_level': 'health_zone', 'country': 'DRC', 'province': province, **extra}

def prov(province):
    return {'location': province, 'location_level': 'province', 'country': 'DRC', 'province': province}

r14 = {'source': 'INSP', 'date_report': '2026-08-15', 'file_name': '2026-08-14_INSP_report.pdf'}
r15 = {'source': 'INSP', 'date_report': '2026-08-16', 'file_name': '2026-08-15_INSP_report.pdf'}
daily14 = 'INSP situation report N°092, for the reporting day of 14 August 2026, records new confirmed cases in this location during the previous 24 hours; its most recent confirmed case date advances to 14 August 2026 and the episode remains active.'
touch({'location': 'DRC', 'location_level': 'country', 'country': 'DRC', 'province': None}, r14, '2026-08-14', 'active', 'INSP situation report N°092, for the reporting day of 14 August 2026, records 116 new confirmed cases nationally; the most recent confirmed case date advances to 14 August 2026 and the outbreak remains active.')
for p in ['Ituri', 'North Kivu', 'Haut-Uélé']:
    touch(prov(p), r14, '2026-08-14', 'active', f'INSP situation report N°092, for the reporting day of 14 August 2026, records new confirmed cases in {p} Province; its most recent confirmed case date advances to 14 August 2026 and the outbreak remains active.')
for location, province, extra in [
    ('Aungba', 'Ituri', {}), ('Bambu', 'Ituri', {}), ('Bunia', 'Ituri', {}), ('Damas', 'Ituri', {}), ('Fataki', 'Ituri', {}),
    ('Gety', 'Ituri', {'status': 'active', 'first_case_date': '2026-08-05'}), ('Komanda', 'Ituri', {}), ('Lita', 'Ituri', {}),
    ('Mangala', 'Ituri', {}), ('Mongbwalu', 'Ituri', {}), ('Nia-Nia', 'Ituri', {}), ('Nizi', 'Ituri', {}),
    ('Rwampara', 'Ituri', {}), ('Beni', 'North Kivu', {}), ('Butembo', 'North Kivu', {}),
    ('Kalunguta', 'North Kivu', {'status': 'active', 'first_case_date': '2026-07-26'}), ('Katwa', 'North Kivu', {}),
    ('Kyondo', 'North Kivu', {}), ('Musienene', 'North Kivu', {}), ('Vuhovi', 'North Kivu', {'status': 'active', 'first_case_date': '2026-08-02'}),
    ('Wamba', 'Haut-Uélé', {})
]:
    touch(hz(location, province, **extra), r14, '2026-08-14', 'active', daily14)
touch(prov('South Kivu'), r14, '2026-06-10', 'ended', 'INSP situation report N°092, for the reporting day of 14 August 2026, states that South Kivu had had no new confirmed case for 65 days since 10 June 2026; the province remains ended.')

daily15 = 'INSP situation report N°093, for the reporting day of 15 August 2026, records new confirmed cases in this location during the previous 24 hours; its most recent confirmed case date advances to 15 August 2026 and the episode remains active.'
touch({'location': 'DRC', 'location_level': 'country', 'country': 'DRC', 'province': None}, r15, '2026-08-15', 'active', 'INSP situation report N°093, for the reporting day of 15 August 2026, records 101 new confirmed cases nationally; the most recent confirmed case date advances to 15 August 2026 and the outbreak remains active.')
for p in ['Ituri', 'North Kivu', 'Haut-Uélé', 'Tshopo']:
    touch(prov(p), r15, '2026-08-15', 'active', f'INSP situation report N°093, for the reporting day of 15 August 2026, records new confirmed cases in {p} Province; its most recent confirmed case date advances to 15 August 2026 and the outbreak remains active.')
for location, province in [
    ('Bunia', 'Ituri'), ('Fataki', 'Ituri'), ('Komanda', 'Ituri'), ('Lita', 'Ituri'), ('Lolwa', 'Ituri'),
    ('Mambasa', 'Ituri'), ('Mandima', 'Ituri'), ('Mangala', 'Ituri'), ('Mongbwalu', 'Ituri'), ('Nia-Nia', 'Ituri'),
    ('Nizi', 'Ituri'), ('Rwampara', 'Ituri'), ('Beni', 'North Kivu'), ('Butembo', 'North Kivu'), ('Katwa', 'North Kivu'),
    ('Musienene', 'North Kivu'), ('Isiro', 'Haut-Uélé')
]:
    touch(hz(location, province), r15, '2026-08-15', 'active', daily15)
touch(hz('Makiso-Kisangani', 'Tshopo'), r15, '2026-08-14', 'active', 'INSP situation report N°093, for the reporting day of 15 August 2026, corrects SitRep N°092: one confirmed case in Makiso-Kisangani, Tshopo Province, had been recorded on 14 August 2026 but omitted from the prior cumulative total. The episode resumes from silent to active and its most recent confirmed case date advances to 14 August 2026.')

for record in [
    {'source': 'INSP', 'date_of_screening': '2026-08-17', 'file_name': r14['file_name']},
    {'source': 'INSP', 'date_of_screening': '2026-08-17', 'file_name': r15['file_name']}
]:
    if not any(e.get('file_name') == record['file_name'] for e in screened):
        screened.append(record)
for entry in summary:
    if len(entry['source']) != len(set(entry['source'])):
        raise ValueError(f'Duplicate source on {entry["location"]}')
    files = [h.get('file_name') for h in entry['report_history']]
    if len(files) != len(set(files)):
        raise ValueError(f'Duplicate history on {entry["location"]}')
files = [e.get('file_name') for e in screened]
if len(files) != len(set(files)):
    raise ValueError('Duplicate screening record')
for target, data in [(SUMMARY_PATH, summary), (SCREENED_PATH, screened)]:
    temporary = target + '.tmp'
    with open(temporary, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(temporary, target)
print(json.dumps({'revised': revised, 'source_added': source_added, 'histories': histories, 'screened': 2}))
