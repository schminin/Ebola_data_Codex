const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');
const screenedPath = path.join(root, 'data/spread-summaries/screened_reports.json');

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}

function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const rawReports = [
  { source: 'AfricaCDC', file_name: '2026-09-09_bundibugyo_sitrep.pdf', date_report: '2026-09-10' },
  { source: 'AfricaCDC', file_name: '2026-09-13_bundibugyo_sitrep.pdf', date_report: '2026-09-14' },
  { source: 'INSP', file_name: '2026-09-14_INSP_report.pdf', date_report: '2026-09-15' },
  { source: 'INSP', file_name: '2026-09-15_INSP_report.pdf', date_report: '2026-09-16' }
];

for (const report of rawReports) {
  const directory = report.source === 'AfricaCDC' ? 'africacdc_reports' : 'INSP_reports';
  const reportPath = path.join(root, 'data/raw', directory, report.file_name);
  if (!fs.existsSync(reportPath) || fs.statSync(reportPath).size === 0) {
    throw new Error(`Unreadable report: ${reportPath}`);
  }
}

const screenedNames = new Set(screened.map(item => item.file_name));
if (rawReports.some(report => screenedNames.has(report.file_name))) {
  throw new Error('A mounted report is already in the screening log; refusing to add duplicate screening records');
}

const index = new Map();
for (let i = 0; i < summary.length; i += 1) {
  const item = summary[i];
  const key = [item.location, item.location_level, item.country, item.province ?? ''].join('|');
  if (!index.has(key)) index.set(key, []);
  index.get(key).push(i);
}

function find(location, level, country, province) {
  const matches = index.get([location, level, country, province ?? ''].join('|')) || [];
  if (matches.length !== 1) throw new Error(`Expected exactly one entry for ${location} (${level}); found ${matches.length}`);
  return summary[matches[0]];
}

const historiesAdded = [];
const sourceAddedEntries = new Set();
const revisedEntries = new Set();

function identity(entry) {
  return [entry.location, entry.location_level, entry.country, entry.province ?? '', summary.indexOf(entry)].join('|');
}

function addHistory(entry, report) {
  if (!Array.isArray(entry.report_history)) entry.report_history = [];
  if (!entry.report_history.some(item => item.file_name === report.file_name)) {
    entry.report_history.push({
      source: report.source,
      date_report: report.date_report,
      file_name: report.file_name
    });
    historiesAdded.push({ entry, file_name: report.file_name });
  }
}

function addSource(entry, source) {
  if (!Array.isArray(entry.source)) entry.source = [];
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    sourceAddedEntries.add(identity(entry));
    return true;
  }
  return false;
}

function update(entry, report, changes) {
  let changed = false;
  if (changes.source) changed = addSource(entry, changes.source) || changed;
  for (const [field, value] of Object.entries(changes.fields || {})) {
    if (entry[field] !== value) {
      entry[field] = value;
      changed = true;
    }
  }
  if (changed) {
    revisedEntries.add(identity(entry));
    addHistory(entry, report);
  }
}

const africa09 = rawReports[0];
const africa13 = rawReports[1];
const insp14 = rawReports[2];
const insp15 = rawReports[3];

// Africa CDC explicitly confirms the Bulu case and supplies travel context for the newly affected province and health zone.
const travelPathway = 'The report associates the case with extensive travel through EVD-active Sud-Kivu, Ituri and Tshopo, including public river transport and stays in multiple high-transmission zones; it does not explicitly establish the infection route.';
update(find('Sud Ubangi', 'province', 'DRC', 'Sud Ubangi'), africa09, {
  source: 'AfricaCDC',
  fields: {
    spread_pathway: travelPathway,
    spread_description: 'Newly affected province in DRC. Bulu Health Zone reported a suspected Ebola case on 7 September 2026, later confirmed on 10 September. The 23-year-old patient had travelled extensively through EVD-active Sud-Kivu, Ituri and Tshopo, using public river transport and staying in multiple high-transmission zones; the report does not explicitly establish the infection route. Sud Ubangi remains active.'
  }
});
update(find('Bulu', 'health_zone', 'DRC', 'Sud Ubangi'), africa09, {
  source: 'AfricaCDC',
  fields: {
    spread_pathway: travelPathway,
    spread_description: 'Newly affected health zone in Sud Ubangi Province, DRC. Bulu reported a suspected Ebola case on 7 September 2026, later confirmed on 10 September. The 23-year-old patient had travelled extensively through EVD-active Sud-Kivu, Ituri and Tshopo, using public river transport and staying in multiple high-transmission zones; the report does not explicitly establish the infection route. The health-zone outbreak is active.'
  }
});

