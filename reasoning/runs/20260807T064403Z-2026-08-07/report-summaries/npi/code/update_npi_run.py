import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/npi-summaries")
SUMMARY_PATH = BASE / "npi_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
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

descriptions = {
    0: (
        "DRC response teams carried out alert management and investigations, active case finding, retrospective reviews "
        "of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and "
        "cross-border surveillance across affected and at-risk areas. On 4 August, teams saw 13,393 of 17,781 contacts "
        "under follow-up nationally (75.3%); all 55 contacts under follow-up in South Kivu were seen, including 44 staying "
        "in designated accommodation."
    ),
    1: (
        "DRC operated points of entry and points of control in affected provinces, screening travellers for Ebola symptoms, "
        "directing handwashing, providing prevention messages, detecting alerts, isolating suspected cases, and referring "
        "validated alerts. On 4 August, reporting sites recorded 108,150 travellers; 96.6% were screened, 96.6% washed their "
        "hands, and 99.2% received information. Six live alerts detected at Mudzi Bala in Ituri were isolated, validated, "
        "and referred to the Bunia Ebola treatment centre."
    ),
    2: (
        "Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized "
        "treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, "
        "Bambu, Kasenyi, and the newly opened 120-bed Rwankole Ebola treatment centre. At the end of 4 August, 674 patients "
        "were reported in isolation: 468 in Ituri, 186 in North Kivu, three in Tshopo, and 17 suspected cases in South Kivu; "
        "Haut-Uele data were unavailable."
    ),
    3: (
        "DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including deployments "
        "to Bunia, Mongbwalu, Mahagi, and additional health zones, alongside expanded PCR and GeneXpert testing. On 4 August, "
        "samples were tested in Ituri, North Kivu, Haut-Uele, and South Kivu; Tshopo received 12 suspect-case samples from "
        "Bas-Uele and briefed laboratory and Red Cross personnel on Ebola diagnosis, biosafety, swabbing, and sample transport."
    ),
    4: (
        "IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, "
        "facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE "
        "use, and distribution of IPC supplies. On 4 August, teams supported 26 facilities and trained 112 frontline workers "
        "in Ituri; in North Kivu, they supported 36 facilities and briefed 158 providers; and in Tshopo, they assessed eight "
        "facilities, supported seven, and briefed 22 providers."
    ),
    5: (
        "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, "
        "health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 4 August, "
        "Ituri teams opened 27 IPC rings, decontaminated all 57 identified sites, four health facilities, 27 vehicles, and 55 "
        "of 82 case households within 48 hours. North Kivu teams decontaminated four health facilities, while Tshopo teams "
        "decontaminated the household of the Baego case in Bafwasende."
    ),
    6: (
        "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC "
        "provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. On 4 August, teams "
        "completed 75 safe and dignified burials in Ituri and 48 in North Kivu; training of two additional burial teams in "
        "Lita continued for a second day."
    ),
    8: (
        "DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, "
        "local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport "
        "sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote "
        "isolation and safe burial. On 4 August, these activities continued across affected provinces; Ituri teams reached "
        "4,112 people at home, 3,603 through educational talks, and 4,558 through mass sensitization, while Haut-Uele teams "
        "reached 1,271 people at home and 963 through mass sensitization."
    ),
}

history_item = {
    "source": "INSP",
    "date_report": "2026-08-05",
    "file_name": "2026-08-04_INSP_report.pdf",
}

for index, description in descriptions.items():
    entry = summary[index]
    if entry.get("npi_description") == description:
        continue
    if any(item.get("file_name") == history_item["file_name"] for item in entry.get("report_history", [])):
        raise ValueError(f"Entry {index} already has history for {history_item['file_name']}")
    entry["npi_description"] = description
    entry.setdefault("report_history", []).append(history_item.copy())

new_screening = [
    {
        "source": "AfroWHO",
        "date_of_screening": "2026-08-07",
        "file_name": "2026-08-02_afro_who_reports.pdf",
    },
    {
        "source": "INSP",
        "date_of_screening": "2026-08-07",
        "file_name": "2026-08-04_INSP_report.pdf",
    },
]

existing_names = {item.get("file_name") for item in screened}
for record in new_screening:
    if record["file_name"] not in existing_names:
        screened.append(record)
        existing_names.add(record["file_name"])

for entry in summary:
    sources = entry.get("source")
    if not isinstance(sources, list) or len(sources) != len(set(sources)):
        raise ValueError("Invalid or duplicate source array")
    histories = entry.get("report_history")
    names = [item.get("file_name") for item in histories]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate report_history file name in an NPI entry")

screen_names = [item.get("file_name") for item in screened]
if len(screen_names) != len(set(screen_names)):
    raise ValueError("Duplicate file name in screening log")

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
