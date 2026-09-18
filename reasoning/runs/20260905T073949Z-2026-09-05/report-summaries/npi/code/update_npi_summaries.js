const fs = require('fs');
const path = require('path');

const root = '/work/data/npi-summaries';
const summaryPath = path.join(root, 'npi_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}

function atomicWrite(file, value) {
  const temporary = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, file);
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const originalSummaryCount = summary.length;
const originalScreenedCount = screened.length;
const edited = new Set();
let historyAppended = 0;
let sourceAdditions = 0;

function appendHistory(index, source, dateReport, fileName) {
  const entry = summary[index];
  if (!entry || !Array.isArray(entry.report_history)) throw new Error(`Invalid NPI entry ${index}`);
  if (!entry.report_history.some((item) => item.file_name === fileName)) {
    entry.report_history.push({ source, date_report: dateReport, file_name: fileName });
    historyAppended += 1;
  }
  edited.add(index);
}

function addSource(index, source) {
  const entry = summary[index];
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    sourceAdditions += 1;
  }
  edited.add(index);
}

function appendDescription(index, sentence) {
  const entry = summary[index];
  if (!entry.npi_description.includes(sentence)) entry.npi_description += ` ${sentence}`;
  edited.add(index);
}

const insp02 = '2026-09-02_INSP_report.pdf';
const insp03 = '2026-09-03_INSP_report.pdf';
const who = '2026-08-23_afro_who_reports.pdf';

// Ongoing alert investigation and contact tracing.
appendDescription(0, 'On 2 September 2026, alert investigation continued across the six affected provinces: 2,585 of 2,610 alerts were verified, and all 433 validated suspected alerts were investigated. On 3 September 2026, 1,512 of 1,792 alerts were verified across five reporting provinces, and all 345 validated suspected alerts were investigated.');
appendHistory(0, 'INSP', '2026-09-03', insp02);
appendHistory(0, 'INSP', '2026-09-04', insp03);

appendDescription(3, 'On 2 September 2026, daily contact follow-up reached 17,910 of 20,711 contacts (86.5%) across the affected provinces; coverage was lowest in Tshopo (59.8%) and Bas-Uele (67.0%). On 3 September 2026, 21,678 of 24,497 contacts (88.5%) were followed up, with lower coverage in Tshopo (68.1%) and Bas-Uele (69.6%).');
appendHistory(3, 'INSP', '2026-09-03', insp02);
appendHistory(3, 'INSP', '2026-09-04', insp03);

// National measures at points of entry and points of control.
appendDescription(13, 'On 2 September 2026, traveller screening, handwashing and prevention sensitization continued at points of entry and control across the six affected provinces: 97.8% of 252,527 travellers were screened, 97.9% used handwashing facilities and 98.8% were sensitized. On 3 September 2026, these measures continued, with 98.1% of 255,169 travellers screened, 98.7% using handwashing facilities and 98.7% sensitized.');
appendHistory(13, 'INSP', '2026-09-03', insp02);
appendHistory(13, 'INSP', '2026-09-04', insp03);

// Risk communication and community engagement.
appendDescription(24, 'On 2 September 2026, Ituri RCCE teams supported response activities around 52 community deaths in 10 health zones. On 3 September 2026, RCCE support around recent confirmed cases included a mass sensitization session at a bereavement in Nia-Nia health zone and engagement of the Bahema Banywagi chiefdom in Motumbi health area, Lita health zone.');
appendHistory(24, 'INSP', '2026-09-03', insp02);
appendHistory(24, 'INSP', '2026-09-04', insp03);

appendDescription(113, 'On 2 September 2026, RCCE in Tshopo sensitized 3,634 people, distributed prevention materials, clarified two rumours and trained community leaders in the Lundi and Kenge health areas of Bafwasende health zone. On 3 September 2026, RCCE sensitized 1,049 people, clarified two rumours, collected two community-feedback items, distributed prevention materials and continued community-relay training.');
appendHistory(113, 'INSP', '2026-09-03', insp02);
appendHistory(113, 'INSP', '2026-09-04', insp03);

