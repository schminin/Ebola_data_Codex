import json
import os
from pathlib import Path

summary_path = Path('/work/data/spread-summaries/spread_summary.json')
screened_path = Path('/work/data/spread-summaries/screened_reports.json')
summary = json.loads(summary_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))
if not isinstance(summary, list) or not isinstance(screened, list):
    raise RuntimeError('Top-level JSON must be arrays')

revised_ids, source_ids = set(), set()
histories_existing = 0

def matches(r, location, level, country, province):
    return (r['location'], r['location_level'], r['country'], r.get('province')) == (location, level, country, province)

def find(location, level, country, province, first=None):
    found = [r for r in summary if matches(r, location, level, country, province) and (first is None or r.get('first_case_date') == first)]
    if len(found) != 1:
        raise RuntimeError(f'Expected one candidate for {location}, found {len(found)}')
    return found[0]

def update(location, level, country, province, changes, history, first=None):
    global histories_existing
    r = find(location, level, country, province, first)
    idx = summary.index(r)
    source_added = history['source'] not in r['source']
    if source_added:
        r['source'].append(history['source'])
        source_ids.add(idx)
    revised = any(r.get(k) != v for k, v in changes.items())
    if revised:
        r.update(changes)
        revised_ids.add(idx)
    if (revised or source_added) and not any(h.get('file_name') == history['file_name'] for h in r['report_history']):
        r['report_history'].append(history.copy())
        histories_existing += 1

africa = {'source': 'AfricaCDC', 'date_report': '2026-08-02', 'file_name': '2026-08-01_bundibugyo_sitrep.pdf'}
africa_updates = {
    ('Ituri', 'province', 'DRC', 'Ituri'): {
        'last_confirmed_case_date': '2026-08-01', 'status': 'active',
        'spread_description': 'Ituri province in DRC remained the outbreak epicentre. On 2026-08-01, 49 new confirmed cases were reported in already affected areas, confirming continued active transmission; no newly affected health zone was reported.'},
    ('North Kivu', 'province', 'DRC', 'North Kivu'): {
        'last_confirmed_case_date': '2026-08-01', 'status': 'active',
        'spread_description': "North Kivu province in DRC remained affected. On 2026-08-01, 22 positive samples associated with the day's increase confirmed continued active transmission; no newly affected health zone was reported."},
    ('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'): {
        'last_confirmed_case_date': '2026-08-01', 'status': 'active',
        'spread_description': "Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. On 2026-08-01, three new confirmed cases were reported across the province's five affected health zones, confirming continued active transmission."},
    ('DRC', 'country', 'DRC', None): {
        'last_confirmed_case_date': '2026-08-01', 'status': 'active',
        'spread_description': 'Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-01, 74 new confirmed cases in Ituri, North Kivu and Haut-Uélé showed continued active transmission in five affected provinces; no newly affected health zone was reported.'}
}
for loc_key, changes in africa_updates.items():
    update(*loc_key, changes, africa)

insp = {'source': 'INSP', 'date_report': '2026-08-03', 'file_name': '2026-08-02_INSP_report.pdf'}
ituri_cases = {'Rwampara': 11, 'Bunia': 9, 'Nizi': 5, 'Bambu': 4, 'Lita': 4, 'Mongbwalu': 2, 'Tchomia': 2, 'Aungba': 1, 'Nia Nia': 1}
for location, count in ituri_cases.items():
    r = find(location, 'health_zone', 'DRC', 'Ituri')
    first_note = ' It was already affected when first explicitly listed; no reliable first-case date was stated.' if r.get('first_case_date') is None else ''
    update(location, 'health_zone', 'DRC', 'Ituri', {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': f"{location} health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease.{first_note} On 2026-08-02, the report recorded {count} new confirmed case{'s' if count != 1 else ''}, confirming continued active transmission."
    }, insp)

for location, count in {'Katwa': 10, 'Beni': 3, 'Musienene': 2, 'Kalunguta': 1}.items():
    intro = ' This was the continuing re-introduction episode that began after the earlier episode had ended.' if location == 'Kalunguta' else ''
    update(location, 'health_zone', 'DRC', 'North Kivu', {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': f"{location} health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease.{intro} On 2026-08-02, the report recorded {count} new confirmed case{'s' if count != 1 else ''}, confirming active transmission."
    }, insp, first='2026-07-26' if location == 'Kalunguta' else None)

update('Isiro', 'health_zone', 'DRC', 'Haut-Uélé', {
    'last_confirmed_case_date': '2026-08-02', 'status': 'active',
    'spread_description': 'Isiro health zone in Haut-Uélé, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-02, one newly positive swab established a new confirmed case and confirmed that the zone remained active.'
}, insp)

