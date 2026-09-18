import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/spread-summaries")
SUMMARY = BASE / "spread_summary.json"
SCREENED = BASE / "screened_reports.json"

WHO_FILE = "2026-08-02_afro_who_reports.pdf"
INSP_FILE = "2026-08-04_INSP_report.pdf"
WHO_HISTORY = {"source": "AfroWHO", "date_report": "2026-08-02", "file_name": WHO_FILE}
INSP_HISTORY = {"source": "INSP", "date_report": "2026-08-05", "file_name": INSP_FILE}


def atomic_json(path, data):
    fd, name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out:
            json.dump(data, out, ensure_ascii=False, indent=2)
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
        os.replace(name, path)
    except Exception:
        try:
            os.unlink(name)
        except FileNotFoundError:
            pass
        raise


def find(records, location, level, province=None, first=None):
    matches = [
        r for r in records
        if r["location"] == location
        and r["location_level"] == level
        and r.get("province") == province
        and (first is None or r.get("first_case_date") == first)
    ]
    if len(matches) != 1:
        raise RuntimeError(f"Expected one match for {(location, level, province, first)}, got {len(matches)}")
    return matches[0]


def add_history(record, history):
    if any(h.get("file_name") == history["file_name"] for h in record["report_history"]):
        raise RuntimeError(f"History already exists for {record['location']}: {history['file_name']}")
    record["report_history"].append(dict(history))


with SUMMARY.open(encoding="utf-8") as src:
    records = json.load(src)
with SCREENED.open(encoding="utf-8") as src:
    screened = json.load(src)

if not isinstance(records, list) or not isinstance(screened, list):
    raise RuntimeError("Both JSON files must contain top-level arrays")
existing_screened = {r.get("file_name") for r in screened}
if WHO_FILE in existing_screened or INSP_FILE in existing_screened:
    raise RuntimeError("One or more mounted reports are already screened")

# WHO: advance explicit last-case dates from Table 1 where they are newer than
# the dates already stored. Preserve older first-case details and pathways.
who_date_updates = {
    ("Drodro", "Ituri"): "2026-08-01",
    ("Lolwa", "Ituri"): "2026-07-29",
    ("Mambasa", "Ituri"): "2026-08-01",
    ("Pawa", "Haut-Uélé"): "2026-08-01",
    ("Wamba", "Haut-Uélé"): "2026-08-01",
}
for (location, province), last_date in who_date_updates.items():
    r = find(records, location, "health_zone", province)
    if not (r["last_confirmed_case_date"] < last_date):
        raise RuntimeError(f"Expected advancing WHO date for {location}")
    r["last_confirmed_case_date"] = last_date
    r["status"] = "active"
    pathway_tail = f" {r['spread_pathway']}" if r.get("spread_pathway") else ""
    first_text = (
        f" It was explicitly reported as newly affected on {r['first_case_date']}."
        if r.get("first_case_date")
        else " It was already affected when first explicitly listed; no reliable first-case date was stated."
    )
    r["spread_description"] = (
        f"{location} health zone in {province}, DRC, reported confirmed Bundibugyo virus disease."
        f"{first_text} WHO's 2026-08-02 geographic table explicitly dated the latest confirmed case to "
        f"{last_date}, confirming that the zone remained active.{pathway_tail}"
    )
    add_history(r, WHO_HISTORY)

# WHO: Kabondo gains an explicit last-case date and active status.
r = find(records, "Kabondo", "health_zone", "Tshopo")
r["source"].append("AfroWHO")
r["last_confirmed_case_date"] = "2026-07-27"
r["status"] = "active"
r["spread_description"] = (
    "Kabondo health zone in Tshopo, DRC, was one of the latest affected health zones in WHO's "
    "2026-08-02 report. It had one cumulative confirmed Bundibugyo virus disease case, dated "
    "2026-07-27 as the latest case; no reliable first-case date or introduction pathway was stated."
)
add_history(r, WHO_HISTORY)

# WHO: three Tshopo zones had gone at least 21 days without a confirmed case.
for location in ("Lubunga", "Makiso-Kisangani", "Mangobo"):
    r = find(records, location, "health_zone", "Tshopo")
    r["status"] = "silent"
    r["spread_description"] = r["spread_description"].replace(
        "The zone remained active.",
        "By 2026-08-02, 22 days had passed since the latest confirmed case, placing the zone in the silent 21–42-day interval."
    ).replace(
        "and the zone remained active.",
        "and by 2026-08-02, 22 days had passed without a new confirmed case, placing the zone in the silent 21–42-day interval."
    )
    add_history(r, WHO_HISTORY)

