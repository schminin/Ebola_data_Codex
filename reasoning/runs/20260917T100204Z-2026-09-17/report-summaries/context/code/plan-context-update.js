const fs = require('fs');

const summaryPath = '/work/data/context-summaries/context_summary.json';
const screenedPath = '/work/data/context-summaries/screened_reports.json';
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

function history(date_report, file_name, source = 'INSP') {
  return { source, date_report, file_name };
}

function update(index, suffix, histories) {
  const item = summary[index];
  if (!item) throw new Error(`Missing summary entry ${index}`);
  item.context_description += suffix;
  for (const entry of histories) {
    if (!item.report_history.some((h) => h.file_name === entry.file_name)) {
      item.report_history.push(entry);
    }
  }
}

const insp14 = '2026-09-14_INSP_report.pdf';
const insp15 = '2026-09-15_INSP_report.pdf';

update(181,
  ' National contact follow-up improved to 89.3% on 14 September 2026, but fell to 87.4% on 15 September; it remained below target in Sud Ubangi (41.0%), Bas-Uele (78.5% then 67.9%), Tshopo (79.3% then 75.5%) and Haut-Uele (83.1% then 81.1%).',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(150,
  ' On 14 September 2026, contact follow-up in Haut-Uele improved to 83.1% but remained below the 85% threshold; it fell to 81.1% on 15 September. Point-of-entry/control reporting remained incomplete at 63.6% (7 of 11 reports) on both days because Dusu, Apodo, Aungba and Gossamu lacked connectivity.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(156,
  ' On 14 September 2026, point-of-entry/control reporting completeness in Tshopo fell to 44.4% (8 of 18 reports); by 15 September it had recovered to 60.0% (18 of 30), but only 18 of 30 planned sites were active. On 15 September, a body at Horizon Medical Centre in Makiso-Kisangani was not swabbed because no sampling team was mobilised, leaving the death untested.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(206,
  ' On 15 September 2026, only 14 of 41 Bas-Uele points of control and reinforced points of entry (34.1%) were active; sites also lacked trained health personnel and faced mobility and connectivity problems, further limiting surveillance capacity.',
  [history('2026-09-16', insp15)]);

update(214,
  ' On 14 September 2026, Bas-Uele contact follow-up was 78.5% (146 of 186 contacts); it fell to 67.9% (169 of 249) on 15 September, remaining below the 85% threshold.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(191,
  ' On 14 September 2026, North Kivu treatment occupancy reached 152.6%, with 45% of hospitalised patients managed outside designated treatment centres and no beds available in Butembo or Katwa. On 15 September, occupancy eased to 94.7% but remained near saturation; 42.1% of hospitalised patients were still outside designated structures and no beds were available in Butembo or Katwa.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(209,
  ' On 14 September 2026, only 21 of 57 expected infection-prevention rings (36.8%) were opened; Nizi decontamination teams were on strike over non-payment, and Lita lacked PPE. On 15 September, ring opening remained low (26 of 42, 61.9%), shortages of decontamination teams persisted in Komanda and Mangala, and Lita still lacked PPE.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(232,
  ' On 14 September 2026, a validated intercepted body at the Uguro point of control in Mahagi Health Zone was not swabbed. On 15 September, ten bodies in Fataki and Mandima Health Zones were not swabbed because of insufficient inputs and teams and because families refused, limiting death ascertainment.',
  [history('2026-09-15', insp14), history('2026-09-16', insp15)]);

update(166,
  ' On 14 September 2026, among 13 highly exposed frontline personnel at Bafwandambo Health Centre, only one had accepted vaccination and the others had refused, indicating limited acceptance of this response measure.',
  [history('2026-09-15', insp14)]);

update(176,
  ' On 15 September 2026, one safe and dignified burial in Haut-Uele could not be performed because of community resistance.',
  [history('2026-09-16', insp15)]);

update(216,
  ' On 15 September 2026, most essential-service facilities in Bafwasende remained without PPE, sustaining the infection-prevention capacity gap.',
  [history('2026-09-16', insp15)]);

summary.push({
  source: ['AfricaCDC'],
  report_history: [history('2026-09-10', '2026-09-09_bundibugyo_sitrep.pdf', 'AfricaCDC')],
  category: 'risk_assessment',
  location: 'South Ubangi Province',
  starting_date: '2026-09-07',
  end_date: null,
  context_description: 'Africa CDC assessed the epidemiological risk as High after a traveller used public river transport and stayed in multiple high-transmission provinces; local response capacity also lacked sampling kits and faced difficulty tracing all contacts from the river journey.'
});

summary.push({
  source: ['INSP'],
  report_history: [history('2026-09-15', insp14)],
  category: 'community_behavior',
  location: 'Rwampara Health Zone',
  starting_date: '2026-09-14',
  end_date: null,
  context_description: 'At the Dele point of control, a person whose alert was validated refused transfer, limiting isolation and containment in Rwampara Health Zone.'
});

summary.push({
  source: ['INSP'],
  report_history: [history('2026-09-15', insp14)],
  category: 'health_system',
  location: 'North Kivu Province',
  starting_date: '2026-09-14',
  end_date: null,
  context_description: 'The North Kivu IPC/WASH workforce faced an incentive-roster mismatch: 86.6% of pillar members were not aligned on the INSP motivation list, constraining the availability and motivation of infection-prevention personnel.'
});

const newScreens = [
  { source: 'AfricaCDC', date_of_screening: '2026-09-17', file_name: '2026-09-09_bundibugyo_sitrep.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-17', file_name: '2026-09-13_bundibugyo_sitrep.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-17', file_name: insp14 },
  { source: 'INSP', date_of_screening: '2026-09-17', file_name: insp15 }
];
for (const entry of newScreens) {
  if (!screened.some((s) => s.file_name === entry.file_name)) screened.push(entry);
}

fs.writeFileSync('/work/tmp/context_summary.new.json', JSON.stringify(summary, null, 2) + '\n');
fs.writeFileSync('/work/tmp/screened_reports.new.json', JSON.stringify(screened, null, 2) + '\n');