insp_area_updates = {
    ('Ituri', 'province', 'DRC', 'Ituri'): {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': 'Ituri province in DRC remained the outbreak epicentre. On 2026-08-02, 39 new confirmed cases were reported across nine already affected health zones, confirming continued active transmission.'},
    ('North Kivu', 'province', 'DRC', 'North Kivu'): {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': "North Kivu province in DRC remained affected. On 2026-08-02, 18 new confirmed cases were reported across six health zones, including Lubero's first confirmed case; Lubero became the province's twelfth affected health zone."},
    ('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'): {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': 'Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. On 2026-08-02, one new confirmed case was reported in Isiro, confirming continued active transmission in the province.'},
    ('DRC', 'country', 'DRC', None): {
        'last_confirmed_case_date': '2026-08-02', 'status': 'active',
        'spread_description': 'Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-02, 58 new confirmed cases showed continued active transmission in Ituri, North Kivu and Haut-Uélé. Lubero was newly affected, bringing the country to 51 affected health zones across five provinces.'}
}
for loc_key, changes in insp_area_updates.items():
    update(*loc_key, changes, insp)

imported = 'The confirmed fatal case was imported from Tshopo province.'
update('Miti-Murhesa', 'health_zone', 'DRC', 'South Kivu', {
    'status': 'ended', 'spread_pathway': imported,
    'spread_description': 'Miti-Murhesa health zone in South Kivu, DRC, reported three confirmed Bundibugyo virus disease cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated 2026-06-10. By 2026-08-02 the report stated 53 days without a new confirmed case (and noted the actual interval was 52 days), beyond the 42-day threshold; the episode remained ended.'
}, insp)
update('South Kivu', 'province', 'DRC', 'South Kivu', {
    'status': 'ended', 'spread_pathway': imported,
    'spread_description': 'South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated 2026-06-10. By 2026-08-02 the report stated 53 days without a new confirmed case (and noted the actual interval was 52 days), beyond the 42-day threshold; the provincial episode remained ended.'
}, insp)
update('Tshopo', 'province', 'DRC', 'Tshopo', {
    'spread_description': "Tshopo province in DRC remained affected by confirmed Bundibugyo virus disease. Earlier provincial cases were linked to transmission originating in Nia Nia Health Zone, Ituri. The province's seventh case was confirmed on 2026-07-29 in Wanie-Rukula; the 2026-08-02 report integrated that classification, making Wanie-Rukula the fifth affected health zone. No new provincial case was reported on 2026-08-02."
}, insp)
update('Wanie-Rukula', 'health_zone', 'DRC', 'Tshopo', {
    'spread_description': "Wanie-Rukula health zone in Tshopo, DRC, was newly affected by the province's seventh confirmed Bundibugyo virus disease case on 2026-07-29. The 2026-08-02 report confirmed and integrated the geographic classification, making it Tshopo's fifth affected health zone. No introduction pathway was stated."
}, insp)

new_entries = [
    {'source': ['INSP'], 'report_history': [insp.copy()], 'location': 'Lubero', 'location_level': 'health_zone', 'country': 'DRC', 'province': 'North Kivu', 'first_case_date': '2026-08-02', 'last_confirmed_case_date': '2026-08-02', 'status': 'active', 'spread_pathway': None, 'spread_description': "Lubero health zone in North Kivu, DRC, was newly affected on 2026-08-02 when it recorded its first confirmed Bundibugyo virus disease case, who died. This made Lubero North Kivu's twelfth affected health zone; no introduction pathway was stated."},
    {'source': ['INSP'], 'report_history': [insp.copy()], 'location': 'Vuhovi', 'location_level': 'health_zone', 'country': 'DRC', 'province': 'North Kivu', 'first_case_date': '2026-08-02', 'last_confirmed_case_date': '2026-08-02', 'status': 'active', 'spread_pathway': None, 'spread_description': 'Vuhovi health zone in North Kivu, DRC, reported a fresh re-introduction on 2026-08-02 after its previous outbreak episode had ended. The report recorded one new confirmed case, making the new episode active; no introduction pathway was stated.'}
]
for entry in new_entries:
    if any(matches(r, entry['location'], entry['location_level'], entry['country'], entry['province']) and r.get('status') != 'ended' for r in summary):
        raise RuntimeError(f"Open duplicate for {entry['location']}")
    summary.append(entry)

files = [('2026-07-30_bundibugyo_sitrep.pdf', 'AfricaCDC'), ('2026-07-31_bundibugyo_sitrep.pdf', 'AfricaCDC'), ('2026-08-01_bundibugyo_sitrep.pdf', 'AfricaCDC'), ('2026-08-02_INSP_report.pdf', 'INSP')]
for file_name, source in files:
    if any(r.get('file_name') == file_name for r in screened):
        raise RuntimeError(f'Already screened unexpectedly: {file_name}')
    screened.append({'source': source, 'date_of_screening': '2026-08-04', 'file_name': file_name})

def write_atomic(path, value):
    temp = path.with_name(f'.{path.name}.tmp-{os.getpid()}')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    json.loads(temp.read_text(encoding='utf-8'))
    os.replace(temp, path)

write_atomic(summary_path, summary)
write_atomic(screened_path, screened)
print(json.dumps({'new_entries': len(new_entries), 'revised_existing_entries': len(revised_ids), 'additional_source_entries': len(source_ids), 'report_histories_appended_existing': histories_existing, 'summary_records': len(summary), 'screening_records': len(screened)}, indent=2))
