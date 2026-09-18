const fs = require('fs');

const summaryPath = '/work/data/npi-summaries/npi_summary.json';
const screenedPath = '/work/data/npi-summaries/screened_reports.json';

const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));
if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Top-level JSON value is not an array');
if (summary.length !== 43) throw new Error(`Unexpected NPI count: ${summary.length}`);

const reports = [
  { source: 'INSP', date_report: '2026-08-06', file_name: '2026-08-05_INSP_report.pdf' },
  { source: 'INSP', date_report: '2026-08-07', file_name: '2026-08-06_INSP_report.pdf' },
  { source: 'INSP', date_report: '2026-08-08', file_name: '2026-08-07_INSP_report.pdf' },
];

const descriptions = {
  0: 'DRC response teams carried out alert management and investigations, active case finding, retrospective reviews of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. On 7 August, teams saw 14,923 of 17,896 contacts under follow-up nationally (83.4%); 305 suspected cases were investigated and 198 were transferred to transit or Ebola treatment centres.',
  1: 'DRC operated points of entry and points of control in affected provinces, screening travellers for Ebola symptoms, directing handwashing, providing prevention messages, detecting alerts, isolating suspected cases, and referring validated alerts. On 7 August, 148,287 travellers were checked in Ituri and Haut-Uele, with 98.2% screened; six alerts detected in Ituri and North Kivu were validated, isolated, and referred. Only 10 of 38 points were operational in Haut-Uele, one of 18 strategic points in Ituri operated without interruption, and all priority points in North Kivu were operational.',
  2: 'Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, Bambu, Kasenyi, and the Rwankole Ebola treatment centre. On 7 August, 595 patients occupied 860 available beds in Ituri, and isolation infrastructure was under construction or improvement at Musienene and Vuhovi in North Kivu.',
  3: 'DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including deployments to Bunia, Mongbwalu, Mahagi, and additional health zones, alongside expanded PCR and GeneXpert testing. On 7 August, laboratories analysed 326 samples reported from Ituri, North Kivu, and Haut-Uele; Tshopo did not report laboratory data.',
  4: 'IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, and distribution of IPC supplies. On 7 August in North Kivu, teams supported 130 health facilities and briefed 453 providers; IPC supplies were delivered to Oicha, and work continued on isolation and transit infrastructure at Vuhovi and Musienene.',
  5: 'Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 7 August, Ituri teams decontaminated 31 of 32 identified sites and 20 of 66 case households, while North Kivu teams decontaminated nine health facilities where cases had stayed.',
  6: 'Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. On 7 August, teams carried out 56 safe and dignified burials in Ituri and 42 in North Kivu, and secured 44 bodies in North Kivu after post-mortem sampling.',
  7: 'WASH measures in DRC included installing or supplying handwashing stations in health facilities, schools, examination centres, markets, points of entry, and other public sites, providing water, chlorine, and hygiene materials, and training staff in chlorine preparation and cleaning. From 5 to 7 August, response teams continued supplying water at the PK23 point of control in Tshopo, delivered IPC/WASH kits to Ebola treatment centres in Ituri, and delivered three 3,000-litre water tanks for points of entry and control in North Kivu.',
  8: 'DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 7 August, activities included interpersonal risk communication and briefing community ambassadors in Mongbwalu, household outreach around cases and rumour clarification in North Kivu, and home visits and sensitization of motorcycle-taxi drivers in Haut-Uele.',
};

for (const [rawIndex, description] of Object.entries(descriptions)) {
  const index = Number(rawIndex);
  const entry = summary[index];
  if (!entry || !entry.source.includes('INSP') || !Array.isArray(entry.report_history)) {
    throw new Error(`Unexpected existing entry at index ${index}`);
  }
  entry.npi_description = description;
  for (const report of reports) {
    if (!entry.report_history.some(h => h.file_name === report.file_name)) entry.report_history.push(report);
  }
}

summary.push(
  {
    source: ['INSP'],
    report_history: [reports[0]],
    location: 'Niania–Wamba corridor, Haut-Uele',
    starting_date: '2026-08-05',
    end_date: null,
    npi_description: 'Haut-Uele authorities ordered a temporary closure of population movements along the Niania–Wamba corridor as part of the provincial Ebola response decree.'
  },
  {
    source: ['INSP'],
    report_history: [reports[0]],
    location: 'Niania–Wamba corridor, Haut-Uele',
    starting_date: '2026-08-05',
    end_date: null,
    npi_description: 'Haut-Uele authorities ordered the establishment of a quarantine centre where passengers using the Niania–Wamba corridor would be quarantined for 21 days.'
  }
);

for (const report of reports) {
  if (screened.some(r => r.file_name === report.file_name)) throw new Error(`Already screened: ${report.file_name}`);
  screened.push({ source: 'INSP', date_of_screening: '2026-08-10', file_name: report.file_name });
}

function validateSummary(entries) {
  for (const [i, entry] of entries.entries()) {
    if (!Array.isArray(entry.source) || new Set(entry.source).size !== entry.source.length) throw new Error(`Bad source at ${i}`);
    if (!Array.isArray(entry.report_history)) throw new Error(`Bad history at ${i}`);
    const files = entry.report_history.map(h => h.file_name).filter(x => x !== null);
    if (new Set(files).size !== files.length) throw new Error(`Duplicate history at ${i}`);
  }
}
validateSummary(summary);
if (new Set(screened.map(r => r.file_name)).size !== screened.length) throw new Error('Duplicate screening filename');

function atomicWrite(path, value) {
  const tmp = `${path}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(tmp, path);
}
atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
