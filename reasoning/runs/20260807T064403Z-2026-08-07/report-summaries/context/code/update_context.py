import json
import os
import tempfile
from pathlib import Path

BASE = Path("/work/data/context-summaries")
SUMMARY = BASE / "context_summary.json"
SCREENED = BASE / "screened_reports.json"

with SUMMARY.open("r", encoding="utf-8") as f:
    factors = json.load(f)
with SCREENED.open("r", encoding="utf-8") as f:
    screened = json.load(f)

assert isinstance(factors, list) and len(factors) == 62
assert isinstance(screened, list) and len(screened) == 125

who = {
    "source": "AfroWHO",
    "date_report": "2026-08-02",
    "file_name": "2026-08-02_afro_who_reports.pdf",
}
insp = {
    "source": "INSP",
    "date_report": "2026-08-05",
    "file_name": "2026-08-04_INSP_report.pdf",
}

def append_history(index, item):
    history = factors[index]["report_history"]
    assert not any(h.get("file_name") == item["file_name"] for h in history)
    history.append(dict(item))

def set_description(index, description):
    factors[index]["context_description"] = description

set_description(2, "Reluctance toward post-mortem swabbing and safe and dignified burial activities delays confirmation, contributes to under-ascertainment and disrupts key response activities. On 4 August, family refusal meant community resistance to post-mortem procedures persisted in Komanda.")
append_history(2, insp)

factors[3]["location"] = "Ituri, North Kivu, South Kivu and Haut-Uélé provinces"
set_description(3, "Confirmed and suspected patients have refused or fled isolation or referral in several facilities; reports linked some departures to community pressure, inadequate treatment-centre standards or nutritional support, undermining isolation and increasing community-transmission and mistrust risks. On 4 August, a confirmed patient in Musienene, North Kivu, refused transfer to the treatment centre and escaped.")
append_history(3, insp)

set_description(14, "Epidemiological and operational data remain provisional and subject to revision through laboratory investigation, reclassification, retrospective allocation, harmonization and batch reporting. WHO said the most recent epidemiological week was incomplete because of reporting delays, and INSP cautioned that recent temporal fluctuations reflected delayed notification and progressive data consolidation. The 4 August INSP data also corrected North Kivu's prior cumulative death total by two, reported conflicting Ituri frontline-worker totals of 134 and 140, and gave inconsistent national alert-investigation rates in its table and narrative, limiting confidence in the current picture.")
append_history(14, who)
append_history(14, insp)

set_description(16, "Contact follow-up remained well below the 95% operational target and fell from 78.4% to 75.3% nationally on 4 August. Performance was 77.4% in Ituri, 74.1% in North Kivu, 49.9% in Haut-Uélé and 100% in South Kivu, while Tshopo did not report; Mangala and Bunia accounted for 66.9% of Ituri contacts not seen, and five Ituri health zones had no contacts listed despite recorded infections, leaving transmission chains at risk of remaining undetected.")
append_history(16, insp)

set_description(18, "Local diagnostic capacity remained insufficient, with proximity laboratories still needed in Rwampara, Fataki, Bambu-mine, Boga and Mambasa. WHO reported continuing delayed result reporting, weak data integration and information systems, limited laboratory logistics and shortages of complementary diagnostic tests. On 4 August, Tshopo again returned no results despite receiving 12 suspect samples from Bas-Uélé, sustaining risks of delayed confirmation and undetected transmission.")
append_history(18, who)
append_history(18, insp)

set_description(20, "Deaths continued to occur predominantly before access to designated treatment centres, indicating persistent delays in detection, referral, isolation and specialized care. WHO reported that 55.4% of confirmed deaths through 2 August occurred outside treatment facilities, with a median of eight days from symptom onset to death and almost half of deaths within the first week of illness. On 4 August, 71.2% of that day's confirmed deaths occurred in the community, and INSP said North Kivu's high mortality probably reflected later detection.")
append_history(20, who)
append_history(20, insp)

set_description(21, "Treatment and transit capacity remained uneven and insufficient at facility level. WHO reported North Kivu bed occupancy of 131.9% on 2 August. On 4 August, Ituri's overall occupancy was 56.2%, but confirmed-patient capacity was exceeded at Nizi (233%), ISTM (147%) and Bambu (140%), while Logo was at 150% occupancy for suspected patients.")
append_history(21, who)
append_history(21, insp)

set_description(23, "Persistent shortages of IPC inputs—including PPE, chlorine, household/base kits and hygiene supplies—limit safe operations and contribute to a high risk of healthcare-associated infection. On 4 August, Ituri reported that insufficient decontamination teams, PPE and replacement kits constrained operations, while two facilities in Musienene, North Kivu, received incomplete IPC kits.")
append_history(23, insp)

set_description(25, "Insufficient ambulances and transport resources continued to delay transfer and isolation of suspected patients. On 4 August, Ituri reported 24 ambulances available out of 29 and specifically identified four ambulances as out of service in Bambu, Mongbwalu, Rwampara and the call centre; the report continued to list ambulance shortages and inadequate pre-positioning at points of control as a major challenge.")
append_history(25, insp)

