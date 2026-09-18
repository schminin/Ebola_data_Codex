import fs from 'node:fs';
import path from 'node:path';

const root = '/work';
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');
const screenedPath = path.join(root, 'data/spread-summaries/screened_reports.json');
const fileName = '2026-09-09_INSP_report.pdf';
const reportHistory = {
  source: 'INSP',
  date_report: '2026-09-10',
  file_name: fileName,
};

const updates = [
  { location: 'DRC', location_level: 'country', province: null, cases: 99,
    description: 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 99 new confirmed Ebola cases nationally during the preceding 24 hours (47 in Ituri, 46 in North Kivu and 6 in Haut-Uélé). No new health zone was affected; the national outbreak remains active.' },
  { location: 'Ituri', location_level: 'province', province: 'Ituri', cases: 47,
    description: 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 47 new confirmed Ebola cases in Ituri Province during the preceding 24 hours. Transmission remains active.' },
  { location: 'North Kivu', location_level: 'province', province: 'North Kivu', cases: 46,
    description: 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 46 new confirmed Ebola cases in North Kivu Province during the preceding 24 hours. Transmission remains active.' },
  { location: 'Haut-Uélé', location_level: 'province', province: 'Haut-Uélé', cases: 6,
    description: 'INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, recorded 6 new confirmed Ebola cases in Haut-Uélé Province during the preceding 24 hours. Transmission remains active.' },
  ...[
    ['Bambu', 'Ituri', 1], ['Bunia', 'Ituri', 5], ['Damas', 'Ituri', 1],
    ['Komanda', 'Ituri', 5], ['Lita', 'Ituri', 4], ['Lolwa', 'Ituri', 6],
    ['Mangala', 'Ituri', 12], ['Mongbwalu', 'Ituri', 4], ['Nia-Nia', 'Ituri', 1],
    ['Nizi', 'Ituri', 3], ['Rwampara', 'Ituri', 5],
    ['Beni', 'North Kivu', 10], ['Biena', 'North Kivu', 1], ['Butembo', 'North Kivu', 3],
    ['Kalunguta', 'North Kivu', 3], ['Katwa', 'North Kivu', 9], ['Kyondo', 'North Kivu', 1],
    ['Lubero', 'North Kivu', 3], ['Mabalako', 'North Kivu', 8], ['Musienene', 'North Kivu', 2],
    ['Mutwanga', 'North Kivu', 1], ['Oicha', 'North Kivu', 1], ['Vuhovi', 'North Kivu', 4],
    ['Pawa', 'Haut-Uélé', 6],
  ].map(([location, province, cases]) => ({
    location,
    location_level: 'health_zone',
    province,
    cases,
    description: `INSP SitRep No. 118, reporting 9 September 2026 and published 10 September 2026, records ${cases} new confirmed Ebola case${cases === 1 ? '' : 's'} in this health zone during the preceding 24 hours. Its most recent confirmed case date advances to 2026-09-09; the outbreak remains active.`,
  })),
];

function readArray(filePath) {
  const parsed = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${filePath} must contain a JSON array`);
  return parsed;
}

function writeAtomically(filePath, value) {
  const tempPath = `${filePath}.tmp-${process.pid}`;
  fs.writeFileSync(tempPath, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tempPath, filePath);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
if (screened.some((record) => record.file_name === fileName)) {
  throw new Error(`${fileName} is already present in the screening log`);
}

let revised = 0;
let sourceAdded = 0;
let historyAppended = 0;
for (const update of updates) {
  const matches = summary.filter((entry) =>
    entry.location === update.location &&
    entry.location_level === update.location_level &&
    entry.country === 'DRC' &&
    entry.province === update.province,
  );
  if (matches.length !== 1) {
    throw new Error(`Expected one matching entry for ${update.location} (${update.location_level}); found ${matches.length}`);
  }
  const entry = matches[0];
  if (!entry.source.includes('INSP')) {
    entry.source.push('INSP');
    sourceAdded += 1;
  }
  if (entry.last_confirmed_case_date === null || entry.last_confirmed_case_date < '2026-09-09') {
    entry.last_confirmed_case_date = '2026-09-09';
  }
  entry.status = 'active';
  if (!entry.spread_description.includes(update.description)) {
    entry.spread_description = `${entry.spread_description} ${update.description}`;
  }
  if (!entry.report_history.some((item) => item.file_name === fileName)) {
    entry.report_history.push(reportHistory);
    historyAppended += 1;
  }
  revised += 1;
}

screened.push({
  source: 'INSP',
  date_of_screening: '2026-09-11',
  file_name: fileName,
});

writeAtomically(summaryPath, summary);
writeAtomically(screenedPath, screened);
console.log(JSON.stringify({ revised, sourceAdded, historyAppended, screened: 1 }));
