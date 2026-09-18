const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');
const screenedPath = path.join(root, 'data/spread-summaries/screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Expected top-level JSON arrays.');

const reports = {
  '2026-08-09_INSP_report.pdf': { date_report: '2026-08-10', report_day: '2026-08-09', sitrep: '087' },
  '2026-08-10_INSP_report.pdf': { date_report: '2026-08-11', report_day: '2026-08-10', sitrep: '088' },
  '2026-08-11_INSP_report.pdf': { date_report: '2026-08-12', report_day: '2026-08-11', sitrep: '089' },
};

const zoneMeta = {
  'Bunia': ['Ituri', 'Bunia'], 'Nizi': ['Ituri', 'Nizi'], 'Fataki': ['Ituri', 'Fataki'],
  'Rwampara': ['Ituri', 'Rwampara'], 'Lita': ['Ituri', 'Lita'], 'Mangala': ['Ituri', 'Mangala'],
  'Nia-Nia': ['Ituri', 'Nia-Nia'], 'Tchomia': ['Ituri', 'Tchomia'], 'Aru': ['Ituri', 'Aru'],
  'Mongbwalu': ['Ituri', 'Mongbwalu'], 'Nyankunde': ['Ituri', 'Nyankunde'],
  'Beni': ['North Kivu', 'Beni'], 'Katwa': ['North Kivu', 'Katwa'], 'Butembo': ['North Kivu', 'Butembo'],
  'Wamba': ['Haut-Uélé', 'Wamba'], 'Isiro': ['Haut-Uélé', 'Isiro'], 'Bambu': ['Ituri', 'Bambu'],
  'Damas': ['Ituri', 'Damas'], 'Kilo': ['Ituri', 'Kilo'], 'Musienene': ['North Kivu', 'Musienene'],
};

const daily = {
  '2026-08-09_INSP_report.pdf': {
    Bunia: 12, Nizi: 9, Fataki: 9, Rwampara: 6, Lita: 6, Mangala: 6, 'Nia-Nia': 4,
    Tchomia: 2, Aru: 1, Mongbwalu: 1, Nyankunde: 1, Beni: 6, Katwa: 5, Butembo: 2,
    Wamba: 14, Isiro: 1,
  },
  '2026-08-10_INSP_report.pdf': {
    Bambu: 1, Bunia: 22, Fataki: 1, Mongbwalu: 10, 'Nia-Nia': 4, Nizi: 10, Rwampara: 5,
    Beni: 2, Butembo: 2, Katwa: 10,
  },
  '2026-08-11_INSP_report.pdf': {
    Bunia: 29, Damas: 2, Kilo: 1, Lita: 6, Mangala: 4, Mongbwalu: 3, 'Nia-Nia': 4,
    Nizi: 13, Nyankunde: 1, Rwampara: 35, Beni: 2, Butembo: 2, Katwa: 10,
    Musienene: 4, Isiro: 2, Wamba: 2,
  },
};

let historyAppended = 0;
let revisedEntries = new Set();
let sourceOnlyEntries = new Set();

function findEntry(location, level, country, province) {
  return summary.find(x => x.location === location && x.location_level === level && x.country === country && (x.province || null) === (province || null));
}
function addHistory(entry, fileName, report) {
  if (!entry.report_history.some(h => h.file_name === fileName)) {
    entry.report_history.push({ source: 'INSP', date_report: report.date_report, file_name: fileName });
    historyAppended++;
  }
}
function updateZone(fileName, name, count) {
  const report = reports[fileName];
  const [province, printedName] = zoneMeta[name];
  const entry = findEntry(name, 'health_zone', 'DRC', province);
  if (!entry) throw new Error(`Missing expected health-zone entry: ${name} (${province})`);
  let changed = false;
  if (!entry.source.includes('INSP')) { entry.source.push('INSP'); sourceOnlyEntries.add(entry); changed = true; }
  if (!entry.last_confirmed_case_date || entry.last_confirmed_case_date < report.report_day) {
    entry.last_confirmed_case_date = report.report_day;
    entry.status = 'active';
    const noun = count === 1 ? 'case' : 'cases';
    entry.spread_description += ` INSP SitRep N°${report.sitrep}, for the reporting day of ${humanDate(report.report_day)}, records ${count} new confirmed ${noun} in ${printedName} health zone, ${province} Province; its most recent confirmed case date advances to ${humanDate(report.report_day)} and the zone remains active.`;
    changed = true;
  }
  if (changed) { addHistory(entry, fileName, report); revisedEntries.add(entry); }
}
function humanDate(iso) {
  const [y, m, d] = iso.split('-');
  return `${Number(d)} ${['January','February','March','April','May','June','July','August','September','October','November','December'][Number(m)-1]} ${y}`;
}

for (const [fileName, zones] of Object.entries(daily)) {
  for (const [name, count] of Object.entries(zones)) updateZone(fileName, name, count);
}

const report11 = reports['2026-08-11_INSP_report.pdf'];
const aggregateUpdates = [
  ['DRC', 'country', 'DRC', null, 'DRC'],
  ['Ituri', 'province', 'DRC', 'Ituri', 'Ituri Province'],
  ['North Kivu', 'province', 'DRC', 'North Kivu', 'North Kivu Province'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 'Haut-Uélé Province'],
];
for (const [name, level, country, province, label] of aggregateUpdates) {
  const entry = findEntry(name, level, country, province);
  if (!entry) throw new Error(`Missing expected aggregate entry: ${name}`);
  let changed = false;
  if (!entry.source.includes('INSP')) { entry.source.push('INSP'); sourceOnlyEntries.add(entry); changed = true; }
  if (!entry.last_confirmed_case_date || entry.last_confirmed_case_date < report11.report_day) {
    entry.last_confirmed_case_date = report11.report_day;
    entry.status = 'active';
    const text = level === 'country'
      ? 'INSP SitRep N°089, for the reporting day of 11 August 2026, records 118 new confirmed cases in DRC (98 in Ituri, 18 in North Kivu and 2 in Haut-Uélé), advancing the country\'s most recent confirmed case date to 11 August 2026; the outbreak remains active.'
      : `INSP SitRep N°089, for the reporting day of 11 August 2026, records ${name === 'Ituri' ? 98 : name === 'North Kivu' ? 18 : 2} new confirmed cases in ${label}, advancing its most recent confirmed case date to 11 August 2026; transmission remains active.`;
    entry.spread_description += ` ${text}`;
    changed = true;
  }
  if (changed) { addHistory(entry, '2026-08-11_INSP_report.pdf', report11); revisedEntries.add(entry); }
}

const screenFiles = [
  ['2026-08-08_INSP_report.pdf', '2026-08-09'],
  ['2026-08-09_INSP_report.pdf', '2026-08-10'],
  ['2026-08-10_INSP_report.pdf', '2026-08-11'],
  ['2026-08-11_INSP_report.pdf', '2026-08-12'],
];
for (const [file_name] of screenFiles) {
  if (!screened.some(x => x.file_name === file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-14', file_name });
  }
}

function atomicWrite(file, value) {
  const tmp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tmp, file);
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);

console.log(JSON.stringify({ revised_entries: revisedEntries.size, source_only_entries: sourceOnlyEntries.size, history_appended: historyAppended }, null, 2));
