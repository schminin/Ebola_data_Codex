import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/npi-summaries")
SUMMARY_PATH = BASE / "npi_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"


def load_array(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return data


def atomic_write(path, data):
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

updates = {
    1: (
        "DRC operated and progressively expanded points of entry and points of control in affected provinces, "
        "screening travellers for BVD symptoms, directing handwashing, providing Ebola messages, detecting alerts, "
        "and referring validated alerts. By 26 July, all 76 planned sites were operational and 96.8% of 152,039 "
        "travellers passing through screening sites during the reporting period were screened.",
        [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-28",
                "file_name": "2026-07-26_afro_who_reports.pdf",
            }
        ],
    ),
    2: (
        "Suspected and confirmed BVD cases in DRC were isolated in treatment or transit facilities, while standardized "
        "treatment and isolation capacity was established and expanded in affected health zones, including Bunia, "
        "Rwampara, Bambu, and Kasenyi. By 26 July, national capacity had increased to 941 isolation and treatment beds, "
        "with 723 patients in isolation.",
        [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-28",
                "file_name": "2026-07-26_afro_who_reports.pdf",
            }
        ],
    ),
    3: (
        "DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including "
        "deployments to Bunia, Mongbwalu, Mahagi, and additional health zones, alongside expanded PCR and GeneXpert "
        "testing. By late July, 19 diagnostic laboratories and testing units were reported operational across Ituri, "
        "South Kivu, Tshopo, Haut-Uélé, and North Kivu, in addition to INRB laboratories in Kinshasa and Goma.",
        [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-28",
                "file_name": "2026-07-26_afro_who_reports.pdf",
            }
        ],
    ),
    4: (
        "IPC measures were implemented and reinforced in DRC health facilities through screening and triage "
        "improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, "
        "bio-cleaning, PPE use, and distribution of IPC supplies. By 26 July, more than 1,000 frontline workers and SDB "
        "team members had received IPC training, more than 115 screening and triage points had been established, and "
        "more than 130 IPC kits had been distributed to health facilities. On 26 July, 40 health workers at Bas-Uélé "
        "General Referral Hospital were briefed on IPC and IPC supplies were handed over; on 27 July, 141 North Kivu "
        "health facilities received IPC follow-up and support and 490 facility providers were briefed.",
        [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-28",
                "file_name": "2026-07-26_afro_who_reports.pdf",
            },
            {
                "source": "INSP",
                "date_report": "2026-07-27",
                "file_name": "2026-07-26_INSP_report.pdf",
            },
            {
                "source": "INSP",
                "date_report": "2026-07-28",
                "file_name": "2026-07-27_INSP_report.pdf",
            },
        ],
    ),
    5: (
        "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, "
        "health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. By 26 July, "
        "more than 450 activated IPC rings had contributed to decontamination of over 1,000 households and health "
        "facilities; on 27 July, three case households and 10 health facilities used by cases were decontaminated in "
        "North Kivu.",
        [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-28",
                "file_name": "2026-07-26_afro_who_reports.pdf",
            },
            {
                "source": "INSP",
                "date_report": "2026-07-28",
                "file_name": "2026-07-27_INSP_report.pdf",
            },
        ],
    ),
    6: (
        "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected "
        "DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. By 27 July, "
        "additional SDB teams had been trained in Nia-Nia, Fataki, Kasenyi, and Rwampara health zones.",
        [
            {
                "source": "INSP",
                "date_report": "2026-07-28",
                "file_name": "2026-07-27_INSP_report.pdf",
            }
        ],
    ),
    7: (
        "WASH measures in DRC included installing or supplying handwashing stations in health facilities, schools, "
        "examination centres, markets, points of entry, and other public sites, providing chlorine and hygiene materials, "
        "and training staff in chlorine preparation and cleaning. On 26 July, 30 hygienists at Buta General Referral "
        "Hospital in Bas-Uélé received training and simulation exercises on hand hygiene, PPE use, bio-cleaning, and "
        "preparation of chlorine solutions.",
        [
            {
                "source": "INSP",
                "date_report": "2026-07-27",
                "file_name": "2026-07-26_INSP_report.pdf",
            }
        ],
    ),
}

expected_locations = {
    1: "national",
    2: "national",
    3: "national",
    4: "national",
    5: "national",
    6: "national",
    7: "national",
}

for index, (description, histories) in updates.items():
    record = summary[index]
    if record.get("location") != expected_locations[index]:
        raise ValueError(f"Unexpected record at summary index {index}")
    record["npi_description"] = description
    existing_files = {
        item.get("file_name")
        for item in record.get("report_history", [])
        if item.get("file_name") is not None
    }
    for history in histories:
        if history["file_name"] not in existing_files:
            record["report_history"].append(history)
            existing_files.add(history["file_name"])

new_screening_records = [
    {
        "source": "INSP",
        "date_of_screening": "2026-07-29",
        "file_name": "2026-07-26_INSP_report.pdf",
    },
    {
        "source": "AfroWHO",
        "date_of_screening": "2026-07-29",
        "file_name": "2026-07-26_afro_who_reports.pdf",
    },
    {
        "source": "INSP",
        "date_of_screening": "2026-07-29",
        "file_name": "2026-07-27_INSP_report.pdf",
    },
]
screened_names = {item.get("file_name") for item in screened}
for record in new_screening_records:
    if record["file_name"] not in screened_names:
        screened.append(record)
        screened_names.add(record["file_name"])

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
