const fs = require('fs');
const path = require('path');

const base = '/work/data/context-summaries';
const contextPath = path.join(base, 'context_summary.json');
const screenedPath = path.join(base, 'screened_reports.json');
const fileName = '2026-07-10_bundibugyo_sitrep.pdf';
const report = {
  source: 'AfricaCDC',
  date_report: '2026-08-11',
  file_name: fileName
};

function readArray(file) {
  const value = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}

function atomicWrite(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const context = readArray(contextPath);
const screened = readArray(screenedPath);
if (screened.some((x) => x && x.file_name === fileName)) {
  throw new Error(`Report is already screened: ${fileName}`);
}

let sourceAdditions = 0;
let revisions = 0;
let historyAppended = 0;

function entry(index, category, location) {
  const item = context[index];
  if (!item || item.category !== category || item.location !== location) {
    throw new Error(`Unexpected context entry at index ${index}`);
  }
  return item;
}

function update(index, category, location, descriptionAppend, addSource) {
  const item = entry(index, category, location);
  if (addSource && !item.source.includes(report.source)) {
    item.source.push(report.source);
    sourceAdditions += 1;
  }
  if (descriptionAppend) {
    item.context_description += ` ${descriptionAppend}`;
    revisions += 1;
  }
  if (!item.report_history.some((x) => x && x.file_name === fileName)) {
    item.report_history.push(report);
    historyAppended += 1;
  }
}

update(
  62,
  'health_system',
  'Ituri Province',
  'For data as of 10 August 2026, Africa CDC reports 49.3% treatment-centre occupancy in Ituri (417 patients on 845 beds), but saturation continued at the Rwampara, ISTM and Nizi centres, indicating locally uneven care-capacity pressure.',
  false
);
update(
  150,
  'surveillance_data_quality',
  'Haut-Uele Province',
  'Africa CDC reports that Haut-Uele transmitted no daily data for 10 August 2026, continuing the gap in provincial surveillance reporting.',
  false
);
update(
  152,
  'health_system',
  'Tshopo Province',
  null,
  true
);
update(
  160,
  'health_system',
  'Democratic Republic of the Congo',
  'For data as of 10 August 2026, Africa CDC reports that infection-prevention and control and safe-burial operations in Ituri, North Kivu and Tshopo remained constrained by incomplete reporting, partial decontamination and infection-control gaps.',
  true
);
update(
  163,
  'health_system',
  'Haut-Uele Province',
  'Africa CDC reports for data as of 10 August 2026 that Haut-Uele still has no standard treatment-centre capacity in its six affected health zones.',
  false
);
update(
  179,
  'security_access',
  'North Kivu Province',
  null,
  true
);
update(
  181,
  'surveillance_data_quality',
  'Democratic Republic of the Congo',
  'For data as of 10 August 2026, the reported 82.7% follow-up rate covers only currently listed contacts: about eight contacts are listed per confirmed case versus an expected 40–60, so Africa CDC estimates actual contact-tracing coverage at only 12–18% and says the headline rate overestimates true coverage.',
  false
);

screened.push({
  source: 'AfricaCDC',
  date_of_screening: '2026-08-13',
  file_name: fileName
});

atomicWrite(contextPath, context);
atomicWrite(screenedPath, screened);
console.log(JSON.stringify({ sourceAdditions, revisions, historyAppended, screened: 1 }));
