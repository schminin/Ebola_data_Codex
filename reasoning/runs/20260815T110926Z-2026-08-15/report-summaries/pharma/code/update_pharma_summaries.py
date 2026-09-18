import json
import os
from pathlib import Path


ROOT = Path("/work")
SUMMARY_PATH = ROOT / "data/pharma-summaries/pharma_summary.json"
SCREENED_PATH = ROOT / "data/pharma-summaries/screened_reports.json"


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} must contain a top-level JSON array")
    return value


def atomic_write(path, value):
    temporary = path.with_name(path.name + ".tmp-pharma")
    with temporary.open("w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)
new_files = {
    "2026-08-12_INSP_report.pdf": "2026-08-13",
    "2026-08-13_INSP_report.pdf": "2026-08-14",
}
if any(item.get("file_name") in new_files for item in screened):
    raise ValueError("One or more input files is already marked as screened")

history_12 = {
    "source": "INSP",
    "date_report": "2026-08-13",
    "file_name": "2026-08-12_INSP_report.pdf",
}
history_13 = {
    "source": "INSP",
    "date_report": "2026-08-14",
    "file_name": "2026-08-13_INSP_report.pdf",
}

def has_history(entry, filename):
    return any(record.get("file_name") == filename for record in entry["report_history"])


# Existing national ETC/CTE capacity entry: 12 August report.
etc_entry = summary[2]
if "Nizi, ISTM and Bambu" not in etc_entry["pharma_description"]:
    etc_entry["pharma_description"] += (
        " INSP reported for 12 August 2026 (published 13 August 2026) that expansion "
        "of the Ebola Treatment Centres at Nizi, ISTM and Bambu was requested because of "
        "treatment-centre saturation; status at reporting: expansion requested."
    )
    if not has_history(etc_entry, history_12["file_name"]):
        etc_entry["report_history"].append(history_12)

# New aggregate Tshopo experimental-treatment update; it cannot be reliably merged with
# existing Tshopo entries because the report does not identify the intervention product or population.
experimental_entry = {
    "source": ["INSP"],
    "report_history": [history_12, history_13],
    "location": "Tshopo Province",
    "starting_date": None,
    "end_date": None,
    "pharma_description": (
        "Experimental treatment in Tshopo Province: INSP reported that 17 people had benefited "
        "cumulatively as of 12 August 2026. On 13 August 2026, 20 people had benefited "
        "cumulatively, including 11 still receiving the treatment; status at reporting: ongoing."
    ),
}
summary.append(experimental_entry)

# Existing Nia-Nia CTE entry: 13 August report.
nia_nia_entry = summary[39]
if "filling and paving work" not in nia_nia_entry["pharma_description"]:
    nia_nia_entry["pharma_description"] += (
        " INSP reported for 13 August 2026 (published 14 August 2026) that filling and paving "
        "work at the Ebola Treatment Centre of Nia-Nia was continuing; status at reporting: "
        "fitting-out work ongoing."
    )
    if not has_history(nia_nia_entry, history_13["file_name"]):
        nia_nia_entry["report_history"].append(history_13)

for filename in new_files:
    screened.append({
        "source": "INSP",
        "date_of_screening": "2026-08-15",
        "file_name": filename,
    })

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
print(json.dumps({
    "new_pi_entries": 1,
    "existing_source_updates": 0,
    "existing_description_or_date_updates": 2,
    "existing_history_appends": 2,
    "screened": 2,
}))
