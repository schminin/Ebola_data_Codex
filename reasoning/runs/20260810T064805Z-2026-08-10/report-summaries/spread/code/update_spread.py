import json
import os
import tempfile
from pathlib import Path

BASE = Path("/work")
SUMMARY = BASE / "data/spread-summaries/spread_summary.json"
SCREENED = BASE / "data/spread-summaries/screened_reports.json"


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} is not a JSON array")
    return value


def atomic_write(path, value):
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


summary = load_array(SUMMARY)
screened = load_array(SCREENED)

reports = {
    "r5": {"source": "INSP", "date_report": "2026-08-06", "file_name": "2026-08-05_INSP_report.pdf"},
    "r6": {"source": "INSP", "date_report": "2026-08-07", "file_name": "2026-08-06_INSP_report.pdf"},
    "r7": {"source": "INSP", "date_report": "2026-08-08", "file_name": "2026-08-07_INSP_report.pdf"},
}

existing_screened = {item.get("file_name") for item in screened}
for report in reports.values():
    if report["file_name"] in existing_screened:
        raise ValueError(f"Report unexpectedly already screened: {report['file_name']}")


def candidates(location, level, country="DRC", province=None):
    return [
        item for item in summary
        if item.get("location") == location
        and item.get("location_level") == level
        and item.get("country") == country
        and item.get("province") == province
    ]


def open_episode(location, level, province):
    matches = [item for item in candidates(location, level, province=province) if item.get("status") != "ended"]
    if len(matches) != 1:
        raise ValueError(f"Expected one open episode for {location}/{level}/{province}, found {len(matches)}")
    return matches[0]


def append_history(item, report):
    if any(hist.get("file_name") == report["file_name"] for hist in item.get("report_history", [])):
        raise ValueError(f"Duplicate report history for {item['location']}: {report['file_name']}")
    item["report_history"].append(dict(report))


daily_health_zones = {
    ("Aru", "Ituri"): 1,
    ("Bambu", "Ituri"): 8,
    ("Bunia", "Ituri"): 17,
    ("Fataki", "Ituri"): 5,
    ("Komanda", "Ituri"): 1,
    ("Lita", "Ituri"): 1,
    ("Mongbwalu", "Ituri"): 3,
    ("Nia Nia", "Ituri"): 2,
    ("Nizi", "Ituri"): 6,
    ("Rwampara", "Ituri"): 16,
    ("Beni", "North Kivu"): 1,
    ("Katwa", "North Kivu"): 8,
    ("Musienene", "North Kivu"): 2,
    ("Boma Mangbetu", "Haut-Uélé"): 2,
    ("Isiro", "Haut-Uélé"): 1,
    ("Pawa", "Haut-Uélé"): 3,
}

for (location, province), count in daily_health_zones.items():
    item = open_episode(location, "health_zone", province)
    item["last_confirmed_case_date"] = "2026-08-05"
    item["status"] = "active"
    prefix = f"{location} health zone in {province}, DRC, reported confirmed Bundibugyo virus disease."
    if item.get("first_case_date") is None:
        prefix += " It was already affected when first explicitly listed; no reliable first-case date was stated."
    item["spread_description"] = f"{prefix} On 2026-08-05, INSP reported {count} new confirmed case{'s' if count != 1 else ''}, confirming continued active transmission."
    append_history(item, reports["r5"])


province_updates = {
    "Ituri": [
        (reports["r5"], "2026-08-05", "Ituri province in DRC remained affected. On 2026-08-05, INSP reported 61 new confirmed cases across 11 affected health zones, confirming continued active transmission."),
        (reports["r6"], "2026-08-06", "Ituri province in DRC remained affected. On 2026-08-06, INSP reported 42 new confirmed cases; 28 of its 36 health zones had been affected, and transmission remained active."),
        (reports["r7"], "2026-08-07", "Ituri province in DRC remained affected. On 2026-08-07, INSP reported 73 new confirmed cases; 28 of its 36 health zones had been affected, and transmission remained active."),
    ],
    "North Kivu": [
        (reports["r5"], "2026-08-05", "North Kivu province in DRC remained affected. On 2026-08-05, INSP reported 11 new confirmed cases in Katwa, Musienene and Beni, confirming continued active transmission."),
        (reports["r6"], "2026-08-06", "North Kivu province in DRC remained affected. On 2026-08-06, INSP reported 11 new confirmed cases; 12 of its 34 health zones had been affected, and transmission remained active."),
        (reports["r7"], "2026-08-07", "North Kivu province in DRC remained affected. On 2026-08-07, INSP reported 12 new confirmed cases; 12 of its 34 health zones had been affected, and transmission remained active."),
    ],
    "Haut-Uélé": [
        (reports["r5"], "2026-08-05", "Haut-Uélé province in DRC remained affected. On 2026-08-05, INSP reported seven new confirmed cases in Pawa, Boma Mangbetu, Isiro and newly affected Gombari; Gombari's case was imported from PK-51 Niania in Ituri."),
        (reports["r6"], "2026-08-06", "Haut-Uélé province in DRC remained affected. On 2026-08-06, INSP reported 13 new confirmed cases; six of its 13 health zones had been affected, and transmission remained active."),
        (reports["r7"], "2026-08-07", "Haut-Uélé province in DRC remained affected. On 2026-08-07, INSP reported four new confirmed cases; six of its 13 health zones had been affected, and transmission remained active."),
    ],
    "Tshopo": [
        (reports["r5"], "2026-08-05", "Tshopo province in DRC remained affected. On 2026-08-05, its eighth confirmed case was reported in newly affected Bafwasende health zone, which was linked to the Niania axis; six of the province's 23 health zones had been affected."),
        (reports["r6"], "2026-08-06", "Tshopo province in DRC remained affected. On 2026-08-06, INSP reported one new confirmed case, bringing the provincial cumulative total to nine; six of its 23 health zones had been affected, and transmission remained active."),
    ],
}

