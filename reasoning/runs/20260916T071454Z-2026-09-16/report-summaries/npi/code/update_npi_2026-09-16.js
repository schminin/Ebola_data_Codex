const fs = require('fs');
const path = require('path');

const base = '/work/data/npi-summaries';
const summaryPath = path.join(base, 'npi_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const inspFile = '2026-09-13_INSP_report.pdf';
const whoFile = '2026-09-13_afro_who_reports.pdf';
const inspHistory = { source: 'INSP', date_report: '2026-09-14', file_name: inspFile };
const whoHistory = { source: 'AfroWHO', date_report: null, file_name: whoFile };

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}
function addUpdate(records, index, history, sentence) {
  const entry = records[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  if (!entry.source.includes(history.source)) entry.source.push(history.source);
  if (!entry.report_history.some((item) => item.file_name === history.file_name)) {
    entry.report_history.push(history);
  }
  if (!entry.npi_description.includes(sentence)) entry.npi_description += ` ${sentence}`;
}
function addEntry(records, location, description) {
  records.push({
    source: ['INSP'],
    report_history: [inspHistory],
    location,
    starting_date: '2026-09-13',
    end_date: null,
    npi_description: description
  });
}
function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const records = readArray(summaryPath);
const screened = readArray(screenedPath);

addUpdate(records, 0, inspHistory, 'On 13 September 2026, alert verification and investigation continued across all seven affected provinces: 1,766 of 1,965 reported alerts were verified, all 351 validated suspected cases were investigated, and 189 were referred to transit or treatment centres.');
addUpdate(records, 0, whoHistory, 'WHO reported that from 7 to 13 September 2026, 11,366 of 13,709 reported alerts were verified and 2,720 of 2,845 validated suspected cases were investigated; 1,370 investigated suspected cases were isolated and referred within 24 hours.');
addUpdate(records, 3, inspHistory, 'On 13 September 2026, daily contact follow-up continued for 21,935 of 27,905 contacts (78.6%) across the seven affected provinces.');
addUpdate(records, 3, whoHistory, 'WHO reported that contact tracing continued from 7 to 13 September 2026, with 27,905 contacts under follow-up as of 13 September and 21,935 (78.6%) seen.');
addUpdate(records, 4, inspHistory, 'On 13 September 2026, 65 safe and dignified burials were completed from 77 burial alerts in Ituri.');
addUpdate(records, 4, whoHistory, 'WHO likewise reported 65 safe and dignified burials completed from 77 expected in Ituri on 13 September 2026.');
addUpdate(records, 5, whoHistory, 'WHO reported 26 active laboratories in the Democratic Republic of the Congo on 13 September 2026, with a reported combined public-health testing capacity of more than 4,700 samples per day and new laboratory capacity activated in Butembo health zone.');
addUpdate(records, 13, inspHistory, 'On 13 September 2026, strategic points of entry and control remained functional: 252,583 travellers passed through them, 98.1% were screened, 98.0% used handwashing measures, and 98.8% received sensitization.');
addUpdate(records, 13, whoHistory, 'WHO reported that 252,583 travellers were recorded at points of entry and control on 13 September 2026, with 98.1% screened.');
addUpdate(records, 24, inspHistory, 'On 13 September 2026, Ituri risk communication included 1,179 household visits reaching 13,969 people, 581 educational talks, 15 mass-sensitization actions, and 15 community debates.');
addUpdate(records, 69, inspHistory, 'On 13 September 2026, Ituri opened 25 of 61 expected IPC rings, decontaminated 94 of 100 identified households and 10 of 12 health facilities, and provided 15 hygiene kits in Mongbwalu.');
addUpdate(records, 69, whoHistory, 'WHO reported that targeted IPC interventions around confirmed cases were initiated for 41.0% of expected case clusters in Ituri as of 13 September 2026.');
addUpdate(records, 110, inspHistory, 'On 13 September 2026, IPC follow-up in Tshopo covered 13 health facilities in five health zones; 142 providers were briefed on standard precautions and 11 handwashing facilities were monitored.');
addUpdate(records, 112, inspHistory, 'On 13 September 2026, three safe and dignified burials were completed in Tshopo.');
addUpdate(records, 113, inspHistory, 'On 13 September 2026, Tshopo conducted 28 mass-sensitization activities in religious settings reaching 27,109 people, four educational talks, 476 household visits, interactive radio programmes and prevention-spot broadcasts.');
addUpdate(records, 119, inspHistory, 'On 13 September 2026, Haut-Uele opened two of five expected IPC rings and decontaminated five of 10 identified households and one health facility in Isiro and Wamba health zones; safe and dignified burial activities also continued.');
addUpdate(records, 119, whoHistory, 'WHO reported that targeted IPC interventions around confirmed cases were initiated for 40.0% of expected case clusters in Haut-Uele as of 13 September 2026.');
addUpdate(records, 132, inspHistory, 'On 13 September 2026, Haut-Uele conducted 25 educational talks, eight mass-sensitization activities in churches, and a community dialogue, reaching 3,979 people.');
addUpdate(records, 140, inspHistory, 'On 13 September 2026, North Kivu risk communication reached 83,328 people through 19,231 household visits, alongside 62 educational talks and 19 mass-communication activities; targeted dialogue and prevention messaging were also conducted.');
addUpdate(records, 142, inspHistory, 'On 13 September 2026, North Kivu opened 29 of 44 expected IPC rings, decontaminated 11 of 49 identified households and 23 of 31 health facilities.');
addUpdate(records, 142, whoHistory, 'WHO reported that only 22.4% of identified affected households in North Kivu had been decontaminated as of 13 September 2026.');
addUpdate(records, 143, inspHistory, 'On 13 September 2026, one IPC ring was opened in Ganga health zone, Bas-Uele.');
addUpdate(records, 147, inspHistory, 'On 13 September 2026, Bas-Uele briefed and sensitized 31 community relays in Buta, held a prevention discussion with religious leaders, conducted an Ebola-prevention poster campaign at Ligilibe mine, and established a community radio station in Buta.');
addUpdate(records, 148, inspHistory, 'On 13 September 2026, 53 safe and dignified burials were completed in North Kivu.');
addUpdate(records, 148, whoHistory, 'WHO likewise reported 53 safe and dignified burials conducted in North Kivu on 13 September 2026.');
addUpdate(records, 158, inspHistory, 'On 13 September 2026, contact follow-up was reported for 16 of 39 contacts (41.0%) in Sud Ubangi.');
addUpdate(records, 158, whoHistory, 'WHO also reported contact follow-up in Sud Ubangi at 16 of 39 contacts (41.0%) as of 13 September 2026.');

addEntry(records, 'Mongbwalu health zone (Ituri)', 'Provision of 15 hygiene kits in Mongbwalu as an infection-prevention-and-control measure (13 September 2026).');
addEntry(records, 'North Kivu', 'Installation of seven triage units at health facilities as an infection-prevention-and-control measure (13 September 2026).');
addEntry(records, 'Oicha health zone (North Kivu)', 'Supply of 240 litres of water to Oicha as infection-prevention-and-control and WASH support (13 September 2026).');
addEntry(records, 'Tshopo', 'Decontamination of an aircraft that transported a suspected case from Buta, Bas-Uele, as an infection-prevention-and-control measure (13 September 2026).');
addEntry(records, 'Sud Ubangi', 'Disinfection of health-facility premises visited by suspected cases, with IPC inputs deployed to Bulu health zone (13 September 2026).');

for (const entry of records) {
  entry.source = [...new Set(entry.source)];
  const seenFiles = new Set();
  entry.report_history = entry.report_history.filter((item) => {
    const key = item.file_name === null ? `null:${item.source}:${item.date_report}` : item.file_name;
    if (seenFiles.has(key)) return false;
    seenFiles.add(key);
    return true;
  });
}
for (const sourceRecord of [
  { source: 'INSP', date_of_screening: '2026-09-16', file_name: inspFile },
  { source: 'AfroWHO', date_of_screening: '2026-09-16', file_name: whoFile }
]) {
  if (!screened.some((item) => item.file_name === sourceRecord.file_name)) screened.push(sourceRecord);
}

atomicWrite(summaryPath, records);
atomicWrite(screenedPath, screened);
