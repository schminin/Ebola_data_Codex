const fs = require('fs');
const path = require('path');

const root = '/work/data/context-summaries';
const contextPath = path.join(root, 'context_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} must contain a JSON array`);
  return parsed;
}
function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}
function find(context, category, location, prefix) {
  const record = context.find((x) => x.category === category && x.location === location && x.context_description.startsWith(prefix));
  if (!record) throw new Error(`Missing expected factor: ${category} / ${location} / ${prefix}`);
  return record;
}
function addHistory(record, source, date_report, file_name) {
  if (!record.report_history.some((x) => x.file_name === file_name)) {
    record.report_history.push({ source, date_report, file_name });
  }
}
function addSource(record, source) {
  if (!record.source.includes(source)) record.source.push(source);
}
function addDetail(record, text) {
  if (!record.context_description.includes(text)) record.context_description += text;
}

const context = readArray(contextPath);
const screened = readArray(screenedPath);

const whoFile = '2026-09-13_afro_who_reports.pdf';
const inspFile = '2026-09-13_INSP_report.pdf';

const regionalReadiness = find(context, 'risk_assessment', null, 'A regional preparedness and prioritisation framework');
addDetail(regionalReadiness, ' As of 13 September 2026, WHO reports that 10 of 11 high-priority countries completed repeat readiness assessments and that their average readiness score increased from 55% to 61%. The Democratic Republic of the Congo is classified as Priority 1A; Uganda, the Central African Republic, South Sudan, the Republic of the Congo, Burundi and Rwanda as Priority 1B; and Angola, Ethiopia, the United Republic of Tanzania, Kenya and Zambia as Priority 2.');
addHistory(regionalReadiness, 'AfroWHO', '2026-09-13', whoFile);

const supplyPipeline = find(context, 'funding_resources', 'Democratic Republic of the Congo', 'The supply pipeline is only partly delivered');
addDetail(supplyPipeline, ' As of 13 September 2026, 92% of the emergency supply pipeline by value was delivered or in transit, while 9% was not yet ready for shipment; the increase in the unready share from 7% in the preceding update leaves a residual risk of delayed availability of response supplies.');
addHistory(supplyPipeline, 'AfroWHO', '2026-09-13', whoFile);

const followUp = find(context, 'surveillance_data_quality', 'Democratic Republic of the Congo', 'Africa CDC identifies weak alert escalation');
addDetail(followUp, ' On 13 September 2026, INSP reported national contact follow-up of 78.6%, down from 88.0% the day before and below the 85% threshold; performance was especially low in Sud-Ubangi (41.0%), Haut-Uele (65.7%) and North Kivu (69.2%). WHO reports that the weekly average for 7–13 September also declined, from 86.9% to 85.6%, and remained below its 95% target.');
addHistory(followUp, 'INSP', '2026-09-14', inspFile);
addHistory(followUp, 'AfroWHO', '2026-09-13', whoFile);

const hautIpc = find(context, 'health_system', 'Haut-Uele Province', 'Infection-prevention-and-control readiness is weak');
addDetail(hautIpc, ' On 13 September 2026, INSP additionally reported no community IPC-kit distribution, no triage units in health facilities, and slow daily data reporting from health zones, compounding facility IPC gaps.');
addHistory(hautIpc, 'INSP', '2026-09-14', inspFile);

const nkBeds = find(context, 'health_system', 'North Kivu Province', 'Suspected-patient treatment capacity in North Kivu');
addDetail(nkBeds, ' On 13 September 2026, occupancy remained severely above capacity at 145.6%; 45% of hospitalized patients were managed outside designated treatment centres and no beds were available in Butembo or Katwa.');
addHistory(nkBeds, 'INSP', '2026-09-14', inspFile);
addHistory(nkBeds, 'AfroWHO', '2026-09-13', whoFile);

const basCare = find(context, 'health_system', 'Bas-Uele Province', 'Bas-Uele care and referral capacity remains inadequate');
addSource(basCare, 'AfroWHO');
addHistory(basCare, 'AfroWHO', '2026-09-13', whoFile);

