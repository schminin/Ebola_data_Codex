import json
import os

summary_path = "/work/data/npi-summaries/npi_summary.json"
screened_path = "/work/data/npi-summaries/screened_reports.json"

with open(summary_path, encoding="utf-8") as handle:
    summary = json.load(handle)
with open(screened_path, encoding="utf-8") as handle:
    screened = json.load(handle)
if not isinstance(summary, list) or not isinstance(screened, list):
    raise RuntimeError("Top-level JSON value is not an array")
if len(summary) != 43:
    raise RuntimeError(f"Unexpected NPI count: {len(summary)}")

reports = [
    {"source": "INSP", "date_report": "2026-08-06", "file_name": "2026-08-05_INSP_report.pdf"},
    {"source": "INSP", "date_report": "2026-08-07", "file_name": "2026-08-06_INSP_report.pdf"},
    {"source": "INSP", "date_report": "2026-08-08", "file_name": "2026-08-07_INSP_report.pdf"},
]

descriptions = {
    0: "DRC response teams carried out alert management and investigations, active case finding, retrospective reviews of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. On 7 August, teams saw 14,923 of 17,896 contacts under follow-up nationally (83.4%); 305 suspected cases were investigated and 198 were transferred to transit or Ebola treatment centres.",
    1: "DRC operated points of entry and points of control in affected provinces, screening travellers for Ebola symptoms, directing handwashing, providing prevention messages, detecting alerts, isolating suspected cases, and referring validated alerts. On 7 August, 148,287 travellers were checked in Ituri and Haut-Uele, with 98.2% screened; six alerts detected in Ituri and North Kivu were validated, isolated, and referred. Only 10 of 38 points were operational in Haut-Uele, one of 18 strategic points in Ituri operated without interruption, and all priority points in North Kivu were operational.",
    2: "Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, Bambu, Kasenyi, and the Rwankole Ebola treatment centre. On 7 August, 595 patients occupied 860 available beds in Ituri, and isolation infrastructure was under construction or improvement at Musienene and Vuhovi in North Kivu.",
    3: "DRC decentralized diagnostic testing through mobile and point-of-care laboratory capacity, including deployments to Bunia, Mongbwalu, Mahagi, and additional health zones, alongside expanded PCR and GeneXpert testing. On 7 August, laboratories analysed 326 samples reported from Ituri, North Kivu, and Haut-Uele; Tshopo did not report laboratory data.",
    4: "IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, and distribution of IPC supplies. On 7 August in North Kivu, teams supported 130 health facilities and briefed 453 providers; IPC supplies were delivered to Oicha, and work continued on isolation and transit infrastructure at Vuhovi and Musienene.",
    5: "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 7 August, Ituri teams decontaminated 31 of 32 identified sites and 20 of 66 case households, while North Kivu teams decontaminated nine health facilities where cases had stayed.",
    6: "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. On 7 August, teams carried out 56 safe and dignified burials in Ituri and 42 in North Kivu, and secured 44 bodies in North Kivu after post-mortem sampling.",
    7: "WASH measures in DRC included installing or supplying handwashing stations in health facilities, schools, examination centres, markets, points of entry, and other public sites, providing water, chlorine, and hygiene materials, and training staff in chlorine preparation and cleaning. From 5 to 7 August, response teams continued supplying water at the PK23 point of control in Tshopo, delivered IPC/WASH kits to Ebola treatment centres in Ituri, and delivered three 3,000-litre water tanks for points of entry and control in North Kivu.",
    8: "DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 7 August, activities included interpersonal risk communication and briefing community ambassadors in Mongbwalu, household outreach around cases and rumour clarification in North Kivu, and home visits and sensitization of motorcycle-taxi drivers in Haut-Uele.",
}

for index, description in descriptions.items():
    entry = summary[index]
    if "INSP" not in entry.get("source", []) or not isinstance(entry.get("report_history"), list):
        raise RuntimeError(f"Unexpected existing entry at index {index}")
    entry["npi_description"] = description
    existing_files = {item.get("file_name") for item in entry["report_history"]}
    for report in reports:
        if report["file_name"] not in existing_files:
            entry["report_history"].append(report.copy())

summary.extend([
    {
        "source": ["INSP"],
        "report_history": [reports[0].copy()],
        "location": "Niania–Wamba corridor, Haut-Uele",
        "starting_date": "2026-08-05",
        "end_date": None,
        "npi_description": "Haut-Uele authorities ordered a temporary closure of population movements along the Niania–Wamba corridor as part of the provincial Ebola response decree.",
    },
    {
        "source": ["INSP"],
        "report_history": [reports[0].copy()],
        "location": "Niania–Wamba corridor, Haut-Uele",
        "starting_date": "2026-08-05",
        "end_date": None,
        "npi_description": "Haut-Uele authorities ordered the establishment of a quarantine centre where passengers using the Niania–Wamba corridor would be quarantined for 21 days.",
    },
])

for report in reports:
    if any(item.get("file_name") == report["file_name"] for item in screened):
        raise RuntimeError(f"Already screened: {report['file_name']}")
    screened.append({"source": "INSP", "date_of_screening": "2026-08-10", "file_name": report["file_name"]})

for index, entry in enumerate(summary):
    sources = entry.get("source")
    if not isinstance(sources, list) or len(sources) != len(set(sources)):
        raise RuntimeError(f"Bad source at {index}")
    history = entry.get("report_history")
    if not isinstance(history, list):
        raise RuntimeError(f"Bad history at {index}")
    files = [item.get("file_name") for item in history if item.get("file_name") is not None]
    if len(files) != len(set(files)):
        raise RuntimeError(f"Duplicate history at {index}")
screened_files = [item["file_name"] for item in screened]
if len(screened_files) != len(set(screened_files)):
    raise RuntimeError("Duplicate screening filename")

def atomic_write(path, value):
    temporary = f"{path}.tmp-{os.getpid()}"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)

atomic_write(summary_path, summary)
atomic_write(screened_path, screened)
