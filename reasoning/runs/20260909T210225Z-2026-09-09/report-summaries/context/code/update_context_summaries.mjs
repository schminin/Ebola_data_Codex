import fs from 'node:fs';

const base = '/work/data/context-summaries';
const summaryPath = `${base}/context_summary.json`;
const screenedPath = `${base}/screened_reports.json`;
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const stats = { added: 0, sourceAdded: 0, revised: 0, existingHistory: 0, screened: 0 };
const reports = {
  who: { source: 'AfroWHO', date_report: '2026-09-06', file_name: '2026-09-06_afro_who_reports.pdf' },
  insp7: { source: 'INSP', date_report: '2026-09-07', file_name: '2026-09-07_INSP_report.pdf' },
  insp8: { source: 'INSP', date_report: '2026-09-08', file_name: '2026-09-08_INSP_report.pdf' }
};

function entry(index, category, location) {
  const value = summary[index];
  if (!value || value.category !== category || value.location !== location) {
    throw new Error(`Unexpected entry at index ${index}`);
  }
  return value;
}

function addHistory(value, report, existing = true) {
  if (!value.report_history.some(h => h.file_name === report.file_name)) {
    value.report_history.push({ ...report });
    if (existing) stats.existingHistory += 1;
  }
}

function revise(index, category, location, report, addition, addSource = false) {
  const value = entry(index, category, location);
  let changed = false;
  if (addSource && !value.source.includes(report.source)) {
    value.source.push(report.source);
    stats.sourceAdded += 1;
    changed = true;
  }
  if (!value.context_description.includes(addition)) {
    value.context_description += ` ${addition}`;
    changed = true;
  }
  const before = value.report_history.length;
  addHistory(value, report);
  if (changed) stats.revised += 1;
  return value.report_history.length !== before;
}

// WHO, 6 September 2026.
revise(8, 'funding_resources', 'Democratic Republic of the Congo', reports.who,
  'On 4 September 2026, the Government launched a revised 180-day multisectoral response plan estimated to require US$1.3 billion; WHO states that rapid resource mobilization is critical to deliver the planned scale-up.');
revise(17, 'surveillance_data_quality', 'Democratic Republic of the Congo', reports.who,
  'WHO cautioned on 6 September 2026 that the latest national trends should be interpreted cautiously because of reporting delays and retrospective data reconciliation.');
revise(18, 'surveillance_data_quality', 'Democratic Republic of the Congo', reports.who,
  'During 31 August–6 September 2026, daily contact follow-up improved to 86.9% from 84.6% in the preceding period but remained below the ≥95% target, leaving a persistent monitoring gap despite the high workload.');
revise(49, 'risk_assessment', 'Democratic Republic of the Congo', reports.who,
  'On 6 September 2026, WHO maintained the risk of further spread as very high within the Democratic Republic of the Congo and high for neighbouring land-bordering countries, citing sustained transmission, geographic expansion, high mortality, population mobility, insecurity and persistent response challenges.');
revise(73, 'funding_resources', 'Democratic Republic of the Congo', reports.who,
  'As of 6 September 2026, 93% of the emergency supply pipeline by value was delivered or in transit, but 7% was not yet ready for shipment; international suppliers accounted for about 83% of procurement value, making timely international shipment and onward distribution important constraints.');
revise(141, 'community_behavior', 'Democratic Republic of the Congo', reports.who,
  'In the week ending 6 September 2026, 75.0% of confirmed deaths occurred in the community, up from 56.6% two weeks earlier; WHO says the persistent high community mortality may reflect delayed detection, notification, referral or transfer, limited recognition of severity, geographic and transport barriers, care outside formal facilities, and acceptance or trust barriers.');
revise(160, 'health_system', 'Democratic Republic of the Congo', reports.who,
  'On 6 September 2026, WHO reported that IPC implementation remained uneven in intense or expanding transmission areas: only 30% of expected IPC rings were activated in Ituri and 33% in North Kivu, while household decontamination in North Kivu reached 29%, sustaining infection-prevention gaps.');
revise(206, 'surveillance_data_quality', 'Bas-Uele Province', reports.who,
  'WHO reported point-of-entry/control reporting completeness of 34.6% in Bas-Uele on 6 September 2026, continuing to limit visibility of surveillance performance.', true);
revise(220, 'health_system', 'Democratic Republic of the Congo', reports.who,
  'As of 6 September 2026, WHO continued to identify healthcare-worker infections as a major concern (167 confirmed infections and 47 deaths), signalling persistent healthcare-associated transmission risk and workforce depletion.');

// INSP, 7–8 September 2026.
revise(163, 'health_system', 'Haut-Uele Province', reports.insp7,
  'On 7 September 2026, the Pawa treatment centre lacked sanitation facilities and the Isiro centre lacked adequate space, water and reliable electricity, constraining safe care capacity.');
revise(163, 'health_system', 'Haut-Uele Province', reports.insp8,
  'On 8 September 2026, Haut-Uele treatment-bed occupancy had eased to 36.6%, but the reported facility constraints at Pawa and Isiro remained unresolved.');
revise(189, 'health_system', 'Haut-Uele Province', reports.insp7,
  'On 7 September 2026, only 8 of 30 health facilities under surveillance (26.7%) had a functional triage unit, while persistent unavailability of household kits limited support activities.');
revise(201, 'health_system', 'North Kivu Province', reports.insp7,
  'On 7 September 2026, only 13 of 26 identified households had been decontaminated, and teams still required activation and training in Biena, Masereka, Kyondo, Mabalako and Vuhovi Health Zones.');
revise(201, 'health_system', 'North Kivu Province', reports.insp8,
  'On 8 September 2026, the same 13 households had been decontaminated out of 47 identified, indicating that the coverage gap had widened as the number of identified households increased.');
revise(207, 'security_access', 'Ituri Province', reports.insp7,
  'Insecurity continued to prevent commissioning of the Avakubi point of control on 7 September 2026.');
revise(207, 'security_access', 'Ituri Province', reports.insp8,
  'The Avakubi point of control remained blocked by insecurity on 8 September 2026.');
revise(210, 'health_system', 'Ituri Province', reports.insp7,
  'On 7 September 2026, non-payment-related strikes also affected the Nzebi, Galay, Pluto and Bey points of control, disrupting their operations.');

// Two distinct new factors identified in the newly screened reports.
summary.push({
  source: ['AfroWHO'],
  report_history: [{ ...reports.who }],
  category: 'health_system',
  location: 'Democratic Republic of the Congo',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'During 31 August–6 September 2026, all validated suspected cases were investigated, but only 53.2% were isolated and transferred to treatment centres, revealing a substantial gap between detection and referral or isolation.'
});
stats.added += 1;
summary.push({
  source: ['INSP'],
  report_history: [{ ...reports.insp7 }],
  category: 'community_behavior',
  location: 'Mangobo Health Zone',
  starting_date: '2026-09-07',
  end_date: null,
  context_description: 'In Bethsaïda health area, rumours that the response is an “Ebola business” preceded an attack on response teams; in Matete health area, 11 contacts refused follow-up, limiting acceptance of outbreak-control activities.'
});
stats.added += 1;

for (const report of Object.values(reports)) {
  if (!screened.some(x => x.file_name === report.file_name)) {
    screened.push({ source: report.source, date_of_screening: '2026-09-09', file_name: report.file_name });
    stats.screened += 1;
  }
}

function atomicWrite(path, data) {
  const temporary = `${path}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(data, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, path);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify(stats));