# WHO: add the source and provenance report to already-established recent episodes.
for location, province, first in (
    ("Wanie-Rukula", "Tshopo", "2026-07-29"),
    ("Lubero", "North Kivu", "2026-08-02"),
    ("Vuhovi", "North Kivu", "2026-08-02"),
):
    r = find(records, location, "health_zone", province, first)
    if "AfroWHO" in r["source"]:
        raise RuntimeError(f"AfroWHO already present for {location}")
    r["source"].append("AfroWHO")
    add_history(r, WHO_HISTORY)

# INSP: explicit new confirmed cases on 2026-08-04 advance these active zones.
insp_zone_cases = {
    ("Bunia", "Ituri", None): 25,
    ("Nizi", "Ituri", None): 21,
    ("Rwampara", "Ituri", None): 18,
    ("Lita", "Ituri", None): 9,
    ("Mongbwalu", "Ituri", None): 5,
    ("Fataki", "Ituri", None): 5,
    ("Mangala", "Ituri", None): 2,
    ("Katwa", "North Kivu", None): 5,
    ("Butembo", "North Kivu", None): 3,
    ("Kalunguta", "North Kivu", "2026-07-26"): 1,
    ("Musienene", "North Kivu", None): 1,
    ("Isiro", "Haut-Uélé", None): 4,
}
for (location, province, first), count in insp_zone_cases.items():
    r = find(records, location, "health_zone", province, first)
    r["last_confirmed_case_date"] = "2026-08-04"
    r["status"] = "active"
    episode = " This is the continuing re-introduction episode after the earlier episode ended." if first and location == "Kalunguta" else ""
    first_note = " It was already affected when first explicitly listed; no reliable first-case date was stated." if r.get("first_case_date") is None else ""
    r["spread_description"] = (
        f"{location} health zone in {province}, DRC, reported confirmed Bundibugyo virus disease."
        f"{first_note}{episode} On 2026-08-04, INSP reported {count} new confirmed "
        f"{'case' if count == 1 else 'cases'}, confirming continued active transmission."
    )
    add_history(r, INSP_HISTORY)

# INSP: advance the affected province and country records using explicit daily case totals.
province_updates = {
    "Ituri": (85, "across seven already affected health zones"),
    "North Kivu": (10, "in Katwa, Butembo, Kalunguta and Musienene"),
    "Haut-Uélé": (4, "all in Isiro"),
}
for location, (count, where) in province_updates.items():
    r = find(records, location, "province", location)
    r["last_confirmed_case_date"] = "2026-08-04"
    r["status"] = "active"
    pathway = f" {r['spread_pathway']}" if r.get("spread_pathway") else ""
    r["spread_description"] = (
        f"{location} province in DRC remained affected. On 2026-08-04, INSP reported {count} new confirmed "
        f"cases {where}, confirming continued active transmission.{pathway}"
    )
    add_history(r, INSP_HISTORY)

r = find(records, "DRC", "country", None)
r["last_confirmed_case_date"] = "2026-08-04"
r["status"] = "active"
r["spread_description"] = (
    "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially "
    "declared the outbreak on 2026-05-15. On 2026-08-04, 99 new confirmed cases were reported in Ituri, "
    "North Kivu and Haut-Uélé; no new health zone was affected, leaving 51 affected health zones across five provinces."
)
add_history(r, INSP_HISTORY)

# INSP explicitly updates the length of South Kivu's closed episode.
r = find(records, "South Kivu", "province", "South Kivu")
r["spread_description"] = (
    "South Kivu province in DRC remained affected only in Miti-Murhesa health zone, with three cumulative confirmed "
    "cases, including a confirmed fatal case imported from Tshopo province. The latest confirmed case was dated "
    "2026-06-10. By 2026-08-04 the report stated 56 days without a new confirmed case, beyond the 42-day threshold; "
    "the provincial episode remained ended."
)
add_history(r, INSP_HISTORY)

# Integrity checks before committing either file.
allowed_sources = {"AfricaCDC", "AfroWHO", "INSP"}
for r in records:
    if len(r["source"]) != len(set(r["source"])) or not set(r["source"]) <= allowed_sources:
        raise RuntimeError(f"Invalid source array for {r['location']}")
    files = [h.get("file_name") for h in r["report_history"]]
    if len(files) != len(set(files)):
        raise RuntimeError(f"Duplicate report history for {r['location']}")

screened.extend([
    {"source": "AfroWHO", "date_of_screening": "2026-08-07", "file_name": WHO_FILE},
    {"source": "INSP", "date_of_screening": "2026-08-07", "file_name": INSP_FILE},
])
if len([r for r in screened if r.get("file_name") in {WHO_FILE, INSP_FILE}]) != 2:
    raise RuntimeError("Screening records are not unique")

atomic_json(SUMMARY, records)
atomic_json(SCREENED, screened)
print(json.dumps({"summary_records": len(records), "screened_records": len(screened)}))
