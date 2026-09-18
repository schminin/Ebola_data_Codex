import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/spread-summaries")
SUMMARY = BASE / "spread_summary.json"
SCREENED = BASE / "screened_reports.json"


with SUMMARY.open(encoding="utf-8") as f:
    records = json.load(f)
with SCREENED.open(encoding="utf-8") as f:
    screened = json.load(f)

if not isinstance(records, list) or not isinstance(screened, list):
    raise ValueError("Both output files must contain top-level JSON arrays")


def find(location, level, country, province):
    matches = [
        r
        for r in records
        if r.get("location") == location
        and r.get("location_level") == level
        and r.get("country") == country
        and r.get("province") == province
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one match for {location}/{level}/{country}/{province}, "
            f"found {len(matches)}"
        )
    return matches[0]


def cite(record, report_date, file_name):
    if not any(h.get("file_name") == file_name for h in record["report_history"]):
        record["report_history"].append(
            {
                "source": "AfroWHO",
                "date_report": report_date,
                "file_name": file_name,
            }
        )


def add_source(record):
    if "AfroWHO" not in record["source"]:
        record["source"].append("AfroWHO")


file12 = "2026-07-12_afro_who_reports.pdf"
file19 = "2026-07-19_afro_who_reports.pdf"

# Situation Report 09 (data as of and published 2026-07-12):
# add WHO provenance to locations first supported by this WHO report.
for key in [
    ("Wamba", "health_zone", "DRC", "Haut-Uélé"),
    ("Ariwara", "health_zone", "DRC", "Ituri"),
    ("Boga", "health_zone", "DRC", "Ituri"),
    ("Lubunga", "health_zone", "DRC", "Tshopo"),
    ("Makiso-Kisangani", "health_zone", "DRC", "Tshopo"),
    ("Mangobo", "health_zone", "DRC", "Tshopo"),
    ("Haut-Uélé", "province", "DRC", "Haut-Uélé"),
    ("Tshopo", "province", "DRC", "Tshopo"),
]:
    record = find(*key)
    add_source(record)
    cite(record, "2026-07-12", file12)

# Explicit table dates that improve existing values.
aungba = find("Aungba", "health_zone", "DRC", "Ituri")
aungba["last_confirmed_case_date"] = "2026-06-19"
aungba["status"] = "silent"
aungba["spread_description"] = (
    "Aungba health zone in Ituri, DRC, reported confirmed Bundibugyo virus "
    "disease. It was explicitly reported as newly affected on 2026-05-29. "
    "The latest confirmed case was dated 2026-06-19; by 2026-07-12, the zone "
    "had gone 23 days without a confirmed case and was silent under the "
    "21-day criterion."
)
cite(aungba, "2026-07-12", file12)

lubunga = find("Lubunga", "health_zone", "DRC", "Tshopo")
lubunga["last_confirmed_case_date"] = "2026-07-11"
lubunga["spread_description"] = (
    "Lubunga health zone in Tshopo, DRC, reported confirmed Bundibugyo virus "
    "disease. It was explicitly reported as newly affected on 2026-07-07. "
    "WHO's 2026-07-12 geographic table explicitly dated the latest confirmed "
    "case to 2026-07-11. The zone remained active. A confirmed patient had "
    "escaped from Nia Nia Hospital in Ituri and was found in Lubunga."
)

makiso = find("Makiso-Kisangani", "health_zone", "DRC", "Tshopo")
makiso["last_confirmed_case_date"] = "2026-07-11"
makiso["spread_description"] = (
    "Makiso-Kisangani health zone in Tshopo, DRC, reported confirmed "
    "Bundibugyo virus disease and was newly affected in the reporting period "
    "ending 2026-07-12. The latest confirmed case was dated 2026-07-11, and "
    "the zone remained active. Epidemiological investigations linked the "
    "Tshopo cases to transmission originating in Nia Nia Health Zone, Ituri."
)

mangobo = find("Mangobo", "health_zone", "DRC", "Tshopo")
mangobo["last_confirmed_case_date"] = "2026-07-11"
mangobo["spread_description"] = (
    "Mangobo health zone in Tshopo, DRC, reported confirmed Bundibugyo virus "
    "disease and was newly affected in the reporting period ending "
    "2026-07-12. The latest confirmed case was dated 2026-07-11, and the zone "
    "remained active. Epidemiological investigations linked the Tshopo cases "
    "to transmission originating in Nia Nia Health Zone, Ituri."
)

tshopo = find("Tshopo", "province", "DRC", "Tshopo")
tshopo["last_confirmed_case_date"] = "2026-07-11"
tshopo["spread_description"] = (
    "Tshopo province in DRC was newly affected by confirmed Bundibugyo virus "
    "disease in the reporting period ending 2026-07-12. Confirmed cases were "
    "reported in Lubunga, Makiso-Kisangani, and Mangobo health zones; the "
    "latest case was dated 2026-07-11. Epidemiological investigations linked "
    "the provincial spread to transmission originating in Nia Nia Health "
    "Zone, Ituri."
)

uganda = find("Uganda", "country", "Uganda", None)
uganda["status"] = "silent"
uganda["spread_description"] = (
    "Uganda confirmed its first imported case from DRC on 2026-05-15. The "
    "latest confirmed case, a truck driver travelling on the DRC–Uganda "
    "international route, was dated 2026-06-21. By 2026-07-12, Uganda had "
    "gone 21 days without another confirmed case, with no evidence of ongoing "
    "transmission, and was silent rather than declared over."
)
cite(uganda, "2026-07-12", file12)

