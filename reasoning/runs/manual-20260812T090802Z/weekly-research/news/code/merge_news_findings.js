const fs = require('fs');
const path = require('path');

const root = '/work/data/web_research';
const accessed = '2026-08-12';

const sources = {
  ap7: { agent: 'news', source: 'AP', source_type: 'news_outlet', url: 'https://apnews.com/article/ebola-congo-unpaid-workers-strikes-c676ddd7dadf8517426962d6cf855efd', date_published: '2026-08-07', date_accessed: accessed, language: 'en' },
  ap11: { agent: 'news', source: 'AP', source_type: 'news_outlet', url: 'https://apnews.com/article/congo-ebola-outbreak-2316ac0838e4383ea443584adc267136', date_published: '2026-08-11', date_accessed: accessed, language: 'en' },
  ap10: { agent: 'news', source: 'AP', source_type: 'news_outlet', url: 'https://apnews.com/article/congo-ebola-outbreak-who-health-virus-c4f179c021836ee2c9319e660010452a', date_published: '2026-08-10', date_accessed: accessed, language: 'en' },
  ap6: { agent: 'news', source: 'AP', source_type: 'news_outlet', url: 'https://apnews.com/article/congo-ebola-outbreak-ituri-tedros-tshisekedi-kinshasa-555dadc59c3a976974bb0e492c8ad524', date_published: '2026-08-06', date_accessed: accessed, language: 'en' },
  lemonde: { agent: 'news', source: 'Le Monde', source_type: 'news_outlet', url: 'https://www.lemonde.fr/en/le-monde-africa/article/2026/08/06/as-ebola-spreads-in-drc-declining-international-aid-exposes-the-vulnerable_6756213_124.html', date_published: '2026-08-06', date_accessed: accessed, language: 'en' },
  elpais: { agent: 'news', source: 'El País', source_type: 'news_outlet', url: 'https://elpais.com/planeta-futuro/2026-08-10/vivir-morir-y-sobrevivir-a-la-epidemia-de-ebola-de-crecimiento-mas-rapido-jamas-registrado-de-la-historia.html', date_published: '2026-08-10', date_accessed: accessed, language: 'es' }
};

function readArray(name) {
  const file = path.join(root, name);
  const raw = fs.readFileSync(file, 'utf8');
  const value = JSON.parse(raw);
  if (!Array.isArray(value)) throw new Error(`${file} is not a JSON array`);
  return value;
}

function atomicallyWrite(name, value) {
  const file = path.join(root, name);
  const temporary = path.join(root, `.${name}.${process.pid}.tmp`);
  fs.writeFileSync(temporary, JSON.stringify(value, null, 2) + '\n', 'utf8');
  fs.renameSync(temporary, file);
}

function record(list, topic) {
  const found = list.find((item) => item.topic === topic);
  if (!found) throw new Error(`Missing finding for topic: ${topic}`);
  return found;
}

function attach(item, source) {
  if (!item.source.includes(source.source)) item.source.push(source.source);
  if (!item.source_history.some((entry) => entry.url === source.url)) item.source_history.push(source);
}

const acceptance = readArray('acceptance_summary.json');
let item = record(acceptance, 'treatment-centre avoidance and late presentation');
[sources.ap7, sources.ap10, sources.ap11, sources.elpais].forEach((source) => attach(item, source));
if (!item.geography.includes('Kigonze')) item.geography.push('Kigonze');
item.acceptance_description += ' More recent reporting strengthens the late-presentation signal. AP (7 August 2026) reported rumours that health workers profit from the outbreak or hospitals withhold care, and said misinformation has made early care-seeking and contact tracing harder; AP (10 and 11 August) again reported people, including some pregnant women, avoiding health centres and said late or absent symptom reporting remains a problem. El País (10 August, reporting from Kigonze displacement camp in Bunia) reported mobile-clinic staff saying many people declined referral to specialised centres, and described a displaced resident who feared hospital care and instead obtained medicine at a pharmacy. These reports do not quantify refusal or late-presentation rates.';

item = record(acceptance, 'refusal of barrier measures; local-leader engagement as proposed remedy');
attach(item, sources.ap7);
item.acceptance_description += ' AP (7 August 2026) adds an Ituri response worker\'s account that some communities continue to resist regular handwashing and other basic prevention measures; the same worker said awareness work can lead to threats or assault. AP did not quantify the resistance.';
atomicallyWrite('acceptance_summary.json', acceptance);

const effectiveness = readArray('effectiveness_summary.json');
item = record(effectiveness, 'treatment-centre service disruption from response-worker strikes');
attach(item, sources.ap7);
item.effectiveness_description += ' AP (7 August 2026) adds that hundreds of response workers continued reporting for duty despite unpaid wages, but says strikes and workers walking off the job had disrupted care. It reports the response operations manager saying a mobile-money payment process was under way and arrears were expected to be cleared; AP did not independently verify that resolution.';

item = record(effectiveness, 'contact tracing coverage');
[sources.ap10, sources.ap6, sources.elpais].forEach((source) => attach(item, source));
item.effectiveness_description += ' El País (10 August 2026) reports contact follow-up at 75 percent nationally and 59 percent in Ituri, both below the 95 percent target it cites, and says MSF reported that nine in ten patients admitted to its Bunia treatment centre were not previously on contact lists. The article does not state an as-of date for these three indicators, and its measures are not directly reconciled with the other coverage metrics above.';
atomicallyWrite('effectiveness_summary.json', effectiveness);

const other = readArray('other_findings_summary.json');
item = record(other, 'revision of the outbreak\'s start date to February 2026');
attach(item, sources.ap10);

item = record(other, 'response funding pledges and appeals as reported');
attach(item, sources.ap6);

item = record(other, 'reported decline in US aid to DR Congo');
attach(item, sources.lemonde);
item.finding_description += ' Le Monde (6 August 2026) reports that the aid cuts forced organisations to scale back and quotes a Kinshasa-based humanitarian official saying community disease-surveillance projects had been halted in 2025 and that stronger funding could have enabled a faster response; the article does not independently establish that counterfactual.';

item = record(other, 'reporting discrepancy: contact-tracing coverage');
attach(item, sources.elpais);
item.finding_description += ' El País (10 August 2026) introduces further unreconciled indicators: it reports 75 percent follow-up nationally and 59 percent in Ituri, while attributing to MSF a finding that nine in ten admissions at its Bunia treatment centre were not on prior contact lists. The article gives no as-of date for these measures and does not reconcile their different denominators with the earlier figures. Flagged as an additional coverage-measure discrepancy, not as a resolved estimate.';
atomicallyWrite('other_findings_summary.json', other);

const screened = readArray('screened_sources.json');
for (const source of [sources.ap7, sources.ap11, sources.ap10, sources.ap6, sources.lemonde, sources.elpais]) {
  if (!screened.some((entry) => entry.url === source.url)) {
    screened.push({ agent: 'news', source_type: 'news_outlet', source: source.source, url: source.url, date_published: source.date_published, date_accessed: source.date_accessed });
  }
}
atomicallyWrite('screened_sources.json', screened);
