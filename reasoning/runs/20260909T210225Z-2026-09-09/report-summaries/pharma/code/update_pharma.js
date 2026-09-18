const fs = require('fs');
const path = require('path');

const base = '/work/data/pharma-summaries';
const pharmaPath = path.join(base, 'pharma_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const pharma = JSON.parse(fs.readFileSync(pharmaPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

function history(source, date_report, file_name) {
  return { source, date_report, file_name };
}

function appendHistory(index, item) {
  const entry = pharma[index];
  if (!entry.report_history.some(x => x.file_name === item.file_name)) entry.report_history.push(item);
}

function appendDescription(index, text) {
  pharma[index].pharma_description += ` ${text}`;
}

// WHO report, published/data date 2026-09-06.
const who = history('AfroWHO', '2026-09-06', '2026-09-06_afro_who_reports.pdf');
appendDescription(2, 'WHO reported that, as of 6 September 2026, 49 treatment centres/units in DR Congo were providing 1,366 active beds, 819 of which were occupied by confirmed cases; status at reporting: clinical treatment capacity continuing to expand.');
appendHistory(2, who);
appendDescription(8, 'WHO reported that, as of 6 September 2026, clinical capacity and quality of care were being strengthened, including deployment of clinical-care equipment to more than 20 treatment centres; status at reporting: strengthening ongoing.');
appendHistory(8, who);
appendDescription(29, 'WHO reported that, as of 6 September 2026, the PARTNERS therapeutic trial continued in DR Congo for confirmed Bundibugyo virus disease; no interim efficacy results had been reported.');
appendHistory(29, who);
appendDescription(32, 'WHO reported that, as of 6 September 2026, the EBO-PEP trial continued to evaluate post-exposure prophylaxis for high-risk contacts; status at reporting: ongoing.');
appendHistory(32, who);
appendDescription(46, 'WHO reported that, as of 6 September 2026, Oxford\'s ChAdOx1 and Moderna\'s mRNA Bundibugyo-virus vaccine candidates were in Phase 1 trials, with further clinical studies planned in Africa; status at reporting: Phase 1 trials ongoing.');
appendHistory(46, who);
pharma[67].source.push('AfroWHO');
appendDescription(67, 'WHO reported that, as of 6 September 2026, Ervebo vaccination of healthcare and frontline workers was under way in six health zones across Tshopo, Bas-Uele and Ituri Provinces, with 2,007 people vaccinated: 1,489 in Tshopo (Makiso-Kisangani, Mangobo, Kabondo and Bafwasende), 498 in Buta, Bas-Uele, and 20 in Gombe, Ituri; status at reporting: ongoing.');
appendHistory(67, who);
appendDescription(73, 'WHO reported as of 6 September 2026 that the 70,000 allocated doses were planned as 20,000 for the Phase 3 clinical trial, 20,000 for the BRAVO observational vaccine-effectiveness study among healthcare workers in Ituri, and 30,000 for healthcare and frontline workers; status at reporting: allocation plans further defined.');
appendHistory(73, who);

// INSP report for 7 September, published 8 September 2026.
const insp7 = history('INSP', '2026-09-08', '2026-09-07_INSP_report.pdf');
appendDescription(67, 'INSP reported for 7 September 2026 (published 8 September) that 3,000 Ervebo doses had been received in Tshopo Province and that 100 doses were deployed to Kabondo, 300 to Makiso-Kisangani and 100 to Mangobo; status at reporting: supplies received and partially deployed.');
appendHistory(67, insp7);
pharma.push({
  source: ['INSP'],
  report_history: [insp7],
  location: 'Lubunga health zone (Tshopo Province)',
  starting_date: '2026-09-07',
  end_date: null,
  pharma_description: 'Deployment of three truckloads (11 tonnes) of medicines to Lubunga health zone, Tshopo Province, reported by INSP for 7 September 2026 (published 8 September); status at reporting: deployed.'
});
pharma.push({
  source: ['INSP'],
  report_history: [insp7],
  location: 'Météo, Tshopo Province',
  starting_date: null,
  end_date: null,
  pharma_description: 'Construction of an Ebola Treatment Centre (CTE) at Météo, Tshopo Province, for clinical care of Ebola patients. INSP reported follow-up of the construction for 7 September 2026 (published 8 September); status at reporting: construction ongoing.'
});
pharma.push({
  source: ['INSP'],
  report_history: [insp7],
  location: 'Bafwasende health zone (Tshopo Province)',
  starting_date: null,
  end_date: null,
  pharma_description: 'Construction of an Ebola Treatment Centre (CTE) in Bafwasende health zone, Tshopo Province, for clinical care of Ebola patients. INSP reported follow-up of the construction for 7 September 2026 (published 8 September); status at reporting: construction ongoing.'
});

// INSP report for 8 September, published 9 September 2026.
const insp8 = history('INSP', '2026-09-09', '2026-09-08_INSP_report.pdf');
appendDescription(67, 'INSP reported for 8 September 2026 (published 9 September) that 1,582 people had been vaccinated in Tshopo Province, including 1,079 in Makiso-Kisangani, 269 in Kabondo and 234 in Mangobo, with 2,918 doses remaining. INSP also reported preparation of vaccination of people deprived of liberty in Bunia, Ituri Province; status at reporting: vaccination ongoing in Tshopo and preparation under way in Bunia.');
appendHistory(67, insp8);
appendDescription(75, 'INSP reported for 8 September 2026 (published 9 September) that 12 high-risk contacts in Buta and Ganga-Dingila health zones remained on compassionate prophylactic treatment, while post-exposure prophylaxis for frontline people continued in Ganga; status at reporting: ongoing.');
appendHistory(75, insp8);
appendDescription(58, 'INSP reported for 8 September 2026 (published 9 September) that 116 people in Tshopo Province had received experimental treatment, including 13 confirmed cases and 103 people on post-exposure prophylaxis; 60 treatments had ended, 11 had been interrupted and 32 were ongoing.');
appendHistory(58, insp8);
const lubungaIndex = pharma.length - 3;
appendDescription(lubungaIndex, 'INSP reported for 8 September 2026 (published 9 September) continued follow-up of the deployment of PHATKIN medicines to Lubunga; status at reporting: follow-up ongoing.');
appendHistory(lubungaIndex, insp8);

for (const item of [
  { source: 'AfroWHO', date_of_screening: '2026-09-09', file_name: '2026-09-06_afro_who_reports.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-09', file_name: '2026-09-07_INSP_report.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-09', file_name: '2026-09-08_INSP_report.pdf' }
]) {
  if (!screened.some(x => x.file_name === item.file_name)) screened.push(item);
}

function atomicWrite(target, value) {
  const temp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temp, target);
}

atomicWrite(pharmaPath, pharma);
atomicWrite(screenedPath, screened);
