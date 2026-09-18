import fs from 'node:fs';
import path from 'node:path';

const root = '/work';
const screeningPath = path.join(root, 'data/spread-summaries/screened_reports.json');
const summaryPath = path.join(root, 'data/spread-summaries/spread_summary.json');

const screening = JSON.parse(fs.readFileSync(screeningPath, 'utf8'));
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
if (!Array.isArray(screening) || !Array.isArray(summary)) {
  throw new Error('Expected both JSON files to contain arrays.');
}

const reports = [
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-29_bundibugyo_sitrep.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-30_bundibugyo_sitrep.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-02', file_name: '2026-08-31_INSP_report.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-09-01_bundibugyo_sitrep.pdf' },
];

const updates = [
  ['DRC', 'country', 'DRC', null, 86, 'DRC recorded 86 new confirmed Ebola cases on 31 August 2026; the outbreak remained active in six provinces and no new health zone was affected.'],
  ['Ituri', 'province', 'DRC', 'Ituri', 49, 'Ituri Province recorded 49 new confirmed Ebola cases on 31 August 2026; it remained the epicentre and active.'],
  ['North Kivu', 'province', 'DRC', 'North Kivu', 32, 'North Kivu Province recorded 32 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', 5, 'Haut-Uélé Province recorded 5 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Bambu', 'health_zone', 'DRC', 'Ituri', 4, 'Bambu health zone in Ituri Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Bunia', 'health_zone', 'DRC', 'Ituri', 10, 'Bunia health zone in Ituri Province recorded 10 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Drodro', 'health_zone', 'DRC', 'Ituri', 1, 'Drodro health zone in Ituri Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'],
  ['Komanda', 'health_zone', 'DRC', 'Ituri', 9, 'Komanda health zone in Ituri Province recorded 9 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Lita', 'health_zone', 'DRC', 'Ituri', 2, 'Lita health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Mangala', 'health_zone', 'DRC', 'Ituri', 11, 'Mangala health zone in Ituri Province recorded 11 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Mongbwalu', 'health_zone', 'DRC', 'Ituri', 2, 'Mongbwalu health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Nia-Nia', 'health_zone', 'DRC', 'Ituri', 1, 'Nia-Nia health zone in Ituri Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'],
  ['Nizi', 'health_zone', 'DRC', 'Ituri', 2, 'Nizi health zone in Ituri Province recorded 2 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Rwampara', 'health_zone', 'DRC', 'Ituri', 7, 'Rwampara health zone in Ituri Province recorded 7 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Beni', 'health_zone', 'DRC', 'North Kivu', 3, 'Beni health zone in North Kivu Province recorded 3 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Butembo', 'health_zone', 'DRC', 'North Kivu', 9, 'Butembo health zone in North Kivu Province recorded 9 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Katwa', 'health_zone', 'DRC', 'North Kivu', 14, 'Katwa health zone in North Kivu Province recorded 14 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Lubero', 'health_zone', 'DRC', 'North Kivu', 1, 'Lubero health zone in North Kivu Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'],
  ['Musienene', 'health_zone', 'DRC', 'North Kivu', 4, 'Musienene health zone in North Kivu Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Mutwanga', 'health_zone', 'DRC', 'North Kivu', 1, 'Mutwanga health zone in North Kivu Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'],
  ['Pawa', 'health_zone', 'DRC', 'Haut-Uélé', 4, 'Pawa health zone in Haut-Uélé Province recorded 4 new confirmed Ebola cases on 31 August 2026 and remained active.'],
  ['Wamba', 'health_zone', 'DRC', 'Haut-Uélé', 1, 'Wamba health zone in Haut-Uélé Province recorded 1 new confirmed Ebola case on 31 August 2026 and remained active.'],
];

const history = { source: 'INSP', date_report: '2026-09-01', file_name: '2026-08-31_INSP_report.pdf' };
let revised = 0;
for (const [location, location_level, country, province, count, updateText] of updates) {
  const entry = summary.find((item) => item.location === location && item.location_level === location_level && item.country === country && item.province === province);
  if (!entry) throw new Error(`Missing update target: ${location} (${location_level}, ${province ?? country})`);
  if (entry.status === 'ended') throw new Error(`Closed episode unexpectedly selected: ${location}`);
  if (entry.last_confirmed_case_date && entry.last_confirmed_case_date > '2026-08-31') throw new Error(`Later case date already present for ${location}`);
  entry.last_confirmed_case_date = '2026-08-31';
  entry.status = 'active';
  if (!entry.spread_description.includes(updateText)) entry.spread_description += ` ${updateText}`;
  if (!entry.source.includes('INSP')) entry.source.push('INSP');
  if (!entry.report_history.some((item) => item.file_name === history.file_name)) entry.report_history.push(history);
  revised += 1;
}

for (const report of reports) {
  if (!screening.some((item) => item.file_name === report.file_name)) screening.push(report);
}

const validateHistory = (entry) => {
  if (!Array.isArray(entry.source) || new Set(entry.source).size !== entry.source.length) throw new Error(`Invalid source list for ${entry.location}`);
  if (!Array.isArray(entry.report_history)) throw new Error(`Invalid report history for ${entry.location}`);
  const names = entry.report_history.map((item) => item.file_name).filter(Boolean);
  if (new Set(names).size !== names.length) throw new Error(`Duplicate history file for ${entry.location}`);
};
summary.forEach(validateHistory);
const screeningNames = screening.map((item) => item.file_name);
if (new Set(screeningNames).size !== screeningNames.length) throw new Error('Duplicate screening file name.');

const writeAtomic = (target, value) => {
  const temp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, target);
};
writeAtomic(summaryPath, summary);
writeAtomic(screeningPath, screening);
console.log(JSON.stringify({ revised, screened: reports.length }));
