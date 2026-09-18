const fs = require('fs');
const path = require('path');

const base = '/work/data/pharma-summaries';
const summaryPath = path.join(base, 'pharma_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

if (!Array.isArray(summary) || !Array.isArray(screened)) {
  throw new Error('Both JSON files must contain top-level arrays');
}

const reports = {
  aug05: {source: 'INSP', date_report: '2026-08-06', file_name: '2026-08-05_INSP_report.pdf'},
  aug06: {source: 'INSP', date_report: '2026-08-07', file_name: '2026-08-06_INSP_report.pdf'},
  aug07: {source: 'INSP', date_report: '2026-08-08', file_name: '2026-08-07_INSP_report.pdf'},
};

for (const report of Object.values(reports)) {
  if (screened.some(x => x.file_name === report.file_name)) {
    throw new Error(`Report was already screened: ${report.file_name}`);
  }
}

function findEntry(predicate, label) {
  const matches = summary.filter(predicate);
  if (matches.length !== 1) throw new Error(`${label}: expected one match, found ${matches.length}`);
  return matches[0];
}

function appendHistory(entry, report) {
  if (!entry.report_history.some(x => x.file_name === report.file_name)) {
    entry.report_history.push({...report});
  }
}

const nationalCapacity = findEntry(
  x => x.location === 'national' && x.starting_date === '2026-06-07' && x.pharma_description.startsWith('Clinical treatment capacity expanded'),
  'national treatment capacity'
);
nationalCapacity.pharma_description += ' On 5 August, INSP reported 468 patients in Ituri treatment facilities with 833 beds, 205 hospitalized patients in North Kivu, 4 in Tshopo and 17 in South Kivu; Haut-Uélé data were unavailable. On 6 August, Ituri facilities occupied 488 of 833 beds (59%), while North Kivu reported 235 cumulative admissions, including 187 confirmed cases. On 7 August, Ituri facilities held 595 patients across 860 beds (69.2%), with the Rwampara, ISTM and Nizi centres saturated; North Kivu reported 247 cumulative admissions, including 200 confirmed cases.';
appendHistory(nationalCapacity, reports.aug05);
appendHistory(nationalCapacity, reports.aug06);
appendHistory(nationalCapacity, reports.aug07);

const niaNia = findEntry(
  x => x.location === 'Nia-Nia' && x.starting_date === '2026-07-17',
  'Nia-Nia treatment centre'
);
niaNia.pharma_description = 'Two tents were installed at the Nia-Nia Ebola Treatment Centre by 17 July, assembly of additional expansion tents was ongoing on 30 July, and seven tents were installed by 3 August. Finishing work on its clinical-care infrastructure continued on 5 August and remained in the finishing phase on 6 August.';
appendHistory(niaNia, reports.aug05);
appendHistory(niaNia, reports.aug06);

const tshopoConstruction = findEntry(
  x => x.location === 'Tshopo' && x.starting_date === '2026-08-03' && x.pharma_description.startsWith('Construction began on a large-capacity'),
  'Tshopo large-capacity treatment centre'
);
tshopoConstruction.pharma_description = 'Construction began on a large-capacity Ebola Treatment Centre in Tshopo, with the site-clearing area demarcated and workers recruited; progress was initially slowed by a site-management blockage. On 5 August, site assessment and treatment-circuit planning involved COUSP, IMC and IMA, and construction began with MSF support.';
appendHistory(tshopoConstruction, reports.aug05);

const wanieRukula = findEntry(
  x => x.location === 'Wanie-Rukula' && x.starting_date === '2026-07-30',
  'Wanie-Rukula experimental treatment'
);
wanieRukula.pharma_description = 'Three high-risk frontline-worker contacts were receiving an unnamed experimental treatment in the Madula health area of Wanie-Rukula Health Zone; treatment continued through 31 July. By 3 August, treatment was continuing for two contacts, one of whom had been discharged; on 5 August, the report clarified that the discharged contact had received a single dose.';
appendHistory(wanieRukula, reports.aug05);

const kisanganiContacts = findEntry(
  x => x.location === 'Tshopo' && x.starting_date === '2026-08-03' && x.pharma_description.startsWith('Experimental treatment continued'),
  'HC Kisangani experimental treatment'
);
kisanganiContacts.pharma_description = 'Experimental treatment was reported for seven professional contacts of HC Kisangani; one contact’s treatment had been interrupted by 4 August, and six professionals were continuing treatment on day 6 on 5 August.';
appendHistory(kisanganiContacts, reports.aug05);

const partners = findEntry(
  x => x.location === 'national' && x.starting_date === '2026-07-02' && x.pharma_description.includes('PARTNERS clinical trial'),
  'PARTNERS trial'
);
partners.pharma_description += ' On 5 August, PARTNERS was ongoing with 60 participants: 40 at the CME Ebola Treatment Centre and 20 at the Elikya Ebola Treatment Centre.';
appendHistory(partners, reports.aug05);

const eboPep = findEntry(
  x => x.location === 'Ituri' && x.starting_date === '2026-07-13' && x.pharma_description.includes('EBO-PEP clinical study'),
  'EBO-PEP study'
);
eboPep.pharma_description += ' On 5 August, EBO-PEP was ongoing with 41 participants: 33 at the CME Ebola Treatment Centre and 8 at the Elikya Ebola Treatment Centre.';
appendHistory(eboPep, reports.aug05);

summary.push({
  source: ['INSP'],
  report_history: [{...reports.aug05}],
  location: 'Makiso-Kisangani',
  starting_date: '2026-08-05',
  end_date: null,
  pharma_description: 'The HC Kisangani Ebola Treatment Centre was providing clinical treatment with 20 beds; four patients occupied the centre on 5 August, including two confirmed cases still under treatment.'
});

for (const report of Object.values(reports)) {
  screened.push({
    source: 'INSP',
    date_of_screening: '2026-08-10',
    file_name: report.file_name,
  });
}

function validate() {
  const allowed = new Set(['AfricaCDC', 'AfroWHO', 'INSP']);
  const screeningNames = new Set();
  for (const x of screened) {
    if (!allowed.has(x.source) || !/^\d{4}-\d{2}-\d{2}$/.test(x.date_of_screening) || typeof x.file_name !== 'string') {
      throw new Error('Invalid screening record');
    }
    if (screeningNames.has(x.file_name)) throw new Error(`Duplicate screening filename: ${x.file_name}`);
    screeningNames.add(x.file_name);
  }
  for (const x of summary) {
    if (!Array.isArray(x.source) || x.source.length === 0 || new Set(x.source).size !== x.source.length || x.source.some(s => !allowed.has(s))) {
      throw new Error('Invalid PI source array');
    }
    if (!Array.isArray(x.report_history)) throw new Error('Invalid report_history');
    const historyNames = new Set();
    for (const h of x.report_history) {
      if (!allowed.has(h.source) || (h.date_report !== null && !/^\d{4}-\d{2}-\d{2}$/.test(h.date_report))) throw new Error('Invalid report_history item');
      if (h.file_name !== null && historyNames.has(h.file_name)) throw new Error(`Duplicate PI report history: ${h.file_name}`);
      if (h.file_name !== null) historyNames.add(h.file_name);
    }
  }
}

validate();
const summaryTmp = path.join(base, '.pharma_summary.json.tmp');
const screenedTmp = path.join(base, '.screened_reports.json.tmp');
fs.writeFileSync(summaryTmp, JSON.stringify(summary, null, 2) + '\n', 'utf8');
fs.writeFileSync(screenedTmp, JSON.stringify(screened, null, 2) + '\n', 'utf8');
fs.renameSync(summaryTmp, summaryPath);
fs.renameSync(screenedTmp, screenedPath);
