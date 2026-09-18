import json
import os
import tempfile
from pathlib import Path

BASE = Path('/work/data/web_research')
ACCESS = '2026-08-12'

URLS = {
    'boat_initial': 'https://apnews.com/article/congo-ebola-outbreak-ituri-protest-health-workers-1de45c3ecedabb974dce0b176f0dcc3f',
    'boat_followup': 'https://apnews.com/article/congo-ebola-vessel-quarantine-kinshasa-e992469947e275eb8fa27d2fe7ebd1b3',
    'uganda_end': 'https://apnews.com/article/uganda-ebola-outbreak-064e8686c420e194638cd095e0bf89f2',
    'ap_aug4': 'https://apnews.com/article/congo-ebola-ituri-19ec34982849f2799f226bfa6ae04c96',
    'security_incident': 'https://apnews.com/article/congo-adf-attack-islamic-state-group-9aa74dd808f7617426962d6cf855efd',
}

# Canonical URL returned by AP.
URLS['security_incident'] = 'https://apnews.com/article/congo-adf-attack-islamic-state-group-9aa74dd808f76180ab00046f7943e358'

def load_array(name):
    path = BASE / name
    if not path.exists() or path.stat().st_size == 0:
        return []
    with path.open(encoding='utf-8') as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ValueError(f'{path} is not a top-level JSON array')
    return data

def write_atomic(name, data):
    path = BASE / name
    fd, tmp = tempfile.mkstemp(prefix=f'.{path.name}.', suffix='.tmp', dir=BASE)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write('\n')
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def history(source, url, date_published):
    return {
        'agent': 'news',
        'source': source,
        'source_type': 'news_outlet',
        'url': url,
        'date_published': date_published,
        'date_accessed': ACCESS,
        'language': 'en',
    }

def add_history(record, item):
    if any(h.get('url') == item['url'] for h in record.get('source_history', [])):
        return False
    record.setdefault('source', [])
    if item['source'] not in record['source']:
        record['source'].append(item['source'])
    record.setdefault('source_history', []).append(item)
    return True

def find_topic(records, topic):
    for record in records:
        if record.get('topic') == topic:
            return record
    raise KeyError(f'missing expected topic: {topic}')