kampala = find("Kampala", "province", "Uganda", "Kampala")
kampala["status"] = "silent"
kampala["spread_description"] = (
    "Kampala, Uganda, reported imported and linked confirmed cases. The first "
    "was confirmed on 2026-05-15 and the latest confirmed case was dated "
    "2026-06-21. By 2026-07-12, 21 days had passed without another confirmed "
    "case, placing the location in the silent interval."
)
cite(kampala, "2026-07-12", file12)

france = find("France", "country", "France", None)
france["status"] = "active"
france["spread_description"] = (
    "France notified WHO on 2026-06-24 of one imported laboratory-confirmed "
    "case in a physician returning from Ituri, DRC. As of 2026-07-12, no "
    "additional cases or secondary transmission had been detected; the case "
    "was still within the 21-day active-status window."
)
cite(france, "2026-07-12", file12)

# Germany was actually reached through medical evacuation, not merely at risk.
records.append(
    {
        "source": ["AfroWHO"],
        "report_history": [
            {
                "source": "AfroWHO",
                "date_report": "2026-07-12",
                "file_name": file12,
            }
        ],
        "location": "Germany",
        "location_level": "country",
        "country": "Germany",
        "province": None,
        "first_case_date": None,
        "last_confirmed_case_date": None,
        "status": "active",
        "spread_pathway": (
            "A U.S. humanitarian logistics worker infected while supporting "
            "the outbreak response in Bunia, Ituri, DRC, was medically "
            "evacuated to Frankfurt University Hospital."
        ),
        "spread_description": (
            "Germany was first explicitly reported as affected in the "
            "2026-07-12 WHO report when an infected U.S. humanitarian worker "
            "was medically evacuated from DRC to a specialized isolation unit "
            "at Frankfurt University Hospital. No exact arrival or "
            "confirmation date was stated; the patient was stable and under "
            "treatment."
        ),
    }
)

# Situation Report 10 (data as of and published 2026-07-19):
# add WHO provenance for newly affected zones first appearing in this report.
for key in [
    ("Adja", "health_zone", "DRC", "Ituri"),
    ("Mahagi", "health_zone", "DRC", "Ituri"),
    ("Boma Mangbetu", "health_zone", "DRC", "Haut-Uélé"),
    ("Isiro", "health_zone", "DRC", "Haut-Uélé"),
    ("Pawa", "health_zone", "DRC", "Haut-Uélé"),
]:
    record = find(*key)
    add_source(record)
    cite(record, "2026-07-19", file19)

mahagi = find("Mahagi", "health_zone", "DRC", "Ituri")
mahagi["first_case_date"] = "2026-07-15"
mahagi["spread_description"] = (
    "Mahagi health zone in Ituri, DRC, was explicitly reported as newly "
    "affected in the 2026-07-19 WHO report. Its single confirmed case in the "
    "report's geographic table was dated 2026-07-15, establishing the "
    "first-case date. The most recent explicitly supported confirmed-case "
    "date from later reporting is 2026-07-25, and the zone remained active."
)

aungba["spread_description"] = (
    "Aungba health zone in Ituri, DRC, reported confirmed Bundibugyo virus "
    "disease. It was explicitly reported as newly affected on 2026-05-29. "
    "The latest confirmed case was dated 2026-06-19; by 2026-07-19, the zone "
    "had gone 30 days without a confirmed case and remained silent under the "
    "21–42-day criteria."
)
cite(aungba, "2026-07-19", file19)

uganda["spread_description"] = (
    "Uganda confirmed its first imported case from DRC on 2026-05-15. The "
    "latest confirmed case, a truck driver travelling on the DRC–Uganda "
    "international route, was dated 2026-06-21. After the last patient was "
    "discharged on 2026-07-16, Uganda entered the 42-day end-of-outbreak "
    "countdown and was on Day 5 as of 2026-07-19; the episode was silent, not "
    "yet ended."
)
cite(uganda, "2026-07-19", file19)

kampala["spread_description"] = (
    "Kampala, Uganda, reported imported and linked confirmed cases. The first "
    "was confirmed on 2026-05-15 and the latest confirmed case was dated "
    "2026-06-21. By 2026-07-19, 28 days had passed without another confirmed "
    "case, so the location remained silent rather than ended."
)
cite(kampala, "2026-07-19", file19)

france["status"] = "silent"
france["spread_description"] = (
    "France notified WHO on 2026-06-24 of one imported laboratory-confirmed "
    "case in a physician returning from Ituri, DRC. By 2026-07-19, 25 days "
    "had passed with no additional case or secondary transmission, and all "
    "five flight contacts had completed 21-day monitoring; the episode was "
    "silent rather than ended."
)
cite(france, "2026-07-19", file19)

# Append screening records only after both reports have been processed.
known_screened = {r.get("file_name") for r in screened}
for file_name in (file12, file19):
    if file_name not in known_screened:
        screened.append(
            {
                "source": "AfroWHO",
                "date_of_screening": "2026-07-27",
                "file_name": file_name,
            }
        )
        known_screened.add(file_name)


def atomic_dump(path, value):
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(value, f, ensure_ascii=False, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


atomic_dump(SUMMARY, records)
atomic_dump(SCREENED, screened)
