import json
import os

SUMMARY_PATH = "/work/data/npi-summaries/npi_summary.json"
SCREENED_PATH = "/work/data/npi-summaries/screened_reports.json"
SCREENED_TODAY = "2026-08-17"


def read_array(filename):
    with open(filename, encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{filename} is not a JSON array")
    return value


def atomic_write(filename, value):
    temporary = f"{filename}.tmp-{os.getpid()}"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    os.replace(temporary, filename)


summary = read_array(SUMMARY_PATH)
screened = read_array(SCREENED_PATH)
reports = [
    {"file": "2026-08-14_INSP_report.pdf", "date": "2026-08-15"},
    {"file": "2026-08-15_INSP_report.pdf", "date": "2026-08-16"},
]

for report in reports:
    if any(item.get("file_name") == report["file"] for item in screened):
        raise ValueError(f"Report is already screened: {report['file']}")

metrics = {
    "new_entries": 0,
    "additional_sources": 0,
    "revised_entries": set(),
    "history_appended": 0,
}


def entry(prefix, location):
    matches = [
        item
        for item in summary
        if item.get("location") == location
        and item.get("npi_description", "").startswith(prefix)
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one matching entry for {prefix} at {location}; found {len(matches)}"
        )
    return matches[0]


def revise(item, report, detail):
    if detail not in item["npi_description"]:
        item["npi_description"] += f" {detail}"
        metrics["revised_entries"].add(id(item))
    if "INSP" not in item["source"]:
        item["source"].append("INSP")
        metrics["additional_sources"] += 1
    if not any(history.get("file_name") == report["file"] for history in item["report_history"]):
        item["report_history"].append(
            {
                "source": "INSP",
                "date_report": report["date"],
                "file_name": report["file"],
            }
        )
        metrics["history_appended"] += 1


r14, r15 = reports

contacts_ituri = entry("Identification, listing and daily follow-up of contacts", "Ituri")
revise(contacts_ituri, r14, "On 14 August 2026, contact follow-up in Ituri reached 83.2% (13,987 of 16,802 contacts), with weak listing and follow-up around confirmed cases reported.")
revise(contacts_ituri, r15, "On 15 August 2026, 810 new contacts were listed around cases in Ituri and contact follow-up reached 89.8% (13,582 of 15,126 contacts).")

traveller_screening = entry("Traveller screening at points of entry and control points", "national (DRC)")
revise(traveller_screening, r14, "On 14 August 2026, 221,313 travellers were checked at points of entry/control in Ituri and North Kivu, with 97.4% screened; South Kivu reported 84,432 travellers checked with 100% screened, while 10 of 38 priority points were active in Haut-Uele.")
revise(traveller_screening, r15, "On 15 August 2026, 94 of 107 points of entry/control were active or reinforced across Ituri, North Kivu, South Kivu and Tshopo; 298,850 travellers passed through these points, 97.5% were screened, 97.5% washed their hands and 99.0% received sensitization.")

ituri_sdb = entry("Safe handling of bodies and safe and dignified burials", "Ituri")
revise(ituri_sdb, r14, "On 14 August 2026, 76 safe and dignified burials were carried out in Ituri; implementation was constrained by a decontaminator strike, insecurity, refusals and untraceable addresses.")

ituri_rings = entry("Implementation of an infection prevention and control 'ring' approach", "Ituri")
revise(ituri_rings, r14, "On 14 August 2026, 23 IPC rings were opened in Ituri and 69 identified sites were decontaminated, including 61 households and eight health facilities.")
revise(ituri_rings, r15, "On 15 August 2026, 21 IPC rings were opened in Ituri; 64 of 77 identified sites and 70 of 83 identified households were decontaminated, and nine IPC kits were provided to households.")

haut_ipc_sdb = entry("Infection prevention and control activities started in Haut-Uele", "Haut-Uele")
revise(haut_ipc_sdb, r14, "On 14 August 2026, five IPC rings were opened in Haut-Uele and health facilities in Pawa, Wamba and Isiro were decontaminated.")
revise(haut_ipc_sdb, r15, "On 15 August 2026, seven IPC rings were opened in Haut-Uele, six safe and dignified burials were carried out, and health facilities in Pawa, Wamba and Isiro were decontaminated; one burial could not be completed after community removal of a body in Tuluba health area, Isiro health zone.")

ituri_rcce = entry("Community sensitization sessions on Ebola prevention measures", "Ituri")
revise(ituri_rcce, r14, "On 14 August 2026, community engagement in Ituri reached 160 people through household visits, 360 through educational talks, 110 through community dialogues and 3,533 through mass sensitization; six radio spots were broadcast.")
revise(ituri_rcce, r15, "On 15 August 2026, community engagement in Ituri reached 4,121 people through household visits, 2,481 through community dialogues and 4,623 through mass sensitization, with six radio spots broadcast; the RCCE pillar also supported contact listing and family engagement for safe and dignified burials.")

nk_sk_rcce = entry("Mass and door-to-door community sensitization on Bundibugyo virus disease prevention", "North Kivu and South Kivu")
revise(nk_sk_rcce, r14, "On 14 August 2026, 150 youth leaders and 50 motorcycle-taxi parking managers in Beni, North Kivu, were engaged to promote compliance with prevention measures; communication around confirmed cases reached 149 household heads.")
revise(nk_sk_rcce, r15, "On 15 August 2026, mass communication on Ebola prevention was conducted for military personnel, their spouses and military widows at the Mambango parade in North Kivu; communication around confirmed cases reached 113 household heads.")

haut_rcce = entry("Mass and door-to-door community sensitization on Bundibugyo virus disease prevention continued", "Haut-Uele")
revise(haut_rcce, r14, "On 14 August 2026, community engagement in Haut-Uele reached 338 people through household visits, 862 through educational talks and 59 through mass sensitization; five radio stations broadcast prevention messages and 41 IEC tools were distributed.")
revise(haut_rcce, r15, "On 15 August 2026, community engagement in Haut-Uele reached 289 people through household visits, 289 through educational talks and 218 through mass sensitization; five radio stations broadcast prevention messages and 41 IEC tools were distributed.")

nk_sk_sdb = entry("Safe and dignified burials in North Kivu and South Kivu", "North Kivu and South Kivu")
revise(nk_sk_sdb, r14, "On 14 August 2026, safe and dignified burial teams were accompanied for confirmed-case burials in Kamiriki/Kyondo, Kyambogho and Cugeki in North Kivu.")
revise(nk_sk_sdb, r15, "On 15 August 2026, safe and dignified burial teams were accompanied for the burial of a confirmed case in Vulimira, Ndwani and Maisafi health areas of Oicha health zone, North Kivu.")

supplies = entry("Delivery of infection prevention and control, hygiene and burial supplies", "national (DRC)")
revise(supplies, r14, "On 14 August 2026, 23 households in Ituri IPC rings received IPC/WASH kits, comprising eight hand-washing devices in Bunia and 15 hygiene kits in Mongbwalu.")

for report in reports:
    screened.append(
        {
            "source": "INSP",
            "date_of_screening": SCREENED_TODAY,
            "file_name": report["file"],
        }
    )

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
print(
    json.dumps(
        {
            "successfullyScreened": len(reports),
            "newEntries": metrics["new_entries"],
            "additionalSourceUpdates": metrics["additional_sources"],
            "revisedDescriptionOrDateUpdates": len(metrics["revised_entries"]),
            "reportHistoryAppended": metrics["history_appended"],
        }
    )
)
