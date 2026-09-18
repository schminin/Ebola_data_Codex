import json
import os
import tempfile
from pathlib import Path


ROOT = Path("/work")
NPI_PATH = ROOT / "data/npi-summaries/npi_summary.json"
SCREENED_PATH = ROOT / "data/npi-summaries/screened_reports.json"


def load_array(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return data


def atomic_write(path, data):
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_name, path)
    except BaseException:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise


def find_entry(entries, creator_file):
    matches = [
        entry
        for entry in entries
        if any(
            item.get("file_name") == creator_file
            for item in entry.get("report_history", [])
        )
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one NPI created by {creator_file}, found {len(matches)}"
        )
    return matches[0]


def find_description_entry(entries, prefix):
    matches = [
        entry
        for entry in entries
        if entry.get("npi_description", "").startswith(prefix)
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one NPI starting with {prefix!r}, found {len(matches)}")
    return matches[0]


def append_history(entry, source, date_report, file_name):
    if any(
        item.get("file_name") == file_name
        for item in entry.get("report_history", [])
    ):
        raise ValueError(f"Duplicate report history request for {file_name}")
    entry["report_history"].append(
        {
            "source": source,
            "date_report": date_report,
            "file_name": file_name,
        }
    )


npi = load_array(NPI_PATH)
screened = load_array(SCREENED_PATH)

report_12 = "2026-07-12_afro_who_reports.pdf"
report_19 = "2026-07-19_afro_who_reports.pdf"
for report_file in (report_12, report_19):
    if any(item.get("file_name") == report_file for item in screened):
        raise ValueError(f"Report is already screened: {report_file}")

# The 12 July report adds more specific, implemented IPC details in North Kivu.
ipc = find_description_entry(
    npi, "IPC measures were implemented and reinforced in DRC health facilities"
)
expected_ipc = (
    "IPC measures were implemented and reinforced in DRC health facilities through "
    "screening and triage improvements, facility assessments, staff training and "
    "supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, "
    "and distribution of IPC supplies."
)
if ipc["npi_description"] != expected_ipc:
    raise ValueError("The existing DRC IPC entry did not match the expected input")
ipc["npi_description"] = (
    "IPC measures were implemented and reinforced in DRC health facilities through "
    "screening and triage improvements, facility assessments, staff training and "
    "supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, "
    "and distribution of IPC supplies. By 12 July, 34 providers from 17 priority "
    "North Kivu facilities had been trained."
)
append_history(ipc, "AfroWHO", "2026-07-12", report_12)

# The 19 July report provides newer, concrete capacity and implementation details.
isolation = find_entry(npi, "2026-05-17_INSP_report.pdf")
isolation["npi_description"] = (
    "Suspected and confirmed BVD cases in DRC were isolated in treatment or transit "
    "facilities, while standardized treatment and isolation capacity was established "
    "and expanded in affected health zones, including Bunia, Rwampara, Bambu, and "
    "Kasenyi. By 19 July, 22 Ebola treatment and care facilities were operational "
    "nationally, providing about 841 isolation and treatment beds."
)
append_history(isolation, "AfroWHO", "2026-07-19", report_19)

testing = find_description_entry(
    npi, "DRC decentralized diagnostic testing through mobile and point-of-care"
)
testing["npi_description"] = (
    "DRC decentralized diagnostic testing through mobile and point-of-care laboratory "
    "capacity, including deployments to Bunia, Mongbwalu, Mahagi, and additional health "
    "zones, alongside expanded PCR and GeneXpert testing. By 19 July, 16 diagnostic "
    "laboratories and testing units were operating across Ituri and North Kivu, in "
    "addition to INRB laboratories in Kinshasa and Goma."
)
append_history(testing, "AfroWHO", "2026-07-19", report_19)

ipc["npi_description"] += (
    " By 19 July, screening points had also been established in 175 Ituri health "
    "facilities and IPC kits distributed to 45 facilities."
)
append_history(ipc, "AfroWHO", "2026-07-19", report_19)

rcce = find_description_entry(
    npi, "DRC risk communication and community engagement"
)
rcce["npi_description"] = (
    "DRC risk communication and community engagement used door-to-door visits, mass "
    "sensitization, educational talks, local radio and recorded messages, social "
    "listening, religious and community leaders, schools, markets and transport sites "
    "to explain BVD prevention, support alert reporting and contact follow-up, counter "
    "rumours, and promote isolation and safe burial. By 19 July, additional RCCE "
    "personnel and anthropological expertise had been deployed to newly affected "
    "provinces."
)
append_history(rcce, "AfroWHO", "2026-07-19", report_19)

france_quarantine = find_description_entry(
    npi, "France traced five passengers who had shared a flight"
)
france_quarantine["npi_description"] = (
    "France traced five passengers who had shared a flight with the imported case, "
    "placed them in precautionary quarantine, and monitored them for symptoms; by "
    "19 July, all five had completed the 21-day monitoring period."
)
append_history(france_quarantine, "AfroWHO", "2026-07-19", report_19)

# Newly documented, distinct interventions are appended in report/date order.
npi.extend(
    [
        {
            "source": ["AfroWHO"],
            "report_history": [
                {
                    "source": "AfroWHO",
                    "date_report": "2026-07-12",
                    "file_name": report_12,
                }
            ],
            "location": "national",
            "starting_date": "2026-07-12",
            "end_date": None,
            "npi_description": (
                "Germany isolated a humanitarian worker medically evacuated from DRC "
                "with BVD in a specialized high-level isolation unit at Frankfurt "
                "University Hospital."
            ),
        },
        {
            "source": ["AfroWHO"],
            "report_history": [
                {
                    "source": "AfroWHO",
                    "date_report": "2026-07-12",
                    "file_name": report_12,
                }
            ],
            "location": "Bunia health zone",
            "starting_date": "2026-07-12",
            "end_date": None,
            "npi_description": (
                "An integrated outreach centre was established in Bunia to centrally "
                "dispatch ambulances carrying cases to transit or treatment centres and "
                "to dispatch safe and dignified burial teams."
            ),
        },
        {
            "source": ["AfroWHO"],
            "report_history": [
                {
                    "source": "AfroWHO",
                    "date_report": "2026-07-19",
                    "file_name": report_19,
                }
            ],
            "location": "Bunia and Rwampara health zones",
            "starting_date": "2026-07-19",
            "end_date": None,
            "npi_description": (
                "One hundred traditional healers in Bunia and Rwampara were sensitized "
                "on public-health and infection-prevention measures."
            ),
        },
    ]
)

screened.extend(
    [
        {
            "source": "AfroWHO",
            "date_of_screening": "2026-07-27",
            "file_name": report_12,
        },
        {
            "source": "AfroWHO",
            "date_of_screening": "2026-07-27",
            "file_name": report_19,
        },
    ]
)

atomic_write(NPI_PATH, npi)
atomic_write(SCREENED_PATH, screened)