set_description(26, "Infections among healthcare and frontline personnel persisted in Ituri, North Kivu and Haut-Uélé; together with IPC implementation and PPE gaps, this indicates ongoing occupational and nosocomial exposure and erosion of an already fragile workforce. A nutritionist working at the CME treatment centre was newly confirmed infected on 4 August, showing that occupational exposure was continuing.")
append_history(26, insp)

set_description(27, "Non-payment continued to disrupt response-provider work in Bunia and Rwampara. On 4 August, hygienists demanding payment of their allowances disrupted admissions at the CME treatment centre and providers held a strike and demonstration there that morning; the report said payment-related strikes interrupt response activities, including burials, although resumption had been announced after intervention by Ituri's military governor.")
append_history(27, insp)

set_description(29, "The emergency supply pipeline expanded to approximately US$11.29 million by 2 August, but only 37% had been delivered, 22% was in transit and 41% was not yet ready for shipment. WHO stated that the pending share required continued monitoring to ensure timely availability as the response expanded.")
append_history(29, who)

set_description(31, "WHO continued to assess the national public-health risk as Very High on 2 August, driven by sustained transmission, persistently high mortality, spread to newly affected health zones, concentration along the Bunia–Rwampara–Mongbwalu–Nizi corridor and progressive expansion into Haut-Uélé and Tshopo.")
append_history(31, who)

set_description(32, "WHO continued to assess Uganda as facing a High risk of reintroduction on 2 August because transmission persisted in neighbouring Democratic Republic of the Congo along major cross-border mobility corridors, despite no new Ugandan infections and completion of follow-up for all contacts from the previous imported event.")
append_history(32, who)

set_description(38, "WHO reported that Priority 1 and 2 African-region countries retained an average operational readiness score of 58% as of 2 August. Readiness-assessment coverage rose to 31 of 47 Member States, and repeat assessments expanded from Angola, South Sudan and Tanzania to include Kenya, Rwanda and Zambia, which WHO said demonstrated continued improvements in national preparedness capacities.")
append_history(38, who)

set_description(42, "Health facilities and high-risk settings in Tshopo continued to have severe IPC and waste-management gaps. By 4 August, 32 of 81 facilities had been assessed; only one scored above 80%, 23% had received IPC kits and 6% had a triage circuit, indicating that readiness remained very limited.")
append_history(42, insp)

if "AfroWHO" not in factors[44]["source"]:
    factors[44]["source"].append("AfroWHO")
set_description(44, "Timely alert investigation remained suboptimal and the latest national estimate was internally inconsistent: INSP's 4 August table reported 876 of 1,335 alerts investigated within 24 hours (65.6%), while its narrative stated 71.2%. Provincial performance was 49.0% in Ituri, 77.2% in North Kivu, 95.5% in Haut-Uélé and 100% in South Kivu; Tshopo did not report, leaving potential detection delays and uncertainty in the surveillance picture.")
append_history(44, who)
append_history(44, insp)

set_description(50, "Treatment capacity, staffing and equipment remained strained in Haut-Uélé. After Wamba had reported 125% occupancy for confirmed patients and Boma Mangbetu lacked personnel, the 4 August report said Isiro's treatment centre was functional but insufficiently equipped, including gaps in equipment, water and electricity.")
append_history(50, insp)

if "AfroWHO" not in factors[51]["source"]:
    factors[51]["source"].append("AfroWHO")
set_description(51, "Tshopo's surveillance picture remained partial. WHO reported no alert or contact-tracing data for the province as of 2 August. On 4 August, Tshopo again reported no current alerts, contact-follow-up or points-of-entry data and returned no laboratory results despite receipt of suspect samples.")
append_history(51, who)
append_history(51, insp)

set_description(55, "Burial-pillar reporting completeness in Ituri remained low, improving from 13 of 32 health zones (40.6%) on 3 August to 15 of 32 (46.8%) on 4 August, which continued to substantially limit the completeness of community-death ascertainment.")
append_history(55, insp)

set_description(60, "Resistance persisted among high-risk contacts in Tshopo: on 4 August, eight high-risk contacts at the Kongakonga displacement site continued to refuse response-team care and demanded family-based care, indicating continuing reluctance that could impede interruption of transmission.")
append_history(60, insp)

factors.append({
    "source": ["INSP"],
    "report_history": [dict(insp)],
    "category": "surveillance_data_quality",
    "location": "Haut-Uélé Province",
    "starting_date": "2026-08-04",
    "end_date": None,
    "context_description": "Haut-Uélé's 4 August case-management presentation contained no table and did not document patients in isolation, admissions or discharges, preventing assessment of the province's current treatment burden and capacity.",
})

seen_names = {r.get("file_name") for r in screened}
assert who["file_name"] not in seen_names and insp["file_name"] not in seen_names
screened.extend([
    {"source": "AfroWHO", "date_of_screening": "2026-08-07", "file_name": who["file_name"]},
    {"source": "INSP", "date_of_screening": "2026-08-07", "file_name": insp["file_name"]},
])

def atomic_dump(path, data):
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise

atomic_dump(SUMMARY, factors)
atomic_dump(SCREENED, screened)
