import json
import os
import tempfile
from pathlib import Path

BASE = Path("/work/data/spread-summaries")
SUMMARY = BASE / "spread_summary.json"
SCREENED = BASE / "screened_reports.json"


def load_array(path):
    with path.open("r", encoding="utf-8") as fh:
        value = json.load(fh)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(value, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(name, path)
    except Exception:
        try:
            os.unlink(name)
        except FileNotFoundError:
            pass
        raise


summary = load_array(SUMMARY)
screened = load_array(SCREENED)

updates = [
    {
        "location": "Kalunguta",
        "province": "North Kivu",
        "first_case_date": "2026-07-26",
        "history": {
            "source": "AfricaCDC",
            "date_report": "2026-08-05",
            "file_name": "2026-08-04_bundibugyo_sitrep.pdf",
        },
    },
    {
        "location": "Gombari",
        "province": "Haut-Uélé",
        "first_case_date": "2026-08-05",
        "history": {
            "source": "AfricaCDC",
            "date_report": "2026-08-06",
            "file_name": "2026-08-05_bundibugyo_sitrep.pdf",
        },
    },
    {
        "location": "Bafwasende",
        "province": "Tshopo",
        "first_case_date": "2026-08-05",
        "history": {
            "source": "AfricaCDC",
            "date_report": "2026-08-06",
            "file_name": "2026-08-05_bundibugyo_sitrep.pdf",
        },
    },
]

source_updates = 0
history_appends = 0
for update in updates:
    matches = [
        item
        for item in summary
        if item.get("location") == update["location"]
        and item.get("location_level") == "health_zone"
        and item.get("country") == "DRC"
        and item.get("province") == update["province"]
        and item.get("first_case_date") == update["first_case_date"]
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one episode for {update['location']}, found {len(matches)}")
    item = matches[0]
    sources = item.setdefault("source", [])
    if "AfricaCDC" not in sources:
        sources.append("AfricaCDC")
        source_updates += 1
    history = item.setdefault("report_history", [])
    filename = update["history"]["file_name"]
    if not any(entry.get("file_name") == filename for entry in history):
        history.append(update["history"])
        history_appends += 1

new_screening = [
    "2026-08-04_bundibugyo_sitrep.pdf",
    "2026-08-05_bundibugyo_sitrep.pdf",
    "2026-08-06_bundibugyo_sitrep.pdf",
    "2026-08-07_bundibugyo_sitrep.pdf",
]
known = {entry.get("file_name") for entry in screened}
for filename in new_screening:
    if filename not in known:
        screened.append(
            {
                "source": "AfricaCDC",
                "date_of_screening": "2026-08-11",
                "file_name": filename,
            }
        )
        known.add(filename)

atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)
print(json.dumps({"source_updates": source_updates, "history_appends": history_appends}))
