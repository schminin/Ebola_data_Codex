const fs = require('fs');
const path = require('path');

const base = '/work/data/spread-summaries';
const summaryPath = path.join(base, 'spread_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const fileName = '2026-09-10_INSP_report.pdf';
const history = { source: 'INSP', date_report: '2026-09-11', file_name: fileName };

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} does not contain a JSON array`);
  return value;
}

function writeAtomic(file, value) {
  const temporary = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, file);
}

const screened = readArray(screenedPath);
const summary = readArray(summaryPath);
if (screened.some(record => record.file_name === fileName)) {
  throw new Error(`${fileName} is already screened`);
}

const country = summary.find(record => record.location === 'DRC' && record.location_level === 'country' && record.country === 'DRC' && record.province === null);
if (!country) throw new Error('The DRC country-level entry was not found');
if (country.last_confirmed_case_date !== '2026-09-09') throw new Error('Unexpected DRC last-confirmed-case date');
country.last_confirmed_case_date = '2026-09-10';
country.status = 'active';
country.spread_description += ' INSP SitRep No. 119, reporting 10 September 2026 and published 11 September 2026, recorded 80 new confirmed Ebola cases nationally (30 in Ituri, 43 in North Kivu, six in Haut-Uélé and one in the newly affected Sud Ubangi Province), bringing the outbreak to seven affected provinces and 62 affected health zones. The national latest confirmed case date advances to 10 September 2026 and the outbreak remains active.';
if (!country.report_history.some(item => item.file_name === fileName)) country.report_history.push(history);

const pathway = 'The confirmed patient had left South Kivu Province on 2026-07-10; the report does not explicitly establish this travel as the infection route.';
const entries = [
  {
    source: ['INSP'],
    report_history: [history],
    location: 'Sud Ubangi',
    location_level: 'province',
    country: 'DRC',
    province: 'Sud Ubangi',
    first_case_date: '2026-09-10',
    last_confirmed_case_date: '2026-09-10',
    status: 'active',
    spread_pathway: pathway,
    spread_description: 'Newly affected province in DRC. On 10 September 2026, Sud Ubangi was reached through Bulu Health Zone, which reported its first confirmed Ebola case, a community death. The case was a 23-year-old man who had left South Kivu Province on 10 July 2026; the report does not explicitly establish the travel as the infection route. The province is active.'
  },
  {
    source: ['INSP'],
    report_history: [history],
    location: 'Bulu',
    location_level: 'health_zone',
    country: 'DRC',
    province: 'Sud Ubangi',
    first_case_date: '2026-09-10',
    last_confirmed_case_date: '2026-09-10',
    status: 'active',
    spread_pathway: pathway,
    spread_description: 'Newly affected health zone in Sud Ubangi Province, DRC. On 10 September 2026, Bulu notified one confirmed Ebola case, a community death, marking the first confirmed case in the health zone. The patient was a 23-year-old man who had left South Kivu Province on 10 July 2026; the report does not explicitly establish the travel as the infection route. The health-zone outbreak is active.'
  }
];

for (const entry of entries) {
  if (summary.some(record => record.location === entry.location && record.location_level === entry.location_level && record.country === entry.country && record.province === entry.province)) {
    throw new Error(`Duplicate candidate already exists: ${entry.location}`);
  }
  summary.push(entry);
}

screened.push({ source: 'INSP', date_of_screening: '2026-09-12', file_name: fileName });
writeAtomic(summaryPath, summary);
writeAtomic(screenedPath, screened);
console.log(JSON.stringify({ new_entries: entries.length, updated_entries: 1, appended_history_existing: 1 }));
