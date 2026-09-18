const fs = require('fs');
const path = require('path');

const summaryPath = '/work/data/spread-summaries/spread_summary.json';
const screenedPath = '/work/data/spread-summaries/screened_reports.json';
const summary = JSON.parse(fs.readFileSync(summaryPath, 'utf8'));
const screened = JSON.parse(fs.readFileSync(screenedPath, 'utf8'));
if (!Array.isArray(summary) || !Array.isArray(screened)) throw new Error('Top-level JSON must be arrays');

const stats = { new_entries: 0, revised_entry_ids: new Set(), source_entry_ids: new Set(), histories_existing: 0 };
const key = (r) => [r.location, r.location_level, r.country, r.province ?? ''].join('|');
const find = (location, level, country, province) => {
  const candidates = summary.filter(r => key(r) === [location, level, country, province ?? ''].join('|'));
  if (candidates.length !== 1) throw new Error(`Expected one open update candidate for ${location}; found ${candidates.length}`);
  return candidates[0];
};
const addHistory = (r, h, existing = true) => {
  if (!r.report_history.some(x => x.file_name === h.file_name)) {
    r.report_history.push(h);
    if (existing) stats.histories_existing++;
  }
};
const update = (location, level, country, province, changes, history) => {
  const r = find(location, level, country, province);
  const id = summary.indexOf(r);
  let revised = false;
  if (history.source && !r.source.includes(history.source)) {
    r.source.push(history.source);
    stats.source_entry_ids.add(id);
  }
  for (const [field, value] of Object.entries(changes)) {
    if (JSON.stringify(r[field]) !== JSON.stringify(value)) {
      r[field] = value;
      revised = true;
    }
  }
  if (revised || stats.source_entry_ids.has(id)) {
    addHistory(r, history, true);
    if (revised) stats.revised_entry_ids.add(id);
  }
};
const add = (r) => {
  if (summary.some(x => key(x) === key(r) && x.status !== 'ended')) throw new Error(`Open duplicate for ${key(r)}`);
  summary.push(r);
  stats.new_entries++;
};

const africa = { source: 'AfricaCDC', date_report: '2026-08-02', file_name: '2026-08-01_bundibugyo_sitrep.pdf' };
update('Ituri', 'province', 'DRC', 'Ituri', {
  last_confirmed_case_date: '2026-08-01', status: 'active',
  spread_description: 'Ituri province in DRC remained the outbreak epicentre. On 2026-08-01, 49 new confirmed cases were reported in already affected areas, confirming continued active transmission; no newly affected health zone was reported.'
}, africa);
update('North Kivu', 'province', 'DRC', 'North Kivu', {
  last_confirmed_case_date: '2026-08-01', status: 'active',
  spread_description: 'North Kivu province in DRC remained affected. On 2026-08-01, 22 positive samples associated with the day\'s increase confirmed continued active transmission; no newly affected health zone was reported.'
}, africa);
update('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', {
  last_confirmed_case_date: '2026-08-01', status: 'active',
  spread_description: 'Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. On 2026-08-01, three new confirmed cases were reported across the province\'s five affected health zones, confirming continued active transmission.'
}, africa);
update('DRC', 'country', 'DRC', null, {
  last_confirmed_case_date: '2026-08-01', status: 'active',
  spread_description: 'Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-01, 74 new confirmed cases in Ituri, North Kivu and Haut-Uélé showed continued active transmission in five affected provinces; no newly affected health zone was reported.'
}, africa);

const insp = { source: 'INSP', date_report: '2026-08-03', file_name: '2026-08-02_INSP_report.pdf' };
const ituriCases = new Map([
  ['Rwampara', 11], ['Bunia', 9], ['Nizi', 5], ['Bambu', 4], ['Lita', 4],
  ['Mongbwalu', 2], ['Tchomia', 2], ['Aungba', 1], ['Nia Nia', 1]
]);
for (const [location, count] of ituriCases) {
  const r = find(location, 'health_zone', 'DRC', 'Ituri');
  const first = r.first_case_date === null ? ' It was already affected when first explicitly listed; no reliable first-case date was stated.' : '';
  update(location, 'health_zone', 'DRC', 'Ituri', {
    last_confirmed_case_date: '2026-08-02', status: 'active',
    spread_description: `${location} health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease.${first} On 2026-08-02, the report recorded ${count} new confirmed case${count === 1 ? '' : 's'}, confirming continued active transmission.`
  }, insp);
}
const nkCases = new Map([['Katwa', 10], ['Beni', 3], ['Musienene', 2], ['Kalunguta', 1]]);
for (const [location, count] of nkCases) {
  const r = find(location, 'health_zone', 'DRC', 'North Kivu');
  const intro = location === 'Kalunguta' ? ' This was the continuing re-introduction episode that began after the earlier episode had ended.' : '';
  update(location, 'health_zone', 'DRC', 'North Kivu', {
    last_confirmed_case_date: '2026-08-02', status: 'active',
    spread_description: `${location} health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease.${intro} On 2026-08-02, the report recorded ${count} new confirmed case${count === 1 ? '' : 's'}, confirming active transmission.`
  }, insp);
}
update('Isiro', 'health_zone', 'DRC', 'Haut-Uélé', {
  last_confirmed_case_date: '2026-08-02', status: 'active',
  spread_description: 'Isiro health zone in Haut-Uélé, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-02, one newly positive swab established a new confirmed case and confirmed that the zone remained active.'
}, insp);