const nkIpc = find(context, 'health_system', 'North Kivu Province', 'No decontamination of locations where confirmed cases had stayed');
addSource(nkIpc, 'AfroWHO');
addDetail(nkIpc, ' On 13 September 2026, WHO reported that only 22.4% of identified affected households in North Kivu had been decontaminated, confirming the continued infection-prevention coverage gap.');
addHistory(nkIpc, 'INSP', '2026-09-14', inspFile);
addHistory(nkIpc, 'AfroWHO', '2026-09-13', whoFile);

const pocStrike = find(context, 'health_system', 'Ituri Province', 'The Nzebi, Frigo and Galay points of control were on strike');
addSource(pocStrike, 'AfroWHO');
addDetail(pocStrike, ' On 13 September 2026, unpaid providers at the Nzebi, Galay and Base Yedi points of control remained on strike, continuing to disrupt operations.');
addHistory(pocStrike, 'INSP', '2026-09-14', inspFile);
addHistory(pocStrike, 'AfroWHO', '2026-09-13', whoFile);

const tshopoIpc = find(context, 'health_system', 'Tshopo Province', 'Infection-prevention capacity in Tshopo was constrained');
addSource(tshopoIpc, 'AfroWHO');
addHistory(tshopoIpc, 'AfroWHO', '2026-09-13', whoFile);

const basIpc = find(context, 'health_system', 'Bas-Uele Province', 'Infection-prevention capacity in Bas-Uele remained inadequate');
addSource(basIpc, 'AfroWHO');
addHistory(basIpc, 'AfroWHO', '2026-09-13', whoFile);

const referralGap = find(context, 'health_system', 'Democratic Republic of the Congo', 'During 31 August–6 September 2026');
addDetail(referralGap, ' During 7–13 September, the share of investigated suspected cases isolated and transferred within 24 hours fell further to 50.4%, alongside declines in alert verification and investigation, indicating persistent gaps in the alert-management and referral cascade.');
addHistory(referralGap, 'AfroWHO', '2026-09-13', whoFile);

const tshopoMisinformation = find(context, 'community_behavior', 'Tshopo Province', 'Public denial of the outbreak');
addSource(tshopoMisinformation, 'AfroWHO');
addDetail(tshopoMisinformation, ' On 13 September 2026, a rumour that a US$300 payment was offered for every case or death alert fuelled an infodemic in Tshopo; it was reported resolved within 48 hours.');
addHistory(tshopoMisinformation, 'INSP', '2026-09-14', inspFile);
addHistory(tshopoMisinformation, 'AfroWHO', '2026-09-13', whoFile);

const communityDeaths = find(context, 'community_behavior', 'Democratic Republic of the Congo', 'Deaths are overwhelmingly occurring in the community');
addDetail(communityDeaths, ' In the week ending 13 September 2026, WHO reports that 68.0% of confirmed deaths still occurred in the community despite a decline from the prior week. It identifies delayed detection, notification, referral and transfer; geographic and transport barriers; care seeking outside formal facilities; and community acceptance or trust as possible barriers to timely care.');
addHistory(communityDeaths, 'AfroWHO', '2026-09-13', whoFile);

context.push({
  source: ['INSP'],
  report_history: [{ source: 'INSP', date_report: '2026-09-14', file_name: inspFile }],
  category: 'environment_other',
  location: 'Bas-Uele Province',
  starting_date: '2026-09-13',
  end_date: null,
  context_description: 'Roads to some health zones and health areas in Bas-Uele were impassable on 13 September 2026, and limited transport further constrained field access and support activities.'
});

for (const record of [
  { source: 'INSP', date_of_screening: '2026-09-16', file_name: inspFile },
  { source: 'AfroWHO', date_of_screening: '2026-09-16', file_name: whoFile }
]) {
  if (!screened.some((x) => x.file_name === record.file_name)) screened.push(record);
}

atomicWrite(contextPath, context);
atomicWrite(screenedPath, screened);
