import fs from 'node:fs';
import path from 'node:path';

const root = '/work/data/npi-summaries';
const screeningPath = path.join(root, 'screened_reports.json');
const summaryPath = path.join(root, 'npi_summary.json');
const fileName = '2026-09-01_INSP_report.pdf';
const history = {
  source: 'INSP',
  date_report: '2026-09-02',
  file_name: fileName,
};

function readArray(filePath) {
  const value = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${filePath} must contain a JSON array`);
  return value;
}

function atomicWrite(filePath, value) {
  const tempPath = `${filePath}.tmp-${process.pid}`;
  fs.writeFileSync(tempPath, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tempPath, filePath);
}

const screening = readArray(screeningPath);
const summary = readArray(summaryPath);
if (screening.some((entry) => entry.file_name === fileName)) {
  throw new Error(`${fileName} is already recorded as screened`);
}

const updates = new Map([
  [3, ' On 1 September 2026, daily contact follow-up in Ituri reached 7,115 of 7,932 contacts (89.7%).'],
  [4, ' On 1 September 2026, 77 safe and dignified burials were carried out in Ituri.'],
  [13, ' On 1 September 2026, point-of-entry and control-point operations across the six affected provinces continued screening, hand-washing and sensitization of travellers: 98.41% were screened, 97.61% washed their hands and 98.59% were sensitized.'],
  [24, ' On 1 September 2026, risk-communication activities in Ituri informed 12 people about contact follow-up and response adherence, sensitized 55 people on IPC measures, and reached 15 people in Rwampara health zone with messages on IPC adherence and regular contact follow-up.'],
  [110, ' On 1 September 2026, IPC follow-up and support covered 11 health facilities in Makiso-Kisangani, Mangobo, Tshopo, Kabondo and Lubunga health zones; 116 providers were briefed on implementing IPC measures.'],
  [113, ' On 1 September 2026, RCCE in Tshopo sensitized 1,289 people, clarified two rumours, collected two community-feedback items, distributed 302 leaflets and 58 posters, sensitized private-school promoters in Kisangani, and continued household visits in Kabondo and Lubunga health zones.'],
  [139, ' On 1 September 2026, IPC teams in Tshopo decontaminated six premises, one latrine and one shower at PEKIS.'],
  [140, ' On 1 September 2026, North Kivu RCCE conducted 14,794 household visits reaching 45,772 people, 77 educational talks, three mass communications and four briefings; it also resolved all eight captured feedback items and infodemics within 48 hours.'],
  [142, ' On 1 September 2026, North Kivu opened 10 of 30 identified IPC rings, decontaminated six of 21 identified households and 21 of 28 health facilities, and conducted six health-facility assessments.'],
  [143, ' On 1 September 2026, Bas-Uele opened all four identified IPC rings, decontaminated both identified households and its one identified health facility, and conducted a health-facility assessment in Buta.'],
  [145, ' On 1 September 2026, a screening and triage system was set up at Bafwasende General Referral Hospital in Tshopo.'],
  [147, ' On 1 September 2026, Bas-Uele conducted prevention sensitization for more than 200 people during a bereavement in Bobagata village (Mabodho health area, Ganga health zone), briefed 30 media actors in Buta, and held a community dialogue in Eganda health area, Bondo health zone.'],
  [148, ' On 1 September 2026, 59 safe and dignified burials were carried out in North Kivu.'],
]);

let descriptionUpdates = 0;
let sourceUpdates = 0;
let historyAppended = 0;
for (const [index, addition] of updates) {
  const entry = summary[index];
  if (!entry || typeof entry.npi_description !== 'string') {
    throw new Error(`Missing valid NPI entry at index ${index}`);
  }
  if (!entry.npi_description.endsWith(addition)) {
    entry.npi_description += addition;
    descriptionUpdates += 1;
  }
  if (!Array.isArray(entry.source)) throw new Error(`Invalid source array at index ${index}`);
  if (!entry.source.includes(history.source)) {
    entry.source.push(history.source);
    sourceUpdates += 1;
  }
  if (!Array.isArray(entry.report_history)) throw new Error(`Invalid report history at index ${index}`);
  if (!entry.report_history.some((item) => item.file_name === fileName)) {
    entry.report_history.push({ ...history });
    historyAppended += 1;
  }
}

screening.push({
  source: 'INSP',
  date_of_screening: '2026-09-03',
  file_name: fileName,
});

atomicWrite(summaryPath, summary);
atomicWrite(screeningPath, screening);
console.log(JSON.stringify({
  reports_discovered: 1,
  reports_skipped: 0,
  reports_screened: 1,
  reports_unprocessed: 0,
  new_npi_entries: 0,
  existing_entries_updated_additional_source: sourceUpdates,
  existing_entries_updated_description_or_dates: descriptionUpdates,
  report_history_appended_existing_entries: historyAppended,
}));