// The 13 September Africa CDC brief provides no location-specific detail that is newer than the existing entries.
void africa13;

function dateUpdates(report, date, entries) {
  for (const [location, level, country, province] of entries) {
    const entry = find(location, level, country, province);
    update(entry, report, { fields: { last_confirmed_case_date: date, status: 'active' } });
  }
}

dateUpdates(insp14, '2026-09-14', [
  ['DRC', 'country', 'DRC', null],
  ['Ituri', 'province', 'DRC', 'Ituri'],
  ['North Kivu', 'province', 'DRC', 'North Kivu'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri'],
  ['Komanda', 'health_zone', 'DRC', 'Ituri'],
  ['Lita', 'health_zone', 'DRC', 'Ituri'],
  ['Mandima', 'health_zone', 'DRC', 'Ituri'],
  ['Mangala', 'health_zone', 'DRC', 'Ituri'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri'],
  ['Tchomia', 'health_zone', 'DRC', 'Ituri'],
  ['Beni', 'health_zone', 'DRC', 'North Kivu'],
  ['Biena', 'health_zone', 'DRC', 'North Kivu'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu'],
  ['Kalunguta', 'health_zone', 'DRC', 'North Kivu'],
  ['Katwa', 'health_zone', 'DRC', 'North Kivu'],
  ['Manguredjipa', 'health_zone', 'DRC', 'North Kivu'],
  ['Masereka', 'health_zone', 'DRC', 'North Kivu'],
  ['Musienene', 'health_zone', 'DRC', 'North Kivu'],
  ['Vuhovi', 'health_zone', 'DRC', 'North Kivu'],
  ['Boma Mangbetu', 'health_zone', 'DRC', 'Haut-Uélé'],
  ['Isiro', 'health_zone', 'DRC', 'Haut-Uélé'],
  ['Pawa', 'health_zone', 'DRC', 'Haut-Uélé'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé']
]);

dateUpdates(insp15, '2026-09-15', [
  ['DRC', 'country', 'DRC', null],
  ['Ituri', 'province', 'DRC', 'Ituri'],
  ['North Kivu', 'province', 'DRC', 'North Kivu'],
  ['Tshopo', 'province', 'DRC', 'Tshopo'],
  ['Bas-Uélé', 'province', 'DRC', 'Bas-Uélé'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri'],
  ['Damas', 'health_zone', 'DRC', 'Ituri'],
  ['Fataki', 'health_zone', 'DRC', 'Ituri'],
  ['Mandima', 'health_zone', 'DRC', 'Ituri'],
  ['Mangala', 'health_zone', 'DRC', 'Ituri'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri'],
  ['Tchomia', 'health_zone', 'DRC', 'Ituri'],
  ['Beni', 'health_zone', 'DRC', 'North Kivu'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu'],
  ['Kalunguta', 'health_zone', 'DRC', 'North Kivu'],
  ['Masereka', 'health_zone', 'DRC', 'North Kivu'],
  ['Oicha', 'health_zone', 'DRC', 'North Kivu'],
  ['Vuhovi', 'health_zone', 'DRC', 'North Kivu'],
  ['Makiso-Kisangani', 'health_zone', 'DRC', 'Tshopo'],
  ['Viadana', 'health_zone', 'DRC', 'Bas-Uélé']
]);

for (const report of rawReports) {
  screened.push({ source: report.source, date_of_screening: '2026-09-17', file_name: report.file_name });
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);

console.log(JSON.stringify({
  discovered: rawReports.length,
  screened: rawReports.length,
  history_appends: historiesAdded.length,
  source_added_entries: sourceAddedEntries.size,
  revised_entries: revisedEntries.size,
  screened_total: screened.length,
  summary_total: summary.length
}));
