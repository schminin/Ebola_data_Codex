const fs = require('fs');
const path = require('path');

const base = '/work/data/npi-summaries';
const summaryPath = path.join(base, 'npi_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const fileName = '2026-09-05_INSP_report.pdf';
const history = { source: 'INSP', date_report: '2026-09-06', file_name: fileName };

function readArray(filePath) {
  const value = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${filePath} must contain a JSON array`);
  return value;
}

function atomicWrite(filePath, value) {
  const tempPath = `${filePath}.tmp-${process.pid}`;
  fs.writeFileSync(tempPath, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tempPath, filePath);
}

const summaries = readArray(summaryPath);
const screened = readArray(screenedPath);
if (screened.some((record) => record && record.file_name === fileName)) {
  throw new Error(`${fileName} is already screened`);
}

const additions = new Map([
  [0, 'On 5 September 2026, alert verification and investigation continued across five reporting provinces: 1,369 of 1,628 alerts were verified, all 286 validated suspected alerts were investigated, and 136 suspected cases were transferred to transit or treatment centres.'],
  [3, 'On 5 September 2026, daily contact follow-up continued across five reporting provinces: 20,459 of 23,880 contacts due for follow-up were seen (85.7%); reported coverage was 90.9% in Ituri, 83.5% in North Kivu and 70.4% in Bas-Uele.'],
  [4, 'On 5 September 2026, 71 safe and dignified burials were carried out in Ituri; community resistance continued to impede implementation.'],
  [13, 'On 5 September 2026, traveller screening, handwashing and prevention sensitization continued at points of entry and control across the six affected provinces: 258,604 travellers passed through the sites, 98.2% were screened, 98.0% used handwashing facilities and 99.0% were sensitized. Screening and handwashing refusals persisted in Ituri and Haut-Uele.'],
  [24, 'On 5 September 2026, risk communication in Ituri included engagement with the 11-village Bayaku grouping and sensitization to promote acceptance of safe and dignified burials around community deaths in Nizi, Nyankunde, Fataki, Komanda and Mongbwalu; educational talks, home visits, mass sessions and radio broadcasts were conducted.'],
  [69, 'On 5 September 2026, Ituri opened 18 of 60 expected IPC rings, decontaminated 50 of 55 identified households and one of four identified health facilities, and provided 15 household IPC kits.'],
  [110, 'On 5 September 2026, IPC follow-up and support in Tshopo covered seven health facilities, and 56 providers were briefed on IPC measures.'],
  [113, 'On 5 September 2026, Tshopo RCCE sensitized 1,205 people, built RCCE capacity for 47 people in Bafwasende, distributed prevention materials, collected community feedback and delivered school-based prevention communication at Collège Mont Fort in Makiso-Kisangani health zone.'],
  [119, 'On 5 September 2026, Haut-Uele opened all three expected IPC rings, decontaminated 16 households and eight health facilities, briefed 53 providers on basic IPC and decontaminated 15 health facilities across the six affected health zones; five safe and dignified burials were carried out.'],
  [127, 'On 5 September 2026, 44 health-care providers in 15 facilities in Bas-Uele were briefed on hand hygiene, triage and health-care waste management as IPC measures; two health facilities were assessed for IPC.'],
  [132, 'On 5 September 2026, communication around the five latest confirmed cases in Haut-Uele reached 71 households in the Isiro, Pawa and Wamba health zones.'],
  [140, 'On 5 September 2026, North Kivu RCCE conducted 3,325 household visits reaching 10,200 people, 67 educational talks, and 14 school-based mass-communication activities; community feedback and incidents were also addressed.'],
  [142, 'On 5 September 2026, North Kivu opened 10 of 30 expected IPC rings, decontaminated six of 21 identified households and 21 of 28 identified health facilities.'],
  [147, 'On 5 September 2026, community action cells in Baruti health area, Ganga health zone, received sensitization related to improving alert reporting.'],
  [148, 'On 5 September 2026, security personnel accompanied safe and dignified burial teams for burials of confirmed cases at Bundji and Masiani cemeteries in North Kivu and helped secure a body in Boiken health area.']
]);

let revised = 0;
let historiesAppended = 0;
for (const [index, addition] of additions) {
  const entry = summaries[index];
  if (!entry || typeof entry.npi_description !== 'string' || !Array.isArray(entry.report_history) || !Array.isArray(entry.source)) {
    throw new Error(`Unexpected schema at summary entry ${index}`);
  }
  if (!entry.npi_description.includes(addition)) {
    entry.npi_description = `${entry.npi_description} ${addition}`;
    revised += 1;
  }
  if (!entry.source.includes('INSP')) entry.source.push('INSP');
  entry.source = [...new Set(entry.source)];
  if (!entry.report_history.some((item) => item && item.file_name === fileName)) {
    entry.report_history.push({ ...history });
    historiesAppended += 1;
  }
}

summaries.push({
  source: ['INSP'],
  report_history: [{ ...history }],
  location: 'Tshopo',
  starting_date: '2026-09-05',
  end_date: null,
  npi_description: 'Water supply to the Madula control point in Tshopo province: 500 litres were supplied on 5 September 2026 as a WASH measure.'
});

screened.push({ source: 'INSP', date_of_screening: '2026-09-07', file_name: fileName });

atomicWrite(summaryPath, summaries);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ new_entries: 1, updated_sources: 0, revised_entries: revised, histories_appended_to_existing: historiesAppended }));
