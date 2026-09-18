const fs = require('fs');
const path = require('path');

const base = '/work';
const summaryPath = path.join(base, 'data/npi-summaries/npi_summary.json');
const screenedPath = path.join(base, 'data/npi-summaries/screened_reports.json');

function readJson(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}

const summary = readJson(summaryPath);
const screened = fs.existsSync(screenedPath) ? readJson(screenedPath) : [];
const existingScreened = new Set(screened.map(x => x.file_name));

const reports = [
  {
    file: '2026-08-12_INSP_report.pdf',
    date: '2026-08-13',
    updates: {
      0: 'On 12 August 2026, alert verification and investigation continued across six reporting provinces: 1,388 of 1,531 alerts were verified and 286 suspected cases were investigated.',
      3: 'On 12 August 2026, contact listing and follow-up continued across the affected provinces, with 17,460 of 20,740 listed contacts seen in the previous 24 hours (84.2%); coverage in Haut-Uele was 69.7%.',
      4: 'In Ituri on 12 August 2026, safe and dignified burial teams completed 43 of 59 household burials, 7 of 8 facility burials and 20 of 21 CTE burials (70 of 88 alerts, 79.5%).',
      8: 'On 12 August 2026, IPC activities continued across affected areas, including facility and household decontamination in Tshopo and Haut-Uele and continued IPC support to health facilities.',
      12: 'On 12 August 2026, IPC and safe-burial kits were delivered to Jina health centre and IPC inputs were supplied to the Ituri coordination; North Kivu received IPC inputs, and Tshopo received chlorine.',
      13: 'On 12 August 2026, 158,613 travellers were controlled in Ituri, Haut-Uele and Tshopo, with 97.4% screened; 7 of 20 Tshopo control points and 10 of 38 priority Haut-Uele sites were active, and Salisa was activated.',
      17: 'On 12 August 2026, decontamination covered 70 sites in Ituri, including 63 households and 6 health facilities; 2 households and 13 health facilities in North Kivu; 6 health facilities and 2 households in Tshopo; and facilities in Haut-Uele.',
      24: 'On 12 August 2026, Ituri community engagement reached 1,269 people through home visits, 78 through educational talks, 204 through community dialogues and 4,774 through mass sensitization.',
      69: 'On 12 August 2026, 19 IPC rings were opened in Ituri and 70 sites were decontaminated, including 63 households and 6 health facilities.',
      70: 'On 12 August 2026, North Kivu reported 44 safe and dignified burials, with 5 postponed; no community-death burial was reported in South Kivu.',
      74: 'On 12 August 2026, North Kivu briefed 200 motorcycle-taxi association leaders on risk communication, community engagement and IPC, communicated around 23 confirmed cases, reached 202 household heads and clarified 14 rumours.',
      113: 'On 12 August 2026, Tshopo community engagement reached 1,051 people through home visits, briefed 72 health-zone management members, and broadcast 3 radio programmes and 12 spots.',
      119: 'On 12 August 2026, decontamination and safe and dignified burial activities resumed in Wamba after the suspension of Red Cross volunteers; decontamination was carried out at the Pinpester and Libiki clinics in Isiro, and IPC kits were supplied to Wamba.',
      132: 'On 12 August 2026, Haut-Uele community engagement reached 656 people through home visits, 419 through educational talks and 59 through mass sensitization; 220 households were visited.'
    }
  },
  {
    file: '2026-08-13_INSP_report.pdf',
    date: '2026-08-14',
    updates: {
      0: 'On 13 August 2026, alert verification and investigation continued across five reporting provinces: 1,630 of 1,679 alerts were verified and 312 suspected cases were investigated.',
      3: 'On 13 August 2026, contact follow-up continued, with 18,113 of 21,926 contacts seen in the previous 24 hours (82.6%); Haut-Uele remained at 69.7%.',
      8: 'On 13 August 2026, IPC activities continued around the affected areas, including decontamination of households and health facilities in North Kivu and Haut-Uele and continued IPC activities in Tshopo.',
      12: 'On 13 August 2026, 198 packages of IPC kits were delivered to Mangala health zone; North Kivu received IPC inputs including masks, and planning continued for distribution of dignity kits.',
      13: 'On 13 August 2026, 267,847 travellers were controlled in four reporting provinces at 97.5% screening coverage, with a further 84,332 controlled in South Kivu; 10 of 38 priority Haut-Uele sites and 7 of 20 Tshopo sites were active, and Salisa was reported active.',
      17: 'On 13 August 2026, 59 of 73 identified sites in Ituri were decontaminated, including 55 households and 4 facilities; in North Kivu, 2 households and 13 health facilities were decontaminated, and 4 facilities were decontaminated in Haut-Uele.',
      24: 'On 13 August 2026, Ituri community engagement reached 1,017 people through home visits, 300 through educational talks, 132 through community dialogues and 9,299 through mass sensitization; 22 radio programmes were produced and 36 community radios engaged.',
      69: 'On 13 August 2026, 19 IPC rings were opened in Ituri; 59 of 73 identified sites were decontaminated, including 55 households and 4 health facilities.',
      70: 'On 13 August 2026, security teams accompanied two safe and dignified burials of confirmed cases in North Kivu at a public cemetery and a family cemetery.',
      74: 'On 13 August 2026, 200 motorcycle-taxi parking leaders in North Kivu were engaged to respect prevention measures, a guided visit to the Katwa treatment centre was organized for community-engagement supervisors, and 21 rumours were clarified.',
      113: 'On 13 August 2026, community engagement continued in Tshopo in Makiso-Kisangani and Tshopo health zones around the 11th confirmed case.',
      119: 'On 13 August 2026, four safe and dignified burials and four IPC rings were reported in Haut-Uele; decontamination was carried out in health facilities while household decontamination remained in progress.',
      132: 'On 13 August 2026, Haut-Uele community engagement reached 313 people through mass sensitization, including 102 motorcycle-taxi drivers and 211 market attendees; 5 of 14 targeted radio stations broadcast messages and 41 IEC tools were distributed.'
    }
  }
];

let historiesAppended = 0;
let descriptionsRevised = new Set();
let additionalSourceUpdates = 0;
for (const report of reports) {
  for (const [indexText, addition] of Object.entries(report.updates)) {
    const index = Number(indexText);
    const entry = summary[index];
    if (!entry) throw new Error(`Missing expected NPI entry index ${index}`);
    if (!Array.isArray(entry.source)) entry.source = [];
    if (!entry.source.includes('INSP')) {
      entry.source.push('INSP');
      additionalSourceUpdates++;
    }
    if (!Array.isArray(entry.report_history)) entry.report_history = [];
    if (!entry.report_history.some(h => h.file_name === report.file)) {
      entry.report_history.push({source: 'INSP', date_report: report.date, file_name: report.file});
      historiesAppended++;
    }
    const marker = `On ${report.file.slice(0, 10).split('-').reverse().join(' ')} 2026`;
    if (!entry.npi_description.includes(addition)) {
      entry.npi_description += ` ${addition}`;
      descriptionsRevised.add(index);
    }
  }
}

let newlyScreened = 0;
for (const report of reports) {
  if (!existingScreened.has(report.file)) {
    screened.push({source: 'INSP', date_of_screening: '2026-08-15', file_name: report.file});
    newlyScreened++;
  }
}

function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temp, file);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({
  newlyScreened,
  historiesAppended,
  descriptionsRevised: descriptionsRevised.size,
  additionalSourceUpdates
}));
