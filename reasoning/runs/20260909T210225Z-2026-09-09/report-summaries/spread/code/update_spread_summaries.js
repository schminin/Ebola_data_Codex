const fs = require('fs');
const path = require('path');

const root = '/work/data/spread-summaries';
const summaryPath = path.join(root, 'spread_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}
function atomicWrite(file, value) {
  const temporary = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, file);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const files = [
  ['AfroWHO', null, '2026-09-06_afro_who_reports.pdf'],
  ['INSP', '2026-09-08', '2026-09-07_INSP_report.pdf'],
  ['INSP', '2026-09-09', '2026-09-08_INSP_report.pdf']
];
const screenedNames = new Set(screened.map(x => x.file_name));
for (const [, , file] of files) {
  if (screenedNames.has(file)) throw new Error(`Already screened: ${file}`);
}

let additionalSourceEntries = 0;
let revisedEntries = 0;
let historiesAppended = 0;
const revisedIds = new Set();
const sourceIds = new Set();

function key(location, province, level = 'health_zone') {
  return `${location}|${level}|DRC|${province}`;
}
function findActive(location, province) {
  const matches = summary.filter(x => x.location === location && x.location_level === 'health_zone' && x.country === 'DRC' && x.province === province && x.status !== 'ended');
  if (matches.length !== 1) throw new Error(`Expected one non-ended record for ${location}, ${province}; found ${matches.length}`);
  return matches[0];
}
function history(entry, source, dateReport, file) {
  entry.report_history ||= [];
  if (!entry.report_history.some(x => x.file_name === file)) {
    entry.report_history.push({ source, date_report: dateReport, file_name: file });
    historiesAppended += 1;
  }
}
function markRevised(entry) {
  revisedIds.add(key(entry.location, entry.province));
}
function addSource(entry, source) {
  entry.source ||= [];
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    sourceIds.add(key(entry.location, entry.province));
  }
}
function updateCase(location, province, date, count, reportDate, file) {
  const entry = findActive(location, province);
  if (entry.last_confirmed_case_date && entry.last_confirmed_case_date > date) {
    throw new Error(`Refusing to move ${location} last-case date backwards`);
  }
  entry.last_confirmed_case_date = date;
  entry.status = 'active';
  const plural = count === 1 ? 'case' : 'cases';
  entry.spread_description += ` INSP Situation Report ${file.includes('09-07') ? 'No. 116' : 'No. 117'} records ${count} new confirmed Ebola ${plural} in this health zone on ${date}; the most recent confirmed case date advances to ${date} and the outbreak remains active.`;
  history(entry, 'INSP', reportDate, file);
  markRevised(entry);
}

const sep7 = [
  ['Bunia', 'Ituri', 14], ['Komanda', 'Ituri', 4], ['Lita', 'Ituri', 3], ['Mandima', 'Ituri', 1], ['Mangala', 'Ituri', 5], ['Mongbwalu', 'Ituri', 4], ['Nia-Nia', 'Ituri', 1], ['Nizi', 'Ituri', 2], ['Rwampara', 'Ituri', 5], ['Tchomia', 'Ituri', 2],
  ['Beni', 'North Kivu', 5], ['Butembo', 'North Kivu', 3], ['Katwa', 'North Kivu', 11], ['Manguredjipa', 'North Kivu', 1], ['Musienene', 'North Kivu', 6], ['Vuhovi', 'North Kivu', 1],
  ['Pawa', 'Haut-Uélé', 3]
];
for (const [location, province, count] of sep7) updateCase(location, province, '2026-09-07', count, '2026-09-08', '2026-09-07_INSP_report.pdf');

const sep8 = [
  ['Bunia', 'Ituri', 21], ['Damas', 'Ituri', 2], ['Komanda', 'Ituri', 1], ['Lita', 'Ituri', 2], ['Mandima', 'Ituri', 2], ['Mangala', 'Ituri', 2], ['Mongbwalu', 'Ituri', 2], ['Nia-Nia', 'Ituri', 1], ['Nizi', 'Ituri', 14], ['Rwampara', 'Ituri', 7], ['Tchomia', 'Ituri', 1],
  ['Beni', 'North Kivu', 4], ['Butembo', 'North Kivu', 6], ['Kalunguta', 'North Kivu', 2], ['Katwa', 'North Kivu', 9], ['Kyondo', 'North Kivu', 2], ['Lubero', 'North Kivu', 1], ['Musienene', 'North Kivu', 1], ['Vuhovi', 'North Kivu', 2],
  ['Wamba', 'Haut-Uélé', 2], ['Bafwasende', 'Tshopo', 2]
];
for (const [location, province, count] of sep8) updateCase(location, province, '2026-09-08', count, '2026-09-09', '2026-09-08_INSP_report.pdf');

// WHO report 17 says these zones reported no confirmed case during 17 August–6 September.
for (const [location, province] of [['Mahagi', 'Ituri'], ['Tshopo', 'Tshopo'], ['Wanie-Rukula', 'Tshopo'], ['Buta', 'Bas-Uélé']]) {
  const entry = findActive(location, province);
  entry.status = 'silent';
  entry.spread_description += ' WHO Weekly External Situation Report 17 (data as of 6 September 2026) lists this among health zones with no new confirmed case during the most recent 21 days; the outbreak is therefore classified as silent.';
  history(entry, 'AfroWHO', null, '2026-09-06_afro_who_reports.pdf');
  markRevised(entry);
}

const kayna = findActive('Kayna', 'North Kivu');
addSource(kayna, 'AfroWHO');
kayna.spread_description += ' WHO Weekly External Situation Report 17 (data as of 6 September 2026) identifies Kayna as the latest affected health zone in North Kivu; it gives no more precise case date or pathway.';
history(kayna, 'AfroWHO', null, '2026-09-06_afro_who_reports.pdf');

for (const [source, , file] of files) screened.push({ source, date_of_screening: '2026-09-09', file_name: file });

// Final integrity checks before replacing either existing file.
for (const entry of summary) {
  if (!Array.isArray(entry.source) || new Set(entry.source).size !== entry.source.length) throw new Error(`Duplicate/malformed source array for ${entry.location}`);
  if (!Array.isArray(entry.report_history)) throw new Error(`Missing report history for ${entry.location}`);
  const historyFiles = entry.report_history.map(x => x.file_name).filter(Boolean);
  if (new Set(historyFiles).size !== historyFiles.length) throw new Error(`Duplicate report history file for ${entry.location}`);
}
if (new Set(screened.map(x => x.file_name)).size !== screened.length) throw new Error('Duplicate screening record');

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ revised_distinct_entries: revisedIds.size, additional_source_distinct_entries: sourceIds.size, histories_appended: historiesAppended }));
