const fs = require('fs');
const path = require('path');

const base = '/work/data/context-summaries';
const summaryPath = path.join(base, 'context_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Top-level JSON value is not an array');

const reports = {
  d05: { source: 'INSP', date_report: '2026-08-06', file_name: '2026-08-05_INSP_report.pdf' },
  d06: { source: 'INSP', date_report: '2026-08-07', file_name: '2026-08-06_INSP_report.pdf' },
  d07: { source: 'INSP', date_report: '2026-08-08', file_name: '2026-08-07_INSP_report.pdf' },
};

let revisedEntries = new Set();
let historiesExisting = 0;

function appendHistory(index, ...items) {
  const record = summary[index];
  for (const item of items) {
    if (!record.report_history.some(h => h.file_name === item.file_name)) {
      record.report_history.push({ ...item });
      historiesExisting++;
    }
  }
}

function revise(index, description, ...items) {
  summary[index].context_description = description;
  revisedEntries.add(index);
  appendHistory(index, ...items);
}

revise(3,
  'Confirmed and suspected patients have refused, fled or escaped isolation or referral in facilities across Ituri, North Kivu, South Kivu, Haut-Uélé and Tshopo; reports linked some departures to community pressure, inadequate treatment-centre standards or nutritional support, undermining isolation and increasing community-transmission and mistrust risks. On 5 August, Tshopo reported another patient escape.',
  reports.d05);

revise(5,
  'Persistent armed-group activity, including CODECO and ADF activity, restricts humanitarian access and response operations in Ituri and North Kivu; insecurity continues to impede alert investigation, surveillance, referrals, burials, IPC, case management and logistics. On 6 August, North Kivu again reported that armed-group presence limited humanitarian access.',
  reports.d05, reports.d06);

revise(14,
  'Epidemiological and operational data remain provisional and subject to revision through laboratory investigation, reclassification, retrospective allocation, harmonization and batch reporting. INSP continued to caution on 5 August that recent fluctuations reflected reporting delays and progressive consolidation. Reports through 7 August also described incomplete reporting across operational pillars and health zones as limiting exhaustive data flow and rapid decision-making.',
  reports.d05, reports.d06, reports.d07);

revise(16,
  'Contact follow-up remained suboptimal nationally, although it improved from 77.7% on 5 August to 83.4% on 7 August. The latest report identified particularly weak performance in Haut-Uélé (50.1%) and North Kivu (77.1%), versus 88.8% in Ituri, leaving transmission chains at risk of remaining undetected.',
  reports.d05, reports.d06, reports.d07);

revise(18,
  'Local diagnostic capacity and laboratory reporting remained insufficient, limiting real-time biological surveillance. Proximity laboratories were still being installed in Rwampara, Fataki, Bambu-mine, Boga and Mambasa, while Haut-Uélé testing had not been decentralized to health-zone level. By 7 August, North Kivu laboratory results remained incompletely reported and Tshopo transmitted no laboratory data.',
  reports.d05, reports.d06, reports.d07);

revise(20,
  'Deaths continued to occur predominantly before access to designated treatment centres, indicating persistent delays in detection, referral, isolation and specialized care. WHO reported that 55.4% of confirmed deaths through 2 August occurred outside treatment facilities, with a median of eight days from symptom onset to death and almost half of deaths within the first week of illness. On 5 August, 67.3% of that day\'s confirmed deaths occurred in the community.',
  reports.d05);

revise(21,
  'Treatment and transit capacity remained uneven and insufficient at facility level in Ituri and North Kivu. On 7 August, Ituri reported overall occupancy of 69.2%, with the Rwampara, ISTM and Nizi treatment centres saturated; extensions at Bambu, Nizi and Logo were requested to relieve capacity pressure.',
  reports.d05, reports.d07);

revise(23,
  'Persistent shortages of IPC inputs—including PPE, chlorine, water, household/base kits and hygiene supplies—limit safe operations and contribute to a high risk of healthcare-associated infection. On 5 August, only 54 of 95 case households in Ituri had been decontaminated within 48 hours because of insufficient teams, PPE and replacement kits. On 7 August, Haut-Uélé control points also reported shortages of inputs, PPE and water.',
  reports.d05, reports.d07);

revise(25,
  'Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On 7 August, four of 29 ambulances in Ituri remained unavailable and seven North Kivu health zones had no ambulance; the report explicitly linked these referral gaps, together with treatment-centre saturation, to delayed access to care and isolation.',
  reports.d05, reports.d06, reports.d07);

