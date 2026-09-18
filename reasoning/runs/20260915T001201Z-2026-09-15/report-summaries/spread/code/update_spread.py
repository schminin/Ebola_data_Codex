import json
import os
import tempfile

ROOT = "/work"
SUMMARY = os.path.join(ROOT, "data/spread-summaries/spread_summary.json")
SCREENED = os.path.join(ROOT, "data/spread-summaries/screened_reports.json")

with open(SUMMARY, encoding="utf-8") as f:
    entries = json.load(f)
with open(SCREENED, encoding="utf-8") as f:
    screened = json.load(f)
if not isinstance(entries, list) or not isinstance(screened, list):
    raise ValueError("Both persistent JSON files must contain arrays")

stats = {"date_updates": 0, "source_updates": 0, "history_appends": 0}

def get_entry(location, level, province=None):
    candidates = [x for x in entries if x.get("location") == location and
                  x.get("location_level") == level and x.get("country") == "DRC" and
                  x.get("province") == province]
    if not candidates:
        raise KeyError(f"No existing entry: {location} / {level} / {province}")
    active = [x for x in candidates if x.get("status") != "ended"]
    return max(active or candidates, key=lambda x: x.get("last_confirmed_case_date") or "")

def append_history(entry, source, report_date, file_name):
    if any(h.get("file_name") == file_name for h in entry.get("report_history", [])):
        return
    entry.setdefault("report_history", []).append({
        "source": source, "date_report": report_date, "file_name": file_name
    })
    stats["history_appends"] += 1

def update(location, level, province, case_date, source, report_date, file_name, description):
    entry = get_entry(location, level, province)
    changed = False
    if source not in entry.setdefault("source", []):
        entry["source"].append(source)
        stats["source_updates"] += 1
        changed = True
    old_date = entry.get("last_confirmed_case_date")
    if old_date is None or case_date > old_date:
        entry["last_confirmed_case_date"] = case_date
        changed = True
    if entry.get("status") != "active":
        entry["status"] = "active"
        changed = True
    old_desc = entry.get("spread_description") or ""
    if description not in old_desc:
        entry["spread_description"] = old_desc.rstrip() + (" " if old_desc.rstrip() else "") + description
        changed = True
    if changed:
        stats["date_updates"] += 1
        append_history(entry, source, report_date, file_name)

def daily_description(source_label, date, count, level, location, province):
    place = f"{location} {level.replace('_', ' ')}" if level != "province" else f"{location} Province"
    if level == "health_zone":
        place += f", {province} Province"
    noun = "case" if count == 1 else "cases"
    return (f"{source_label} reported {count} new confirmed {noun} in {place} on {date}; "
            f"the most recent confirmed-case date advances to {date} and the outbreak is active.")

# Africa CDC brief with reporting date 8 September and publication date 9 September.
update("Tshopo", "province", "Tshopo", "2026-09-08", "AfricaCDC", "2026-09-09",
       "2026-09-08_bundibugyo_sitrep.pdf",
       "Africa CDC reported 2 new confirmed cases in Tshopo Province on 2026-09-08; the most recent confirmed-case date advances to 2026-09-08 and the outbreak remains active.")

def apply_insp(reporting_date, publication_date, file_name, provincial, zones):
    for province, count in provincial.items():
        update(province, "province", province, reporting_date, "INSP", publication_date, file_name,
               daily_description("INSP", reporting_date, count, "province", province, province))
    update("DRC", "country", None, reporting_date, "INSP", publication_date, file_name,
           daily_description("INSP", reporting_date, sum(provincial.values()), "country", "DRC", None))
    for province, location, count in zones:
        update(location, "health_zone", province, reporting_date, "INSP", publication_date, file_name,
               daily_description("INSP", reporting_date, count, "health_zone", location, province))

apply_insp(
    "2026-09-11", "2026-09-12", "2026-09-11_INSP_report.pdf",
    {"Ituri": 33, "North Kivu": 50, "Haut-Uélé": 6, "Tshopo": 1, "Bas-Uélé": 1},
    [
        ("Ituri", "Bambu", 1), ("Ituri", "Bunia", 12), ("Ituri", "Komanda", 4),
        ("Ituri", "Mandima", 2), ("Ituri", "Mongbwalu", 5), ("Ituri", "Nia-Nia", 3),
        ("Ituri", "Nizi", 2), ("Ituri", "Rwampara", 1), ("Ituri", "Tchomia", 3),
        ("North Kivu", "Beni", 9), ("North Kivu", "Butembo", 5),
        ("North Kivu", "Kalunguta", 5), ("North Kivu", "Katwa", 14),
        ("North Kivu", "Lubero", 5), ("North Kivu", "Mabalako", 1),
        ("North Kivu", "Masereka", 4), ("North Kivu", "Musienene", 3),
        ("North Kivu", "Mutwanga", 2), ("North Kivu", "Vuhovi", 2),
        ("Haut-Uélé", "Isiro", 1), ("Haut-Uélé", "Pawa", 5),
        ("Tshopo", "Bafwasende", 1), ("Bas-Uélé", "Ganga", 1),
    ],
)

apply_insp(
    "2026-09-12", "2026-09-13", "2026-09-12_INSP_report.pdf",
    {"Ituri": 44, "North Kivu": 37, "Haut-Uélé": 3, "Tshopo": 3},
    [
        ("Ituri", "Bunia", 14), ("Ituri", "Damas", 3), ("Ituri", "Komanda", 5),
        ("Ituri", "Lita", 3), ("Ituri", "Mandima", 1), ("Ituri", "Mangala", 2),
        ("Ituri", "Mongbwalu", 4), ("Ituri", "Nia-Nia", 5), ("Ituri", "Rwampara", 6),
        ("Ituri", "Tchomia", 1), ("North Kivu", "Beni", 14), ("North Kivu", "Biena", 1),
        ("North Kivu", "Butembo", 6), ("North Kivu", "Kalunguta", 1),
        ("North Kivu", "Katwa", 10), ("North Kivu", "Masereka", 1),
        ("North Kivu", "Musienene", 2), ("North Kivu", "Mutwanga", 1),
        ("North Kivu", "Vuhovi", 1), ("Haut-Uélé", "Boma Mangbetu", 3),
        ("Tshopo", "Bafwasende", 2), ("Tshopo", "Mangobo", 1),
    ],
)

new_files = [
    ("AfricaCDC", "2026-09-05_bundibugyo_sitrep.pdf"),
    ("AfricaCDC", "2026-09-07_bundibugyo_sitrep.pdf"),
    ("AfricaCDC", "2026-09-08_bundibugyo_sitrep.pdf"),
    ("INSP", "2026-09-11_INSP_report.pdf"),
    ("INSP", "2026-09-12_INSP_report.pdf"),
]
seen = {x.get("file_name") for x in screened}
for source, file_name in new_files:
    if file_name in seen:
        raise ValueError(f"Unexpected previously screened file: {file_name}")
    screened.append({"source": source, "date_of_screening": "2026-09-15", "file_name": file_name})

def atomic_dump(path, payload):
    directory = os.path.dirname(path)
    fd, temp_path = tempfile.mkstemp(prefix=".spread-", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(temp_path, path)
    except Exception:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise

atomic_dump(SUMMARY, entries)
atomic_dump(SCREENED, screened)
print(json.dumps(stats))
