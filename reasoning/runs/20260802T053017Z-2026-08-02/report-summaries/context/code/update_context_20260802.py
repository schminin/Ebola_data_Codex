import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/context-summaries")
SUMMARY = BASE / "context_summary.json"
SCREENED = BASE / "screened_reports.json"
FILE_NAME = "2026-07-31_INSP_report.pdf"
REPORT_DATE = "2026-08-01"
HISTORY = {"source": "INSP", "date_report": REPORT_DATE, "file_name": FILE_NAME}


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} must contain a top-level JSON array")
    return value


def atomic_json(path, value):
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


summary = load_array(SUMMARY)
screened = load_array(SCREENED)

if any(item.get("file_name") == FILE_NAME for item in screened):
    raise SystemExit(f"Refusing duplicate processing: {FILE_NAME} is already screened")

updates = {
    3: (
        "Confirmed and suspected patients refused or fled isolation or referral in several facilities; reports linked some "
        "departures to community pressure, inadequate treatment-centre standards or nutritional support, undermining "
        "isolation and increasing community-transmission and mistrust risks. On 27 July, a validated alert at the Nizi point "
        "of control refused transfer to a treatment centre; on 31 July, four ambulance runs in Bunia ended in refusals."
    ),
    16: (
        "Contact follow-up remained below the 95% operational target but improved by 2.7 percentage points from the previous "
        "day to 78.0% nationally on 31 July. Performance was 80.0% in Ituri, 74.7% in North Kivu, 66.7% in Haut-Uélé and "
        "100% in South Kivu after several interruptions; Tshopo did not report, and Kambala, Damas and Mandima in Ituri and "
        "Rungu in Haut-Uélé had no usable data, leaving transmission chains at risk of remaining undetected."
    ),
    21: (
        "Standardized treatment and transit capacity remained insufficient. On 31 July, bed occupancy was 139.0% in North "
        "Kivu, where the stated 141-bed capacity had not been reported for five cycles. Six Ituri facilities were at or above "
        "capacity for confirmed patients—including Nizi at 322% and Lita at 140%—and three Ituri transit centres were saturated "
        "for suspected patients. The report linked inadequate capacity to admission delays and increased healthcare-associated "
        "transmission risk."
    ),
    25: (
        "Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On "
        "31 July, North Kivu had 8 ambulances against 30 required and no hearses against 20 required; three of Ituri's 26 "
        "ambulances were out of service. Tshopo had 4 liaison vehicles and 4 motorcycles against needs of 10 and 27 "
        "respectively, and had received only half of the promised fuel delivery."
    ),
    42: (
        "Health facilities in Tshopo faced poor waste management, insufficient waste receptacles and bins, non-functional "
        "triage services, and personnel not trained in infection prevention and control, increasing vulnerability to "
        "healthcare-associated transmission. On 31 July, an IPC assessment at the Konga Konga displaced-persons site reported "
        "a score of 19.4%."
    ),
    44: (
        "The proportion of alerts investigated within 24 hours remained incomplete and fell from 84.1% on 30 July to 78.7% on "
        "31 July. Performance was 76.8% in Ituri, 82.5% in North Kivu, 100% in Haut-Uélé and only 18.2% in South Kivu; Tshopo "
        "did not report alert data."
    ),
}

for index, description in updates.items():
    entry = summary[index]
    if any(item.get("file_name") == FILE_NAME for item in entry.get("report_history", [])):
        raise ValueError(f"Duplicate report history at summary index {index}")
    entry["context_description"] = description
    entry.setdefault("report_history", []).append(dict(HISTORY))

summary.extend(
    [
        {
            "source": ["INSP"],
            "report_history": [dict(HISTORY)],
            "category": "surveillance_data_quality",
            "location": "Tshopo Province",
            "starting_date": "2026-07-31",
            "end_date": None,
            "context_description": (
                "Tshopo did not report its alert, contact-follow-up or points-of-entry/control data for 31 July, leaving multiple "
                "daily surveillance indicators unavailable."
            ),
        },
        {
            "source": ["INSP"],
            "report_history": [dict(HISTORY)],
            "category": "funding_resources",
            "location": "Ituri Province",
            "starting_date": "2026-07-31",
            "end_date": None,
            "context_description": (
                "Costing for continuity of essential services at 163 shortlisted health facilities estimated a monthly need of "
                "US$2.21–3.98 million; only 43 of the facilities already received partner support."
            ),
        },
    ]
)

screened.append(
    {"source": "INSP", "date_of_screening": "2026-08-02", "file_name": FILE_NAME}
)

atomic_json(SUMMARY, summary)
atomic_json(SCREENED, screened)

print(json.dumps({"summary_records": len(summary), "screened_records": len(screened), "updated": len(updates), "added": 2}))
