const fs = require('fs');

const root = '/work';
const reportFile = '2026-08-28_INSP_report.pdf';
const report = { source: 'INSP', date_report: '2026-08-29', file_name: reportFile };
const updateDate = '2026-08-28';
const cases = {
  'Aru|health_zone|DRC|Ituri': 1,
  'Bambu|health_zone|DRC|Ituri': 1,
  'Bunia|health_zone|DRC|Ituri': 28,
  'Komanda|health_zone|DRC|Ituri': 3,
  'Lita|health_zone|DRC|Ituri': 2,
  'Mandima|health_zone|DRC|Ituri': 3,
  'Mangala|health_zone|DRC|Ituri': 14,
  'Mongbwalu|health_zone|DRC|Ituri': 2,
  'Nia-Nia|health_zone|DRC|Ituri': 2,
  'Nizi|health_zone|DRC|Ituri': 6,
  'Rwampara|health_zone|DRC|Ituri': 4,
  'Beni|health_zone|DRC|North Kivu': 2,
  'Butembo|health_zone|DRC|North Kivu': 5,
  'Katwa|health_zone|DRC|North Kivu': 4,
  'Musienene|health_zone|DRC|North Kivu': 1,
  'Wamba|health_zone|DRC|Haut-Uélé': 4
};
const provinceCases = { 'Ituri': 66, 'North Kivu': 12, 'Haut-Uélé': 4 };

const summaryPath = `${root}/data/spread-summaries/spread_summary.json`;
const screenedPath = `${root}/data/spread-summaries/screened_reports.json`;
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

function appendHistory(entry) {
  if (!entry.report_history.some(h => h.file_name === reportFile)) entry.report_history.push(report);
}
function addSentence(entry, sentence) {
  entry.spread_description = `${entry.spread_description} ${sentence}`;
}

for (const entry of summary) {
  const key = `${entry.location}|${entry.location_level}|${entry.country}|${entry.province || ''}`;
  if (Object.prototype.hasOwnProperty.call(cases, key)) {
    const count = cases[key];
    entry.last_confirmed_case_date = updateDate;
    entry.status = 'active';
    addSentence(entry, `INSP SitRep N°106, for the reporting day of 28 August 2026, records ${count} new confirmed Ebola case${count === 1 ? '' : 's'} in this health zone; its most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.`);
    appendHistory(entry);
  } else if (entry.location_level === 'province' && entry.country === 'DRC' && Object.prototype.hasOwnProperty.call(provinceCases, entry.location)) {
    const count = provinceCases[entry.location];
    entry.last_confirmed_case_date = updateDate;
    entry.status = 'active';
    addSentence(entry, `INSP SitRep N°106, for the reporting day of 28 August 2026, records ${count} new confirmed Ebola case${count === 1 ? '' : 's'} in ${entry.location} Province; its most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.`);
    appendHistory(entry);
  } else if (entry.location === 'DRC' && entry.location_level === 'country' && entry.country === 'DRC') {
    entry.last_confirmed_case_date = updateDate;
    entry.status = 'active';
    addSentence(entry, 'INSP SitRep N°106, for the reporting day of 28 August 2026, records 82 new confirmed Ebola cases nationally; the most recent confirmed case date advances to 28 August 2026 and the outbreak remains active.');
    appendHistory(entry);
  }
}

if (!screened.some(x => x.file_name === reportFile)) {
  screened.push({ source: 'INSP', date_of_screening: '2026-08-30', file_name: reportFile });
}

fs.writeFileSync(`${root}/tmp/spread_summary.new.json`, JSON.stringify(summary, null, 2) + '\n');
fs.writeFileSync(`${root}/tmp/screened_reports.new.json`, JSON.stringify(screened, null, 2) + '\n');
