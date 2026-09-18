import json
import os
import tempfile

ROOT = "/work/data/web_research"
ACCESS = "2026-08-12"

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError(f"not a JSON array: {path}")
    return data

def save(path, data):
    load(path)
    fd, tmp = tempfile.mkstemp(prefix="social-", suffix=".json", dir="/work/tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def history(url, source, date_published, language):
    return {
        "agent": "social",
        "source": source,
        "source_type": "social_media",
        "url": url,
        "date_published": date_published,
        "date_accessed": ACCESS,
        "language": language,
    }

def add_history(record, item):
    histories = record.setdefault("source_history", [])
    if not any(isinstance(x, dict) and x.get("url") == item["url"] for x in histories):
        histories.append(item)
    sources = record.setdefault("source", [])
    if item["source"] not in sources:
        sources.append(item["source"])

def find_topic(data, topic):
    for record in data:
        if record.get("topic") == topic:
            return record
    return None

accept_path = os.path.join(ROOT, "acceptance_summary.json")
accept = load(accept_path)
trust = find_topic(accept, "trust in Uganda's health ministry after the end-of-outbreak declaration")
if trust is None:
    raise ValueError("expected existing Uganda trust record not found")
if not any(isinstance(x, dict) and x.get("url") == "https://www.reddit.com/r/Uganda/comments/1v98bba/uganda_is_officially_declared_ebola_free_today/" for x in trust.get("source_history", [])):
    trust["acceptance_description"] = trust.get("acceptance_description", "") + " Public r/Uganda threads add a supportive counter-signal: a 28 July post by a local subreddit account praised the Ministry of Health and response teams, described contact-tracing and epidemic-management performance as strong, and said life could return to normal outside border communities while those communities remained vigilant. A second r/Uganda post on 30 July framed the end-of-outbreak declaration as reassurance for tourism and confidence in Uganda's response; this was a travel-oriented account rather than a representative community sample. These are small, non-probability social signals and do not remove the mixed replies or the residual distrust noted above."
    add_history(trust, history("https://www.reddit.com/r/Uganda/comments/1v98bba/uganda_is_officially_declared_ebola_free_today/", "Reddit", "2026-07-28", "en"))
    add_history(trust, history("https://www.reddit.com/r/Uganda/comments/1vae9y1/end_of_ebola_in/", "Reddit", "2026-07-30", "en"))
    trust["confidence"] = "med"

travel_topic = "travel-restriction anxiety and outbreak minimization among Ugandan diaspora"
if find_topic(accept, travel_topic) is None:
    accept.append({
        "source": ["Reddit"],
        "source_history": [history("https://www.reddit.com/r/Uganda/comments/1u74ghh/travelling_from_uganda_during_ebola_2026/", "Reddit", "2026-06-16", "en")],
        "geography": ["Uganda"],
        "starting_date": "2026-06-16",
        "end_date": None,
        "topic": travel_topic,
        "acceptance_description": "A public r/Uganda thread from a Ugandan living abroad said they wanted to travel home but viewed international Ebola coverage as overblown, while also worrying about travel restrictions when leaving Uganda. A reply from a Ugandan passport holder described completing a 21-day quarantine before onward travel and later reported being able to travel. This is a small diaspora/travel signal rather than evidence of broad in-country compliance; it combines concern about restrictions with willingness to follow them when encountered.",
        "direction": "mixed",
        "confidence": "low",
    })

burial = find_topic(accept, "safe-burial acceptance")
if burial is None:
    raise ValueError("expected existing safe-burial record not found")
burial_url = "https://www.reddit.com/r/Africa/comments/1ttmwsu/as_ebola_spreads_it_amplifies_mistrust/"
if not any(isinstance(x, dict) and x.get("url") == burial_url for x in burial.get("source_history", [])):
    burial["acceptance_description"] = burial.get("acceptance_description", "") + " A public r/Africa post dated 1 June 2026, built around an eastern-DRC artist's dispatches, described continuing skepticism in Butembo and clashes in Bunia between health workers and relatives insisting on customary burials. The post and replies are not a representative survey and provide low-weight corroboration of the same acceptance friction."
    add_history(burial, history(burial_url, "Reddit", "2026-06-01", "en"))
save(accept_path, accept)

eff_path = os.path.join(ROOT, "effectiveness_summary.json")
eff = load(eff_path)
eff_topic = "North Kivu civil-society concern over delayed response"
if find_topic(eff, eff_topic) is None:
    eff.append({
        "source": ["Reddit"],
        "source_history": [history("https://www.reddit.com/r/HotZone/comments/1tl8fmm/actualit%C3%A9_nordkivu_la_soci%C3%A9t%C3%A9_civile_d%C3%A9nonce_le/", "Reddit", "2026-05-22", "en")],
        "geography": ["North Kivu", "Beni", "Lubero", "Butembo", "Goma"],
        "starting_date": "2026-05-22",
        "end_date": None,
        "topic": eff_topic,
        "effectiveness_description": "A public r/HotZone post relayed a MediaCongo report of a 22 May 2026 statement by North Kivu civil-society coordinations in Beni, Lubero, Butembo and Goma. The groups said the response was arriving too slowly in their area, warned that weak local involvement and coercive implementation could undermine acceptance, urged residents to follow public-health instructions, and warned against rumors. This is a single social relay of a local civil-society statement, not an independent coverage measure, but it is a ground-level warning that response reach and community engagement were perceived as inadequate.",
        "direction": "not_working",
        "confidence": "low",
    })
save(eff_path, eff)

screen_path = os.path.join(ROOT, "screened_sources.json")
screened = load(screen_path)
seen = {x.get("url") for x in screened if isinstance(x, dict)}
new_screening = [
    ("Reddit", "https://www.reddit.com/r/Uganda/comments/1v98bba/uganda_is_officially_declared_ebola_free_today/", "2026-07-28", "en"),
    ("Reddit", "https://www.reddit.com/r/Uganda/comments/1vae9y1/end_of_ebola_in/", "2026-07-30", "en"),
    ("Reddit", "https://www.reddit.com/r/Uganda/comments/1u74ghh/travelling_from_uganda_during_ebola_2026/", "2026-06-16", "en"),
    ("Reddit", "https://www.reddit.com/r/ContagionCuriosity/comments/1vhf6vf/ebola_virus_behind_massive_outbreak_in_drc_could/", "2026-08-06", "en"),
    ("Reddit", "https://www.reddit.com/r/worldnews/comments/1vfzag8/ebola-kills-1700-in-eastern-congo-as-the/", "2026-08-05", "en"),
    ("Reddit", "https://www.reddit.com/r/HotZone/comments/1tl8fmm/actualit%C3%A9_nordkivu_la_soci%C3%A9t%C3%A9_civile_d%C3%A9nonce_le/", "2026-05-22", "en"),
    ("Reddit", "https://www.reddit.com/r/Africa/comments/1ttmwsu/as_ebola_spreads_it_amplifies_mistrust/", "2026-06-01", "en"),
    ("Reddit", "https://www.reddit.com/r/NoSpinMedia/comments/1vghul8/congo_ebola_deaths_surpass_1700_as_outbreak/", "2026-08-06", "en"),
    ("Reddit", "https://www.reddit.com/r/Africa_/comments/1tp86iu/ebola_epidemic_spreading_rapidly_and_outpacing/", "2026-05-27", "en"),
]
appended = 0
for source, url, date_published, language in new_screening:
    if url not in seen:
        screened.append({"agent": "social", "source_type": "social_media", "source": source, "url": url, "date_published": date_published, "date_accessed": ACCESS})
        seen.add(url)
        appended += 1
save(screen_path, screened)
print(json.dumps({"screening_candidates": len(new_screening), "screening_appended": appended, "new_acceptance": 1, "new_effectiveness": 1, "new_other": 0, "existing_records_updated": 2, "existing_records_corroborated": 2, "source_history_appended_existing": 3}, indent=2))