for province, updates in province_updates.items():
    item = open_episode(province, "province", province)
    for report, case_date, description in updates:
        item["last_confirmed_case_date"] = case_date
        item["status"] = "active"
        item["spread_description"] = description
        append_history(item, report)

south_kivu = candidates("South Kivu", "province", province="South Kivu")
if len(south_kivu) != 1:
    raise ValueError("Expected one South Kivu province entry")
south_kivu = south_kivu[0]
south_kivu["spread_description"] = "South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed and two probable cases. The latest confirmed case was dated 2026-06-10. By 2026-08-05, the report stated 57 days without a new confirmed case, beyond the 42-day threshold; the provincial episode remained ended. The confirmed fatal case had been imported from Tshopo province."
append_history(south_kivu, reports["r5"])

drc = open_episode("DRC", "country", None)
country_updates = [
    (reports["r5"], "2026-08-05", "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-05, INSP reported 80 new confirmed cases; Gombari and Bafwasende were newly affected, bringing the total to 53 affected health zones across five provinces."),
    (reports["r6"], "2026-08-06", "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-06, INSP reported 67 new confirmed cases in Ituri, North Kivu, Haut-Uélé and Tshopo; 53 health zones across five provinces had been affected."),
    (reports["r7"], "2026-08-07", "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-07, INSP reported 89 new confirmed cases in Ituri, North Kivu and Haut-Uélé; 53 health zones across five provinces had been affected, and the national outbreak remained active."),
]
for report, case_date, description in country_updates:
    drc["last_confirmed_case_date"] = case_date
    drc["status"] = "active"
    drc["spread_description"] = description
    append_history(drc, report)

new_entries = [
    {
        "source": ["INSP"],
        "report_history": [dict(reports["r5"])],
        "location": "Gethy",
        "location_level": "health_zone",
        "country": "DRC",
        "province": "Ituri",
        "first_case_date": "2026-08-05",
        "last_confirmed_case_date": "2026-08-05",
        "status": "active",
        "spread_pathway": None,
        "spread_description": "Gethy health zone in Ituri, DRC, had a fresh re-introduction after its previous outbreak episode had ended. INSP reported one new confirmed case on 2026-08-05, making the new episode active; no introduction pathway was stated.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(reports["r5"])],
        "location": "Gombari",
        "location_level": "health_zone",
        "country": "DRC",
        "province": "Haut-Uélé",
        "first_case_date": "2026-08-05",
        "last_confirmed_case_date": "2026-08-05",
        "status": "active",
        "spread_pathway": "The confirmed case was imported from PK-51 Niania in Ituri province.",
        "spread_description": "Gombari health zone in Haut-Uélé, DRC, was newly affected on 2026-08-05 by one confirmed case imported from PK-51 Niania in Ituri. It became Haut-Uélé's sixth affected health zone; the patient died and the episode was active.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(reports["r5"])],
        "location": "Bafwasende",
        "location_level": "health_zone",
        "country": "DRC",
        "province": "Tshopo",
        "first_case_date": "2026-08-05",
        "last_confirmed_case_date": "2026-08-05",
        "status": "active",
        "spread_pathway": "The case was linked to the Niania axis; the report did not state a more specific introduction mechanism.",
        "spread_description": "Bafwasende health zone in Tshopo, DRC, was newly affected on 2026-08-05 when the province's eighth confirmed case was identified in Baego health area. The report linked the extension to the Niania axis but did not state a more specific introduction mechanism; the episode was active.",
    },
]

for entry in new_entries:
    if candidates(entry["location"], entry["location_level"], province=entry["province"]) and entry["location"] not in {"Gethy"}:
        raise ValueError(f"Unexpected existing record for new location {entry['location']}")
    summary.append(entry)

for report in reports.values():
    screened.append({
        "source": "INSP",
        "date_of_screening": "2026-08-10",
        "file_name": report["file_name"],
    })

atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)

print(json.dumps({
    "summary_records": len(summary),
    "screening_records": len(screened),
    "new_entries": len(new_entries),
    "distinct_existing_revised": 22,
    "existing_source_additions": 0,
    "history_appended_existing": 31,
}, indent=2))