summary[27].location = 'Ituri, North Kivu, Tshopo and South Kivu provinces';
revise(27,
  'Non-payment and demotivation continued to disrupt response-provider work across Ituri, North Kivu, Tshopo and South Kivu. On 5 August, hygienists at Bunia\'s CME treatment centre had only tentatively resumed work after a strike that interrupted admissions, a psychosocial-care strike was announced in Beni, and demotivation was reported in Tshopo and South Kivu. On 7 August, North Kivu actors remained demotivated after more than two months without payment, threatening continuity of response activities.',
  reports.d05, reports.d06, reports.d07);

revise(30,
  'Funding remained severely inadequate. WHO reported a 72% operational funding gap on 5 July, while the broader interagency regional requirement was estimated at US$517 million and announced pledges had not yet translated into operational resources. INSP reported on 5 August that financial resources remained insufficient and that some partner commitments in North Kivu were not being honoured, limiting implementation across response pillars.',
  reports.d05);

revise(42,
  'Health facilities and high-risk settings in Tshopo continued to have severe IPC and waste-management gaps. As of 6 August, only one of 81 assessed facilities exceeded the 80% IPC threshold, 31 scored below 50%, 23% had received IPC kits and 6% had a one-way triage circuit, indicating that readiness remained very limited.',
  reports.d05, reports.d06);

revise(44,
  'Timely alert and suspect investigation remained suboptimal and inconsistently reported. The 6 August report said 93.8% of alerts were verified within 24 hours but separately characterized the alert-investigation rate as 27.8%. On 7 August, only 68.8% of validated suspects had been investigated; INSP said this weak performance compromised early detection and interruption of transmission.',
  reports.d05, reports.d06, reports.d07);

revise(45,
  'Severe facility-level IPC gaps persisted in North Kivu. On 5 August, all three newly assessed personnel exposures were classified high risk and assessed facility scores in Beni and Butembo were only 25.8% and 32.3%. On 7 August, IPC reporting covered only five of 11 health zones and Katwa scored 29%, indicating continued risk of healthcare-associated infection.',
  reports.d05, reports.d07);

revise(50,
  'Treatment capacity, staffing and equipment remained strained in Haut-Uélé. After Wamba reported 125% occupancy for confirmed patients and Boma Mangbetu lacked personnel, Isiro\'s treatment centre was reported insufficiently equipped, including gaps in equipment, water and electricity. On 7 August, no treatment centre meeting standards was available in any of the province\'s six affected health zones.',
  reports.d07);

revise(51,
  'Tshopo\'s surveillance picture remained partial. Reports through 7 August documented missing alert, contact-tracing, points-of-entry, laboratory and IPC/burial data; the 7 August report stated that Tshopo transmitted no laboratory or IPC/burial data, preventing real-time assessment of transmission and response performance.',
  reports.d06, reports.d07);

revise(53,
  'Ebola-denial misinformation persisted in Tshopo. In addition to a religious leader in Kisangani spreading messages that Ebola did not exist, feedback collected in Kabondo on 5 August included claims that the disease was fabricated and that responders created cases for money; the report also noted fear among young people close to a recent patient.',
  reports.d05);

revise(55,
  'Burial-pillar reporting completeness in Ituri remained low and continued to limit the completeness of community-death ascertainment. After reaching only 46.8% on 4 August, reporting covered just 10 of 29 health zones (34%) on 7 August.',
  reports.d07);

const newRecords = [
  {
    source: ['INSP'],
    report_history: [{ ...reports.d07 }],
    category: 'community_behavior',
    location: 'Haut-Uélé Province',
    starting_date: '2026-08-07',
    end_date: null,
    context_description: 'Ebola denial, opposition to a safe and dignified burial in Isiro and repeated expectations about vaccine availability persisted in Haut-Uélé, conditions INSP said could reduce community adherence to the response.'
  },
  {
    source: ['INSP'],
    report_history: [{ ...reports.d07 }],
    category: 'security_access',
    location: 'North Kivu Province',
    starting_date: '2026-08-07',
    end_date: null,
    context_description: 'At the Mukulia point of control, provincial deputies assaulted response providers and security personnel, while materials were taken from the Vulindi point of control; INSP said persistent insecurity and incidents involving political authorities limited access and continuity of response operations.'
  }
];
summary.push(...newRecords);

for (const item of Object.values(reports)) {
  if (!screened.some(r => r.file_name === item.file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-10', file_name: item.file_name });
  }
}

function atomicWrite(target, value) {
  const temp = path.join(base, `.${path.basename(target)}.${process.pid}.tmp`);
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', { encoding: 'utf8', mode: 0o644 });
  fs.renameSync(temp, target);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);

process.stdout.write(JSON.stringify({
  new_factor_entries: newRecords.length,
  revised_entries: revisedEntries.size,
  report_history_appended_existing: historiesExisting,
  final_summary_count: summary.length,
  final_screened_count: screened.length
}, null, 2) + '\n');
