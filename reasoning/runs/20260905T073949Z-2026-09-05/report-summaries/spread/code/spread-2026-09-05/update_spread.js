const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');
const screenedPath = path.join(root, 'data/spread-summaries/screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const stats = {
  discovered: 3,
  skipped: 0,
  successfully_screened: 0,
  could_not_process: 0,
  new_location_entries: 0,
  entries_updated_additional_source: new Set(),
  entries_updated_revised_details: new Set(),
  report_history_appended: 0,
  failures: []
};

function entryKey(entry) {
  return [entry.location, entry.location_level, entry.country || '', entry.province || ''].join('|');
}

function findEntry(location, level, country, province) {
  const matches = summary.filter((entry) =>
    entry.location === location &&
    entry.location_level === level &&
    entry.country === country &&
    (entry.province || null) === (province || null)
  );
  if (matches.length === 0) throw new Error(`No existing entry for ${location} (${level}, ${province || country})`);
  const open = matches.filter((entry) => entry.status !== 'ended');
  const candidates = open.length ? open : matches;
  return candidates.sort((a, b) => String(b.last_confirmed_case_date || '').localeCompare(String(a.last_confirmed_case_date || '')))[0];
}

function appendHistory(entry, report) {
  if (!entry.report_history.some((item) => item.file_name === report.file_name)) {
    entry.report_history.push({
      source: report.source,
      date_report: report.date_report,
      file_name: report.file_name
    });
    stats.report_history_appended += 1;
  }
}

function addSource(entry, report) {
  if (!entry.source.includes(report.source)) {
    entry.source.push(report.source);
    stats.entries_updated_additional_source.add(entryKey(entry));
    return true;
  }
  return false;
}

function appendDescription(entry, sentence) {
  if (!entry.spread_description.includes(sentence)) {
    entry.spread_description = `${entry.spread_description} ${sentence}`;
  }
}

function updateDaily(location, level, province, count, report) {
  const country = 'DRC';
  const entry = findEntry(location, level, country, province);
  const wasSilent = entry.status === 'silent';
  if (!entry.last_confirmed_case_date || entry.last_confirmed_case_date < report.case_date) {
    entry.last_confirmed_case_date = report.case_date;
  }
  entry.status = 'active';
  addSource(entry, report);
  appendHistory(entry, report);
  const noun = level === 'health_zone' ? 'this health zone' : (level === 'province' ? 'this province' : 'DRC nationally');
  const countText = `${count} new confirmed Ebola ${count === 1 ? 'case' : 'cases'}`;
  const resumed = wasSilent ? ' This resumes the still-open episode, so its status returns to active.' : ' The outbreak is active.';
  appendDescription(entry, `INSP SitRep No. ${report.number} (reporting date ${report.case_date}; published ${report.date_report}) records ${countText} in ${noun} during the preceding 24 hours. Its most recent confirmed case date advances to ${report.case_date}.${resumed}`);
  stats.entries_updated_revised_details.add(entryKey(entry));
}

const whoReport = { source: 'AfroWHO', date_report: null, file_name: '2026-08-23_afro_who_reports.pdf' };
for (const location of ['Viadana', 'Mutwanga']) {
  const entry = findEntry(location, 'health_zone', 'DRC', location === 'Viadana' ? 'Bas-Uélé' : 'North Kivu');
  if (addSource(entry, whoReport)) {
    appendHistory(entry, whoReport);
    appendDescription(entry, 'WHO Weekly External Situation Report 15 (data as of 23 August 2026) identifies this as one of the two most recently affected health zones; it does not provide a more precise case date or pathway.');
  }
}

const sep2 = { source: 'INSP', number: '111', case_date: '2026-09-02', date_report: '2026-09-03', file_name: '2026-09-02_INSP_report.pdf' };
const sep3 = { source: 'INSP', number: '112', case_date: '2026-09-03', date_report: '2026-09-04', file_name: '2026-09-03_INSP_report.pdf' };

updateDaily('DRC', 'country', null, 92, sep2);
for (const [location, count] of Object.entries({ 'Ituri': 60, 'North Kivu': 25, 'Haut-Uélé': 5, 'Tshopo': 2 })) updateDaily(location, 'province', location, count, sep2);
for (const [province, locations] of Object.entries({
  'Ituri': { Bambu: 3, Bunia: 31, Lita: 1, Mangala: 8, Mongbwalu: 1, 'Nia-Nia': 2, Nizi: 5, Rwampara: 7, Tchomia: 2 },
  'North Kivu': { Beni: 5, Butembo: 6, Katwa: 8, Lubero: 1, Mabalako: 1, Masereka: 1, Musienene: 2, Oicha: 1 },
  'Haut-Uélé': { Isiro: 1, Pawa: 2, Rungu: 1, Wamba: 1 },
  'Tshopo': { Kabondo: 1, 'Makiso-Kisangani': 1 }
})) for (const [location, count] of Object.entries(locations)) updateDaily(location, 'health_zone', province, count, sep2);

updateDaily('DRC', 'country', null, 94, sep3);
for (const [location, count] of Object.entries({ 'Ituri': 60, 'North Kivu': 25, 'Haut-Uélé': 9 })) updateDaily(location, 'province', location, count, sep3);
for (const [province, locations] of Object.entries({
  'Ituri': { Bambu: 2, Bunia: 11, Damas: 2, Komanda: 6, Lita: 6, Logo: 1, Mangala: 7, Mongbwalu: 7, 'Nia-Nia': 3, Nizi: 8, Rwampara: 6, Tchomia: 1 },
  'North Kivu': { Beni: 5, Butembo: 7, Kalunguta: 1, Katwa: 11, Masereka: 1 },
  'Haut-Uélé': { 'Boma Mangbetu': 2, Isiro: 3, Wamba: 4 }
})) for (const [location, count] of Object.entries(locations)) updateDaily(location, 'health_zone', province, count, sep3);

for (const report of [whoReport, sep2, sep3]) {
  if (!screened.some((item) => item.file_name === report.file_name)) {
    screened.push({ source: report.source, date_of_screening: '2026-09-05', file_name: report.file_name });
    stats.successfully_screened += 1;
  } else {
    stats.skipped += 1;
  }
}

function atomicWrite(target, value) {
  const temp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, target);
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
fs.writeFileSync(path.join(root, 'tmp/spread-2026-09-05/run_stats.json'), JSON.stringify({
  ...stats,
  entries_updated_additional_source: stats.entries_updated_additional_source.size,
  entries_updated_revised_details: stats.entries_updated_revised_details.size
}, null, 2) + '\n', 'utf8');
