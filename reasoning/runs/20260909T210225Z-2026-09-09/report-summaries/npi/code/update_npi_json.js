const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/npi-summaries/npi_summary.json');
const screenedPath = path.join(root, 'data/npi-summaries/screened_reports.json');

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} must contain a JSON array`);
  return parsed;
}

function atomicWrite(file, value) {
  const tmp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tmp, file);
}

const reports = {
  who: { source: 'AfroWHO', date_report: '2026-09-06', file_name: '2026-09-06_afro_who_reports.pdf' },
  insp7: { source: 'INSP', date_report: '2026-09-08', file_name: '2026-09-07_INSP_report.pdf' },
  insp8: { source: 'INSP', date_report: '2026-09-09', file_name: '2026-09-08_INSP_report.pdf' }
};

const additions = new Map([
  [3, [
    [reports.who, 'WHO reported that contact tracing continued across affected and at-risk areas from 31 August to 6 September 2026: 21,120 of 24,312 contacts due for daily follow-up were seen (86.9%); on 6 September, 20,888 of 24,479 contacts under follow-up were seen.'],
    [reports.insp7, 'On 7 September 2026, daily contact follow-up covered 21,359 of 24,719 contacts (86.4%) across six provinces; coverage was 90.7% in Ituri, 87.3% in North Kivu, 70.4% in Bas-Uele, 69.5% in Tshopo and 67.7% in Haut-Uele.'],
    [reports.insp8, 'On 8 September 2026, daily contact follow-up covered 21,723 of 25,108 contacts (86.5%); coverage was 90.1% in Ituri, 84.3% in North Kivu, 71.1% in Bas-Uele, 83.2% in Tshopo and 76.9% in Haut-Uele.']
  ]],
  [4, [
    [reports.who, 'WHO reported that safe and dignified burial activities continued; 71 such burials were conducted in Ituri during the latest reporting period, while community resistance impeded one burial in Kabondo, Tshopo.'],
    [reports.insp7, 'On 7 September 2026, 79 safe and dignified burials were completed in Ituri from 92 burial alerts.'],
    [reports.insp8, 'On 8 September 2026, 62 safe and dignified burials were completed in Ituri from 75 burial alerts.']
  ]],
  [8, [
    [reports.who, 'WHO reported that IPC capacity continued to expand but remained uneven: more than 3,000 households and 900 health facilities had been decontaminated, 1,200 screening and triage points established, more than 1,000 IPC kits distributed, and IPC/WASH assessments and supportive supervision continued across facilities.']
  ]],
  [13, [
    [reports.who, 'WHO reported that on 6 September 2026, 252,682 travellers passed through points of entry and control, of whom 98.1% were screened; reporting completeness was limited in Bas-Uele and South Kivu.'],
    [reports.insp7, 'On 7 September 2026, all strategic points of entry and control were reported functional across the six affected provinces; 253,549 travellers passed through them, with 98.5% screened, 99.1% using handwashing facilities and 99.25% receiving prevention sensitization.'],
    [reports.insp8, 'On 8 September 2026, all strategic points of entry and control were reported functional across the reporting provinces; 253,819 travellers passed through them, with 97.6% screened, 97.9% using handwashing facilities and 98.9% receiving prevention sensitization.']
  ]],
  [21, [
    [reports.who, 'WHO reported reinforced screening and public-health measures at airports, high-risk border crossings, major ports and internal transit routes in the Democratic Republic of the Congo and Uganda, with cross-border surveillance, case finding and contact tracing strengthened along priority travel corridors.']
  ]],
  [24, [
    [reports.who, 'WHO reported targeted community-engagement deployments to Niania, Mangala and Fataki in Ituri, including engagement with leaders of approximately 50 mining cooperatives to support early referral and reduce community deaths.'],
    [reports.insp7, 'On 7 September 2026, community engagement in Ituri included 17,258 household visits, 566 educational talks, 24 mass-sensitization activities and prevention briefings for civil-society actors that emphasized safe and dignified burials.'],
    [reports.insp8, 'On 8 September 2026, community engagement in Ituri included 11,962 household visits, 447 educational talks, 79 mass-sensitization activities and prevention sensitization for 2,300 pupils and 58 teachers in four schools in Rwampara health zone.']
  ]],
  [113, [
    [reports.insp7, 'On 7 September 2026, Tshopo risk communication reached 4,270 people, including 2,880 pupils in four Kisangani schools; household visits, a community dialogue and a public parade were also conducted.'],
    [reports.insp8, 'On 8 September 2026, Tshopo risk communication reached 2,108 people through seven school-based mass activities in Mangobo health zone; radio broadcasts promoted barrier measures, and a community discussion was held in the Plateau médical neighbourhood.']
  ]],
  [119, [
    [reports.who, 'WHO reported that in the latest reporting period three of three expected IPC rings were activated in Haut-Uele, household decontamination reached 16 of 16 identified households, and five safe and dignified burials were conducted.'],
    [reports.insp7, 'On 7 September 2026, all six expected IPC rings were opened in Haut-Uele; 27 of 30 identified households and all five identified health facilities were decontaminated, and four safe and dignified burials were completed.'],
    [reports.insp8, 'On 8 September 2026, all three expected IPC rings were opened in Haut-Uele; five of six identified households and both identified health facilities were decontaminated, and three safe and dignified burials were completed.']
  ]],
  [132, [
    [reports.insp7, 'On 7 September 2026, Haut-Uele conducted province-wide risk communication through eight mass activities reaching 2,395 people, 76 household visits reaching 456 people and 60 educational talks reaching 433 people; advocacy was also undertaken to support media involvement in the response.']
  ]],
  [139, [
    [reports.insp7, 'On 7 September 2026, two IPC rings were opened in Kabondo and Mangobo health zones; IPC support covered 14 health facilities in five Tshopo health zones, with 125 providers briefed on IPC measures.'],
    [reports.insp8, 'On 8 September 2026, one IPC ring was opened in Kabondo health zone and two rooms at Shukrani Medical Centre were decontaminated; IPC support covered 12 health facilities in five Tshopo health zones, with 128 providers briefed.']
  ]],
  [140, [
    [reports.who, 'WHO reported that community-engagement teams were deployed to affected areas of North Kivu as part of increasingly targeted engagement for transmission hotspots and higher-risk populations.'],
    [reports.insp8, 'On 8 September 2026, North Kivu conducted 12,186 household visits reaching 48,797 people, 61 educational talks, 10 mass-communication activities and four community dialogues; a dialogue with 43 opinion leaders was held in Manguredjipa health zone.']
  ]],
  [142, [
    [reports.who, 'WHO reported that IPC-ring implementation remained uneven in North Kivu during the latest reporting period, with 10 of 30 expected rings activated and household decontamination reaching 6 of 21 identified households.'],
    [reports.insp7, 'On 7 September 2026, North Kivu opened 31 of 34 expected IPC rings, decontaminated 13 of 26 identified households and 30 of 42 identified health facilities, and continued IPC/WASH training.'],
    [reports.insp8, 'On 8 September 2026, North Kivu opened 27 of 30 expected IPC rings and decontaminated 13 of 47 identified households; IPC/WASH training continued for health-zone management teams and began for frontline providers and hygienists.']
  ]],
  [145, [
    [reports.insp8, 'On 8 September 2026, eight of 12 planned triage units were installed in Tshopo health facilities, and water was supplied to the Wanie-Rukula site as part of IPC/WASH support.']
  ]],
  [147, [
    [reports.who, 'WHO reported targeted community engagement in Buta, Bas-Uele, as part of outreach to transmission hotspots and populations at higher risk.'],
    [reports.insp8, 'On 8 September 2026, community sensitization in Bas-Uele reached 1,132 people at Nzilo, the PK5 control point and EP Duembe school; advocacy was conducted with local religious, municipal and education authorities.']
  ]],
  [148, [
    [reports.who, 'WHO reported that 37 safe and dignified burials were conducted in North Kivu during the latest reporting period.'],
    [reports.insp7, 'On 7 September 2026, 50 safe and dignified burials were completed in North Kivu.'],
    [reports.insp8, 'On 8 September 2026, 44 safe and dignified burials were completed in North Kivu.']
  ]]
]);

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const screenedNames = new Set(screened.map((x) => x.file_name));
const stats = { discovered: 3, skipped: 0, screened: 0, failed: 0, newEntries: 0, addedSource: 0, revised: 0, historyExisting: 0 };

for (const [index, changes] of additions) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing expected NPI entry at index ${index}`);
  let changed = false;
  for (const [report, sentence] of changes) {
    if (!entry.source.includes(report.source)) {
      entry.source.push(report.source);
      stats.addedSource += 1;
      changed = true;
    }
    if (!entry.npi_description.includes(sentence)) {
      entry.npi_description += ` ${sentence}`;
      changed = true;
    }
    if (!entry.report_history.some((h) => h.file_name === report.file_name)) {
      entry.report_history.push({ source: report.source, date_report: report.date_report, file_name: report.file_name });
      stats.historyExisting += 1;
      changed = true;
    }
  }
  entry.source = [...new Set(entry.source)];
  if (changed) stats.revised += 1;
}

