import fs from 'node:fs';
import path from 'node:path';

const root = '/work';
const screenedPath = path.join(root, 'data/pharma-summaries/screened_reports.json');
const summaryPath = path.join(root, 'data/pharma-summaries/pharma_summary.json');
const inputFiles = [
  ['AfricaCDC', '2026-08-17_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-18_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-19_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-20_bundibugyo_sitrep.pdf'],
  ['INSP', '2026-08-23_INSP_report.pdf'],
  ['INSP', '2026-08-24_INSP_report.pdf'],
];

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} is not a JSON array`);
  return parsed;
}
function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}
function addHistory(record, history) {
  if (!record.report_history.some((item) => item.file_name === history.file_name)) {
    record.report_history.push(history);
    return true;
  }
  return false;
}
function addSource(record, source) {
  if (!record.source.includes(source)) {
    record.source.push(source);
    return true;
  }
  return false;
}

const screened = readArray(screenedPath);
const summary = readArray(summaryPath);
const existingFiles = new Set(screened.map((item) => item.file_name));
for (const [, fileName] of inputFiles) {
  if (existingFiles.has(fileName)) throw new Error(`already screened: ${fileName}`);
}

const kits = summary[52];
if (!kits || !kits.pharma_description.startsWith('Delivery of case-management (PECH) kits')) {
  throw new Error('expected Ituri case-management-kit record was not found');
}
addSource(kits, 'AfricaCDC');
kits.location = 'Ituri Province (Fataki and Lolwa health zones; Nia-Nia health zone; the CTE of Lita; and the CTEs of Rwampara and Mongbwalu)';
kits.pharma_description += ' Africa CDC reported for 17 August 2026 (published 18 August 2026) delivery of PECH kits to Fataki, Ituri Province; status at reporting: delivered. Africa CDC reported for 18 August 2026 (published 19 August 2026) delivery of 856 kg of PECH kits to Lolwa, Ituri Province; status at reporting: delivered.';
addHistory(kits, { source: 'AfricaCDC', date_report: '2026-08-18', file_name: '2026-08-17_bundibugyo_sitrep.pdf' });
addHistory(kits, { source: 'AfricaCDC', date_report: '2026-08-19', file_name: '2026-08-18_bundibugyo_sitrep.pdf' });

const vaccine = summary[67];
if (!vaccine || !vaccine.pharma_description.startsWith('Launch of the compassionate Ebola vaccination process using Ervebo')) {
  throw new Error('expected Ervebo campaign record was not found');
}
vaccine.pharma_description += ' INSP reported for 23 August 2026 (published 24 August 2026) that provincial trainers and health-zone teams in Tshopo were trained on Ebola vaccination, and that 18 actors in Buta health zone, Bas-Uele Province, were briefed in preparation for vaccination of people at higher risk; status at reporting: preparatory training and briefing under way.';
addHistory(vaccine, { source: 'INSP', date_report: '2026-08-24', file_name: '2026-08-23_INSP_report.pdf' });

summary.push({
  source: ['AfricaCDC'],
  report_history: [
    { source: 'AfricaCDC', date_report: '2026-08-21', file_name: '2026-08-20_bundibugyo_sitrep.pdf' },
  ],
  location: 'Tshopo Province',
  starting_date: '2026-08-20',
  end_date: null,
  pharma_description: 'Delivery of 1,100 kg of medical-care inputs to Tshopo Province for Ebola clinical care, reported by Africa CDC for 20 August 2026 (published 21 August 2026); status at reporting: received.',
});

for (const [source, fileName] of inputFiles) {
  screened.push({ source, date_of_screening: '2026-08-26', file_name: fileName });
}

for (const record of summary) {
  if (!Array.isArray(record.source) || new Set(record.source).size !== record.source.length) {
    throw new Error('duplicate or invalid source array');
  }
  if (!Array.isArray(record.report_history)) throw new Error('invalid report_history');
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
