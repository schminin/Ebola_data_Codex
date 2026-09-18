import fs from 'node:fs';

const contextPath = '/work/data/context-summaries/context_summary.json';
const screenedPath = '/work/data/context-summaries/screened_reports.json';
const report = { source: 'INSP', date_report: '2026-08-26', file_name: '2026-08-25_INSP_report.pdf' };
const context = JSON.parse(fs.readFileSync(contextPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const additions = new Map([
  [60, ' On 25 August 2026, two safe-and-dignified-burial team members were assaulted in the Makabo health area of Rwampara Health Zone.'],
  [96, ' On 25 August 2026, further refusals in Ituri affected specimen collection at Nia-Nia, post-mortem swabbing at Alimasi and contact listing at Kilo Etat.'],
  [100, ' On 25 August 2026, refusal of a body bag at Kalunguta caused a post-mortem swabbing failure.'],
  [150, ' On 25 August 2026, Haut-Uele did not report contact-follow-up data, and reporting from its points of entry/control was only 54.5% (6 of 11 reports), continuing limits on interpretation of surveillance performance.'],
  [165, ' On 25 August 2026, response teams were assaulted at Isiro and Pawa, indicating a continuing access and security risk for operations in Haut-Uele.'],
  [181, ' On 25 August 2026, national contact follow-up was 84.6%, below the 85% threshold; it was low in North Kivu (80.6%) and Bas-Uele (48.2%), with the Bas-Uele shortfall attributed to insufficient dedicated teams, while Haut-Uele data were not reported.'],
  [183, ' On 25 August 2026, five Haut-Uele points of control (Dusu, Apodo, Aungba, PK6 Niangara and Gossamu) were non-functional because unpaid providers were on strike; the report describes continuing actor demotivation from non-payment.'],
  [191, ' On 25 August 2026, North Kivu reported 94.2% overall treatment-bed occupancy and suspected-patient beds over capacity (163 patients for 142 beds).'],
  [196, ' On 25 August 2026, Wamba treatment centre was also over capacity for suspected-patient beds.'],
  [197, ' On 25 August 2026, the Bambu treatment centre for confirmed patients and the Kilo treatment centre for suspected patients remained saturated.']
]);

for (const [index, text] of additions) {
  const entry = context[index];
  if (!entry) throw new Error(`Missing context entry ${index}`);
  if (!entry.context_description.includes(text.trim())) entry.context_description += text;
  if (!entry.source.includes(report.source)) entry.source.push(report.source);
  if (!entry.report_history.some((h) => h.file_name === report.file_name)) entry.report_history.push(report);
}

context.push({
  source: ['INSP'],
  report_history: [report],
  category: 'health_system',
  location: 'Haut-Uele Province',
  starting_date: '2026-08-25',
  end_date: null,
  context_description: 'Psychosocial support in Haut-Uele covered only two of six affected health zones (33.3%) because there were too few psychosocial workers.'
});
context.push({
  source: ['INSP'],
  report_history: [report],
  category: 'security_access',
  location: 'Komanda Health Zone',
  starting_date: '2026-08-25',
  end_date: null,
  context_description: 'Insecurity prevented the swabbing of an intercepted body at the Mangina point of control, leaving a potential community death untested in Komanda Health Zone.'
});

if (!screened.some((r) => r.file_name === report.file_name)) {
  screened.push({ source: 'INSP', date_of_screening: '2026-08-28', file_name: report.file_name });
}

fs.writeFileSync('/work/tmp/context_summary.new.json', JSON.stringify(context, null, 2) + '\n');
fs.writeFileSync('/work/tmp/screened_reports.new.json', JSON.stringify(screened, null, 2) + '\n');
