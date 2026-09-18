const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');
const screenedPath = path.join(root, 'data/spread-summaries/screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));
if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Expected JSON arrays');

const historiesAdded = [];
const changed = new Map();
let additionalSourceEntries = 0;
let revisedExistingEntries = 0;
let newEntries = 0;

function iso(day) { return `2026-08-${day}`; }
function historyFor(day) {
  return { source: 'INSP', date_report: iso(String(Number(day) + 1).padStart(2, '0')), file_name: `${iso(day)}_INSP_report.pdf` };
}
function findEntry(location, province, level = 'health_zone') {
  const candidates = summary.filter(x => x.location === location && x.location_level === level && x.country === 'DRC' && x.province === province);
  if (!candidates.length) throw new Error(`Missing entry: ${location}, ${province}, ${level}`);
  const open = candidates.filter(x => x.status !== 'ended');
  return (open.length ? open : candidates).sort((a, b) => String(b.last_confirmed_case_date || '').localeCompare(String(a.last_confirmed_case_date || '')))[0];
}
function addHistory(entry, history) {
  if (!entry.report_history.some(x => x.file_name === history.file_name)) {
    entry.report_history.push(history);
    historiesAdded.push({ location: entry.location, file_name: history.file_name });
  }
}
function update(entry, day, kind) {
  const date = iso(day);
  const history = historyFor(day);
  let fieldChanged = false;
  if (!entry.last_confirmed_case_date || entry.last_confirmed_case_date < date) {
    entry.last_confirmed_case_date = date;
    fieldChanged = true;
  }
  if (entry.status !== 'active') {
    entry.status = 'active';
    fieldChanged = true;
  }
  if (fieldChanged) {
    if (!changed.has(entry)) {
      changed.set(entry, { dates: [], kind });
      revisedExistingEntries++;
    }
    changed.get(entry).dates.push(date);
    addHistory(entry, history);
  }
}

const daily = {
  '16': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé', 'Tshopo'],
    zones: {
      Ituri: ['Bunia', 'Damas', 'Fataki', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Nyankunde', 'Rwampara', 'Tchomia'],
      'North Kivu': ['Beni', 'Butembo', 'Kalunguta', 'Katwa', 'Vuhovi'],
      'Haut-Uélé': ['Pawa'],
      Tshopo: ['Makiso-Kisangani']
    }
  },
  '17': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé'],
    zones: {
      Ituri: ['Ariwara', 'Bambu', 'Bunia', 'Fataki', 'Gety', 'Komanda', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene', 'Oicha'],
      'Haut-Uélé': ['Boma Mangbetu', 'Isiro']
    }
  },
  '18': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé', 'Bas-Uélé'],
    zones: {
      Ituri: ['Bambu', 'Bunia', 'Fataki', 'Komanda', 'Lita', 'Lolwa', 'Mandima', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa'],
      'Haut-Uélé': ['Isiro'],
      'Bas-Uélé': []
    }
  },
  '19': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé'],
    zones: {
      Ituri: ['Bunia', 'Mangala', 'Nia-Nia', 'Nizi', 'Rimba', 'Rwampara'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene'],
      'Haut-Uélé': ['Isiro', 'Wamba']
    }
  },
  '20': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé'],
    zones: {
      Ituri: ['Aungba', 'Bambu', 'Bunia', 'Damas', 'Komanda', 'Lita', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Musienene'],
      'Haut-Uélé': ['Boma Mangbetu', 'Gombari', 'Isiro', 'Wamba']
    }
  },
  '21': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé'],
    zones: {
      Ituri: ['Bunia', 'Fataki', 'Komanda', 'Lita', 'Mandima', 'Mangala', 'Mongbwalu', 'Nia-Nia', 'Nizi', 'Nyankunde', 'Rwampara', 'Tchomia'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Kyondo'],
      'Haut-Uélé': ['Isiro']
    }
  },
  '22': {
    provinces: ['Ituri', 'North Kivu', 'Haut-Uélé'],
    zones: {
      Ituri: ['Bambu', 'Bunia', 'Komanda', 'Lita', 'Mandima', 'Nia-Nia', 'Nizi', 'Rwampara', 'Tchomia'],
      'North Kivu': ['Beni', 'Butembo', 'Katwa', 'Mabalako'],
      'Haut-Uélé': ['Isiro']
    }
  }
};

for (const [day, info] of Object.entries(daily)) {
  update(findEntry('DRC', null, 'country'), day, 'country');
  for (const province of info.provinces) update(findEntry(province, province, 'province'), day, 'province');
  for (const [province, locations] of Object.entries(info.zones)) {
    for (const location of locations) update(findEntry(location, province), day, 'health_zone');
  }
}

function appendDescription(entry, details) {
  const dates = [...new Set(details.dates)].sort();
  const level = details.kind === 'country' ? 'nationally' : details.kind === 'province' ? 'in this province' : 'in this health zone';
  const label = dates.length === 1 ? dates[0] : `${dates.slice(0, -1).join(', ')} and ${dates.at(-1)}`;
  entry.spread_description += ` INSP situation reports recorded new confirmed Ebola cases ${level} on ${label}; the most recent confirmed case date is ${entry.last_confirmed_case_date} and the episode is active.`;
}
for (const [entry, details] of changed) appendDescription(entry, details);

function newEntry(location, province, day, description) {
  const history = historyFor(day);
  summary.push({
    source: ['INSP'],
    report_history: [history],
    location,
    location_level: 'health_zone',
    country: 'DRC',
    province,
    first_case_date: iso(day),
    last_confirmed_case_date: iso(day),
    status: 'active',
    spread_pathway: null,
    spread_description: description
  });
  newEntries++;
}
newEntry('Viadana', 'Bas-Uélé', '18', 'Health zone in Bas-Uélé Province, DRC, newly affected on 18 August 2026. INSP reported one new confirmed Ebola case there that day; it was the second confirmed case recorded in Bas-Uélé Province. The report does not state how the disease reached the zone.');
newEntry('Mutwanga', 'North Kivu', '21', 'Health zone in North Kivu Province, DRC, newly affected on 21 August 2026. INSP reported one new confirmed Ebola case there that day. The report does not state how the disease reached the zone.');

const mandima = findEntry('Mandima', 'Ituri');
if (!mandima.source.includes('AfricaCDC')) {
  mandima.source.push('AfricaCDC');
  additionalSourceEntries++;
  addHistory(mandima, { source: 'AfricaCDC', date_report: '2026-06-28', file_name: '2026-06-27_bundibugyo_sitrep.pdf' });
}

const rawFiles = [
  '2026-06-27_bundibugyo_sitrep.pdf',
  '2026-08-16_INSP_report.pdf', '2026-08-17_INSP_report.pdf', '2026-08-18_INSP_report.pdf',
  '2026-08-19_INSP_report.pdf', '2026-08-20_INSP_report.pdf', '2026-08-21_INSP_report.pdf', '2026-08-22_INSP_report.pdf'
];
const sourceForFile = file => file.includes('bundibugyo') ? 'AfricaCDC' : 'INSP';
const existingScreened = new Set(screened.map(x => x.file_name));
for (const file_name of rawFiles) {
  if (!existingScreened.has(file_name)) screened.push({ source: sourceForFile(file_name), date_of_screening: '2026-08-24', file_name });
}

function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temp, file);
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ newEntries, additionalSourceEntries, revisedExistingEntries, historiesAdded: historiesAdded.length, changedLocations: [...changed.keys()].map(x => x.location), historyRecords: historiesAdded }, null, 2));
