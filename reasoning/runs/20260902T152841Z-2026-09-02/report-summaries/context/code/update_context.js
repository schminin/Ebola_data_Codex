const fs = require('fs');
const path = require('path');

const base = '/work/data/context-summaries';
const summaryPath = path.join(base, 'context_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');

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
const report = {
  source: 'INSP',
  date_report: '2026-09-01',
  file_name: '2026-08-31_INSP_report.pdf'
};

function update(index, addition) {
  const entry = summary[index];
  if (!entry) throw new Error(`Missing summary entry at index ${index}`);
  if (!entry.context_description.includes(addition)) {
    entry.context_description += addition;
  }
  if (!entry.source.includes(report.source)) entry.source.push(report.source);
  if (!entry.report_history.some((item) => item.file_name === report.file_name)) {
    entry.report_history.push({ ...report });
  }
}

update(181, ' On 31 August 2026, national contact follow-up improved to 88.0%, above the 85% threshold, but Bas-Uele remained weak because of insufficient dedicated teams.');
update(156, ' On 31 August 2026, point-of-entry/control reporting completeness fell to 41% (7/17), leaving Tshopo point-of-entry surveillance partly unobserved.');
update(191, ' On 31 August 2026, overall North Kivu treatment-bed occupancy rose further to 128.6% (283 patients for 220 beds), worsening the capacity strain.');
update(96, ' On 31 August 2026, community resistance in Ituri included 20 refusals of isolation, nine bodies left unswabbed because of resistance, and resistance in Bambu, Fataki and Mandima.');
update(37, ' On 31 August 2026, two further escapes were recorded in Rwampara and Nizi, including one detainee left without a guard.');
update(176, ' On 31 August 2026, resistance around bodies persisted in Haut-Uele, where 10 of 24 health areas were mapped as areas of resistance.');
update(202, ' On 31 August 2026, Magambe point of control in Haut-Uele reported a high rate of refusals of screening and handwashing.');

function add(entry) {
  summary.push({
    source: ['INSP'],
    report_history: [{ ...report }],
    ...entry
  });
}

add({
  category: 'health_system',
  location: 'Ituri Province',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'Insufficient decontamination teams in Fataki, Mangala and Nizi Health Zones constrained infection-prevention capacity on 31 August 2026.'
});
add({
  category: 'health_system',
  location: 'Ituri Province',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'The Nzebi, Frigo and Galay points of control were on strike because personnel had not been paid, disrupting point-of-control operations in Ituri on 31 August 2026.'
});
add({
  category: 'security_access',
  location: 'Ituri Province',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'The Pont Ituri point of control remained non-functional for security reasons on 31 August 2026, constraining response access and surveillance in Ituri.'
});
add({
  category: 'security_access',
  location: 'Ituri Province',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'Permanent security at the Mudzibala point of control was insufficient because uniformed personnel were not engaged, weakening site security on 31 August 2026.'
});
add({
  category: 'health_system',
  location: 'South Kivu Province',
  starting_date: '2026-08-31',
  end_date: null,
  context_description: 'Kavimvira, Kalundu Port SNCC and Baraka points of entry lacked isolation facilities on 31 August 2026, limiting their capacity to manage suspect travellers safely.'
});

const screeningRecords = [
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-29_bundibugyo_sitrep.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-08-30_bundibugyo_sitrep.pdf' },
  { source: 'INSP', date_of_screening: '2026-09-02', file_name: '2026-08-31_INSP_report.pdf' },
  { source: 'AfricaCDC', date_of_screening: '2026-09-02', file_name: '2026-09-01_bundibugyo_sitrep.pdf' }
];
for (const item of screeningRecords) {
  if (!screened.some((existing) => existing.file_name === item.file_name)) screened.push(item);
}

atomicWrite(summaryPath, summary);
atomicWrite(screenedPath, screened);
