const fs = require('fs');
const path = require('path');

const base = '/work/data/context-summaries';
const contextPath = path.join(base, 'context_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');

function loadArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} must contain a JSON array`);
  return value;
}

function atomicallyWrite(file, value) {
  const temporary = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temporary, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temporary, file);
}

const context = loadArray(contextPath);
const screened = loadArray(screenedPath);

const reports = {
  r26: { source: 'INSP', date_report: '2026-08-27', file_name: '2026-08-26_INSP_report.pdf' },
  r27: { source: 'INSP', date_report: '2026-08-28', file_name: '2026-08-27_INSP_report.pdf' }
};

function addHistory(entry, report) {
  if (!entry.source.includes(report.source)) entry.source.push(report.source);
  if (!entry.report_history.some(item => item.file_name === report.file_name)) {
    entry.report_history.push(report);
  }
}

function requireEntry(index, category, location) {
  const entry = context[index];
  if (!entry || entry.category !== category || entry.location !== location) {
    throw new Error(`Unexpected context entry at index ${index}`);
  }
  return entry;
}

// Continuing security constraint at the Avakubi point of control.
{
  const entry = requireEntry(138, 'security_access', 'Ituri Province');
  entry.context_description += ' As of 26 August 2026, the Avakubi point of control remained non-functional for security reasons.';
  addHistory(entry, reports.r26);
}

// Haut-Uele point-of-entry/control reporting improved from the previous day but remained low.
{
  const entry = requireEntry(150, 'surveillance_data_quality', 'Haut-Uele Province');
  entry.context_description += ' On 27 August 2026, point-of-entry/control reporting completeness was still low at 72.7% (8 of 11 reports), limiting surveillance visibility.';
  addHistory(entry, reports.r27);
}

// Tshopo point-of-entry/control reporting and activation remained inconsistent.
{
  const entry = requireEntry(156, 'surveillance_data_quality', 'Tshopo Province');
  entry.context_description += ' On 26 August, only 7 of 20 points of entry/control were active, although reporting completeness was 85.7%; on 27 August, completeness fell to 71.4% (5 of 7 reports), leaving point-of-entry surveillance partly unobserved.';
  addHistory(entry, reports.r26);
  addHistory(entry, reports.r27);
}

// National contact-follow-up performance remained unstable, with persistent provincial gaps.
{
  const entry = requireEntry(181, 'surveillance_data_quality', 'Democratic Republic of the Congo');
  entry.context_description += ' On 26 August 2026, national contact follow-up was 82.3%, below the 85% threshold, with low performance in Haut-Uele (61.0%), Bas-Uele (56.2%) and North Kivu (80.5%); INSP again attributes the Bas-Uele and Haut-Uele shortfalls to insufficient dedicated teams. On 27 August, national follow-up rose to 87.3%, above threshold, but remained low in Bas-Uele (60.4%) and North Kivu and Haut-Uele (both 84.0%); insufficient dedicated teams continued to constrain Bas-Uele.';
  addHistory(entry, reports.r26);
  addHistory(entry, reports.r27);
}

// North Kivu treatment capacity worsened further.
{
  const entry = requireEntry(191, 'health_system', 'North Kivu Province');
  entry.context_description += ' On 26 August 2026, overall occupancy rose to 103.9% and suspected-patient beds were further over capacity (175 patients for 142 beds). On 27 August, overall occupancy rose again to 105.5%; suspected-patient capacity remained exceeded.';
  addHistory(entry, reports.r26);
  addHistory(entry, reports.r27);
}

// Kigonze's suspected-patient capacity was again saturated.
{
  const entry = requireEntry(197, 'health_system', 'Ituri Province');
  entry.context_description += ' On 26 August 2026, the Bambu CTE for confirmed patients and the Kigonze centre for suspected patients were saturated.';
  addHistory(entry, reports.r26);
}

context.push({
  source: ['INSP'],
  report_history: [reports.r26],
  category: 'health_system',
  location: 'North Kivu Province',
  starting_date: '2026-08-26',
  end_date: null,
  context_description: 'No decontamination of locations where confirmed cases had stayed was carried out, and decontamination teams were absent in newly affected health zones, limiting infection-prevention capacity.'
});

context.push({
  source: ['INSP'],
  report_history: [reports.r27],
  category: 'community_behavior',
  location: 'Haut-Uele Province',
  starting_date: '2026-08-27',
  end_date: null,
  context_description: 'Some travellers at points of entry/control refused screening and handwashing, weakening adherence to outbreak-control measures.'
});

for (const report of Object.values(reports)) {
  if (!screened.some(item => item.file_name === report.file_name)) {
    screened.push({ source: report.source, date_of_screening: '2026-08-29', file_name: report.file_name });
  }
}

atomicallyWrite(contextPath, context);
atomicallyWrite(screenedPath, screened);
