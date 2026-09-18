import json
import os
import tempfile


ROOT = "/work"
SUMMARY = os.path.join(ROOT, "data/context-summaries/context_summary.json")
SCREENED = os.path.join(ROOT, "data/context-summaries/screened_reports.json")


def load_array(path):
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError(f"{path} is not a JSON array")
    return data


def atomic_dump(path, data):
    directory = os.path.dirname(path)
    fd, temporary = tempfile.mkstemp(prefix=".context-", suffix=".json", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except Exception:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise


summary = load_array(SUMMARY)
screened = load_array(SCREENED)
if len(summary) != 231:
    raise ValueError(f"Unexpected context summary length: {len(summary)}")


def history(source, date_report, file_name):
    return {
        "source": source,
        "date_report": date_report,
        "file_name": file_name,
    }


def update(index, description_suffix, report):
    entry = summary[index]
    if report["source"] not in entry["source"]:
        entry["source"].append(report["source"])
    seen = {item.get("file_name") for item in entry["report_history"]}
    if report["file_name"] not in seen:
        entry["report_history"].append(report)
    if description_suffix not in entry["context_description"]:
        entry["context_description"] += " " + description_suffix


r11 = history("INSP", "2026-09-12", "2026-09-11_INSP_report.pdf")
r12 = history("INSP", "2026-09-13", "2026-09-12_INSP_report.pdf")

update(181, "On 11 September 2026, contact follow-up remained suboptimal in Tshopo (80.5%) and Bas-Uele (77.3%). On 12 September it was also suboptimal in Haut-Uele (70.7%) because reporting completeness was low; Tshopo (82.0%) and Bas-Uele (83.4%) remained below the 85% threshold.", r11)
update(181, "", r12)
update(150, "On 11 and 12 September 2026, point-of-entry/control reporting completeness in Haut-Uele was 54.5% (6 of 11 reports). On 12 September, Dusu, Apodo, Aungba, Gossamu and Doko did not report because of poor network connectivity.", r11)
update(150, "", r12)
update(191, "On 12 September 2026, North Kivu treatment-bed occupancy reached 150.0%; no beds were available in the Butembo and Katwa treatment/transit centres, and 49% of patients were managed outside treatment centres.", r12)
update(201, "On 12 September 2026, only 10 of 66 identified households in North Kivu had been decontaminated (15.2%), and IPC reporting timeliness and completeness covered only 10 of 16 affected health zones (62.5%); deployment remained constrained by teams needing activation, training and motivation, limited mobility and incomplete case-household traceability.", r12)
update(209, "On 12 September 2026, Ituri opened only 28 of 66 expected IPC rings (42.4%). Decontamination teams were insufficient in Nizi, Mambasa, Mangala and Komanda, mobility was inadequate in Mambasa, Bambu, Mandima and Mangala, and IPC inputs were insufficient in Mandima and Nizi; safe-burial inputs and acceptance were also constrained in several health zones.", r12)
update(214, "On 12 September 2026, contact follow-up in Bas-Uele improved to 83.4% (151 of 181 contacts) but remained below the 85% threshold.", r12)
update(216, "On 12 September 2026, only 2 of 91 assessed facilities in Tshopo (2%) scored above 80% for IPC readiness; IPC inputs remained insufficient in households, schools, markets and churches, and the Makiso-Kisangani General Referral Hospital incinerator was still broken.", r12)
update(218, "On 12 September 2026, psychosocial support around recent confirmed cases in Ituri covered only 5 of the 9 reporting health zones.", r12)
update(221, "On 12 September 2026, all 20 hotspot facilities across five Bas-Uele health zones lacked compliant waste-management areas and triage units; providers in the five priority health zones had not been trained in IPC and there were no provincial IPC supervisors.", r12)
update(184, "On 12 September 2026, North Kivu community-engagement actors were reported demotivated after more than three months without payment, risking disruption of response work.", r12)
update(227, "On 11 September 2026, 38 of 61 health workers assessed in Beni, Kyondo, Biena and Masereka Health Zones were classified as at high exposure risk, confirming substantial occupational exposure and health-care-associated transmission risk.", r11)
update(167, "On 11 September 2026, Tshopo reported three infodemics linked to rumours of an \"Ebola business\", unmet handwashing needs in schools and vaccine demand among frontline personnel; all were reported resolved within 48 hours.", r11)

new_entries = [
    {
        "source": ["INSP"],
        "report_history": [r11, r12],
        "category": "surveillance_data_quality",
        "location": "Ituri Province",
        "starting_date": "2026-09-11",
        "end_date": None,
        "context_description": "Low entry of point-of-entry/control alerts into DHIS2 Tracker in Ituri was reported on 11 and 12 September 2026, limiting the completeness of surveillance data.",
    },
    {
        "source": ["INSP"],
        "report_history": [r12],
        "category": "surveillance_data_quality",
        "location": "Ituri Province",
        "starting_date": "2026-09-12",
        "end_date": None,
        "context_description": "At points of control in Tchomia and Mahagi Health Zones, only 2 of 5 intercepted bodies (40%) were swabbed or secured on 12 September 2026; the other three passed without swab documentation, limiting death ascertainment.",
    },
    {
        "source": ["INSP"],
        "report_history": [r12],
        "category": "community_behavior",
        "location": "North Kivu Province",
        "starting_date": "2026-09-12",
        "end_date": None,
        "context_description": "North Kivu reported multiple community refusals, resistance and sometimes violent incidents, weakening acceptance of response activities.",
    },
    {
        "source": ["INSP"],
        "report_history": [r12],
        "category": "security_access",
        "location": "Tshopo Province",
        "starting_date": "2026-09-12",
        "end_date": None,
        "context_description": "A community health worker was threatened after reporting a community death in Tshopo, creating a safety risk that could deter death alerts and response access.",
    },
]
summary.extend(new_entries)

new_screening = [
    ("AfricaCDC", "2026-09-05_bundibugyo_sitrep.pdf"),
    ("AfricaCDC", "2026-09-07_bundibugyo_sitrep.pdf"),
    ("AfricaCDC", "2026-09-08_bundibugyo_sitrep.pdf"),
    ("INSP", "2026-09-11_INSP_report.pdf"),
    ("INSP", "2026-09-12_INSP_report.pdf"),
]
seen_files = {item.get("file_name") for item in screened}
for source, file_name in new_screening:
    if file_name in seen_files:
        raise ValueError(f"Screening record already exists for {file_name}")
    screened.append({
        "source": source,
        "date_of_screening": "2026-09-15",
        "file_name": file_name,
    })
    seen_files.add(file_name)

for entry in summary:
    if len(entry.get("source", [])) != len(set(entry.get("source", []))):
        raise ValueError("Duplicate source name in context summary")
    file_names = [item.get("file_name") for item in entry.get("report_history", [])]
    if len(file_names) != len(set(file_names)):
        raise ValueError("Duplicate report history file in context summary")

if len({item.get("file_name") for item in screened}) != len(screened):
    raise ValueError("Duplicate screening file name")

atomic_dump(SUMMARY, summary)
atomic_dump(SCREENED, screened)
