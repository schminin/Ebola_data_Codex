import fs from 'node:fs';
import path from 'node:path';

const base = '/work/data/context-summaries';
const contextPath = path.join(base, 'context_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const context = JSON.parse(fs.readFileSync(contextPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));

const historiesAdded = [];
let addedSource = 0;
let revised = 0;
let newEntries = 0;

function history(source, date_report, file_name) {
  return { source, date_report, file_name };
}

function update(index, { source, date_report, file_name, description, starting_date }) {
  const entry = context[index];
  if (!entry) throw new Error(`Missing context entry ${index}`);
  let changed = false;
  if (source && !entry.source.includes(source)) {
    entry.source.push(source);
    addedSource++;
    changed = true;
  }
  if (description && entry.context_description !== description) {
    entry.context_description = description;
    revised++;
    changed = true;
  }
  if (starting_date && entry.starting_date !== starting_date) {
    entry.starting_date = starting_date;
    revised++;
    changed = true;
  }
  if (changed && !entry.report_history.some((h) => h.file_name === file_name)) {
    entry.report_history.push(history(source, date_report, file_name));
    historiesAdded.push({ index, file_name });
  }
}

function add(entry) {
  context.push(entry);
  newEntries++;
}

update(37, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[37].context_description + ' On 30 August 2026, INSP recorded 20 further refusals of isolation in Ituri, showing that reluctance to accept care persisted.'
});

update(150, {
  source: 'INSP', date_report: '2026-08-30', file_name: '2026-08-29_INSP_report.pdf',
  description: context[150].context_description + ' On 29 August, point-of-entry/control reporting completeness was only 64% (7 of 11 reports), continuing to limit surveillance visibility.'
});
update(150, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[150].context_description + ' On 30 August, completeness fell further to 36% (4 of 11 reports); six points of control did not report and Doko point of entry did not operate at weekends.'
});

update(152, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[152].context_description + ' On 30 August, INSP still reported limited treatment-centre capacity and no standards-compliant treatment centre at Bafwasende, alongside insufficient PPE at essential-service facilities and the broken Makiso-Kisangani general-referral-hospital incinerator.'
});

update(181, {
  source: 'INSP', date_report: '2026-08-30', file_name: '2026-08-29_INSP_report.pdf',
  description: context[181].context_description + ' On 29 August, national follow-up was again below threshold at 82.4%; it was particularly weak in Tshopo (44.0%), Haut-Uele (57.4%) and Bas-Uele (62.6%), with the Bas-Uele and Haut-Uele deficits still attributed to insufficient dedicated teams.'
});
update(181, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[181].context_description + ' On 30 August, national follow-up recovered to 86.3%, but remained low in Haut-Uele (68.5%), Bas-Uele (63.3%) and North Kivu (84.8%); INSP continued to attribute the first two shortfalls to insufficient dedicated teams.'
});

update(191, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[191].context_description + ' On 30 August 2026, overall North Kivu treatment-bed occupancy rose to 128.2% (282 patients for 220 beds), further worsening the strain.'
});

update(195, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[195].context_description + ' On 30 August, Bas-Uele also reported stockouts of alcohol-based hand gel, single-use gowns, handwashing devices and reusable aprons.'
});

update(197, {
  source: 'AfricaCDC', date_report: '2026-08-26', file_name: '2026-08-25_bundibugyo_sitrep.pdf',
  description: context[197].context_description
});
update(197, {
  source: 'INSP', date_report: '2026-08-31', file_name: '2026-08-30_INSP_report.pdf',
  description: context[197].context_description + ' On 30 August 2026, Bambu (confirmed patients) and Nizi, Kigonze and Lolwa (suspected patients) were reported saturated.'
});

update(198, {
  source: 'AfricaCDC', date_report: '2026-08-27', file_name: '2026-08-26_bundibugyo_sitrep.pdf',
  description: 'Insecurity persisted around burial areas in North Kivu, and the road to the Bundji cemetery remained impassable, constraining access for safe burials in Beni Health Zone.'
});

update(200, {
  source: 'AfricaCDC', date_report: '2026-08-26', file_name: '2026-08-25_bundibugyo_sitrep.pdf',
  description: context[200].context_description
});

update(203, {
  source: 'AfricaCDC', date_report: '2026-08-27', file_name: '2026-08-26_bundibugyo_sitrep.pdf',
  starting_date: '2026-08-26',
  description: context[203].context_description
});

add({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-30', '2026-08-29_INSP_report.pdf')],
  category: 'community_behavior',
  location: 'Isiro Health Zone',
  starting_date: '2026-08-29',
  end_date: null,
  context_description: 'A person with a validated alert at the Magambe point of control refused transfer to the transit centre, weakening containment in Isiro Health Zone.'
});

add({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-30', '2026-08-29_INSP_report.pdf'), history('INSP', '2026-08-31', '2026-08-30_INSP_report.pdf')],
  category: 'surveillance_data_quality',
  location: 'Bas-Uele Province',
  starting_date: '2026-08-29',
  end_date: null,
  context_description: 'Point-of-entry/control reporting completeness was only 45% on 29 August and 55% on 30 August, limiting visibility of surveillance performance in Bas-Uele.'
});

add({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-31', '2026-08-30_INSP_report.pdf')],
  category: 'security_access',
  location: 'Ituri Province',
  starting_date: '2026-08-30',
  end_date: null,
  context_description: 'The Avakubi point of control remained non-functional for security reasons, constraining response access and surveillance in Ituri.'
});

add({
  source: ['INSP'],
  report_history: [history('INSP', '2026-08-31', '2026-08-30_INSP_report.pdf')],
  category: 'health_system',
  location: 'Ituri Province',
  starting_date: '2026-08-30',
  end_date: null,
  context_description: 'Ambulance availability was constrained in Ituri: 27 ambulances in six health zones lacked fuel and three were out of service, limiting referral capacity.'
});

const files = [
  ['AfricaCDC', '2026-08-25_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-26_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-27_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-28_bundibugyo_sitrep.pdf'],
  ['INSP', '2026-08-29_INSP_report.pdf'],
  ['INSP', '2026-08-30_INSP_report.pdf']
];
for (const [source, file_name] of files) {
  if (screened.some((r) => r.file_name === file_name)) throw new Error(`Already screened: ${file_name}`);
  screened.push({ source, date_of_screening: '2026-09-01', file_name });
}

function atomicWrite(target, value) {
  const temp = `${target}.tmp-${process.pid}`;
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temp, target);
}
atomicWrite(contextPath, context);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ newEntries, addedSource, revised, historiesAdded: historiesAdded.length, contextLength: context.length, screenedLength: screened.length }, null, 2));
