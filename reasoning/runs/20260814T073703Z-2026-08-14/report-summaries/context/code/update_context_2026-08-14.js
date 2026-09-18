const fs = require('fs');
const path = require('path');

const root = '/work';
const contextPath = path.join(root, 'data/context-summaries/context_summary.json');
const screenedPath = path.join(root, 'data/context-summaries/screened_reports.json');

function readArray(file) {
  const parsed = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (!Array.isArray(parsed)) throw new Error(`${file} must contain a JSON array`);
  return parsed;
}

function writeAtomic(file, value) {
  const temp = `${file}.tmp-${process.pid}`;
  fs.writeFileSync(temp, `${JSON.stringify(value, null, 2)}\n`, 'utf8');
  fs.renameSync(temp, file);
}

const context = readArray(contextPath);
const screened = readArray(screenedPath);

function history(source, date_report, file_name) {
  return { source, date_report, file_name };
}

function addHistory(entry, item) {
  if (!entry.report_history.some((x) => x.file_name === item.file_name)) {
    entry.report_history.push(item);
  }
}

function addSource(entry, source) {
  if (!entry.source.includes(source)) entry.source.push(source);
}

function appendDescription(entry, sentence) {
  if (!entry.context_description.includes(sentence)) {
    entry.context_description = `${entry.context_description.trim()} ${sentence}`;
  }
}

function entry(index) {
  if (!context[index]) throw new Error(`Missing expected context entry at index ${index}`);
  return context[index];
}