def main():
    # Re-read every target immediately before merging, preserving all existing records.
    acceptance = load_array('acceptance_summary.json')
    effectiveness = load_array('effectiveness_summary.json')
    other = load_array('other_findings_summary.json')
    screened = load_array('screened_sources.json')

    stats = {'history_appended': 0, 'corroborated': set(), 'updated': set(), 'new': {'acceptance': 0, 'effectiveness': 0, 'other': 0}}

    def attach(records, filename, topic, items, new_description=None):
        record = find_topic(records, topic)
        changed = False
        for item in items:
            if add_history(record, item):
                stats['history_appended'] += 1
                changed = True
        if changed:
            stats['corroborated'].add((filename, topic))
        if new_description is not None and record.get(new_description[0]) != new_description[1]:
            record[new_description[0]] = new_description[1]
            stats['updated'].add((filename, topic))

    ap_aug4 = history('AP', URLS['ap_aug4'], '2026-08-04')
    boat_initial = history('AP', URLS['boat_initial'], '2026-08-06')
    boat_followup = history('AP', URLS['boat_followup'], '2026-08-09')
    uganda_end = history('AP', URLS['uganda_end'], '2026-07-28')

    attach(acceptance, 'acceptance', 'pregnant women avoiding health facilities', [ap_aug4])
    attach(effectiveness, 'effectiveness', 'contact tracing coverage', [ap_aug4, boat_initial])
    attach(effectiveness, 'effectiveness', 'treatment-centre service disruption from response-worker strikes', [boat_initial], (
        'effectiveness_description',
        find_topic(effectiveness, 'treatment-centre service disruption from response-worker strikes')['effectiveness_description']
        + ' AP (6 August 2026) separately reported dozens of health workers at the Ituri epicentre protesting unpaid wages, abandoning several facilities and further disrupting care; the report said the workers had not received wages or bonuses since the outbreak was declared.'
    ))
    attach(effectiveness, 'effectiveness', 'containment of the Ugandan transmission chain', [uganda_end], (
        'effectiveness_description',
        find_topic(effectiveness, 'containment of the Ugandan transmission chain')['effectiveness_description']
        + ' AP (28 July 2026) likewise reported Uganda declaring the outbreak over after no further spread was indicated and after a 42-day period counted from the last patient’s mid-June release; this corroborates the June-date account but does not resolve the conflicting chronology reported by Xinhua.'
    ))
    attach(other, 'other', 'reporting discrepancy: contact-tracing coverage', [ap_aug4, boat_initial])
    attach(other, 'other', 'reporting discrepancy: WHO-sourced vs Congolese-government-sourced cumulative figures', [ap_aug4])

    boat_description = find_topic(other, 'discrete incident: passenger boat held under Ebola alert near Kinshasa')['finding_description']
    boat_description += ' AP (6 August 2026) reported the initial quarantine after a traveler linked to the vessel died with Ebola-like symptoms. AP (9 August 2026) then reported that no Ebola cases were detected among the passengers after specialist teams examined them. These reports corroborate the alert and its no-case outcome; they do not establish broader screening effectiveness.'
    attach(other, 'other', 'discrete incident: passenger boat held under Ebola alert near Kinshasa', [boat_initial, boat_followup], ('finding_description', boat_description))

    new_effect = {
        'source': ['AP'],
        'source_history': [boat_followup],
        'geography': ['Kinshasa'],
        'starting_date': '2026-08-06',
        'end_date': '2026-08-09',
        'topic': 'river-boat quarantine screening outcome',
        'effectiveness_description': 'AP (9 August 2026) reported that no Ebola cases were detected among passengers on a river boat quarantined near Kinshasa after a traveler linked to the vessel died with Ebola-like symptoms. This is a single alert and outcome, not a population-level estimate of screening effectiveness.',
        'direction': 'too_early',
        'confidence': 'low',
    }
    if not any(r.get('topic') == new_effect['topic'] for r in effectiveness):
        effectiveness.append(new_effect)
        stats['new']['effectiveness'] += 1

    # The security report was reviewed successfully but contained no new finding within the requested topic buckets.
    fresh_screened = [
        {'agent': 'news', 'source_type': 'news_outlet', 'source': 'AP', 'url': URLS['boat_initial'], 'date_published': '2026-08-06', 'date_accessed': ACCESS},
        {'agent': 'news', 'source_type': 'news_outlet', 'source': 'AP', 'url': URLS['boat_followup'], 'date_published': '2026-08-09', 'date_accessed': ACCESS},
        {'agent': 'news', 'source_type': 'news_outlet', 'source': 'AP', 'url': URLS['uganda_end'], 'date_published': '2026-07-28', 'date_accessed': ACCESS},
        {'agent': 'news', 'source_type': 'news_outlet', 'source': 'AP', 'url': URLS['ap_aug4'], 'date_published': '2026-08-04', 'date_accessed': ACCESS},
        {'agent': 'news', 'source_type': 'news_outlet', 'source': 'AP', 'url': URLS['security_incident'], 'date_published': '2026-08-08', 'date_accessed': ACCESS},
    ]
    existing_urls = {r.get('url') for r in screened}
    for item in fresh_screened:
        if item['url'] not in existing_urls:
            screened.append(item)
            existing_urls.add(item['url'])

    write_atomic('acceptance_summary.json', acceptance)
    write_atomic('effectiveness_summary.json', effectiveness)
    write_atomic('other_findings_summary.json', other)
    write_atomic('screened_sources.json', screened)

    print(json.dumps({
        'history_appended': stats['history_appended'],
        'corroborated_existing_records': len(stats['corroborated']),
        'updated_existing_records': len(stats['updated']),
        'new_records': stats['new'],
        'screened_added': sum(1 for item in fresh_screened if item['url'] in existing_urls),
        'urls_added': [item['url'] for item in fresh_screened if item['url'] in existing_urls],
    }, indent=2))

if __name__ == '__main__':
    main()
