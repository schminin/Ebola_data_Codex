const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/pharma-summaries/pharma_summary.json');
const screenedPath = path.join(root, 'data/pharma-summaries/screened_reports.json');
const dateScreened = '2026-08-24';

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}

function writeAtomically(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const summaries = readArray(summaryPath);
const screened = readArray(screenedPath);
const files = [
  ['AfricaCDC', '2026-06-27_bundibugyo_sitrep.pdf'],
  ['INSP', '2026-08-16_INSP_report.pdf'],
  ['INSP', '2026-08-17_INSP_report.pdf'],
  ['INSP', '2026-08-18_INSP_report.pdf'],
  ['INSP', '2026-08-19_INSP_report.pdf'],
  ['INSP', '2026-08-20_INSP_report.pdf'],
  ['INSP', '2026-08-21_INSP_report.pdf'],
  ['INSP', '2026-08-22_INSP_report.pdf']
];
const screenedNames = new Set(screened.map((record) => record.file_name));
for (const [, fileName] of files) {
  if (screenedNames.has(fileName)) throw new Error(`Refusing to duplicate screened record: ${fileName}`);
}

function history(source, dateReport, fileName) {
  return { source, date_report: dateReport, file_name: fileName };
}

function update(index, source, dateReport, fileName, suffix) {
  const entry = summaries[index];
  if (!entry) throw new Error(`Missing expected summary entry ${index}`);
  if (!entry.source.includes(source)) entry.source.push(source);
  if (!entry.report_history.some((item) => item.file_name === fileName)) {
    entry.report_history.push(history(source, dateReport, fileName));
  }
  if (!entry.pharma_description.includes(suffix)) {
    entry.pharma_description += ` ${suffix}`;
  }
}

// Africa CDC report dated 27 June 2026, published 28 June 2026.
update(4, 'AfricaCDC', '2026-06-28', '2026-06-27_bundibugyo_sitrep.pdf',
  'Africa CDC reported for 27 June 2026 (published 28 June 2026) that essential medicines were distributed to Nia-Nia, Mambasa and Rwampara, together with IPC supplies, and to the Red Cross; only the medicine component is recorded here.');
update(6, 'AfricaCDC', '2026-06-28', '2026-06-27_bundibugyo_sitrep.pdf',
  'Africa CDC reported for 27 June 2026 (published 28 June 2026) that expansion works at the Mongbwalu Ebola Treatment Centre continued; status at reporting: expansion ongoing.');
update(10, 'AfricaCDC', '2026-06-28', '2026-06-27_bundibugyo_sitrep.pdf',
  'Africa CDC reported for 27 June 2026 (published 28 June 2026) that expansion works at the Bunia Ebola Treatment Centre continued; status at reporting: expansion ongoing.');
update(12, 'AfricaCDC', '2026-06-28', '2026-06-27_bundibugyo_sitrep.pdf',
  'Africa CDC reported for 27 June 2026 (published 28 June 2026) that expansion works at the Rwampara Ebola Treatment Centre continued; status at reporting: expansion ongoing.');

summaries.push({
  source: ['AfricaCDC'],
  report_history: [history('AfricaCDC', '2026-06-28', '2026-06-27_bundibugyo_sitrep.pdf')],
  location: null,
  starting_date: '2026-06-27',
  end_date: null,
  pharma_description: 'Preparatory activities to establish clinical-trial sites commenced, as reported by Africa CDC for 27 June 2026 (published 28 June 2026); the report did not state a location, product or target population. Status at reporting: preparation commenced.'
});

// INSP report dated 16 August 2026, published 17 August 2026.
update(6, 'INSP', '2026-08-17', '2026-08-16_INSP_report.pdf',
  'INSP reported for 16 August 2026 (published 17 August 2026) that a new building at the Mongbwalu Ebola Treatment Centre was operational with 60 beds; status at reporting: operational.');
update(44, 'INSP', '2026-08-17', '2026-08-16_INSP_report.pdf',
  'INSP reported for 16 August 2026 (published 17 August 2026) that construction of the large-capacity Ebola Treatment Centre in Tshopo Province continued; status at reporting: construction ongoing.');

// INSP report dated 17 August 2026, published 18 August 2026.
update(4, 'INSP', '2026-08-18', '2026-08-17_INSP_report.pdf',
  'INSP reported for 17 August 2026 (published 18 August 2026) the delivery of case-management (PECH) kits to the Fataki health zone; reported alongside IPC kits, whose non-pharmaceutical component is excluded here.');
summaries.push({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-18', '2026-08-17_INSP_report.pdf')],
  location: 'Bas-Uele Province',
  starting_date: '2026-08-17',
  end_date: null,
  pharma_description: 'The MEURI clinical trial started in Bas-Uele Province, reported by INSP for 17 August 2026 (published 18 August 2026). The report did not identify the product or target population; status at reporting: started.'
});

// INSP report dated 18 August 2026, published 19 August 2026.
update(4, 'INSP', '2026-08-19', '2026-08-18_INSP_report.pdf',
  'INSP reported for 18 August 2026 (published 19 August 2026) delivery of 856 kg of case-management (PECH) kits to the Lolwa health zone, with further PECH kits delivered to the Butembo and Katwa health zones; status at reporting: delivered.');
update(13, 'INSP', '2026-08-19', '2026-08-18_INSP_report.pdf',
  'INSP reported for 18 August 2026 (published 19 August 2026) that UG-PDSS medicines had been packed for the 11 hotspot health zones of North Kivu Province; status at reporting: packed for distribution.');

// INSP report dated 19 August 2026, published 20 August 2026.
summaries.push({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-20', '2026-08-19_INSP_report.pdf')],
  location: 'North Kivu Province',
  starting_date: null,
  end_date: null,
  pharma_description: 'Preparation for a compassionate Ebola vaccination campaign continued in North Kivu Province, reported by INSP for 19 August 2026 (published 20 August 2026); status at reporting: preparation ongoing.'
});
summaries.push({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-20', '2026-08-19_INSP_report.pdf')],
  location: 'Tshopo Province (Makiso-Kisangani, Kabondo and Mangobo health zones) and Bas-Uele Province (Buta health zone)',
  starting_date: '2026-08-19',
  end_date: null,
  pharma_description: 'Launch of the compassionate Ebola vaccination process using Ervebo: INSP reported for 19 August 2026 (published 20 August 2026) that 2,000 doses were available in the country and were prioritized for deployment to the Makiso-Kisangani, Kabondo and Mangobo health zones in Tshopo Province and the Buta health zone in Bas-Uele Province; status at reporting: process launched and prioritized deployment reported.'
});

// INSP report dated 21 August 2026, published 22 August 2026.
update(67, 'INSP', '2026-08-22', '2026-08-21_INSP_report.pdf',
  'INSP reported for 21 August 2026 (published 22 August 2026) that the first Gavi-funded Ervebo shipment, 16,520 doses, had arrived at N’djili International Airport in Kinshasa, out of 50,120 doses expected in total; status at reporting: first shipment received.');

for (const [source, fileName] of files) {
  screened.push({ source, date_of_screening: dateScreened, file_name: fileName });
}

// Validate the in-memory result before replacing either destination file.
if (!summaries.every((entry) => Array.isArray(entry.source) && Array.isArray(entry.report_history))) {
  throw new Error('Summary schema validation failed');
}
if (new Set(screened.map((record) => record.file_name)).size !== screened.length) {
  throw new Error('Screening log would contain duplicate file names');
}
writeAtomically(summaryPath, summaries);
writeAtomically(screenedPath, screened);
