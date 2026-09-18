const fs = require('fs');
const path = require('path');

const summaryPath = '/work/data/npi-summaries/npi_summary.json';
const screenedPath = '/work/data/npi-summaries/screened_reports.json';
const screenedToday = '2026-08-17';

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}

function atomicWrite(file, value) {
  const temporary = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, file);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const reports = [
  { file: '2026-08-14_INSP_report.pdf', date: '2026-08-15' },
  { file: '2026-08-15_INSP_report.pdf', date: '2026-08-16' }
];

for (const report of reports) {
  if (screened.some((item) => item.file_name === report.file)) {
    throw new Error(`Report is already screened: ${report.file}`);
  }
}

const metrics = {
  newEntries: 0,
  additionalSources: 0,
  revisedEntries: new Set(),
  historyAppended: 0
};

function entry(prefix, location) {
  const matches = summary.filter((item) =>
    item.location === location && item.npi_description.startsWith(prefix)
  );
  if (matches.length !== 1) {
    throw new Error(`Expected one matching entry for ${prefix} at ${location}; found ${matches.length}`);
  }
  return matches[0];
}

function revise(item, report, detail) {
  if (!item.npi_description.includes(detail)) {
    item.npi_description += ` ${detail}`;
    metrics.revisedEntries.add(item);
  }
  if (!item.source.includes('INSP')) {
    item.source.push('INSP');
    metrics.additionalSources += 1;
  }
  if (!item.report_history.some((history) => history.file_name === report.file)) {
    item.report_history.push({ source: 'INSP', date_report: report.date, file_name: report.file });
    metrics.historyAppended += 1;
  }
}

const r14 = reports[0];
const r15 = reports[1];

const contactsIturi = entry('Identification, listing and daily follow-up of contacts', 'Ituri');
revise(contactsIturi, r14, 'On 14 August 2026, contact follow-up in Ituri reached 83.2% (13,987 of 16,802 contacts), with weak listing and follow-up around confirmed cases reported.');
revise(contactsIturi, r15, 'On 15 August 2026, 810 new contacts were listed around cases in Ituri and contact follow-up reached 89.8% (13,582 of 15,126 contacts).');

const travellerScreening = entry('Traveller screening at points of entry and control points', 'national (DRC)');
revise(travellerScreening, r14, 'On 14 August 2026, 221,313 travellers were checked at points of entry/control in Ituri and North Kivu, with 97.4% screened; South Kivu reported 84,432 travellers checked with 100% screened, while 10 of 38 priority points were active in Haut-Uele.');
revise(travellerScreening, r15, 'On 15 August 2026, 94 of 107 points of entry/control were active or reinforced across Ituri, North Kivu, South Kivu and Tshopo; 298,850 travellers passed through these points, 97.5% were screened, 97.5% washed their hands and 99.0% received sensitization.');

const ituriSdb = entry('Safe handling of bodies and safe and dignified burials', 'Ituri');
revise(ituriSdb, r14, 'On 14 August 2026, 76 safe and dignified burials were carried out in Ituri; implementation was constrained by a decontaminator strike, insecurity, refusals and untraceable addresses.');

const ituriRings = entry("Implementation of an infection prevention and control 'ring' approach", 'Ituri');
revise(ituriRings, r14, 'On 14 August 2026, 23 IPC rings were opened in Ituri and 69 identified sites were decontaminated, including 61 households and eight health facilities.');
revise(ituriRings, r15, 'On 15 August 2026, 21 IPC rings were opened in Ituri; 64 of 77 identified sites and 70 of 83 identified households were decontaminated, and nine IPC kits were provided to households.');

const hautIpcSdb = entry('Infection prevention and control activities started in Haut-Uele', 'Haut-Uele');
revise(hautIpcSdb, r14, 'On 14 August 2026, five IPC rings were opened in Haut-Uele and health facilities in Pawa, Wamba and Isiro were decontaminated.');
revise(hautIpcSdb, r15, 'On 15 August 2026, seven IPC rings were opened in Haut-Uele, six safe and dignified burials were carried out, and health facilities in Pawa, Wamba and Isiro were decontaminated; one burial could not be completed after community removal of a body in Tuluba health area, Isiro health zone.');

const ituriRCCE = entry('Community sensitization sessions on Ebola prevention measures', 'Ituri');
revise(ituriRCCE, r14, 'On 14 August 2026, community engagement in Ituri reached 160 people through household visits, 360 through educational talks, 110 through community dialogues and 3,533 through mass sensitization; six radio spots were broadcast.');
revise(ituriRCCE, r15, 'On 15 August 2026, community engagement in Ituri reached 4,121 people through household visits, 2,481 through community dialogues and 4,623 through mass sensitization, with six radio spots broadcast; the RCCE pillar also supported contact listing and family engagement for safe and dignified burials.');

const nkSkRCCE = entry('Mass and door-to-door community sensitization on Bundibugyo virus disease prevention', 'North Kivu and South Kivu');
revise(nkSkRCCE, r14, 'On 14 August 2026, 150 youth leaders and 50 motorcycle-taxi parking managers in Beni, North Kivu, were engaged to promote compliance with prevention measures; communication around confirmed cases reached 149 household heads.');
revise(nkSkRCCE, r15, 'On 15 August 2026, mass communication on Ebola prevention was conducted for military personnel, their spouses and military widows at the Mambango parade in North Kivu; communication around confirmed cases reached 113 household heads.');

const hautRCCE = entry('Mass and door-to-door community sensitization on Bundibugyo virus disease prevention continued', 'Haut-Uele');
revise(hautRCCE, r14, 'On 14 August 2026, community engagement in Haut-Uele reached 338 people through household visits, 862 through educational talks and 59 through mass sensitization; five radio stations broadcast prevention messages and 41 IEC tools were distributed.');
revise(hautRCCE, r15, 'On 15 August 2026, community engagement in Haut-Uele reached 289 people through household visits, 289 through educational talks and 218 through mass sensitization; five radio stations broadcast prevention messages and 41 IEC tools were distributed.');

const nkSkSdb = entry('Safe and dignified burials in North Kivu and South Kivu', 'North Kivu and South Kivu');
revise(nkSkSdb, r14, 'On 14 August 2026, safe and dignified burial teams were accompanied for confirmed-case burials in Kamiriki/Kyondo, Kyambogho and Cugeki in North Kivu.');
revise(nkSkSdb, r15, 'On 15 August 2026, safe and dignified burial teams were accompanied for the burial of a confirmed case in Vulimira, Ndwani and Maisafi health areas of Oicha health zone, North Kivu.');

const supplies = entry('Delivery of infection prevention and control, hygiene and burial supplies', 'national (DRC)');
revise(supplies, r14, 'On 14 August 2026, 23 households in Ituri IPC rings received IPC/WASH kits, comprising eight hand-washing devices in Bunia and 15 hygiene kits in Mongbwalu.');

for (const report of reports) {
  screened.push({ source: 'INSP', date_of_screening: screenedToday, file_name: report.file });
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({
  successfullyScreened: reports.length,
  newEntries: metrics.newEntries,
  additionalSourceUpdates: metrics.additionalSources,
  revisedDescriptionOrDateUpdates: metrics.revisedEntries.size,
  reportHistoryAppended: metrics.historyAppended
}));
