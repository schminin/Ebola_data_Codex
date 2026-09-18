const fs = require('fs');
const path = require('path');

const root = '/work';
const summaryPath = path.join(root, 'data/context-summaries/context_summary.json');
const screenedPath = path.join(root, 'data/context-summaries/screened_reports.json');

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}
function atomicWrite(file, value) {
  const tmp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(tmp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(tmp, file);
}
function history(date_report, file_name) {
  return { source: 'INSP', date_report, file_name };
}

const summary = readArray(summaryPath);
const screened = readArray(screenedPath);
const stats = { newEntries: 0, sourceUpdates: 0, revisedUpdates: 0, historiesToExisting: 0 };

function update(index, description, histories, options = {}) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing expected summary entry at index ${index}`);
  if (description !== null && !entry.context_description.includes(description)) {
    entry.context_description = `${entry.context_description} ${description}`;
    stats.revisedUpdates += 1;
  }
  if (options.end_date !== undefined && entry.end_date !== options.end_date) {
    entry.end_date = options.end_date;
    if (description === null) stats.revisedUpdates += 1;
  }
  if (options.addSource && !entry.source.includes(options.addSource)) {
    entry.source.push(options.addSource);
    stats.sourceUpdates += 1;
  }
  for (const item of histories) {
    if (!entry.report_history.some((existing) => existing.file_name === item.file_name)) {
      entry.report_history.push(item);
      stats.historiesToExisting += 1;
    }
  }
}

const h12 = history('2026-08-13', '2026-08-12_INSP_report.pdf');
const h13 = history('2026-08-14', '2026-08-13_INSP_report.pdf');

update(181,
  'Weak alert notification and incomplete listing and follow-up of contacts around confirmed cases remain national surveillance constraints. INSP reported 84.2% contact follow-up on 12 August 2026, with Haut-Uele lower at 69.7%, and 82.6% nationally on 13 August, below the 85% threshold; Haut-Uele remained at 69.7%. Africa CDC had already warned that the headline follow-up rate covered only currently listed contacts, estimating actual coverage at 12-18% because contact listing was incomplete.',
  [h12, h13]);

update(156,
  'Alert detection, investigation and point-of-entry/control reporting in Tshopo remain erratic, limiting a reliable epidemiological picture. On 12 August 2026 only 7 of 20 priority points of control (35%) were active and reporting completeness was 51%; the 13 August report still carried Tshopo point-of-control data dated 12 August, confirming a reporting lag.',
  [h12, h13]);

update(62,
  'Treatment capacity in Ituri remains unevenly strained despite provincial bed availability. On 12 August 2026 the Bambu and Nizi treatment centres were saturated for confirmed cases; on 13 August Bambu was at 186% and Nizi at 200% occupancy for confirmed cases, while Aru, Kilo and Kigonze were saturated for suspected cases. INSP states that this, together with three broken ambulances, limits rapid referral, isolation and access to care.',
  [h12, h13]);

update(163,
  'Treatment capacity in Haut-Uele remains inadequate and uneven: all six affected health zones still lack a standard Ebola treatment centre. On 12 August 2026, 53 patients occupied 78 installed beds (67.9%), with Boma Mangbetu and Isiro exceeding capacity; on 13 August the Wamba temporary isolation centre was also above capacity. The province needs ten additional ambulances, further limiting referral and isolation capacity.',
  [h12, h13]);

update(183,
  'Response capacity in Haut-Uele remains constrained by unpaid providers, inadequate transport for supervision and stockouts of essential inputs. On 12 August 2026 all active points of entry/control lacked inputs and personal protective equipment; on 13 August INSP reported stockouts of inputs, personal protective equipment and water across all active sites, impairing their functionality.',
  [h12, h13]);

update(160,
  'Infection-prevention-and-control readiness remains critically weak across the response area, sustaining a risk of health-care-associated transmission. On 12 August 2026, incomplete reporting and partial household decontamination persisted; average facility scores were 36.5% in North Kivu, 45.2% at Polyclinique Rekapi and 12.9% at the Makiso-Kisangani military pavilion in Tshopo. On 13 August, partial decontamination in Ituri was attributed in part to a decontaminator strike and insecurity in some villages, and four Haut-Uele facilities scored below 50%.',
  [h12, h13]);

update(96,
  'Community resistance continues to obstruct response operations in Ituri. On 12 August 2026, a family linked to a community death left Mungbwalu for an unknown destination after refusing psychosocial support; young people blocked safe-burial and decontamination work in Pilipili (Mongbwalu), and resistance to safe-burial operations was reported in Mangiva (Nia-Nia). On 13 August, refusals of safe and dignified burials were reported in Rwampara, Nia-Nia, Tchomia, Komanda, Mambasa, Aru and Mandima, reducing response access and adherence.',
  [h12, h13]);

update(167,
  'Denial of Ebola persists in Tshopo and continues to impede screening. On 12 August 2026, 38 travellers (0.7%) refused screening, and on 13 August four (0.08%) refused; reported reasons included denial of the disease, fear that handwashing water would transmit infection, and fear of admission to an Ebola treatment centre.',
  [h12, h13]);

update(74,
  'Industrial action remains a response risk in Ituri. On 13 August 2026, INSP attributed part of the shortfall in household decontamination to a strike by decontamination workers, alongside insecurity in some villages.',
  [h13]);

update(100,
  'Community reluctance and mistrust persist in North Kivu. On 13 August 2026, 2,139 travellers (2.64%) refused screening, citing denial of the disease, fear of contamination from handwashing water and fear of admission to an Ebola treatment centre; 11 community incidents in Musienene Health Zone remained unresolved.',
  [h13]);

update(178,
  'Community expectations and rumours about vaccine availability remain a national adherence challenge. On 13 August 2026, INSP reported persistent rumours about vaccine availability in Hoho health area, Rwampara Health Zone, Ituri.',
  [h13]);

update(35,
  'North Kivu continues to face infection-prevention supply constraints. INSP reported stockouts of personal protective equipment in the province on 13 August 2026, alongside low treatment-centre capacity and referral constraints.',
  [h13]);

update(126,
  'Hostility and insecurity continue to constrain response access in North Kivu. On 12 August 2026, INSP reported attacks on safe-and-dignified-burial teams in burial areas; the report also noted that police assigned to the Katwa and Kitatumba treatment centres were not being supported, and on 13 August security teams still lacked sufficient transport.',
  [h12]);

update(187,
  'The suspension of Red Cross volunteers in Wamba Health Zone, Haut-Uele, which had paralysed decontamination and safe-and-dignified-burial activities, was lifted by 12 August 2026 and these activities resumed.',
  [h12], { end_date: '2026-08-12' });

update(182,
  null,
  [h12], { addSource: 'INSP' });

summary.push({
  source: ['INSP'],
  report_history: [h13],
  category: 'health_system',
  location: 'Haut-Uele Province',
  starting_date: '2026-08-13',
  end_date: null,
  context_description: 'Infection-prevention-and-control readiness is weak in Haut-Uele facilities: on 13 August 2026, four facilities scored below 50%, including Abiangama Health Centre in Pawa Health Zone at 30%, indicating continued risk of health-care-associated transmission.'
});
stats.newEntries += 1;

for (const file_name of ['2026-08-12_INSP_report.pdf', '2026-08-13_INSP_report.pdf']) {
  if (!screened.some((record) => record.file_name === file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-15', file_name });
  }
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify(stats));
