import json
import os
from pathlib import Path

base = Path('/work/data/pharma-summaries')
pharma_path = base / 'pharma_summary.json'
screened_path = base / 'screened_reports.json'
pharma = json.loads(pharma_path.read_text(encoding='utf-8'))
screened = json.loads(screened_path.read_text(encoding='utf-8'))

def history(source, date_report, file_name):
    return {'source': source, 'date_report': date_report, 'file_name': file_name}

def append_history(index, item):
    if not any(x.get('file_name') == item['file_name'] for x in pharma[index]['report_history']):
        pharma[index]['report_history'].append(item)

def append_description(index, text):
    pharma[index]['pharma_description'] += ' ' + text

who = history('AfroWHO', '2026-09-06', '2026-09-06_afro_who_reports.pdf')
append_description(2, 'WHO reported that, as of 6 September 2026, 49 treatment centres/units in DR Congo were providing 1,366 active beds, 819 of which were occupied by confirmed cases; status at reporting: clinical treatment capacity continuing to expand.')
append_history(2, who)
append_description(8, 'WHO reported that, as of 6 September 2026, clinical capacity and quality of care were being strengthened, including deployment of clinical-care equipment to more than 20 treatment centres; status at reporting: strengthening ongoing.')
append_history(8, who)
append_description(29, 'WHO reported that, as of 6 September 2026, the PARTNERS therapeutic trial continued in DR Congo for confirmed Bundibugyo virus disease; no interim efficacy results had been reported.')
append_history(29, who)
append_description(32, 'WHO reported that, as of 6 September 2026, the EBO-PEP trial continued to evaluate post-exposure prophylaxis for high-risk contacts; status at reporting: ongoing.')
append_history(32, who)
append_description(46, "WHO reported that, as of 6 September 2026, Oxford's ChAdOx1 and Moderna's mRNA Bundibugyo-virus vaccine candidates were in Phase 1 trials, with further clinical studies planned in Africa; status at reporting: Phase 1 trials ongoing.")
append_history(46, who)
pharma[67]['source'].append('AfroWHO')
append_description(67, 'WHO reported that, as of 6 September 2026, Ervebo vaccination of healthcare and frontline workers was under way in six health zones across Tshopo, Bas-Uele and Ituri Provinces, with 2,007 people vaccinated: 1,489 in Tshopo (Makiso-Kisangani, Mangobo, Kabondo and Bafwasende), 498 in Buta, Bas-Uele, and 20 in Gombe, Ituri; status at reporting: ongoing.')
append_history(67, who)
append_description(73, 'WHO reported as of 6 September 2026 that the 70,000 allocated doses were planned as 20,000 for the Phase 3 clinical trial, 20,000 for the BRAVO observational vaccine-effectiveness study among healthcare workers in Ituri, and 30,000 for healthcare and frontline workers; status at reporting: allocation plans further defined.')
append_history(73, who)

insp7 = history('INSP', '2026-09-08', '2026-09-07_INSP_report.pdf')
append_description(67, 'INSP reported for 7 September 2026 (published 8 September) that 3,000 Ervebo doses had been received in Tshopo Province and that 100 doses were deployed to Kabondo, 300 to Makiso-Kisangani and 100 to Mangobo; status at reporting: supplies received and partially deployed.')
append_history(67, insp7)
pharma.extend([
    {
        'source': ['INSP'], 'report_history': [insp7], 'location': 'Lubunga health zone (Tshopo Province)', 'starting_date': '2026-09-07', 'end_date': None,
        'pharma_description': 'Deployment of three truckloads (11 tonnes) of medicines to Lubunga health zone, Tshopo Province, reported by INSP for 7 September 2026 (published 8 September); status at reporting: deployed.'
    },
    {
        'source': ['INSP'], 'report_history': [insp7], 'location': 'Météo, Tshopo Province', 'starting_date': None, 'end_date': None,
        'pharma_description': 'Construction of an Ebola Treatment Centre (CTE) at Météo, Tshopo Province, for clinical care of Ebola patients. INSP reported follow-up of the construction for 7 September 2026 (published 8 September); status at reporting: construction ongoing.'
    },
    {
        'source': ['INSP'], 'report_history': [insp7], 'location': 'Bafwasende health zone (Tshopo Province)', 'starting_date': None, 'end_date': None,
        'pharma_description': 'Construction of an Ebola Treatment Centre (CTE) in Bafwasende health zone, Tshopo Province, for clinical care of Ebola patients. INSP reported follow-up of the construction for 7 September 2026 (published 8 September); status at reporting: construction ongoing.'
    }
])

insp8 = history('INSP', '2026-09-09', '2026-09-08_INSP_report.pdf')
append_description(67, 'INSP reported for 8 September 2026 (published 9 September) that 1,582 people had been vaccinated in Tshopo Province, including 1,079 in Makiso-Kisangani, 269 in Kabondo and 234 in Mangobo, with 2,918 doses remaining. INSP also reported preparation of vaccination of people deprived of liberty in Bunia, Ituri Province; status at reporting: vaccination ongoing in Tshopo and preparation under way in Bunia.')
append_history(67, insp8)
append_description(75, 'INSP reported for 8 September 2026 (published 9 September) that 12 high-risk contacts in Buta and Ganga-Dingila health zones remained on compassionate prophylactic treatment, while post-exposure prophylaxis for frontline people continued in Ganga; status at reporting: ongoing.')
append_history(75, insp8)
append_description(58, 'INSP reported for 8 September 2026 (published 9 September) that 116 people in Tshopo Province had received experimental treatment, including 13 confirmed cases and 103 people on post-exposure prophylaxis; 60 treatments had ended, 11 had been interrupted and 32 were ongoing.')
append_history(58, insp8)
lubunga_index = len(pharma) - 3
append_description(lubunga_index, 'INSP reported for 8 September 2026 (published 9 September) continued follow-up of the deployment of PHATKIN medicines to Lubunga; status at reporting: follow-up ongoing.')
append_history(lubunga_index, insp8)

for item in [
    {'source': 'AfroWHO', 'date_of_screening': '2026-09-09', 'file_name': '2026-09-06_afro_who_reports.pdf'},
    {'source': 'INSP', 'date_of_screening': '2026-09-09', 'file_name': '2026-09-07_INSP_report.pdf'},
    {'source': 'INSP', 'date_of_screening': '2026-09-09', 'file_name': '2026-09-08_INSP_report.pdf'}
]:
    if not any(x.get('file_name') == item['file_name'] for x in screened):
        screened.append(item)

def atomic_write(target, value):
    tmp = target.with_name(target.name + '.tmp-' + str(os.getpid()))
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    os.replace(tmp, target)

atomic_write(pharma_path, pharma)
atomic_write(screened_path, screened)
