const fs = require('fs');
const path = require('path');

const root = '/work/data/npi-summaries';
const npiPath = path.join(root, 'npi_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}

function writeAtomic(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const npi = readArray(npiPath);
const screened = readArray(screenedPath);
const changes = { added: 0, sourceAdded: 0, revised: 0, histories: 0, screened: 0 };

function report(source, date_report, file_name) {
  return { source, date_report, file_name };
}

function update(index, suffix, reports) {
  const entry = npi[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  if (!entry.npi_description.includes(suffix)) {
    entry.npi_description += ` ${suffix}`;
    changes.revised += 1;
  }
  for (const item of reports) {
    if (!entry.source.includes(item.source)) {
      entry.source.push(item.source);
      changes.sourceAdded += 1;
    }
    if (!entry.report_history.some(h => h.file_name === item.file_name)) {
      entry.report_history.push(item);
      changes.histories += 1;
    }
  }
}

const a05 = report('AfricaCDC', '2026-09-06', '2026-09-05_bundibugyo_sitrep.pdf');
const a07 = report('AfricaCDC', '2026-09-08', '2026-09-07_bundibugyo_sitrep.pdf');
const a08 = report('AfricaCDC', '2026-09-09', '2026-09-08_bundibugyo_sitrep.pdf');
const i11 = report('INSP', '2026-09-12', '2026-09-11_INSP_report.pdf');
const i12 = report('INSP', '2026-09-13', '2026-09-12_INSP_report.pdf');

const allFive = [a05, a07, a08, i11, i12];

update(0,
  'On 11 September 2026, alert verification and investigation continued in six reporting affected provinces: 1,658 of 1,923 alerts were verified; all 372 validated suspected cases were investigated and 204 were transferred to transit or treatment centres. On 12 September, six provinces reported 1,978 alerts, of which 1,801 (91.1%) were verified; all 445 validated suspected cases were investigated and 197 were transferred.',
  allFive);
update(3,
  'Contact tracing and daily follow-up continued on 11 September 2026, when 23,416 of 26,763 contacts due for follow-up were seen (87.5%) across five provinces; contact listing around the first confirmed case was under way in Sud Ubangi. On 12 September, 24,476 of 26,816 contacts were followed up (91.3%) across the five provinces.',
  allFive);
update(4,
  'Safe and dignified burial activities continued on 11-12 September 2026: Ituri completed 66 then 74 burials, while the reports recorded continuing burial activities in North Kivu, Haut-Uele, Tshopo and Bas-Uele; community resistance continued to impede some activities in Ituri and North Kivu.',
  allFive);
update(13,
  'Point-of-entry and point-of-control screening, handwashing and prevention sensitization continued on 11 September 2026, when 269,580 travellers passed through sites in five reporting provinces (97.7% screened, 97.5% using handwashing facilities and 99.0% sensitized); all strategic sites were reported functional. On 12 September, 260,928 travellers passed through the sites (97.9% screened, 97.4% using handwashing facilities and 98.9% sensitized).',
  allFive);
update(24,
  'Risk communication and community engagement continued in Ituri on 11-12 September 2026 through home visits, educational talks, mass sensitization, community debates and advocacy; 172 community alerts were reported, and community feedback and resistance incidents in Nizi and Nia-Nia were addressed.',
  allFive);
update(69,
  'The Ituri IPC ring approach continued on 11-12 September 2026. The daily reports recorded 26 of 71 and then 28 of 66 expected rings opened, with household and health-facility decontamination continuing; 60 IPC kits were distributed to households in Mongbwalu on 12 September.',
  allFive);
update(74,
  'Mass, door-to-door and school-based prevention communication continued in North Kivu on 11-12 September 2026 through more than 17,000 household visits, educational talks, mass activities and briefings; community alerts and feedback resolution were also reported.',
  allFive);
update(112,
  'Safe and dignified burial activities in Tshopo continued on 12 September 2026: three burial alerts were recorded, three bodies were secured, and two safe and dignified burials were completed.',
  [i12]);
update(113,
  'Risk communication and community engagement continued in Tshopo on 11-12 September 2026 through household visits, educational talks, mass sensitization, radio programming and community-alert and feedback handling, including activities in Kisangani health zones and schools.',
  allFive);
update(119,
  'IPC ring operations continued in Haut-Uele on 11-12 September 2026, with rings opened around cases and decontamination of households and health facilities concentrated in Isiro and Wamba; safe and dignified burial activities continued in Isiro and Pawa.',
  allFive);
update(132,
  'Community sensitization continued in Haut-Uele on 11-12 September 2026 through educational talks, home visits, mass activities and community dialogue around recent cases in Wamba, Pawa and Isiro; community actors continued to notify suspected-case and death alerts.',
  allFive);
update(139,
  'IPC ring operations continued in Tshopo on 11-12 September 2026 around recent cases in Bafwasende, including household and health-facility decontamination and distribution of household IPC/WASH kits.',
  [a07, a08, i11, i12]);
update(142,
  'IPC ring operations continued in North Kivu on 11-12 September 2026, with 31 rings reported open and continuing household and health-facility decontamination; safe and dignified burial activities also continued.',
  allFive);
update(143,
  'The IPC ring approach continued in Ganga, Bas-Uele, on 11-12 September 2026. On 12 September, decontamination of the confirmed case household and Ganga General Referral Hospital was under way.',
  [i11, i12]);
update(145,
  'Triage installation and monitoring continued in Tshopo: 16 units were reported installed on 11 September 2026 and 10 on 12 September, alongside facility IPC support in five health zones.',
  [a08, i11, i12]);
update(147,
  'Community prevention communication continued in Bas-Uele on 11-12 September 2026, including school sensitization in Buta and Monga, engagement with religious and community leaders, and briefing of community and health actors.',
  [a08, i11, i12]);
update(156,
  'IPC capacity-building continued in Bas-Uele on 12 September 2026: 33 health-care providers and 13 hygienists were briefed in 15 health facilities across three health zones.',
  [a05, a08, i12]);

function add(entry) {
  if (npi.some(existing => existing.location === entry.location && existing.starting_date === entry.starting_date && existing.npi_description === entry.npi_description)) return;
  npi.push(entry);
  changes.added += 1;
}

add({
  source: ['INSP'],
  report_history: [i11],
  location: 'Sud Ubangi',
  starting_date: '2026-09-11',
  end_date: null,
  npi_description: 'Contact listing began around the first confirmed case in Sud Ubangi province (reported as under way on 11 September 2026).'
});
add({
  source: ['INSP'],
  report_history: [i11, i12],
  location: 'Lubunga health zone (Tshopo)',
  starting_date: '2026-09-11',
  end_date: null,
  npi_description: 'Water was supplied to Lubunga as a WASH measure: 500 litres were provided on 11 and 12 September 2026.'
});

const screens = [
  ['AfricaCDC', '2026-09-05_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-09-07_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-09-08_bundibugyo_sitrep.pdf'],
  ['INSP', '2026-09-11_INSP_report.pdf'],
  ['INSP', '2026-09-12_INSP_report.pdf']
];
for (const [source, file_name] of screens) {
  if (!screened.some(item => item.file_name === file_name)) {
    screened.push({ source, date_of_screening: '2026-09-15', file_name });
    changes.screened += 1;
  }
}

if (changes.screened !== 5) throw new Error(`Expected 5 newly screened reports, got ${changes.screened}`);
writeAtomic(npiPath, npi);
writeAtomic(screenedPath, screened);
console.log(JSON.stringify(changes));
