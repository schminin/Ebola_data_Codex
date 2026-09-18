import json
import os
import tempfile
from pathlib import Path


SCREENING_PATH = Path("/work/data/context-summaries/screened_reports.json")
SUMMARY_PATH = Path("/work/data/context-summaries/context_summary.json")
SCREENING_DATE = "2026-07-27"

INSP_FILES = [
    "insp_sitrep__national_cumulative_confirmed_cases__daily.csv",
    "insp_sitrep__national_cumulative_confirmed_deaths__daily.csv",
    "insp_sitrep__national_cumulative_recovered_cases__daily.csv",
    "insp_sitrep__national_cumulative_suspected_cases__daily.csv",
    "insp_sitrep__national_cumulative_suspected_deaths__daily.csv",
    "insp_sitrep__national_suspected_cases_in_isolation__daily.csv",
    "insp_sitrep__national_suspected_cases_under_investigation__daily.csv",
]


def load_array(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write_json(path: Path, value):
    descriptor, temporary_name = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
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


screening = load_array(SCREENING_PATH)
summary = load_array(SUMMARY_PATH)

existing_names = {record.get("file_name") for record in screening}
new_records = [
    {
        "source": "INSP",
        "date_of_screening": SCREENING_DATE,
        "file_name": file_name,
    }
    for file_name in INSP_FILES
    if file_name not in existing_names
]

if len(new_records) != len(INSP_FILES):
    duplicates = sorted(set(INSP_FILES) & existing_names)
    raise RuntimeError(f"Unexpected pre-existing screening records: {duplicates}")

# Validate the untouched summary before committing the screening-log update.
allowed_sources = {"AfricaCDC", "AfroWHO", "INSP"}
for index, record in enumerate(summary):
    sources = record.get("source")
    if not isinstance(sources, list) or not sources:
        raise ValueError(f"Invalid source array in summary record {index}")
    if len(sources) != len(set(sources)) or not set(sources) <= allowed_sources:
        raise ValueError(f"Invalid or duplicate sources in summary record {index}")
    history = record.get("report_history")
    if not isinstance(history, list):
        raise ValueError(f"Invalid report_history in summary record {index}")

screening.extend(new_records)
atomic_write_json(SCREENING_PATH, screening)
print(json.dumps({"screening_records_appended": len(new_records), "summary_records": len(summary)}))