const newEntry = {
  source: ['INSP'],
  report_history: [{ source: reports.insp8.source, date_report: reports.insp8.date_report, file_name: reports.insp8.file_name }],
  location: 'Bas-Uele',
  starting_date: '2026-09-08',
  end_date: null,
  npi_description: 'IPC and handwashing measures in Bas-Uele: 48 health-care providers in eight health facilities across four health zones and 67 detainees at Buta central prison were briefed on IPC; handwashing devices and IPC inputs were provided, and cleaning was conducted at the Ganga-Dingila health-zone office (8 September 2026).'
};
if (!summary.some((e) => e.npi_description === newEntry.npi_description && e.location === newEntry.location)) {
  summary.push(newEntry);
  stats.newEntries += 1;
}

for (const report of Object.values(reports)) {
  if (screenedNames.has(report.file_name)) {
    stats.skipped += 1;
  } else {
    screened.push({ source: report.source, date_of_screening: '2026-09-09', file_name: report.file_name });
    screenedNames.add(report.file_name);
    stats.screened += 1;
  }
}

for (const entry of summary) {
  if (!Array.isArray(entry.source) || new Set(entry.source).size !== entry.source.length) throw new Error('Duplicate source found');
  if (!Array.isArray(entry.report_history)) throw new Error('Missing report history');
  const seen = new Set();
  for (const history of entry.report_history) {
    if (history.file_name && seen.has(history.file_name)) throw new Error(`Duplicate report history for ${history.file_name}`);
    if (history.file_name) seen.add(history.file_name);
  }
}
if (new Set(screened.map((x) => x.file_name)).size !== screened.length) throw new Error('Duplicate screening record found');

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify(stats));
