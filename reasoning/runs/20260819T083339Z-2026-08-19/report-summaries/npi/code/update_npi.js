const fs = require('fs');
const path = require('path');

const root = '/work';
const summariesPath = path.join(root, 'data/npi-summaries/npi_summary.json');
const screenedPath = path.join(root, 'data/npi-summaries/screened_reports.json');
const readArray = (p) => {
  const data = JSON.parse(fs.readFileSync(p, 'utf8'));
  if (!Array.isArray(data)) throw new Error(`${p} must contain a JSON array`);
  return data;
};
const atomicWrite = (p, data) => {
  const temp = `${p}.${process.pid}.tmp`;
  fs.writeFileSync(temp, `${JSON.stringify(data, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, p);
};

const summaries = readArray(summariesPath);
const screened = readArray(screenedPath);
const counts = {
  new_entries: 0,
  updated_additional_source: 0,
  updated_description_or_dates: 0,
  history_appended_existing: 0,
  screened_appended: 0,
};
const history = (source, date_report, file_name) => ({ source, date_report, file_name });

function updateEntry(index, { source, report, appendDescription }) {
  const entry = summaries[index];
  if (!entry) throw new Error(`Missing NPI entry ${index}`);
  let changedDescription = false;
  let sourceAdded = false;
  if (source && !entry.source.includes(source)) {
    entry.source.push(source);
    sourceAdded = true;
    counts.updated_additional_source += 1;
  }
  if (appendDescription && !entry.npi_description.includes(appendDescription)) {
    entry.npi_description += ` ${appendDescription}`;
    changedDescription = true;
    counts.updated_description_or_dates += 1;
  }
  if ((sourceAdded || changedDescription) && report && !entry.report_history.some((h) => h.file_name === report.file_name)) {
    entry.report_history.push(report);
    counts.history_appended_existing += 1;
  }
}

const who16 = history('AfroWHO', '2026-08-16', '2026-08-16_afro_who_reports.pdf');
updateEntry(1, {
  report: who16,
  appendDescription: 'WHO reported that active case finding, alert management and investigation, contact tracing, mortality surveillance, community-based surveillance, and surveillance at points of entry and control continued across affected and at-risk areas (16 August 2026).',
});
updateEntry(3, {
  report: history('AfricaCDC', '2026-08-15', '2026-08-14_bundibugyo_sitrep.pdf'),
  appendDescription: 'On 14 August 2026, daily contact follow-up reached 83.2% (13,987 of 16,802 listed contacts), below the operational threshold, with weaker performance in Haut-Uele (61.6%).',
});
updateEntry(3, {
  report: history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf'),
  appendDescription: 'On 15 August 2026, daily contact follow-up reached 85.3% (20,791 of 24,383 listed contacts); Haut-Uele remained weaker at 61.8%.',
});
updateEntry(3, {
  report: who16,
  appendDescription: 'WHO reported that 19,630 contacts were under follow-up on 16 August 2026, of whom 16,130 (82.2%) were seen; follow-up continued across affected and at-risk areas.',
});
updateEntry(4, {
  report: who16,
  appendDescription: 'WHO reported that safe and dignified burial capacity continued to expand across affected provinces, although timely coverage remained constrained by community resistance, insecurity, operational limitations and difficult access to some communities (16 August 2026).',
});
updateEntry(8, {
  report: who16,
  appendDescription: 'WHO reported that IPC capacity continued to be strengthened across affected areas through expanded IPC-ring interventions, decontamination capacity, supportive supervision and IPC supplies, although implementation remained uneven (16 August 2026).',
});
updateEntry(13, {
  report: who16,
  appendDescription: 'On 16 August 2026, 208,687 travellers were screened at points of entry and control (96.4% coverage); 94 of 107 designated points were operational, with particularly low functionality in Tshopo (35%).',
});
updateEntry(113, { source: 'AfroWHO', report: who16 });

updateEntry(117, {
  source: 'AfricaCDC',
  report: history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'),
  appendDescription: 'On 12 August 2026, 200 taxi-moto association leaders in Butembo were briefed on RCCE and IPC.',
});
updateEntry(117, {
  report: history('AfricaCDC', '2026-08-13', '2026-08-13_bundibugyo_sitrep.pdf'),
  appendDescription: 'On 13 August 2026, 200 taxi-moto parking leaders in North Kivu were engaged on prevention measures.',
});
updateEntry(117, {
  report: history('AfricaCDC', '2026-08-15', '2026-08-14_bundibugyo_sitrep.pdf'),
  appendDescription: 'On 14 August 2026, 150 youth leaders and 50 taxi-moto parking leaders in North Kivu were engaged, with prevention-related rumours clarified.',
});
updateEntry(119, {
  source: 'AfricaCDC',
  report: history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'),
});
updateEntry(139, {
  source: 'AfricaCDC',
  report: history('AfricaCDC', '2026-08-12', '2026-08-12_bundibugyo_sitrep.pdf'),
});

function addEntry(entry) {
  summaries.push(entry);
  counts.new_entries += 1;
}
addEntry({
  source: ['AfricaCDC'],
  report_history: [history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf')],
  location: 'North Kivu',
  starting_date: '2026-08-15',
  end_date: null,
  npi_description: 'Risk communication and community engagement in North Kivu: mass communication was conducted with the military community, and communication around 20 confirmed cases reached 113 household heads; 17 rumours were clarified (15 August 2026).',
});
addEntry({
  source: ['AfricaCDC'],
  report_history: [history('AfricaCDC', '2026-08-16', '2026-08-15_bundibugyo_sitrep.pdf')],
  location: 'Tshopo',
  starting_date: '2026-08-15',
  end_date: null,
  npi_description: 'A school-prevention work session was held in Tshopo province (15 August 2026).',
});

const screeningRecords = [
  ['AfricaCDC', '2026-08-12_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-13_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-14_bundibugyo_sitrep.pdf'],
  ['AfricaCDC', '2026-08-15_bundibugyo_sitrep.pdf'],
  ['AfroWHO', '2026-08-16_afro_who_reports.pdf'],
];
for (const [source, file_name] of screeningRecords) {
  if (!screened.some((r) => r.file_name === file_name)) {
    screened.push({ source, date_of_screening: '2026-08-19', file_name });
    counts.screened_appended += 1;
  }
}

if (counts.screened_appended !== 5) throw new Error(`Expected 5 new screening records, found ${counts.screened_appended}`);
atomicWrite(summariesPath, summaries);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify(counts));
