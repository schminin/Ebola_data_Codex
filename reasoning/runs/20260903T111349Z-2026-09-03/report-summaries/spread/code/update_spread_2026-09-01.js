const fs = require('fs');
const path = require('path');

const root = '/work/data/spread-summaries';
const summaryPath = path.join(root, 'spread_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');
const fileName = '2026-09-01_INSP_report.pdf';
const history = { source: 'INSP', date_report: '2026-09-02', file_name: fileName };

const zones = [
  ['Bunia', 'Ituri', 6, 1413], ['Fataki', 'Ituri', 1, 77],
  ['Komanda', 'Ituri', 5, 92], ['Lita', 'Ituri', 4, 224],
  ['Mangala', 'Ituri', 6, 263], ['Mongbwalu', 'Ituri', 3, 615],
  ['Nizi', 'Ituri', 6, 670], ['Rimba', 'Ituri', 1, 11],
  ['Rwampara', 'Ituri', 7, 964], ['Beni', 'North Kivu', 5, 146],
  ['Butembo', 'North Kivu', 6, 180], ['Katwa', 'North Kivu', 4, 408],
  ['Lubero', 'North Kivu', 1, 3], ['Mabalako', 'North Kivu', 1, 6],
  ['Manguredjipa', 'North Kivu', 1, 2], ['Masereka', 'North Kivu', 2, 11],
  ['Isiro', 'Haut-Uélé', 4, 85], ['Mangobo', 'Tshopo', 1, 3]
];
const provinces = [
  ['Ituri', 39, 5104, '28/36'], ['North Kivu', 20, 888, '15/34'],
  ['Haut-Uélé', 4, 231, '6/13'], ['Tshopo', 1, 20, '7/23']
];

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}
function atomicJson(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temp, file);
}
function casePhrase(n) { return `${n} new confirmed Ebola ${n === 1 ? 'case' : 'cases'}`; }
function addHistory(entry) {
  if (!Array.isArray(entry.report_history)) entry.report_history = [];
  if (!entry.report_history.some((item) => item.file_name === fileName)) {
    entry.report_history.push({ ...history });
    return 1;
  }
  return 0;
}
function advance(entry, description) {
  let sourceAdded = 0;
  if (!Array.isArray(entry.source)) entry.source = [];
  if (!entry.source.includes('INSP')) { entry.source.push('INSP'); sourceAdded = 1; }
  if (entry.last_confirmed_case_date === null || entry.last_confirmed_case_date < '2026-09-01') {
    entry.last_confirmed_case_date = '2026-09-01';
  }
  entry.status = 'active';
  entry.spread_description = `${entry.spread_description} ${description}`;
  return { sourceAdded, historyAdded: addHistory(entry) };
}
function one(entries, predicate, label) {
  const matches = entries.filter(predicate);
  if (matches.length !== 1) throw new Error(`Expected one ${label}; found ${matches.length}`);
  return matches[0];
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
if (screened.some((item) => item.file_name === fileName)) throw new Error(`${fileName} is already screened`);
if (summary.some((entry) => (entry.report_history || []).some((item) => item.file_name === fileName))) {
  throw new Error(`${fileName} is already in report history`);
}

let revised = 0;
let sourcesAdded = 0;
let historiesAdded = 0;
const update = (entry, text) => {
  const result = advance(entry, text);
  revised += 1;
  sourcesAdded += result.sourceAdded;
  historiesAdded += result.historyAdded;
};

update(
  one(summary, (e) => e.location === 'DRC' && e.location_level === 'country' && e.country === 'DRC', 'DRC country record'),
  'INSP SitRep 110, with data as of 1 September 2026, recorded 64 new confirmed Ebola cases nationwide, bringing the cumulative total to 6,250 across 60 affected health zones in six affected provinces. No newly affected health zone was reported in the previous 24 hours; the latest confirmed case date advances to 1 September 2026 and the outbreak remains active.'
);
for (const [province, newCases, cumulative, affected] of provinces) {
  update(
    one(summary, (e) => e.location === province && e.location_level === 'province' && e.country === 'DRC' && e.province === province, `${province} province record`),
    `INSP SitRep 110, with data as of 1 September 2026, recorded ${casePhrase(newCases)} in ${province} Province during the previous 24 hours (cumulative ${cumulative} confirmed cases; ${affected} health zones affected). The latest confirmed case date advances to 1 September 2026 and the outbreak remains active.`
  );
}
for (const [location, province, newCases, cumulative] of zones) {
  update(
    one(summary, (e) => e.location === location && e.location_level === 'health_zone' && e.country === 'DRC' && e.province === province, `${location} health-zone record in ${province}`),
    `INSP SitRep 110, with data as of 1 September 2026, recorded ${casePhrase(newCases)} in this health zone during the previous 24 hours, bringing its cumulative total to ${cumulative} confirmed cases. The latest confirmed case date advances to 1 September 2026 and the outbreak remains active.`
  );
}

if (revised !== 23 || historiesAdded !== 23) throw new Error(`Unexpected update totals: revised=${revised}, histories=${historiesAdded}`);
screened.push({ source: 'INSP', date_of_screening: '2026-09-03', file_name: fileName });
atomicJson(summaryPath, summary);
atomicJson(screenedPath, screened);
console.log(JSON.stringify({ successfully_screened: 1, new_location_entries: 0, existing_entries_updated_with_additional_source: sourcesAdded, existing_entries_revised: revised, report_history_appended_to_existing_entries: historiesAdded }));
