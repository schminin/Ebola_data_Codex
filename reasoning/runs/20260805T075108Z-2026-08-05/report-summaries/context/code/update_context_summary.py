import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/context-summaries")
SUMMARY_PATH = BASE / "context_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"
INSP_FILE = "2026-08-03_INSP_report.pdf"
AFRICA_FILE = "2026-08-02_bundibugyo_sitrep.pdf"
INSP_HISTORY = {
    "source": "INSP",
    "date_report": "2026-08-04",
    "file_name": INSP_FILE,
}


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_dump(path, value):
    fd, temporary = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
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


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

known_screened = {record.get("file_name") for record in screened}
if AFRICA_FILE in known_screened or INSP_FILE in known_screened:
    raise ValueError("One or both mounted reports became screened before this update")


def update(category, location, starting_date, description, *, old_contains=None, end_date_marker=False, end_date=None):
    matches = [
        record for record in summary
        if record.get("category") == category
        and record.get("location") == location
        and record.get("starting_date") == starting_date
        and (old_contains is None or old_contains in record.get("context_description", ""))
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected one match for {(category, location)}, found {len(matches)}")
    record = matches[0]
    record["context_description"] = description
    if end_date_marker:
        record["end_date"] = end_date
    history = record.setdefault("report_history", [])
    if not any(item.get("file_name") == INSP_FILE for item in history):
        history.append(dict(INSP_HISTORY))


update(
    "community_behavior",
    "Ituri Province",
    "2026-05-25",
    "Reluctance toward post-mortem swabbing and safe and dignified burial activities delays confirmation, contributes to under-ascertainment and disrupts key response activities. On 3 August, 69 of 78 reported death alerts (88.5%) resulted in completed burials, but resistance persisted in Bambu because of a family refusal and in Mambasa because of disbelief in Ebola.",
)
update(
    "community_behavior",
    "Ituri, North Kivu and South Kivu provinces",
    "2026-05-25",
    "Confirmed and suspected patients have refused or fled isolation or referral in several facilities; reports linked some departures to community pressure, inadequate treatment-centre standards or nutritional support, undermining isolation and increasing community-transmission and mistrust risks. On 3 August, a refusal persisted in Rwampara, a woman in Nizi who had lost 10 family members refused transfer, resistance in Nyankunde linked to delayed burial teams remained unresolved, and an escaped confirmed patient in Haut-Uélé was located in Adjangwe health area.",
)
update(
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "2026-05-18",
    "Epidemiological and operational data remain provisional and subject to revision through laboratory investigation, reclassification, retrospective allocation, harmonization and batch reporting. The 3 August INSP report contained material internal inconsistencies: its alert table reported 1,062 investigations while the narrative stated 1,260 and transposed provincial counts; Ituri frontline-worker totals differed between sections; and North Kivu burial-pillar sections reported conflicting swab and burial totals. These discrepancies limit confidence in the current operational picture.",
)
update(
    "surveillance_data_quality",
    "Ituri, North Kivu and South Kivu provinces",
    "2026-05-25",
    "Low community alert reporting across affected provinces has delayed case detection. On 3 August, North Kivu communities generated only 36.6% of the expected suspect alerts, indicating that this detection gap remained substantial.",
)
update(
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "2026-05-24",
    "Contact follow-up remained well below the 95% operational target and declined from 79.2% to 78.4% nationally on 3 August. Performance was 80.2% in Ituri, 76.0% in North Kivu, 63.0% in Haut-Uélé, 81.7% in Tshopo and 100% in South Kivu; Bunia and Mangala accounted for 77.4% of Ituri contacts not seen, and Damas, Fataki and Kambala had no contacts listed despite reported infections, leaving transmission chains at risk of remaining undetected.",
)
update(
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "2026-06-20",
    "Local diagnostic capacity remained insufficient, with proximity laboratories still needed in Rwampara, Fataki, Bambu-mine, Boga and Mambasa. On 3 August, a diagnostic machine for Wamba was available but still awaiting installation, while Tshopo returned no laboratory results despite receiving 12 suspect samples from Bas-Uélé, sustaining risks of delayed confirmation and undetected transmission.",
)
update(
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "2026-07-05",
    "Deaths continued to occur predominantly before access to designated treatment centres, indicating persistent delays in detection, referral, isolation and specialized care. On 3 August, INSP attributed North Kivu's markedly higher reported fatality to very late detection: deaths comprised 46.8% of that province's suspected patients, and 63.6% of deaths nationally occurred in the community, which the report said showed transmission was still largely escaping early detection.",
    old_contains="Deaths continued",
)
update(
    "health_system",
    "Ituri and North Kivu provinces",
    "2026-05-14",
    "Standardized treatment and transit capacity remained insufficient. On 3 August, North Kivu held 196 isolated patients against 141 beds (139.0% occupancy), and Oicha's 10-bed centre was fully occupied. In Ituri, centres at Nizi and ISTM were at 272% and 140% occupancy for confirmed patients, respectively, while Aru was at 100% for suspected patients, indicating continued facility-level saturation.",
)
update(
    "health_system",
    "Democratic Republic of the Congo",
    "2026-05-14",
    "Persistent shortages of IPC inputs—including PPE, chlorine, household/base kits and hygiene supplies—limit safe operations and contribute to a high risk of healthcare-associated infection. On 3 August, Tshopo warned of imminent PPE and laboratory-input stockouts, Haut-Uélé reported a chlorine stockout, and 10 North Kivu facilities had incomplete IPC kits while Oicha's treatment centre had insufficient PPE.",
    old_contains="Persistent shortages",
)
update(
    "health_system",
    "Tshopo Province",
    "2026-07-27",
    "Health facilities and high-risk settings in Tshopo continued to have severe IPC and waste-management gaps. On 3 August, Boyoma Health Centre scored 17.7% on an IPC assessment; the Kongakonga displacement site had no handwashing facilities in its 46 tents and 39 tents were torn; and the Makiso-Kisangani General Referral Hospital incinerator was out of service.",
)
update(
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "2026-07-25",
    "The proportion of alerts investigated within 24 hours fell to 82.3% nationally on 3 August. Ituri investigated only 61.9%, while North Kivu reported 97.7% and Haut-Uélé, Tshopo and South Kivu each reported 100%; accompanying narrative and tabular totals were internally inconsistent, adding uncertainty to the apparent performance.",
)
update(
    "health_system",
    "North Kivu Province",
    "2026-07-27",
    "Severe facility-level IPC gaps persisted in North Kivu. On 3 August, assessment scores ranged from 79.9% at Musienene to 27.4% at Beni; 58 of 79 personnel-exposure assessments were high risk, 10 facilities had incomplete IPC kits, and Oicha's fully occupied treatment centre had insufficient PPE and an unprotected site.",
)
update(
    "surveillance_data_quality",
    "Tshopo Province",
    "2026-07-31",
    "Tshopo resumed reporting alert and contact-follow-up data on 3 August after transmitting no reporting deck through 2 August, but its points-of-entry alert status remained explicitly unreported and its laboratory returned no results, so the current surveillance picture remained partial.",
)
update(
    "surveillance_data_quality",
    "Haut-Uélé Province",
    "2026-08-01",
    "Haut-Uélé resumed alert-management reporting on 3 August and reported that all six alerts were investigated within 24 hours, closing the renewed alert-data gap that began on 1 August.",
    end_date_marker=True,
    end_date="2026-08-03",
)
update(
    "surveillance_data_quality",
    "Ituri Province",
    "2026-08-01",
    "Burial-pillar reporting completeness in Ituri worsened from 16 of 32 health zones (50%) on 2 August to 13 of 32 (40.6%) on 3 August, substantially limiting the completeness of community-death ascertainment.",
)

new_records = [
    {
        "source": ["INSP"],
        "report_history": [dict(INSP_HISTORY)],
        "category": "security_access",
        "location": "Beni health zone",
        "starting_date": "2026-08-03",
        "end_date": None,
        "context_description": "An ambulance retrieving a suspected patient at La Joie Health Centre in Kanzulinzuli was stoned; intervention by the armed forces and police prevented major damage, but the attack exposed referral operations to insecurity.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(INSP_HISTORY)],
        "category": "population_mobility",
        "location": "Kongakonga displacement site, Tshopo Province",
        "starting_date": "2026-08-03",
        "end_date": None,
        "context_description": "The Kongakonga displacement site housed 5,853 people in 1,342 households; its dense and vulnerable setting included only 16 latrines and 11 showers, no handwashing facilities across 46 tents, and 39 torn tents, conditions that could facilitate transmission.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(INSP_HISTORY)],
        "category": "community_behavior",
        "location": "Tshopo Province",
        "starting_date": "2026-08-03",
        "end_date": None,
        "context_description": "Resistance persisted among high-risk contacts linked to a body brought to Kabondo, while eight high-risk contacts at Kongakonga refused the offered response, indicating continuing reluctance that could impede interruption of transmission.",
    },
    {
        "source": ["INSP"],
        "report_history": [dict(INSP_HISTORY)],
        "category": "health_system",
        "location": "Tshopo Province",
        "starting_date": "2026-08-03",
        "end_date": None,
        "context_description": "Construction of a planned high-capacity treatment centre in Tshopo was slowed by obstruction from the site manager, delaying expansion of treatment capacity.",
    },
]
summary.extend(new_records)

screened.extend([
    {
        "source": "AfricaCDC",
        "date_of_screening": "2026-08-05",
        "file_name": AFRICA_FILE,
    },
    {
        "source": "INSP",
        "date_of_screening": "2026-08-05",
        "file_name": INSP_FILE,
    },
])

atomic_dump(SUMMARY_PATH, summary)
atomic_dump(SCREENED_PATH, screened)