// Existing factors: add a new source only where the INSP report independently confirms it.
for (const [index, item] of [
  [180, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf')],
  [181, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf')]
]) {
  addSource(entry(index), 'INSP');
  addHistory(entry(index), item);
}

const ipcNational = entry(160);
addSource(ipcNational, 'INSP');
addHistory(ipcNational, history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'));
appendDescription(ipcNational, 'On 8 August 2026, INSP reported incomplete IPC reporting in Ituri (10 of 29 health zones) and North Kivu (4 of 12), no IPC/burial data from Tshopo, and low facility scorecards in North Kivu, demonstrating a continuing risk of health-care-associated infection.');

const ituriCapacity = entry(62);
addHistory(ituriCapacity, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'));
appendDescription(ituriCapacity, 'On 11 August 2026, overall occupancy in Ituri had eased to 44.4% (375 of 845 beds), but confirmed-case capacity remained saturated at the Rwampara, Bambu and Nizi treatment centres; only 31 of 33 ambulances assigned to the response were available.');

const nkTransport = entry(144);
addHistory(nkTransport, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'));
appendDescription(nkTransport, 'On 11 August 2026, seven North Kivu health zones still had no ambulance and four had no treatment or transit centre, constraining referral and isolation of suspected patients.');

const nkCommunity = entry(100);
addHistory(nkCommunity, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'));
appendDescription(nkCommunity, 'On 11 August 2026, 2,100 travellers (2.9% of those screened) in North Kivu refused screening because they denied the disease or feared admission to an Ebola treatment centre, and community resistance caused two safe-and-dignified-burial failures at Kitovo and Butuhe.');

const ituriCommunity = entry(96);
addHistory(ituriCommunity, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'));
appendDescription(ituriCommunity, 'On 11 August 2026, refusal of safe and dignified burials caused 10 failures in Mangala and four in Komanda, further demonstrating resistance that obstructs response operations in Ituri.');

const nkSecurity = entry(126);
addHistory(nkSecurity, history('INSP', '2026-08-10', '2026-08-09_INSP_report.pdf'));
appendDescription(nkSecurity, 'On 9 August 2026, the Naissance Désirable health centre in the Butsili health area was threatened with arson by the population, requiring security protection.');

const tshopoSurveillance = entry(156);
addHistory(tshopoSurveillance, history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf'));
appendDescription(tshopoSurveillance, 'On 11 August 2026, only 6 of Tshopo\'s 19 points of control were active (32%) and reporting completeness was 57%; a lack of transport for supervision was listed as a continuing constraint.');

// New, separate factors first stated in the newly screened reports.
context.push(
  {
    source: ['INSP'],
    report_history: [
      history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'),
      history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf')
    ],
    category: 'health_system',
    location: 'Haut-Uele Province',
    starting_date: '2026-08-08',
    end_date: null,
    context_description: 'Response capacity in Haut-Uele is constrained by stockouts of inputs, personal protective equipment and water, non-payment of providers, and insufficient mobility for safe-burial teams in Wamba, Pawa and Boma Mangbetu. By 11 August 2026, personal protective equipment was out of stock at Pawa and hygiene kits were unavailable across all affected health zones, impeding infection-prevention activities.'
  },
  {
    source: ['INSP'],
    report_history: [
      history('INSP', '2026-08-09', '2026-08-08_INSP_report.pdf'),
      history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf')
    ],
    category: 'health_system',
    location: 'North Kivu Province',
    starting_date: '2026-08-08',
    end_date: null,
    context_description: 'Response actors in North Kivu are demotivated by non-payment lasting more than two months, and an impending strike by the psychosocial pillar was reported on 10 August 2026, risking disruption of response services.'
  },
  {
    source: ['INSP'],
    report_history: [history('INSP', '2026-08-10', '2026-08-09_INSP_report.pdf')],
    category: 'security_access',
    location: 'Isiro Health Zone',
    starting_date: '2026-08-09',
    end_date: null,
    context_description: 'Armed resistance prevented joint response interventions at Isiro, Haut-Uele, limiting response-team access and continuity of operations.'
  },
  {
    source: ['INSP'],
    report_history: [history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf')],
    category: 'security_access',
    location: 'Mangala Health Zone',
    starting_date: '2026-08-10',
    end_date: null,
    context_description: 'Insecurity, together with a stockout of protective suits, blocked 10 safe-and-dignified-burial operations in Mangala, Ituri, on 10 August 2026.'
  },
  {
    source: ['INSP'],
    report_history: [history('INSP', '2026-08-12', '2026-08-11_INSP_report.pdf')],
    category: 'funding_resources',
    location: 'Wamba Health Zone',
    starting_date: '2026-08-11',
    end_date: null,
    context_description: 'The zonal suspension of the Red Cross paralysed decontamination and safe-and-dignified-burial activities in Wamba, Haut-Uele, on 11 August 2026.'
  },
  {
    source: ['INSP'],
    report_history: [history('INSP', '2026-08-11', '2026-08-10_INSP_report.pdf')],
    category: 'community_behavior',
    location: 'Tshopo Province',
    starting_date: '2026-08-10',
    end_date: null,
    context_description: 'Refusal of specimen collection was listed among the persistent community challenges in Tshopo on 10 August 2026, with the stated potential to reduce adherence to the response.'
  }
);

const screenedFiles = [
  '2026-08-08_INSP_report.pdf',
  '2026-08-09_INSP_report.pdf',
  '2026-08-10_INSP_report.pdf',
  '2026-08-11_INSP_report.pdf'
];
const alreadyScreened = new Set(screened.map((x) => x.file_name));
for (const file_name of screenedFiles) {
  if (!alreadyScreened.has(file_name)) {
    screened.push({ source: 'INSP', date_of_screening: '2026-08-14', file_name });
    alreadyScreened.add(file_name);
  }
}

for (const record of context) {
  if (!Array.isArray(record.source) || new Set(record.source).size !== record.source.length) {
    throw new Error('Invalid or duplicate source array');
  }
  if (!Array.isArray(record.report_history)) throw new Error('Invalid report_history');
  const files = record.report_history.map((x) => x.file_name).filter(Boolean);
  if (new Set(files).size !== files.length) throw new Error('Duplicate report-history file in an entry');
}
if (new Set(screened.map((x) => x.file_name)).size !== screened.length) {
  throw new Error('Duplicate screening record');
}

writeAtomic(contextPath, context);
writeAtomic(screenedPath, screened);
