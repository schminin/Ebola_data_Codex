const fs = require('fs');

const summaryPath = 'data/pharma-summaries/pharma_summary.json';
const screenedPath = 'data/pharma-summaries/screened_reports.json';
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

if (!Array.isArray(summary) || !Array.isArray(screened)) {
  throw new Error('Both destination files must be JSON arrays.');
}

let historyAppended = 0;
let descriptionDateUpdates = 0;
let sourceUpdates = 0;
let screenedAdded = 0;

function oneEntry(predicate, label) {
  const matches = summary.filter(predicate);
  if (matches.length !== 1) throw new Error(`Expected one ${label} entry; found ${matches.length}.`);
  return matches[0];
}

function addHistory(entry, history) {
  if (!entry.report_history.some((item) => item.file_name === history.file_name)) {
    entry.report_history.push(history);
    historyAppended += 1;
  }
}

function ensureSource(entry, source) {
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    sourceUpdates += 1;
  }
}

const capacity = oneEntry(
  (entry) => entry.location === 'Ituri Province, DR Congo (affected health zones)' &&
    entry.pharma_description.startsWith('Establishment, rehabilitation and operationalization of Ebola Treatment Centres'),
  'national treatment-capacity'
);
const capacityUpdate = ' Africa CDC reported as of 8 August 2026 that 722 patients were in isolation or CTEs nationally; Ituri CTE/CT occupancy was 501 patients for 840 beds (60.0%), with saturation in Rwampara, ISTM, Nizi and Bambu and no standard CTE in the six affected health zones of Haut-Uele. Africa CDC reported as of 9 August 2026 that 704 patients were in isolation or CTEs nationally; Ituri CTE/CT occupancy was 508 patients for 840 beds (61%), with saturation continuing in Rwampara, ISTM, Nizi and Bambu and no standard CTE in the six affected health zones of Haut-Uele; an 80-bed CTE at Kasenyi was inaugurated.';
if (!capacity.pharma_description.includes('Africa CDC reported as of 8 August 2026 that 722 patients')) {
  capacity.pharma_description += capacityUpdate;
  descriptionDateUpdates += 1;
}
ensureSource(capacity, 'AfricaCDC');
addHistory(capacity, { source: 'AfricaCDC', date_report: '2026-08-09', file_name: '2026-08-08_bundibugyo_sitrep.pdf' });
addHistory(capacity, { source: 'AfricaCDC', date_report: '2026-08-10', file_name: '2026-08-09_bundibugyo_sitrep.pdf' });

const kasenyi = oneEntry(
  (entry) => entry.location === 'Aru and Kasenyi health zones (Ituri Province, DR Congo), Uganda-DR Congo border' &&
    entry.pharma_description.startsWith('Planned establishment and operation of joint cross-border Ebola treatment facilities'),
  'Kasenyi cross-border treatment-centre'
);
const kasenyiUpdate = ' Africa CDC reported that the 80-bed Kasenyi CTE was inaugurated as of 9 August 2026; status at reporting: opened and inaugurated.';
if (!kasenyi.pharma_description.includes('the 80-bed Kasenyi CTE was inaugurated as of 9 August 2026')) {
  kasenyi.pharma_description += kasenyiUpdate;
  descriptionDateUpdates += 1;
}
ensureSource(kasenyi, 'AfricaCDC');
addHistory(kasenyi, { source: 'AfricaCDC', date_report: '2026-08-10', file_name: '2026-08-09_bundibugyo_sitrep.pdf' });

const screeningRecords = [
  { source: 'INSP', date_of_screening: '2026-08-12', file_name: '2026-05-19_INSP_report_2.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-08-12', file_name: '2026-08-08_bundibugyo_sitrep.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-08-12', file_name: '2026-08-09_bundibugyo_sitrep.pdf' }
];
for (const record of screeningRecords) {
  if (!screened.some((item) => item.file_name === record.file_name)) {
    screened.push(record);
    screenedAdded += 1;
  }
}

function atomicWrite(path, value) {
  const temporary = `${path}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, path);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ screenedAdded, historyAppended, descriptionDateUpdates, sourceUpdates }));
