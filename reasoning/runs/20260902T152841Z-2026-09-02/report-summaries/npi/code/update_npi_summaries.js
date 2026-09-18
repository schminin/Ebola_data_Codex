const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/npi-summaries/npi_summary.json');
const screenedPath = path.join(root, 'data/npi-summaries/screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const insp31 = { source: 'INSP', date_report: '2026-09-01', file_name: '2026-08-31_INSP_report.pdf' };
const cdc30 = { source: 'AfricaCDC', date_report: '2026-08-31', file_name: '2026-08-30_bundibugyo_sitrep.pdf' };
const cdc01 = { source: 'AfricaCDC', date_report: '2026-09-01', file_name: '2026-09-01_bundibugyo_sitrep.pdf' };

let descriptionUpdates = 0;
let sourceUpdates = 0;
let historyAppends = 0;

function addHistory(entry, history) {
  if (entry.report_history.some((item) => item.file_name === history.file_name)) return;
  entry.report_history.push(history);
  historyAppends += 1;
}

function revise(index, sentence) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  entry.npi_description += ` ${sentence}`;
  addHistory(entry, insp31);
  descriptionUpdates += 1;
}

function addSource(index, source, history) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    sourceUpdates += 1;
  }
  addHistory(entry, history);
}

revise(4, 'On 31 August 2026, 71 safe and dignified burials were completed in Ituri from 93 burial alerts; 10 could not be completed.');
revise(13, 'On 31 August 2026, points of entry and control across the six affected provinces screened 98.5% of 276,254 travellers; 97.9% used handwashing facilities and 98.8% received sensitization.');
revise(24, 'On 31 August 2026, advocacy and prevention communication in Ituri involved Catholic parish and youth leaders in Nizi, traditional practitioners in Bunia, and village-level sensitization in Mungamba/Bamande.');
revise(69, 'On 31 August 2026, 16 of 30 IPC rings in Ituri were opened; 132 of 142 identified households and all 22 identified health facilities were decontaminated.');
revise(110, 'On 31 August 2026, 128 providers at 13 health facilities in Makiso-Kisangani, Mangobo, Tshopo, Kabondo and Lubunga health zones received briefings on implementing IPC measures.');
revise(113, 'On 31 August 2026, RCCE in Tshopo reached 1,038 people, resolved two refusals, clarified two rumours, and distributed prevention leaflets and posters.');
revise(139, 'On 31 August 2026, IPC teams supported 13 health facilities in five Tshopo health zones and decontaminated seven households, two latrines and two showers.');
revise(140, 'On 31 August 2026, North Kivu conducted 42 RCCE activities, including educational talks, household visits and mass sensitization; all eight identified rumours were clarified, five community incidents resolved, and traditional practitioners and school officials were briefed.');
revise(142, 'On 31 August 2026, 20 IPC rings were opened in North Kivu; 18 of 49 identified households and 47 of 56 health facilities were decontaminated.');
revise(143, 'On 31 August 2026, one of five IPC rings in Bas-Uele was opened and one of two identified health facilities was decontaminated; no household decontamination was reported.');
revise(147, 'On 31 August 2026, sensitization of civil-society actors in Bas-Uele began with FHI360 support.');
revise(148, 'On 31 August 2026, 48 safe and dignified burials were completed in North Kivu.');

addSource(153, 'AfricaCDC', cdc30);
addSource(110, 'AfricaCDC', cdc01);

const screeningRecords = [
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-29_bundibugyo_sitrep.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-30_bundibugyo_sitrep.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-02', file_name: '2026-08-31_INSP_report.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-09-01_bundibugyo_sitrep.pdf' }
];
for (const record of screeningRecords) {
  if (!screened.some((item) => item.file_name === record.file_name)) screened.push(record);
}

for (const entry of summary) {
  if (new Set(entry.source).size !== entry.source.length) throw new Error('Duplicate source name found');
  const files = entry.report_history.map((item) => item.file_name).filter(Boolean);
  if (new Set(files).size !== files.length) throw new Error('Duplicate report-history file found');
}
if (new Set(screened.map((item) => item.file_name)).size !== screened.length) throw new Error('Duplicate screened-report file found');

function atomicWrite(target, value) {
  const temp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, target);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ descriptionUpdates, sourceUpdates, historyAppends, totalNpis: summary.length, totalScreened: screened.length }));
