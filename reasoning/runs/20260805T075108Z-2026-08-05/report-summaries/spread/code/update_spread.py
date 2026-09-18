import json
import os
import tempfile

BASE = "/work/data/spread-summaries"
SUMMARY = os.path.join(BASE, "spread_summary.json")
SCREENED = os.path.join(BASE, "screened_reports.json")


def load_array(path):
    with open(path, "r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, temporary = tempfile.mkstemp(prefix=os.path.basename(path) + ".", suffix=".tmp", dir=BASE)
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


def find(location, level, country, province):
    matches = [
        item for item in summary
        if item.get("location") == location
        and item.get("location_level") == level
        and item.get("country") == country
        and item.get("province") == province
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one match for {location}/{level}/{country}/{province}, found {len(matches)}")
    return matches[0]


def append_history(item, source, date_report, file_name):
    if any(history.get("file_name") == file_name for history in item.get("report_history", [])):
        raise ValueError(f"Duplicate report history attempted for {item['location']}: {file_name}")
    item.setdefault("report_history", []).append({
        "source": source,
        "date_report": date_report,
        "file_name": file_name,
    })


# Africa CDC independently reported Lubero's first confirmed case and death.
lubero = find("Lubero", "health_zone", "DRC", "North Kivu")
if "AfricaCDC" not in lubero["source"]:
    lubero["source"].append("AfricaCDC")
append_history(lubero, "AfricaCDC", "2026-08-03", "2026-08-02_bundibugyo_sitrep.pdf")


insp_file = "2026-08-03_INSP_report.pdf"
health_zone_updates = {
    ("Bambu", "Ituri"): (5, "Bambu health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 5 new confirmed cases, confirming continued active transmission."),
    ("Bunia", "Ituri"): (11, "Bunia health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 11 new confirmed cases, confirming continued active transmission."),
    ("Komanda", "Ituri"): (1, "Komanda health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was explicitly reported as newly affected on 2026-05-29. On 2026-08-03, the report recorded 1 new confirmed case, confirming continued active transmission."),
    ("Lita", "Ituri"): (1, "Lita health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, the report recorded 1 new confirmed case, confirming continued active transmission."),
    ("Logo", "Ituri"): (1, "Logo health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was explicitly reported as newly affected on 2026-05-31. On 2026-08-03, the report recorded 1 new confirmed case, confirming continued active transmission."),
    ("Mangala", "Ituri"): (1, "Mangala health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, the report recorded 1 new confirmed case, confirming continued active transmission."),
    ("Mongbwalu", "Ituri"): (1, "Mongbwalu health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 1 new confirmed case, confirming continued active transmission."),
    ("Nia Nia", "Ituri"): (8, "Nia Nia health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, the report recorded 8 new confirmed cases, confirming continued active transmission."),
    ("Nizi", "Ituri"): (8, "Nizi health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 8 new confirmed cases, confirming continued active transmission."),
    ("Rwampara", "Ituri"): (19, "Rwampara health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 19 new confirmed cases, confirming continued active transmission."),
    ("Tchomia", "Ituri"): (2, "Tchomia health zone in Ituri, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 2 new confirmed cases, confirming continued active transmission."),
    ("Butembo", "North Kivu"): (2, "Butembo health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. It was already affected when first explicitly listed; no reliable first-case date was stated. On 2026-08-03, the report recorded 2 new confirmed cases, confirming continued active transmission."),
    ("Katwa", "North Kivu"): (9, "Katwa health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, the report recorded 9 new confirmed cases, confirming active transmission."),
    ("Musienene", "North Kivu"): (1, "Musienene health zone in North Kivu, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, the report recorded 1 new confirmed case, confirming active transmission."),
    ("Isiro", "Haut-Uélé"): (2, "Isiro health zone in Haut-Uélé, DRC, reported confirmed Bundibugyo virus disease. On 2026-08-03, two new confirmed cases were reported; both had died and were confirmed by swab, confirming continued active transmission."),
}

for (location, province), (_, description) in health_zone_updates.items():
    item = find(location, "health_zone", "DRC", province)
    item["last_confirmed_case_date"] = "2026-08-03"
    item["status"] = "active"
    item["spread_description"] = description
    append_history(item, "INSP", "2026-08-04", insp_file)


province_updates = {
    "Ituri": "Ituri province in DRC remained the outbreak epicentre. On 2026-08-03, 58 new confirmed cases were reported across 11 already affected health zones, confirming continued active transmission.",
    "North Kivu": "North Kivu province in DRC remained affected. On 2026-08-03, 12 new confirmed cases were reported in Katwa, Butembo and Musienene, confirming continued active transmission across the province's 12 affected health zones.",
    "Haut-Uélé": "Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. On 2026-08-03, two new confirmed cases were reported in Isiro, confirming continued active transmission in the province.",
}
for province, description in province_updates.items():
    item = find(province, "province", "DRC", province)
    item["last_confirmed_case_date"] = "2026-08-03"
    item["status"] = "active"
    item["spread_description"] = description
    append_history(item, "INSP", "2026-08-04", insp_file)

drc = find("DRC", "country", "DRC", None)
drc["last_confirmed_case_date"] = "2026-08-03"
drc["status"] = "active"
drc["spread_description"] = "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared the outbreak on 2026-05-15. On 2026-08-03, 72 new confirmed cases showed continued active transmission in Ituri, North Kivu and Haut-Uélé; no new health zone was affected, leaving 51 affected health zones across five provinces."
append_history(drc, "INSP", "2026-08-04", insp_file)

for location, level in (("Miti-Murhesa", "health_zone"), ("South Kivu", "province")):
    item = find(location, level, "DRC", "South Kivu")
    item["status"] = "ended"
    if level == "health_zone":
        item["spread_description"] = "Miti-Murhesa health zone in South Kivu, DRC, reported three cumulative confirmed cases, including one death. Its latest confirmed case was on 2026-06-10; by 2026-08-03, the report stated 54 days without a new confirmed case, beyond the 42-day threshold, so this episode remained ended."
    else:
        item["spread_description"] = "South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated 2026-06-10. By 2026-08-03 the report stated 54 days without a new confirmed case, beyond the 42-day threshold; the provincial episode remained ended."
    append_history(item, "INSP", "2026-08-04", insp_file)

new_screening = [
    {"source": "AfricaCDC", "date_of_screening": "2026-08-05", "file_name": "2026-08-02_bundibugyo_sitrep.pdf"},
    {"source": "INSP", "date_of_screening": "2026-08-05", "file_name": "2026-08-03_INSP_report.pdf"},
]
existing_names = {item.get("file_name") for item in screened}
for item in new_screening:
    if item["file_name"] in existing_names:
        raise ValueError(f"Screening record already exists: {item['file_name']}")
    screened.append(item)
    existing_names.add(item["file_name"])

atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)
