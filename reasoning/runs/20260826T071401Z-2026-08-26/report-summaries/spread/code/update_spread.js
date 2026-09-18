const fs = require('fs');
const path = require('path');

const root = '/work/data/spread-summaries';
const summaryPath = path.join(root, 'spread_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const historiesAppended = [];
let addedSources = 0;
let revisedEntries = new Set();
let newEntries = 0;

function find(location, level, country, province) {
  const matches = summary.filter((r) => r.location === location && r.location_level === level && r.country === country && (r.province ?? null) === (province ?? null));
  if (matches.length !== 1) throw new Error(`Expected exactly one current entry for ${location}/${level}/${country}/${province}; got ${matches.length}`);
  return matches[0];
}

function findActiveEpisode(location, level, country, province) {
  const matches = summary.filter((r) => r.location === location && r.location_level === level && r.country === country && (r.province ?? null) === (province ?? null) && r.status === 'active');
  if (matches.length !== 1) throw new Error(`Expected exactly one active entry for ${location}/${level}/${country}/${province}; got ${matches.length}`);
  return matches[0];
}

function addHistory(record, source, date_report, file_name) {
  if (!record.report_history.some((h) => h.file_name === file_name)) {
    record.report_history.push({source, date_report, file_name});
    historiesAppended.push(`${record.location}:${file_name}`);
  }
}

function appendDescription(record, sentence) {
  if (!record.spread_description.includes(sentence)) record.spread_description += ` ${sentence}`;
}

function update(record, {source, date_report, file_name, last, sentence, sourceOnly = false}) {
  let changed = false;
  if (!record.source.includes(source)) {
    record.source.push(source);
    addedSources++;
    changed = true;
  }
  if (last && (!record.last_confirmed_case_date || last > record.last_confirmed_case_date)) {
    record.last_confirmed_case_date = last;
    changed = true;
  }
  if (last && record.status !== 'active') {
    record.status = 'active';
    changed = true;
  }
  if (sentence && !record.spread_description.includes(sentence)) {
    appendDescription(record, sentence);
    changed = true;
  }
  if (changed) {
    addHistory(record, source, date_report, file_name);
    if (!sourceOnly) revisedEntries.add(record);
  }
}

// Africa CDC brief published 19 August independently confirms Viadana as newly affected.
update(find('Viadana', 'health_zone', 'DRC', 'Bas-Uélé'), {
  source: 'AfricaCDC', date_report: '2026-08-19', file_name: '2026-08-18_bundibugyo_sitrep.pdf', sourceOnly: true,
  sentence: "Africa CDC's Executive Situation Brief No. 93 (reporting date 18 August 2026; published 19 August) independently reports Viadana in Bas-Uélé as newly affected in the preceding 24 hours, without a more precise case date or pathway."
});

const insp23 = {source: 'INSP', date_report: '2026-08-24', file_name: '2026-08-23_INSP_report.pdf'};
const day23 = [
  ['DRC', 'country', 'DRC', null, 70, 'DRC'],
  ['Ituri', 'province', 'DRC', 'Ituri', 48, 'Ituri Province'],
  ['North Kivu', 'province', 'DRC', 'North Kivu', 14, 'North Kivu Province'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 8, 'Haut-Uélé Province'],
  ['Kilo', 'health_zone', 'DRC', 'Ituri', 1, 'Kilo health zone, Ituri Province'],
  ['Lolwa', 'health_zone', 'DRC', 'Ituri', 1, 'Lolwa health zone, Ituri Province'],
  ['Mangala', 'health_zone', 'DRC', 'Ituri', 6, 'Mangala health zone, Ituri Province'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri', 2, 'Mongbwalu health zone, Ituri Province'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri', 2, 'Nia-Nia health zone, Ituri Province'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri', 3, 'Nizi health zone, Ituri Province'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri', 11, 'Rwampara health zone, Ituri Province'],
  ['Tchomia', 'health_zone', 'DRC', 'Ituri', 1, 'Tchomia health zone, Ituri Province'],
  ['Beni', 'health_zone', 'DRC', 'North Kivu', 3, 'Beni health zone, North Kivu Province'],
  ['Kalunguta', 'health_zone', 'DRC', 'North Kivu', 2, 'Kalunguta health zone, North Kivu Province'],
  ['Musienene', 'health_zone', 'DRC', 'North Kivu', 2, 'Musienene health zone, North Kivu Province'],
  ['Boma Mangbetu', 'health_zone', 'DRC', 'Haut-Uélé', 2, 'Boma Mangbetu health zone, Haut-Uélé Province'],
  ['Isiro', 'health_zone', 'DRC', 'Haut-Uélé', 1, 'Isiro health zone, Haut-Uélé Province'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé', 5, 'Wamba health zone, Haut-Uélé Province'],
];
for (const [location, level, country, province, cases, label] of day23) {
  update(location === 'Kalunguta' ? findActiveEpisode(location, level, country, province) : find(location, level, country, province), {
    ...insp23, last: '2026-08-23',
    sentence: `INSP situation report N°101, for the reporting day of 23 August 2026, reports ${cases} new confirmed Ebola case${cases === 1 ? '' : 's'} in ${label}; its most recent confirmed case date advances to 23 August 2026 and the outbreak remains active.`
  });
}

const insp24 = {source: 'INSP', date_report: '2026-08-25', file_name: '2026-08-24_INSP_report.pdf'};
const day24 = [
  ['DRC', 'country', 'DRC', null, 72, 'DRC'],
  ['Ituri', 'province', 'DRC', 'Ituri', 61, 'Ituri Province'],
  ['North Kivu', 'province', 'DRC', 'North Kivu', 7, 'North Kivu Province'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 3, 'Haut-Uélé Province'],
  ['Bas-Uélé', 'province', 'DRC', 'Bas-Uélé', 1, 'Bas-Uélé Province'],
  ['Bambu', 'health_zone', 'DRC', 'Ituri', 12, 'Bambu health zone, Ituri Province'],
  ['Boga', 'health_zone', 'DRC', 'Ituri', 1, 'Boga health zone, Ituri Province'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri', 14, 'Bunia health zone, Ituri Province'],
  ['Komanda', 'health_zone', 'DRC', 'Ituri', 2, 'Komanda health zone, Ituri Province'],
  ['Lita', 'health_zone', 'DRC', 'Ituri', 7, 'Lita health zone, Ituri Province'],
  ['Mangala', 'health_zone', 'DRC', 'Ituri', 6, 'Mangala health zone, Ituri Province'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri', 1, 'Mongbwalu health zone, Ituri Province'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri', 10, 'Nizi health zone, Ituri Province'],
  ['Nyankunde', 'health_zone', 'DRC', 'Ituri', 1, 'Nyankunde health zone, Ituri Province'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri', 7, 'Rwampara health zone, Ituri Province'],
  ['Tchomia', 'health_zone', 'DRC', 'Ituri', 2, 'Tchomia health zone, Ituri Province'],
  ['Beni', 'health_zone', 'DRC', 'North Kivu', 1, 'Beni health zone, North Kivu Province'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu', 2, 'Butembo health zone, North Kivu Province'],
  ['Katwa', 'health_zone', 'DRC', 'North Kivu', 3, 'Katwa health zone, North Kivu Province'],
  ['Oicha', 'health_zone', 'DRC', 'North Kivu', 1, 'Oicha health zone, North Kivu Province'],
  ['Isiro', 'health_zone', 'DRC', 'Haut-Uélé', 2, 'Isiro health zone, Haut-Uélé Province'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé', 1, 'Wamba health zone, Haut-Uélé Province'],
];
for (const [location, level, country, province, cases, label] of day24) {
  update(find(location, level, country, province), {
    ...insp24, last: '2026-08-24',
    sentence: `INSP situation report N°102, for the reporting day of 24 August 2026, reports ${cases} new confirmed Ebola case${cases === 1 ? '' : 's'} in ${label}; its most recent confirmed case date advances to 24 August 2026 and the outbreak remains active.`
  });
}

summary.push({
  source: ['INSP'],
  report_history: [{source: 'INSP', date_report: '2026-08-25', file_name: '2026-08-24_INSP_report.pdf'}],
  location: 'Ganga',
  location_level: 'health_zone',
  country: 'DRC',
  province: 'Bas-Uélé',
  first_case_date: '2026-08-24',
  last_confirmed_case_date: '2026-08-24',
  status: 'active',
  spread_pathway: null,
  spread_description: "Newly affected health zone in Bas-Uélé Province, DRC. INSP's situation report N°102, for the reporting day of 24 August 2026, states that Ganga was affected in the preceding 24 hours and records 1 new confirmed Ebola case there, making it the third affected health zone of Bas-Uélé and the 58th affected health zone across DRC's six affected provinces. The report gives no onset or confirmation date beyond the reporting day and does not state how the disease reached Ganga; 24 August 2026 is therefore recorded as both its first and most recent confirmed case date, and the outbreak is active."
});
newEntries++;

const screeningRecords = [
  ['AfricaCDC', '2026-08-26', '2026-08-17_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-26', '2026-08-18_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-26', '2026-08-19_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-26', '2026-08-20_bundibugyo_sitrep.pdf'],
  ['INSP', '2026-08-26', '2026-08-23_INSP_report.pdf'],
  ['INSP', '2026-08-26', '2026-08-24_INSP_report.pdf'],
];
for (const [source, date_of_screening, file_name] of screeningRecords) {
  if (screened.some((r) => r.file_name === file_name)) throw new Error(`Already-screened file unexpectedly present: ${file_name}`);
  screened.push({source, date_of_screening, file_name});
}

function atomicWrite(target, value) {
  const temporary = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temporary, target);
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);

console.log(JSON.stringify({
  newEntries,
  addedSources,
  revisedEntries: revisedEntries.size,
  historiesAppended: historiesAppended.length,
  summaryLength: summary.length,
  screenedLength: screened.length
}, null, 2));
