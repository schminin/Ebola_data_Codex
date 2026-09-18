const fs = require('fs');
const path = require('path');

const summaryPath = '/work/data/npi-summaries/npi_summary.json';
const screenedPath = '/work/data/npi-summaries/screened_reports.json';
const reports = {
  r8: { source: 'INSP', date_report: '2026-08-09', file_name: '2026-08-08_INSP_report.pdf' },
  r9: { source: 'INSP', date_report: '2026-08-10', file_name: '2026-08-09_INSP_report.pdf' },
  r10: { source: 'INSP', date_report: '2026-08-11', file_name: '2026-08-10_INSP_report.pdf' },
  r11: { source: 'INSP', date_report: '2026-08-12', file_name: '2026-08-11_INSP_report.pdf' }
};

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
const updates = [
  [3, ['r8','r9','r10','r11'], 'Contact follow-up continued across the five affected provinces on 8-11 August 2026 (84.6%, 86.7%, 82.7%, and 82.4% of listed contacts reached, respectively); in Ituri, contact listing around cases in Rwampara health zone was supported on 10 and 11 August.'],
  [4, ['r8','r9','r10'], 'Safe and dignified burial activities continued in Ituri on 8-10 August 2026, though community resistance delayed or prevented 15 burials on 8 August, 10 on 9 August, and 14 on 10 August.'],
  [7, ['r9'], 'The 80-bed Kasenyi Ebola treatment centre in Ituri was inaugurated on 9 August 2026.'],
  [13, ['r8','r9','r10','r11'], 'Traveller screening at points of entry and control continued on 8-11 August 2026 in Ituri, North Kivu, Haut-Uele and Tshopo, screening 106,546 to 216,357 travellers per day (97-99.7% coverage where reported). Operational coverage remained limited in Haut-Uele (10 of 38 priority sites) and Tshopo (6 of 19 sites).'],
  [17, ['r8','r9','r10','r11'], 'Environmental decontamination continued on 8-11 August 2026: 39 of 85 identified sites in Ituri were decontaminated on 8 August, 47 sites on 9 August, 55 sites on 10 August, and 80 of 83 sites on 11 August. In Tshopo, four households and two health facilities were decontaminated on 10 and 11 August.'],
  [24, ['r8','r9','r10','r11'], 'Risk communication and community outreach continued in Ituri on 8-11 August 2026, including market and household outreach, briefings of community relays, educational talks, mass sensitization and radio programming; reported reach ranged from 4,213 people through household visits on 8 August to 7,404 people through combined outreach activities on 11 August.'],
  [69, ['r8','r9','r10','r11'], 'The IPC ring approach around cases continued in Ituri on 8-11 August 2026, with 25, 20, 23 and 19 rings reported opened, respectively.'],
  [70, ['r8','r9','r10','r11'], 'Safe and dignified burial activities continued in North Kivu on 8-11 August 2026; reports recorded 36, 52, 54 and 31 safe-burial activities, respectively, with two failures attributed to community resistance on 11 August.'],
  [72, ['r8','r9','r10','r11'], 'IPC support in North Kivu continued on 8-11 August 2026, including accompaniment of health facilities and briefings of providers; on 11 August, 48 point-of-control providers in the Beni and Butembo pools were briefed on surveillance, IPC and risk communication. In South Kivu, 50 people deprived of liberty were trained on IPC in Nyangezi and Kadutu health zones on 11 August.'],
  [74, ['r8','r9','r10'], 'Risk communication and community engagement continued in North Kivu on 8-10 August 2026, including communication around confirmed cases, outreach to household heads, clarification of rumours, resolution of reported community incidents, and a guided visit to the Kitatumba Ebola treatment centre for 17 community leaders.'],
  [110, ['r10','r11'], 'IPC operations continued in four Tshopo health zones on 10 and 11 August 2026, including four IPC rings and decontamination of four households and two health facilities.'],
  [112, ['r10'], 'On 10 August 2026, a body at Kisangani health centre in Tshopo was prepared for safe and dignified burial.'],
  [113, ['r10','r11'], 'Risk communication and community engagement continued in Tshopo on 10 and 11 August 2026 through household visits, briefings of community and health-zone leaders, and sensitization activities; 771 people were reached through household visits on 10 August and 889 on 11 August.'],
  [119, ['r11'], 'On 11 August 2026, decontamination and safe and dignified burial activities in Wamba health zone were reported as disrupted after the zonal Red Cross suspension; triage compliance was checked at two facilities in Isiro.'],
  [130, ['r11'], 'On 11 August 2026, 61 contacts were discharged from cantonment sites in South Kivu.'],
  [132, ['r8','r9'], 'Community sensitization continued in Haut-Uele on 8 and 9 August 2026: 2,332 people were reached through household visits across Isiro, Wamba and Pawa on 8 August, and mass sensitization in Isiro and Wamba reached 8,602 people on 9 August.']
];

let descriptionUpdates = 0;
let historyAppends = 0;
let sourceAdditions = 0;
for (const [index, reportKeys, note] of updates) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  if (!Array.isArray(entry.source) || !Array.isArray(entry.report_history)) throw new Error(`Malformed NPI entry ${index}`);
  if (!entry.source.includes('INSP')) {
    entry.source.push('INSP');
    entry.source = [...new Set(entry.source)];
    sourceAdditions++;
  }
  if (!entry.npi_description.includes(note)) {
    entry.npi_description = `${entry.npi_description.trim()} ${note}`;
    descriptionUpdates++;
  }
  for (const key of reportKeys) {
    const report = reports[key];
    if (!entry.report_history.some(h => h.file_name === report.file_name)) {
      entry.report_history.push(report);
      historyAppends++;
    }
  }
}

let screenedAppends = 0;
for (const report of Object.values(reports)) {
  if (!screened.some(row => row.file_name === report.file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-14', file_name: report.file_name });
    screenedAppends++;
  }
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({descriptionUpdates, sourceAdditions, historyAppends, screenedAppends, summaryLength: summary.length, screenedLength: screened.length}));
