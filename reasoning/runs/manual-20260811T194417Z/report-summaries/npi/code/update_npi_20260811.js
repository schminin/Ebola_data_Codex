const fs = require('fs');
const path = require('path');

const base = '/work/data/npi-summaries';
const summaryPath = path.join(base, 'npi_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const fileName = '2026-08-08_bundibugyo_sitrep.pdf';
const source = 'AfricaCDC';
const reportDate = '2026-08-09';
const screeningDate = '2026-08-11';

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
if (screened.some((record) => record && record.file_name === fileName)) {
  throw new Error(`${fileName} is already screened`);
}

const descriptions = new Map([
  [0, 'DRC response teams conducted alert management and investigation, active case finding, retrospective case and community-death reviews, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. On 8 August, contact follow-up reached 84.6% nationally (87.7% in Ituri, 80.2% in North Kivu, and 76.1% in Haut-Uele).'],
  [1, 'DRC operated points of entry and points of control in affected provinces to screen travellers, direct handwashing, provide prevention messages, detect alerts, isolate suspected cases, and refer validated alerts. On 8 August, teams screened 135,404 travellers and reported nine alerts; five living alerts in Ituri were validated, isolated, and referred.'],
  [2, 'Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones. On 8 August, DRC reported 722 patients in isolation or Ebola treatment centres; Ituri had 501 patients occupying 840 beds, with saturation in Rwampara, ISTM, Nizi, and Bambu, and Haut-Uele had no standard Ebola treatment-centre capacity in its six affected health zones.'],
  [3, 'DRC maintained decentralized diagnostic testing through mobile and point-of-care laboratory capacity across affected provinces. On 8 August, laboratories analysed 400 samples.'],
  [4, 'IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff briefings and supervision, hand hygiene, bio-cleaning, PPE use, and IPC supplies. On 8 August, Ituri opened 25 IPC rings and identified 85 sites; North Kivu supported 76 facilities and briefed 229 providers.'],
  [5, 'Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 8 August, Ituri teams decontaminated 39 sites, while North Kivu teams decontaminated seven locations where cases had stayed.'],
  [6, 'Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on safe and dignified burial procedures. On 8 August, the safe and dignified burial response remained constrained in Ituri, where 15 burials were postponed.'],
  [8, 'DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets, and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 8 August, activities reached 4,213 people through household visits in Ituri, briefed 17 community leaders and clarified 16 rumours in North Kivu, and reached 2,332 people across 749 households in Haut-Uele.'],
]);

let revised = 0;
let histories = 0;
for (const [index, description] of descriptions) {
  const entry = summary[index];
  if (!entry || !Array.isArray(entry.source) || !Array.isArray(entry.report_history)) {
    throw new Error(`Invalid expected NPI entry at index ${index}`);
  }
  let changed = false;
  if (!entry.source.includes(source)) {
    entry.source.push(source);
    changed = true;
  }
  if (entry.npi_description !== description) {
    entry.npi_description = description;
    changed = true;
    revised += 1;
  }
  if (changed && !entry.report_history.some((record) => record && record.file_name === fileName)) {
    entry.report_history.push({ source, date_report: reportDate, file_name: fileName });
    histories += 1;
  }
}

atomicWrite(summaryPath, summary);
screened.push({ source, date_of_screening: screeningDate, file_name: fileName });
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ new_entries: 0, additional_source_updates: 0, revised_entries: revised, appended_history_records: histories }));
