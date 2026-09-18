import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/spread-summaries")
SUMMARY_PATH = BASE / "spread_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"

REPORT_25 = {
    "source": "AfricaCDC",
    "date_report": "2026-07-26",
    "file_name": "2026-07-25_bundibugyo_sitrep.pdf",
}
REPORT_27 = {
    "source": "AfricaCDC",
    "date_report": "2026-07-28",
    "file_name": "2026-07-27_bundibugyo_sitrep.pdf",
}


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise


def find_unique(records, location, level, country, province):
    matches = [
        record
        for record in records
        if record.get("location") == location
        and record.get("location_level") == level
        and record.get("country") == country
        and record.get("province") == province
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one matching {level} record for {location}, found {len(matches)}"
        )
    return matches[0]


def append_history(record, report):
    history = record.get("report_history")
    if not isinstance(history, list):
        raise ValueError(f"Invalid report_history for {record.get('location')}")
    if not any(item.get("file_name") == report["file_name"] for item in history):
        history.append(report.copy())


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

target_names = {REPORT_25["file_name"], REPORT_27["file_name"]}
if any(item.get("file_name") in target_names for item in screened):
    raise ValueError("A target report is already present in the screening log")

miti = find_unique(summary, "Miti-Murhesa", "health_zone", "DRC", "South Kivu")
south_kivu = find_unique(summary, "South Kivu", "province", "DRC", "South Kivu")
tshopo = find_unique(summary, "Tshopo", "province", "DRC", "Tshopo")
uganda = find_unique(summary, "Uganda", "country", "Uganda", None)

# The 25 July report added exact, current silence durations for these locations.
for record in (miti, south_kivu, tshopo):
    append_history(record, REPORT_25)

# The 27 July report superseded those durations and explicitly closed Uganda's episode.
for record in (miti, south_kivu, tshopo, uganda):
    append_history(record, REPORT_27)

miti["spread_description"] = (
    "Miti-Murhesa health zone in South Kivu, DRC, reported confirmed "
    "Bundibugyo virus disease. It was already affected when first explicitly "
    "listed in 2026-05-21 reporting; no reliable first-case date was stated. "
    "The most recent explicitly supported confirmed-case date is 2026-05-20. "
    "As of 2026-07-27, it had reached 62 days without a new confirmed case, "
    "well past the 42-day threshold, and its outbreak episode was ended."
)

south_kivu["spread_description"] = (
    "South Kivu province in DRC had confirmed Bundibugyo virus disease in "
    "Miti-Murhesa health zone. As of 2026-07-27, Miti-Murhesa had reached 62 "
    "days without a new confirmed case, so the provincial outbreak episode "
    "was ended."
)

tshopo["spread_description"] = (
    "Tshopo province in DRC was newly affected by confirmed Bundibugyo virus "
    "disease in the reporting period ending 2026-07-12. Confirmed cases were "
    "reported in Lubunga, Makiso-Kisangani, and Mangobo health zones; the "
    "latest explicitly dated case was on 2026-07-11. Epidemiological "
    "investigations linked the provincial spread to transmission originating "
    "in Nia Nia Health Zone, Ituri. As of 2026-07-27, Africa CDC reported 13 "
    "days without a new confirmed case, so the province remained active under "
    "the 21-day criterion."
)

uganda["status"] = "ended"
uganda["spread_description"] = (
    "Uganda confirmed its first imported case from DRC on 2026-05-15. The "
    "latest confirmed case, a truck driver travelling on the DRC–Uganda "
    "international route, was dated 2026-06-21. Africa CDC reported that "
    "Uganda's Ministry of Health declared the outbreak over on 2026-07-28."
)

for report in (REPORT_25, REPORT_27):
    screened.append(
        {
            "source": report["source"],
            "date_of_screening": "2026-07-30",
            "file_name": report["file_name"],
        }
    )

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