addSource(140, 'AfroWHO');
appendDescription(140, 'WHO, in a report with data through 23 August 2026, also described expanded RCCE in North Kivu, including outreach to motorcycle-taxi associations and targeted household and community activities. On 2 September 2026, North Kivu RCCE conducted 6,033 household visits reaching 19,680 people, held 83 educational talks and resolved 11 of 15 captured feedback or misinformation items within 48 hours. On 3 September 2026, it conducted 5,980 household visits reaching 17,624 people, held 58 educational talks, ran three mass-communication activities and began school-based interventions in hotspot zones.');
appendHistory(140, 'AfroWHO', null, who);
appendHistory(140, 'INSP', '2026-09-03', insp02);
appendHistory(140, 'INSP', '2026-09-04', insp03);

appendDescription(147, 'On 2 September 2026, Bas-Uele sensitized 1,278 people in health facilities and among pregnant women, briefed 50 motorcycle-taxi representatives in Buta, conducted handwashing promotion activities in Buta and Bili health-zone schools, supported community-based surveillance in Monga health zone and broadcast an interactive prevention programme on Rubi radio in Buta. On 3 September 2026, 50 young people in Buta were briefed and a training session for 160 young people, civil-society members, media workers and motorcycle-taxi representatives was completed; prevention messaging also covered schools in Dingila, the Monga market and university, and community-based surveillance was intensified in Aketi health zone.');
appendHistory(147, 'INSP', '2026-09-03', insp02);
appendHistory(147, 'INSP', '2026-09-04', insp03);

// IPC rings, decontamination and triage.
appendDescription(69, 'On 2 September 2026, Ituri opened 18 of 55 identified IPC rings, decontaminated 133 of 143 identified households and all 11 identified health facilities. On 3 September 2026, Ituri opened 20 rings around 27 cases, decontaminated 140 of 151 identified households and seven of nine identified health facilities, and provided 15 household IPC kits.');
appendHistory(69, 'INSP', '2026-09-03', insp02);
appendHistory(69, 'INSP', '2026-09-04', insp03);

appendDescription(139, 'On 2 September 2026, IPC teams continued decontamination at PEKIS and supported 11 health facilities in five Tshopo health zones, briefing 116 providers on IPC measures. On 3 September 2026, community resistance prevented opening an IPC ring around the 20th case; five rooms at Kabondo General Referral Hospital were decontaminated, and IPC follow-up covered 13 health facilities in five health zones.');
appendHistory(139, 'INSP', '2026-09-03', insp02);
appendHistory(139, 'INSP', '2026-09-04', insp03);

appendDescription(145, 'On 3 September 2026, seven triage units were installed during IPC follow-up at health facilities in Makiso-Kisangani, Kabondo, Tshopo, Lubunga and Mangobo health zones; 46 of 79 facilities under surveillance had IPC kits and a triage circuit.');
appendHistory(145, 'INSP', '2026-09-04', insp03);

// Safe and dignified burial operations.
appendDescription(148, 'On 2 September 2026, safe-and-dignified-burial teams buried four confirmed cases at the Mankizo and Bundji cemeteries in North Kivu. On 3 September 2026, they buried two confirmed cases and one community death in North Kivu.');
appendHistory(148, 'INSP', '2026-09-03', insp02);
appendHistory(148, 'INSP', '2026-09-04', insp03);

summary.push({
  source: ['INSP'],
  report_history: [{ source: 'INSP', date_report: '2026-09-04', file_name: insp03 }],
  location: 'Bas-Uele',
  starting_date: '2026-09-03',
  end_date: null,
  npi_description: 'A functional screening and triage system was established at Buta General Referral Hospital in Bas-Uele (3 September 2026).'
});

const screeningRecords = [
  { source: 'AfroWHO', date_of_screening: '2026-09-05', file_name: who },
  { source: 'INSP', date_of_screening: '2026-09-05', file_name: insp02 },
  { source: 'INSP', date_of_screening: '2026-09-05', file_name: insp03 }
];
for (const record of screeningRecords) {
  if (!screened.some((item) => item.file_name === record.file_name)) screened.push(record);
  else throw new Error(`Report already screened: ${record.file_name}`);
}

if (summary.length !== originalSummaryCount + 1) throw new Error('Unexpected NPI entry count');
if (screened.length !== originalScreenedCount + 3) throw new Error('Unexpected screening record count');
if (historyAppended !== 22) throw new Error(`Unexpected report-history count: ${historyAppended}`);
if (sourceAdditions !== 1) throw new Error(`Unexpected source addition count: ${sourceAdditions}`);

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({
  new_entries: summary.length - originalSummaryCount,
  revised_entries: edited.size,
  source_additions: sourceAdditions,
  appended_history_existing: historyAppended,
  screened_added: screened.length - originalScreenedCount
}));
