import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/npi-summaries")
SUMMARY = BASE / "npi_summary.json"
SCREENED = BASE / "screened_reports.json"
FILE_NAME = "2026-07-30_INSP_report.pdf"
REPORT_HISTORY = {
    "source": "INSP",
    "date_report": "2026-07-31",
    "file_name": FILE_NAME,
}

UPDATES = {
    0: "DRC response teams carried out alert management and investigations, active case finding, retrospective reviews of cases and community deaths, contact listing and follow-up, mortality surveillance, and community-based and cross-border surveillance across affected and at-risk areas. Contact follow-up had closed in South Kivu while continuing elsewhere; on 30 July, teams saw 13,455 of 17,863 contacts under follow-up nationally (75.3%).",
    1: "DRC operated points of entry and points of control in affected provinces, screening travellers for Ebola symptoms, directing handwashing, providing prevention messages, detecting alerts, and referring validated alerts. On 30 July, 195,098 travellers passed through reporting sites; an estimated 97.2% were screened, 97.1% washed their hands, and 98.7% received information. Three alerted travellers at Mud'zibala control point in Ituri were isolated and referred to Bunia General Referral Hospital's Ebola treatment centre.",
    2: "Suspected and confirmed Ebola cases in DRC were isolated in treatment or transit facilities, while standardized treatment and isolation capacity was established and expanded in affected health zones, including Bunia, Rwampara, Bambu, and Kasenyi. On 30 July, 748 patients were in isolation across 1,049 reported beds in Ituri, North Kivu, Haut-Uele, and Tshopo; patients continued to be transferred from health facilities, transit centres, and communities to Ebola treatment centres.",
    4: "IPC measures were implemented and reinforced in DRC health facilities through screening and triage improvements, facility assessments, staff training and supervision, biomedical-waste management, hand hygiene, bio-cleaning, PPE use, and distribution of IPC supplies. On 30 July, training began for 50 providers and hygienists in Nizi and continued for 40 IPC/WASH focal points and supervisors in Kalunguta; teams supported 39 facilities in Ituri and 67 in North Kivu, briefed or trained providers, and delivered IPC supplies to affected health zones and facilities.",
    5: "Environmental decontamination was carried out around suspected and confirmed cases in DRC, covering households, health facilities, isolation rooms, ambulances, and other transport vehicles in affected provinces. On 30 July, Ituri teams opened 25 IPC rings and decontaminated all 28 identified sites plus 27 of 69 case households within 48 hours; teams also decontaminated one case household and three health facilities in North Kivu, and the Konga Konga displacement site and FONAREV dispensary in Tshopo.",
    6: "Safe and dignified burial teams conducted burials and post-mortem infection-control interventions in affected DRC provinces; response staff and local Red Cross teams were trained or briefed on SDB procedures. On 30 July, teams performed 54 safe and dignified burials in Ituri and 31 in North Kivu; training began for two teams in Tchomia and concluded for two teams in Mangala.",
    7: "WASH measures in DRC included installing or supplying handwashing stations in health facilities, schools, examination centres, markets, points of entry, and other public sites, providing water, chlorine, and hygiene materials, and training staff in chlorine preparation and cleaning. On 30 July, 10 handwashing devices were supplied to Gouvernorat 2 market in Ituri, water was supplied to PK 23 control point in Tshopo, and Madula health-centre staff were briefed on water chlorination.",
    8: "DRC risk communication and community engagement used door-to-door visits, mass sensitization, educational talks, local radio and recorded messages, social listening, religious and community leaders, schools, markets and transport sites to explain Ebola prevention, support alert reporting and contact follow-up, counter rumours, and promote isolation and safe burial. On 30 July, these activities continued across Ituri, North Kivu, Tshopo, and Haut-Uele, including practical demonstrations about body bags and chlorinated water at Hoho market, household and public-place outreach, community dialogues, radio broadcasts, and sensitization at the Konga Konga displacement camp.",
}


def read_array(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path: Path, value):
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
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


summary = read_array(SUMMARY)
screened = read_array(SCREENED)

if any(item.get("file_name") == FILE_NAME for item in screened):
    raise RuntimeError(f"{FILE_NAME} is already present in the screening log")

if len(summary) <= max(UPDATES):
    raise RuntimeError("NPI summary is shorter than expected; refusing to update")

for index, description in UPDATES.items():
    entry = summary[index]
    if "INSP" not in entry.get("source", []):
        raise RuntimeError(f"Summary entry {index} does not contain source INSP")
    history = entry.get("report_history")
    if not isinstance(history, list):
        raise RuntimeError(f"Summary entry {index} has invalid report_history")
    if any(item.get("file_name") == FILE_NAME for item in history):
        raise RuntimeError(f"Summary entry {index} already references {FILE_NAME}")
    entry["npi_description"] = description
    history.append(dict(REPORT_HISTORY))

screened.append({
    "source": "INSP",
    "date_of_screening": "2026-08-01",
    "file_name": FILE_NAME,
})

# Commit the summary before the screening log so a partial failure cannot mark
# the report screened without its successfully processed NPI updates.
atomic_write(SUMMARY, summary)
atomic_write(SCREENED, screened)
