import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/context-summaries")
SUMMARY_PATH = BASE / "context_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"
FILE_NAME = "2026-08-01_INSP_report.pdf"
HISTORY = {
    "source": "INSP",
    "date_report": "2026-08-02",
    "file_name": FILE_NAME,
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


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

if any(item.get("file_name") == FILE_NAME for item in screened):
    raise RuntimeError(f"{FILE_NAME} is already recorded as screened")

updates = {
    2: "Reluctance toward post-mortem swabbing and safe and dignified burial activities delays confirmation, contributes to under-ascertainment and disrupts key response activities. On 1 August, refusals linked to disbelief in Ebola were recorded in Mandima, and resistance persisted in Mambasa, Nyankunde, Mandima, Aru and Bambu.",
    14: "Epidemiological and operational data remain provisional and subject to revision through laboratory investigation, reclassification, retrospective geographic allocation, data harmonization and batch reporting. On 1 August, unresolved inconsistencies included divergent surveillance and laboratory records in Tshopo, differing frontline-worker infection totals in Ituri, and patient-movement figures in Haut-Uélé that did not reconcile.",
    16: "Contact follow-up remained below the 95% operational target but improved by 2.1 percentage points from the previous day to 80.1% nationally on 1 August. Performance was 83.4% in Ituri, 75.1% in North Kivu, 66.7% in Haut-Uélé, 66.2% in Tshopo and 100% in South Kivu; Damas, Logo and Kambala health zones in Ituri had no usable data, leaving transmission chains at risk of remaining undetected.",
    21: "Standardized treatment and transit capacity remained insufficient. On 1 August, bed occupancy was 128.4% in North Kivu, where the stated 141-bed capacity had not been reported for six cycles and only two of 11 planned treatment centres met standards, with none of 36 planned transit centres available. Five Ituri facilities were at or near capacity for confirmed patients, including Nizi at 278% and ISTM at 110%; the report linked inadequate capacity to admission delays and increased healthcare-associated transmission risk.",
    25: "Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On 1 August, North Kivu had five ambulances against 30 required, no hearses against 20 required, 50 functional motorcycles against 100 expected and six of seven required vehicles.",
    26: "Infections among healthcare and frontline personnel persisted in Ituri, North Kivu and Haut-Uélé; together with IPC implementation and PPE gaps, this indicates ongoing occupational and nosocomial exposure and erosion of an already fragile workforce. A newly confirmed infection in a frontline worker in Nizi on 1 August showed that occupational exposure was continuing.",
    44: "The proportion of alerts investigated within 24 hours remained incomplete but rose from 78.7% on 31 July to 87.2% on 1 August. Performance was 86.1% in Ituri, 89.8% in North Kivu, 25.0% in Tshopo and 100% in South Kivu; Haut-Uélé supplied no alert-management indicators and was excluded from the national total.",
    51: "Tshopo's current surveillance picture remained incomplete on 1 August: alert and points-of-entry/control indicators still relied on data through 30 July, contact follow-up was not reported for 31 July, two points of control were unreachable and points-of-entry/control reporting completeness was only 50%.",
}

expected = {
    2: ("community_behavior", "Ituri Province"),
    14: ("surveillance_data_quality", "Democratic Republic of the Congo"),
    16: ("surveillance_data_quality", "Democratic Republic of the Congo"),
    21: ("health_system", "Ituri and North Kivu provinces"),
    25: ("health_system", "Democratic Republic of the Congo"),
    26: ("health_system", "Democratic Republic of the Congo"),
    44: ("surveillance_data_quality", "Democratic Republic of the Congo"),
    51: ("surveillance_data_quality", "Tshopo Province"),
}

for index, description in updates.items():
    entry = summary[index]
    actual = (entry.get("category"), entry.get("location"))
    if actual != expected[index]:
        raise RuntimeError(f"Unexpected entry at index {index}: {actual!r}")
    if any(item.get("file_name") == FILE_NAME for item in entry["report_history"]):
        raise RuntimeError(f"Duplicate report history at index {index}")
    entry["context_description"] = description
    entry["report_history"].append(dict(HISTORY))

new_entries = [
    {
        "source": ["INSP"],
        "report_history": [dict(HISTORY)],
        "category": "community_behavior",
        "location": "Tshopo Province",
        "starting_date": "2026-08-01",
        "end_date": None,
        "context_description": "A religious leader in Kisangani was spreading messages denying that Ebola exists, an explicit misinformation condition that could undermine trust and acceptance of the response.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(HISTORY)],
        "category": "surveillance_data_quality",
        "location": "Haut-Uélé Province",
        "starting_date": "2026-08-01",
        "end_date": None,
        "context_description": "Haut-Uélé provided no alert-management slide or indicators on 1 August, so its alert data were unavailable and excluded from the national totals, creating a renewed gap in the epidemiological picture.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(HISTORY)],
        "category": "surveillance_data_quality",
        "location": "Ituri Province",
        "starting_date": "2026-08-01",
        "end_date": None,
        "context_description": "Only 13 of 32 health zones (40.6%) reported burial-pillar data on 1 August, limiting the completeness of community-death ascertainment.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(HISTORY)],
        "category": "environment_other",
        "location": "Democratic Republic of the Congo",
        "starting_date": "2026-08-01",
        "end_date": None,
        "context_description": "Adults aged 18–50 predominated among reported infections, which INSP attributed to more frequent community and occupational exposures; the share of paediatric infections indicated persistent within-household transmission.",
    },
]

summary.extend(new_entries)
screened.append(
    {
        "source": "INSP",
        "date_of_screening": "2026-08-03",
        "file_name": FILE_NAME,
    }
)

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)

print(json.dumps({"updated": len(updates), "added": len(new_entries)}, indent=2))
