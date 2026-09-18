const fs = require('fs');
const path = require('path');

const root = '/work/data/context-summaries';
const summaryPath = path.join(root, 'context_summary.json');
const screenedPath = path.join(root, 'screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Expected JSON arrays');

const report14 = { source: 'INSP', date_report: '2026-08-15', file_name: '2026-08-14_INSP_report.pdf' };
const report15 = { source: 'INSP', date_report: '2026-08-16', file_name: '2026-08-15_INSP_report.pdf' };
const metrics = { new_entries: 0, source_updates: 0, revised_entries: 0, history_appended_existing: 0 };

function appendHistory(entry, report, existing) {
  entry.report_history ??= [];
  if (!entry.report_history.some(h => h.file_name === report.file_name)) {
    entry.report_history.push(report);
    if (existing) metrics.history_appended_existing += 1;
  }
}

function update(index, sentence, reports) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing expected entry at index ${index}`);
  let changed = false;
  entry.source ??= [];
  if (!entry.source.includes('INSP')) {
    entry.source.push('INSP');
    metrics.source_updates += 1;
    changed = true;
  }
  if (!entry.context_description.includes(sentence)) {
    entry.context_description += ` ${sentence}`;
    changed = true;
  }
  for (const report of reports) {
    const had = (entry.report_history ?? []).some(h => h.file_name === report.file_name);
    appendHistory(entry, report, true);
    if (!had) changed = true;
  }
  if (changed) metrics.revised_entries += 1;
}

function add(entry, report) {
  if (summary.some(x => x.category === entry.category && x.location === entry.location && x.context_description === entry.context_description)) {
    throw new Error('Attempted exact duplicate new entry');
  }
  summary.push({ ...entry, source: ['INSP'], report_history: [report] });
  metrics.new_entries += 1;
}

// Existing entries: append only report-specific, forecast-relevant updates.
update(4,
  'On 14-15 August, ring opening and decontamination in Ituri remained markedly incomplete, constrained by a decontaminator strike, insecurity, family refusals, untraceable addresses, insufficient decontamination teams and insufficient inputs; IPC reporting covered only 9 of 14 reporting health zones.',
  [report14, report15]);
update(9,
  'On 14-15 August, insecurity continued to restrict response access in Ituri: it impeded ring opening at Komanda and prevented a safe-and-dignified-burial operation at the Epulu/Zunguluka point of control in Mambasa Health Zone.',
  [report14, report15]);
update(56,
  'Referral capacity remained constrained on 14-15 August: four ambulances were out of service in Ituri on 14 August and two remained out of service on 15 August.',
  [report14, report15]);
update(62,
  'Treatment capacity remained locally saturated on 14-15 August: Bambu and Fataki treatment centres were saturated on 14 August; by 15 August Nizi was also saturated for confirmed patients, while suspected-patient capacity was saturated at Aru, Kilo, Logo and Kigonze.',
  [report14, report15]);
update(74,
  'The industrial-action constraint persisted in Ituri on 14-15 August: a decontaminator strike at Nizi limited infection-prevention operations, and the following report again cited the strike as a cause of incomplete decontamination.',
  [report14, report15]);
update(96,
  'Community resistance continued to obstruct infection-prevention and burial-related work on 14-15 August: in Rwampara, refusals of decontamination were linked to the belief that chlorinated water brings Ebola; family resistance also impeded activity at Kilo.',
  [report14, report15]);
update(100,
  'Community resistance and mistrust remained operational constraints on 14-15 August: North Kivu recorded screening refusals of 2.46% and then 2.78% of travellers, 14 unresolved community incidents remained concentrated in Musienene, and rumours persisted in Katwa that Ebola tablets were infected.',
  [report14, report15]);
update(126,
  'Persistent insecurity and resistance during safe-and-dignified-burial activities continued to limit response-team access in North Kivu on 14-15 August; 17 health areas were identified as problem zones.',
  [report14, report15]);
update(150,
  'Haut-Uele surveillance reporting remained incomplete on 14-15 August: contact follow-up was 61.6% and flagged as internally incomplete on 14 August, and on 15 August four health zones had not submitted data consolidated at provincial level, leaving follow-up at 61.8%.',
  [report14, report15]);
update(152,
  'Tshopo response capacity remained constrained on 15 August by severe supply and mobility gaps: head covers and surgical masks were out of stock, chlorine was far below the stated need, hand gel and protective goggles were nearly exhausted, and 178 motorcycles and seven vehicles were still missing; the Kisangani HC treatment centre had only 12 beds.',
  [report15]);
update(156,
  'Tshopo alert reporting was unavailable for the reporting period ending 14 August and the province remained non-reporting on 15 August, preventing assessment of its current alert-detection and investigation performance.',
  [report14, report15]);
update(163,
  'Haut-Uele treatment capacity remained acutely strained on 14 August: the temporary isolation centre at Wamba was operating at more than four times its capacity, while the province still lacked standard Ebola treatment centres in all six affected health zones.',
  [report14]);
update(165,
  'Health-worker safety remained an access constraint in Haut-Uele on 15 August: the nurse in charge of Apodo health area in Gombari Health Zone was assaulted.',
  [report15]);
update(176,
  'Community refusal of safe-and-dignified-burial activities persisted in Haut-Uele on 14-15 August: an EDS refusal was reported at Isiro, and at Tuluba health area a body was removed by the community and remained unswabbed.',
  [report14, report15]);
update(181,
  'National contact follow-up remained fragile: it was 83.2% on 14 August, below the 85% threshold, then 85.3% on 15 August, but North Kivu was at 79.0% and Haut-Uele at 61.8% with four health zones missing from its consolidated report.',
  [report14, report15]);

// New, distinct factors not represented by an equivalent location/category entry.
add({
  category: 'surveillance_data_quality',
  location: 'Bas-Uele Province',
  starting_date: '2026-08-14',
  end_date: null,
  context_description: 'Alert data for Bas-Uele were unavailable for the reporting period ending 14 August 2026, preventing assessment of current provincial alert detection and investigation.'
}, report14);
add({
  category: 'health_system',
  location: 'North Kivu Province',
  starting_date: '2026-08-14',
  end_date: null,
  context_description: 'Suspected-patient treatment capacity in North Kivu was near saturation on 14 August (94.3% occupied) and fully saturated on 15 August (100% occupied); only five ambulances were available, constraining isolation and referral capacity.'
}, report15);
add({
  category: 'security_access',
  location: 'Tshopo Province',
  starting_date: '2026-08-15',
  end_date: null,
  context_description: 'Insecurity was reported to be worsening at Baego in Bafwasende Health Zone on 15 August 2026, adding an access constraint to the response.'
}, report15);

for (const report of [report14, report15]) {
  if (!screened.some(x => x.file_name === report.file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-17', file_name: report.file_name });
  }
}

function atomicWrite(target, value) {
  const tmp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tmp, target);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify(metrics));