update('Ituri', 'province', 'DRC', 'Ituri', {
  last_confirmed_case_date: '2026-08-02', status: 'active',
  spread_description: 'Ituri province in DRC remained the outbreak epicentre. On 2026-08-02, 39 new confirmed cases were reported across nine already affected health zones, confirming continued active transmission.'
}, insp);
update('North Kivu', 'province', 'DRC', 'North Kivu', {
  last_confirmed_case_date: '2026-08-02', status: 'active',
  spread_description: 'North Kivu province in DRC remained affected. On 2026-08-02, 18 new confirmed cases were reported across six health zones, including Lubero\'s first confirmed case; Lubero became the province\'s twelfth affected health zone.'
}, insp);
update('Haut-Uélé', 'province', 'DRC', 'Haut-Uélé', {
  last_confirmed_case_date: '2026-08-02', status: 'active',
  spread_description: 'Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. On 2026-08-02, one new confirmed case was reported in Isiro, confirming continued active transmission in the province.'
}, insp);
update('DRC', 'country', 'DRC', null, {
  last_confirmed_case_date: '2026-08-02', status: 'active',
  spread_description: 'Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-02, 58 new confirmed cases showed continued active transmission in Ituri, North Kivu and Haut-Uélé. Lubero was newly affected, bringing the country to 51 affected health zones across five provinces.'
}, insp);

const importedPathway = 'The confirmed fatal case was imported from Tshopo province.';
update('Miti-Murhesa', 'health_zone', 'DRC', 'South Kivu', {
  status: 'ended', spread_pathway: importedPathway,
  spread_description: 'Miti-Murhesa health zone in South Kivu, DRC, reported three confirmed Bundibugyo virus disease cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated 2026-06-10. By 2026-08-02 the report stated 53 days without a new confirmed case (and noted the actual interval was 52 days), beyond the 42-day threshold; the episode remained ended.'
}, insp);
update('South Kivu', 'province', 'DRC', 'South Kivu', {
  status: 'ended', spread_pathway: importedPathway,
  spread_description: 'South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated 2026-06-10. By 2026-08-02 the report stated 53 days without a new confirmed case (and noted the actual interval was 52 days), beyond the 42-day threshold; the provincial episode remained ended.'
}, insp);
update('Tshopo', 'province', 'DRC', 'Tshopo', {
  spread_description: 'Tshopo province in DRC remained affected by confirmed Bundibugyo virus disease. Earlier provincial cases were linked to transmission originating in Nia Nia Health Zone, Ituri. The province\'s seventh case was confirmed on 2026-07-29 in Wanie-Rukula; the 2026-08-02 report integrated that classification, making Wanie-Rukula the fifth affected health zone. No new provincial case was reported on 2026-08-02.'
}, insp);
update('Wanie-Rukula', 'health_zone', 'DRC', 'Tshopo', {
  spread_description: 'Wanie-Rukula health zone in Tshopo, DRC, was newly affected by the province\'s seventh confirmed Bundibugyo virus disease case on 2026-07-29. The 2026-08-02 report confirmed and integrated the geographic classification, making it Tshopo\'s fifth affected health zone. No introduction pathway was stated.'
}, insp);

add({
  source: ['INSP'], report_history: [insp], location: 'Lubero', location_level: 'health_zone',
  country: 'DRC', province: 'North Kivu', first_case_date: '2026-08-02', last_confirmed_case_date: '2026-08-02',
  status: 'active', spread_pathway: null,
  spread_description: 'Lubero health zone in North Kivu, DRC, was newly affected on 2026-08-02 when it recorded its first confirmed Bundibugyo virus disease case, who died. This made Lubero North Kivu\'s twelfth affected health zone; no introduction pathway was stated.'
});
add({
  source: ['INSP'], report_history: [insp], location: 'Vuhovi', location_level: 'health_zone',
  country: 'DRC', province: 'North Kivu', first_case_date: '2026-08-02', last_confirmed_case_date: '2026-08-02',
  status: 'active', spread_pathway: null,
  spread_description: 'Vuhovi health zone in North Kivu, DRC, reported a fresh re-introduction on 2026-08-02 after its previous outbreak episode had ended. The report recorded one new confirmed case, making the new episode active; no introduction pathway was stated.'
});

for (const [file_name, source] of [
  ['2026-07-30_bundibugyo_sitrep.pdf', 'AfricaCDC'],
  ['2026-07-31_bundibugyo_sitrep.pdf', 'AfricaCDC'],
  ['2026-08-01_bundibugyo_sitrep.pdf', 'AfricaCDC'],
  ['2026-08-02_INSP_report.pdf', 'INSP']
]) {
  if (screened.some(x => x.file_name === file_name)) throw new Error(`Already screened unexpectedly: ${file_name}`);
  screened.push({ source, date_of_screening: '2026-08-04', file_name });
}

const writeAtomic = (target, value) => {
  const temp = path.join(path.dirname(target), `.${path.basename(target)}.tmp-${process.pid}`);
  fs.writeFileSync(temp, JSON.stringify(value, null, 2) + '\n', 'utf8');
  JSON.parse(fs.readFileSync(temp, 'utf8'));
  fs.renameSync(temp, target);
};
writeAtomic(summaryPath, summary);
writeAtomic(screenedPath, screened);
console.log(JSON.stringify({
  new_entries: stats.new_entries,
  revised_existing_entries: stats.revised_entry_ids.size,
  additional_source_entries: stats.source_entry_ids.size,
  report_histories_appended_existing: stats.histories_existing,
  summary_records: summary.length,
  screening_records: screened.length
}, null, 2));
