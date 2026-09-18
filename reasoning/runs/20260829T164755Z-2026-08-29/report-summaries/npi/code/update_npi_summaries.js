const fs = require('fs');
const path = require('path');

const summaryPath = '/work/data/npi-summaries/npi_summary.json';
const screenedPath = '/work/data/npi-summaries/screened_reports.json';
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const reports = {
  r26: { source: 'INSP', date_report: '2026-08-27', file_name: '2026-08-26_INSP_report.pdf' },
  r27: { source: 'INSP', date_report: '2026-08-28', file_name: '2026-08-27_INSP_report.pdf' }
};

function entry(index, expectedLocation) {
  const value = summary[index];
  if (!value || value.location !== expectedLocation) {
    throw new Error(`Unexpected NPI entry at index ${index}`);
  }
  return value;
}

function update(index, expectedLocation, report, addition) {
  const value = entry(index, expectedLocation);
  if (!value.source.includes(report.source)) value.source.push(report.source);
  if (!value.report_history.some((item) => item.file_name === report.file_name)) {
    value.report_history.push({ ...report });
  }
  value.npi_description += ` ${addition}`;
}

update(13, 'national (DRC)', reports.r26,
  'On 26 August 2026, traveller screening, hand washing and sensitization continued at points of entry and control in the six affected provinces: 261,402 travellers passed through the sites, of whom 98.0% were screened, 97.6% washed their hands and 98.8% were sensitized.');
update(13, 'national (DRC)', reports.r27,
  'On 27 August 2026, point-of-entry and point-of-control measures continued: 261,780 travellers passed through the sites, with 98.0% screened, 97.8% washing their hands and 99.0% sensitized; operational coverage remained incomplete in Ituri, Tshopo and Haut-Uele.');

update(69, 'Ituri', reports.r26,
  'On 26 August 2026, 31 of 50 identified IPC rings were opened in Ituri; 65 of 68 identified households and all eight identified health facilities were decontaminated, and five IPC kits were provided to households.');
update(69, 'Ituri', reports.r27,
  'On 27 August 2026, 27 of 52 identified IPC rings were opened in Ituri; 123 of 141 identified households and all four identified health facilities were decontaminated, and 15 IPC kits were provided to households.');

update(142, 'North Kivu', reports.r26,
  'On 26 August 2026, five of 10 reported health facilities were decontaminated and 48 were supported under IPC activities in North Kivu.');
update(142, 'North Kivu', reports.r27,
  'On 27 August 2026, one of 22 identified IPC rings was opened in North Kivu; 13 health facilities and two households were decontaminated.');

update(4, 'Ituri', reports.r26,
  'On 26 August 2026, 78 safe and dignified burials were carried out in Ituri.');
update(4, 'Ituri', reports.r27,
  'On 27 August 2026, 77 safe and dignified burials were carried out in Ituri.');

update(148, 'North Kivu', reports.r26,
  'On 26 August 2026, 43 safe and dignified burials were carried out in North Kivu.');
update(148, 'North Kivu', reports.r27,
  'On 27 August 2026, 50 safe and dignified burials were carried out in North Kivu.');

update(24, 'Ituri', reports.r26,
  'On 26 August 2026, communication around confirmed cases reached 270 people in the Mambasa, Nia-Nia, Mangala, Bunia and Lolwa health zones.');
update(24, 'Ituri', reports.r27,
  'On 27 August 2026, communication around confirmed cases reached 120 people in the Rwampara and Nia-Nia health zones; educational talks and a mass sensitization session were also conducted.');

update(113, 'Tshopo', reports.r26,
  'On 26 August 2026, household-visit sensitization continued in 186 households in Makiso-Kisangani, Mangobo and Kabondo health zones.');
update(113, 'Tshopo', reports.r27,
  'On 27 August 2026, community sensitization reached 2,006 people in Tshopo; 987 leaflets were distributed, 15 banners were displayed and one rumour was clarified.');

update(140, 'North Kivu', reports.r26,
  'On 26 August 2026, 20 religious leaders in Beni and 90 members of a cultural movement in Katwa and Butembo were briefed as part of community engagement, and communities in Katwa, Butembo, Kyondo, Beni and Vuhovi were prepared for decontamination.');
update(140, 'North Kivu', reports.r27,
  'On 27 August 2026, close communication around 19 confirmed cases reached 88 household heads across Katwa, Butembo, Lubero, Beni, Kyondo, Masereka, Kalunguta, Vuhovi and Mabalako; 17 rumours were clarified and four community incidents resolved.');

update(132, 'Haut-Uele', reports.r26,
  'A provincial sensitization and community-engagement campaign in Haut-Uele reached 582 people on 22 August and more than 5,200 people on 25 August 2026 at Ibambi in Wamba territory.');

update(110, 'Tshopo', reports.r27,
  'On 27 August 2026, 158 providers from 15 health facilities in the Makiso-Kisangani, Mangobo, Tshopo, Kabondo and Lubunga health zones were briefed on implementation of IPC measures.');

summary.push({
  source: ['INSP'],
  report_history: [{ ...reports.r27 }],
  location: 'Tshopo',
  starting_date: '2026-08-27',
  end_date: null,
  npi_description: 'The premises of Polyclinique ART in Tshopo were decontaminated as an infection-prevention-and-control measure (27 August 2026).'
});

summary.push({
  source: ['INSP'],
  report_history: [{ ...reports.r26 }],
  location: 'Bas-Uele',
  starting_date: '2026-08-26',
  end_date: null,
  npi_description: 'A radio programme on Ebola prevention was conducted with civil-society and risk-communication task-force representatives in Buta and Bondo, Bas-Uele (26 August 2026).'
});

for (const file_name of [reports.r26.file_name, reports.r27.file_name]) {
  if (screened.some((item) => item.file_name === file_name)) {
    throw new Error(`Report already screened: ${file_name}`);
  }
  screened.push({ source: 'INSP', date_of_screening: '2026-08-29', file_name });
}

function writeAtomic(filePath, data) {
  const tempPath = path.join(path.dirname(filePath), `.${path.basename(filePath)}.${process.pid}.tmp`);
  fs.writeFileSync(tempPath, `${JSON.stringify(data, null, 2)}\n`, 'utf8');
  fs.renameSync(tempPath, filePath);
}

writeAtomic(summaryPath, summary);
writeAtomic(screenedPath, screened);
