import json
import os
import tempfile
from pathlib import Path

BASE = Path("/work/data/spread-summaries")
SUMMARY = BASE / "spread_summary.json"
SCREENED = BASE / "screened_reports.json"
FILE_NAME = "2026-07-30_INSP_report.pdf"
REPORT_DATE = "2026-07-31"
SCREEN_DATE = "2026-08-01"
HISTORY = {"source": "INSP", "date_report": REPORT_DATE, "file_name": FILE_NAME}


def read_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} is not a JSON array")
    return value


def atomic_write(path, value):
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


summary = read_array(SUMMARY)
screened = read_array(SCREENED)

if any(item.get("file_name") == FILE_NAME for item in screened):
    raise ValueError(f"{FILE_NAME} is already screened")


def find(location, level, country="DRC", province=None):
    matches = [
        item for item in summary
        if item.get("location") == location
        and item.get("location_level") == level
        and item.get("country") == country
        and item.get("province") == province
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one match for {location}/{level}/{province}; found {len(matches)}")
    return matches[0]


def append_history(item):
    history = item.setdefault("report_history", [])
    if not any(entry.get("file_name") == FILE_NAME for entry in history):
        history.append(dict(HISTORY))


daily_zones = {
    ("Aungba", "Ituri"): "3",
    ("Bambu", "Ituri"): "1",
    ("Bunia", "Ituri"): "32",
    ("Damas", "Ituri"): "1",
    ("Kilo", "Ituri"): "1",
    ("Lita", "Ituri"): "2",
    ("Mangala", "Ituri"): "1",
    ("Mongbwalu", "Ituri"): "1",
    ("Nia Nia", "Ituri"): "1",
    ("Nizi", "Ituri"): "1",
    ("Rimba", "Ituri"): "1",
    ("Rwampara", "Ituri"): "7",
    ("Butembo", "North Kivu"): "4",
    ("Katwa", "North Kivu"): "8",
    ("Kyondo", "North Kivu"): "1",
    ("Musienene", "North Kivu"): "2",
    ("Boma Mangbetu", "Haut-Uélé"): "4",
    ("Isiro", "Haut-Uélé"): "2",
}

for (location, province), count in daily_zones.items():
    item = find(location, "health_zone", province=province)
    item["last_confirmed_case_date"] = "2026-07-30"
    item["status"] = "active"
    first_note = (
        f" It was already affected when first explicitly listed; no reliable first-case date was stated."
        if item.get("first_case_date") is None else ""
    )
    qualifier = " (including one repeat-positive sample)" if location == "Isiro" else ""
    item["spread_description"] = (
        f"{location} health zone in {province}, DRC, reported confirmed Bundibugyo virus disease."
        f"{first_note} On 2026-07-30, the report recorded {count} new confirmed case"
        f"{'s' if count != '1' else ''}{qualifier}, establishing that the zone remained active."
    )
    append_history(item)


province_updates = {
    "Ituri": "Ituri province in DRC remained the outbreak epicentre among five affected provinces. The report recorded 52 new confirmed cases on 2026-07-30 across 12 already-affected health zones, so provincial transmission remained active.",
    "North Kivu": "North Kivu province in DRC remained affected. The report recorded 15 new confirmed cases on 2026-07-30 in Butembo, Katwa, Kyondo, and Musienene health zones, so provincial transmission remained active.",
    "Haut-Uélé": "Haut-Uélé province in DRC remained affected; its initial cases were imported or reclassified from Nia Nia Health Zone in Ituri. The report recorded six new confirmed cases on 2026-07-30 in Boma Mangbetu and Isiro, so provincial transmission remained active.",
}
for location, description in province_updates.items():
    item = find(location, "province", province=location)
    item["last_confirmed_case_date"] = "2026-07-30"
    item["status"] = "active"
    item["spread_description"] = description
    append_history(item)


tshopo = find("Tshopo", "province", province="Tshopo")
tshopo["last_confirmed_case_date"] = "2026-07-29"
tshopo["status"] = "active"
tshopo["spread_description"] = (
    "Tshopo province in DRC remained affected by confirmed Bundibugyo virus disease. "
    "Earlier provincial cases were linked to transmission originating in Nia Nia Health Zone, Ituri. "
    "The province attributed its seventh confirmed case, confirmed on 2026-07-29, to Wanie-Rukula health zone, "
    "although that geographic classification was still pending harmonization. This made the province active."
)
append_history(tshopo)


drc = find("DRC", "country", country="DRC", province=None)
drc["last_confirmed_case_date"] = "2026-07-30"
drc["status"] = "active"
drc["spread_description"] = (
    "Laboratory testing confirmed Bundibugyo virus disease in DRC on 2026-05-14, and the country officially declared "
    "the outbreak on 2026-05-15. On 2026-07-30, active transmission continued in five provinces; the official total "
    "remained 49 affected health zones, while Wanie-Rukula's attribution as a fifth affected Tshopo health zone awaited harmonization."
)
append_history(drc)


miti = find("Miti-Murhesa", "health_zone", province="South Kivu")
miti["spread_description"] = (
    "Miti-Murhesa health zone in South Kivu, DRC, reported confirmed Bundibugyo virus disease. It was already affected "
    "when first explicitly listed in 2026-05-21 reporting; no reliable first-case date was stated. The most recent "
    "explicitly supported confirmed-case date is 2026-05-20. As of 2026-07-30, it had reached 65 days without a new "
    "confirmed case, well past the 42-day threshold, and its outbreak episode was ended."
)
append_history(miti)


summary.append({
    "source": ["INSP"],
    "report_history": [dict(HISTORY)],
    "location": "Kabondo",
    "location_level": "health_zone",
    "country": "DRC",
    "province": "Tshopo",
    "first_case_date": None,
    "last_confirmed_case_date": None,
    "status": None,
    "spread_pathway": None,
    "spread_description": (
        "Kabondo health zone in Tshopo, DRC, was explicitly listed as affected and had one cumulative confirmed "
        "Bundibugyo virus disease case as of 2026-07-30. The report did not reliably state the first or latest case date, "
        "the introduction pathway, or enough timing detail to determine current status."
    ),
})

summary.append({
    "source": ["INSP"],
    "report_history": [dict(HISTORY)],
    "location": "Wanie-Rukula",
    "location_level": "health_zone",
    "country": "DRC",
    "province": "Tshopo",
    "first_case_date": "2026-07-29",
    "last_confirmed_case_date": "2026-07-29",
    "status": "active",
    "spread_pathway": None,
    "spread_description": (
        "Wanie-Rukula health zone in Tshopo, DRC, was newly attributed the province's seventh confirmed Bundibugyo "
        "virus disease case, confirmed on 2026-07-29. This would make it Tshopo's fifth affected health zone, but the "
        "geographic classification was still pending harmonization with the provincial health division. No introduction "
        "pathway was stated."
    ),
})

screened.append({"source": "INSP", "date_of_screening": SCREEN_DATE, "file_name": FILE_NAME})

atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)
