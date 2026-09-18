import json
from pathlib import Path

context_path = Path('/work/data/context-summaries/context_summary.json')
screened_path = Path('/work/data/context-summaries/screened_reports.json')
report = {'source': 'INSP', 'date_report': '2026-08-26', 'file_name': '2026-08-25_INSP_report.pdf'}
context = json.loads(context_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))

additions = {
    60: ' On 25 August 2026, two safe-and-dignified-burial team members were assaulted in the Makabo health area of Rwampara Health Zone.',
    96: ' On 25 August 2026, further refusals in Ituri affected specimen collection at Nia-Nia, post-mortem swabbing at Alimasi and contact listing at Kilo Etat.',
    100: ' On 25 August 2026, refusal of a body bag at Kalunguta caused a post-mortem swabbing failure.',
    150: ' On 25 August 2026, Haut-Uele did not report contact-follow-up data, and reporting from its points of entry/control was only 54.5% (6 of 11 reports), continuing limits on interpretation of surveillance performance.',
    181: ' On 25 August 2026, national contact follow-up was 84.6%, below the 85% threshold; it was low in North Kivu (80.6%) and Bas-Uele (48.2%), with the Bas-Uele shortfall attributed to insufficient dedicated teams, while Haut-Uele data were not reported.',
    183: ' On 25 August 2026, five Haut-Uele points of control (Dusu, Apodo, Aungba, PK6 Niangara and Gossamu) were non-functional because unpaid providers were on strike; the report describes continuing actor demotivation from non-payment.',
    191: ' On 25 August 2026, North Kivu reported 94.2% overall treatment-bed occupancy and suspected-patient beds over capacity (163 patients for 142 beds).',
    196: ' On 25 August 2026, Wamba treatment centre was also over capacity for suspected-patient beds.',
    197: ' On 25 August 2026, the Bambu treatment centre for confirmed patients and the Kilo treatment centre for suspected patients remained saturated.',
}

for index, text in additions.items():
    entry = context[index]
    if text.strip() not in entry['context_description']:
        entry['context_description'] += text
    if report['source'] not in entry['source']:
        entry['source'].append(report['source'])
    if not any(item.get('file_name') == report['file_name'] for item in entry['report_history']):
        entry['report_history'].append(report)

context.extend([
    {
        'source': ['INSP'],
        'report_history': [report],
        'category': 'health_system',
        'location': 'Haut-Uele Province',
        'starting_date': '2026-08-25',
        'end_date': None,
        'context_description': 'Psychosocial support in Haut-Uele covered only two of six affected health zones (33.3%) because there were too few psychosocial workers.',
    },
    {
        'source': ['INSP'],
        'report_history': [report],
        'category': 'security_access',
        'location': 'Komanda Health Zone',
        'starting_date': '2026-08-25',
        'end_date': None,
        'context_description': 'Insecurity prevented the swabbing of an intercepted body at the Mangina point of control, leaving a potential community death untested in Komanda Health Zone.',
    },
])

if not any(item.get('file_name') == report['file_name'] for item in screened):
    screened.append({'source': 'INSP', 'date_of_screening': '2026-08-28', 'file_name': report['file_name']})

Path('/work/tmp/context_summary.new.json').write_text(json.dumps(context, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
Path('/work/tmp/screened_reports.new.json').write_text(json.dumps(screened, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
