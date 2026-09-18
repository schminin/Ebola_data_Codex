const fs = require('fs');
const path = require('path');

const base = '/work/data/npi-summaries';
const screeningPath = path.join(base, 'screened_reports.json');
const summaryPath = path.join(base, 'npi_summary.json');
const fileName = '2026-09-10_INSP_report.pdf';
const report = { source: 'INSP', date_report: '2026-09-10', file_name: fileName };
const screening = { source: 'INSP', date_of_screening: '2026-09-12', file_name: fileName };

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} does not contain a JSON array`);
  return parsed;
}
function writeAtomic(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const screened = readArray(screeningPath);
const summary = readArray(summaryPath);
if (screened.some(x => x && x.file_name === fileName)) throw new Error('Report is already screened');

const updates = new Map([
  [0, 'On 10 September 2026, alert investigation continued across five of the seven affected provinces: 2,254 alerts were reported, 1,846 (81.9%) verified, and all 429 validated suspected cases were investigated; 192 were transferred to transit or treatment centres.'],
  [3, 'On 10 September 2026, daily contact follow-up continued for 28,672 contacts across five reporting provinces, with 25,117 seen (87.6%): Ituri 90.0%, North Kivu 86.7%, Bas-Uele 77.6%, Haut-Uele 76.1% and Tshopo 72.9%. Contact listing around the first confirmed case was under way in South Ubangi.'],
  [4, 'On 10 September 2026, safe and dignified burial teams in Ituri completed 71 of 95 registered burial alerts (74.7%).'],
  [13, 'On 10 September 2026, all strategic points of entry and control were functional in Ituri, North Kivu, South Kivu, Tshopo and Haut-Uele. Of 180,107 travellers passing through them, 98.1% were screened, 98.0% used handwashing facilities and 99.3% received sensitization; Haut-Uele also received 84 thermal-screening devices to reinforce screening and surveillance at these points.'],
  [24, 'On 10 September 2026, Ituri conducted 24,627 household visits reaching 76,958 people, 1,499 educational talks reaching 19,657 people and 53 mass-sensitization activities reaching 3,468 people; a community dialogue was held with youth and church leaders in Shari health area, Rwampara health zone.'],
  [69, 'On 10 September 2026, Ituri opened 25 of 83 expected IPC rings, decontaminated 238 of 255 identified households and five of nine identified health facilities; no household IPC kits were provided.'],
  [110, 'On 10 September 2026, IPC follow-up in Tshopo covered 15 health facilities, and 159 providers were briefed.'],
  [113, 'On 10 September 2026, Tshopo conducted five mass-sensitization activities reaching 1,506 people across the five health zones of Kisangani, two educational talks reaching 80 people in Bafwasende and Mangobo, and 284 household visits reaching 1,589 people; three radio programmes and 12 prevention spots were broadcast.'],
  [119, 'On 10 September 2026, Haut-Uele opened all six expected IPC rings in Pawa health zone, decontaminated all seven identified households and both identified health facilities, and completed nine safe and dignified burials in Isiro, Wamba and Pawa.'],
  [132, 'On 10 September 2026, Haut-Uele conducted three mass-sensitization activities reaching 3,994 people, 103 educational talks reaching 525 people and 350 household visits reaching 2,329 people.'],
  [139, 'On 10 September 2026, in Bafwasende health zone, Tshopo decontaminated three rooms at Bafwandambo health centre and nine rooms in five households linked to the 23rd and 24th confirmed cases.'],
  [140, 'On 10 September 2026, North Kivu conducted 13,815 household visits reaching 48,370 people, 45 educational talks reaching 2,167 people and 21 mass-communication activities; prevention measures were followed up in three schools in Beni.'],
  [142, 'On 10 September 2026, North Kivu opened 28 of 30 expected IPC rings, decontaminated 10 of 27 identified households and 24 of 36 identified health facilities, and began training hygienists and safe-and-dignified-burial team members in Butembo and Musienene.'],
  [145, 'On 10 September 2026, Tshopo had installed eight of 15 expected triage units and supplied 500 litres of water to Wanie-Rukula as IPC/WASH support.'],
  [148, 'On 10 September 2026, safe and dignified burial teams in North Kivu completed 46 of 54 registered burial alerts (85.2%).']
]);

let addedSources = 0;
let updated = 0;
let historiesAdded = 0;
for (const [index, sentence] of updates) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing expected NPI entry at index ${index}`);
  if (!Array.isArray(entry.source)) throw new Error(`Invalid source field at index ${index}`);
  if (!entry.source.includes(report.source)) {
    entry.source.push(report.source);
    addedSources++;
  }
  if (!entry.npi_description.includes(sentence)) {
    entry.npi_description = `${entry.npi_description} ${sentence}`;
    updated++;
  }
  if (!Array.isArray(entry.report_history)) throw new Error(`Invalid report_history at index ${index}`);
  if (!entry.report_history.some(x => x && x.file_name === fileName)) {
    entry.report_history.push({ ...report });
    historiesAdded++;
  }
}

summary.push({
  source: ['INSP'],
  report_history: [{ ...report }],
  location: 'Musienene health zone (North Kivu)',
  starting_date: '2026-09-10',
  end_date: null,
  npi_description: 'Two 3,000-litre water tanks were deployed at the Mususa point of control to construct two permanent handwashing facilities (10 September 2026).'
});

screened.push(screening);
writeAtomic(summaryPath, summary);
writeAtomic(screeningPath, screened);
console.log(JSON.stringify({ updated, addedSources, historiesAdded, newEntries: 1, screened: 1 }));
