const fs = require('fs');
const path = require('path');

const base = '/work/data/spread-summaries';
const summaryPath = path.join(base, 'spread_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const fileName = '2026-08-25_INSP_report.pdf';
const reportHistory = { source: 'INSP', date_report: '2026-08-26', file_name: fileName };
const screeningRecord = { source: 'INSP', date_of_screening: '2026-08-28', file_name: fileName };

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} must contain a JSON array`);
  return parsed;
}
function atomicJson(file, value) {
  const tmp = path.join(path.dirname(file), `.${path.basename(file)}.${process.pid}.tmp`);
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tmp, file);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
if (screened.some(x => x && x.file_name === fileName)) throw new Error(`${fileName} is already screened`);

const targets = [
  ['DRC', 'country', 'DRC', null],
  ['Ituri', 'province', 'DRC', 'Ituri'],
  ['North Kivu', 'province', 'DRC', 'North Kivu'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'],
  ['Bambu', 'health_zone', 'DRC', 'Ituri'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri'],
  ['Lolwa', 'health_zone', 'DRC', 'Ituri'],
  ['Mambasa', 'health_zone', 'DRC', 'Ituri'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri'],
  ['Nyankunde', 'health_zone', 'DRC', 'Ituri'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu'],
  ['Kalunguta', 'health_zone', 'DRC', 'North Kivu'],
  ['Katwa', 'health_zone', 'DRC', 'North Kivu'],
  ['Musienene', 'health_zone', 'DRC', 'North Kivu'],
  ['Isiro', 'health_zone', 'DRC', 'Haut-Uélé'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé']
];

let revised = 0;
let histories = 0;
for (const [location, locationLevel, country, province] of targets) {
  const matches = summary.filter(x => x.location === location && x.location_level === locationLevel && x.country === country && (x.province ?? null) === province);
  if (!matches.length) throw new Error(`No existing entry for ${location} (${locationLevel}, ${province ?? country})`);
  // A re-introduction can result in an older ended entry plus a current entry.
  const entry = [...matches].reverse().find(x => x.status !== 'ended') || matches[matches.length - 1];
  if (!entry.last_confirmed_case_date || entry.last_confirmed_case_date < '2026-08-25') {
    entry.last_confirmed_case_date = '2026-08-25';
    entry.status = 'active';
    revised += 1;
    entry.source = Array.isArray(entry.source) ? entry.source : [];
    if (!entry.source.includes('INSP')) entry.source.push('INSP');
    entry.report_history = Array.isArray(entry.report_history) ? entry.report_history : [];
    if (!entry.report_history.some(x => x && x.file_name === fileName)) {
      entry.report_history.push({ ...reportHistory });
      histories += 1;
    }
  }
}
if (revised !== targets.length || histories !== targets.length) throw new Error(`Expected ${targets.length} revisions and histories; got ${revised} and ${histories}`);

screened.push(screeningRecord);
atomicJson(summaryPath, summary);
atomicJson(screenedPath, screened);
console.log(JSON.stringify({ revised, histories, screened: 1 }));
