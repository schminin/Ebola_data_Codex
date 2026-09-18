import json
import os
import re
import tempfile
from pathlib import Path

ROOT = Path("/work")
RAW = ROOT / "data/raw"
OUT = ROOT / "data/context-summaries"
SCREENED = OUT / "screened_reports.json"
SUMMARY = OUT / "context_summary.json"
TODAY = "2026-07-27"


def history(source, date_report, file_name):
    return {"source": source, "date_report": date_report, "file_name": file_name}


def factor(sources, histories, category, location, starting_date, description, end_date=None):
    return {
        "source": list(dict.fromkeys(sources)),
        "report_history": histories,
        "category": category,
        "location": location,
        "starting_date": starting_date,
        "end_date": end_date,
        "context_description": description,
    }


factors = [
    factor(
        ["INSP"],
        [history("INSP", "2026-05-14", "2026-05-14_INSP_report.pdf")],
        "community_behavior",
        "Mongbwalu health zone",
        "2026-05-05",
        "The initial cluster occurred amid unsafe handling of bodies, risky funeral rituals and prayer-group practices, conditions reported as possible contributors to community transmission.",
    ),
    factor(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-05-14", "2026-05-14_INSP_report.pdf"),
            history("AfricaCDC", "2026-05-26", "2026-05-26_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-05-29", "2026-05-29_INSP_report.pdf"),
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
        ],
        "community_behavior",
        "Ituri Province",
        "2026-05-14",
        "Persistent misinformation and mistrust included claims that Ebola was mystical or nonexistent, that response workers inflated figures for money or buried empty coffins, and belief in herbal cures; reports linked these rumours to distrust of the response and delayed care-seeking.",
    ),
    factor(
        ["AfricaCDC", "INSP", "AfroWHO"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-05-31", "2026-05-31_INSP_report.pdf"),
            history("AfroWHO", "2026-06-21", "2026-06-21_afro_who_reports.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "community_behavior",
        "Ituri Province",
        "2026-05-25",
        "Reluctance toward post-mortem swabbing and safe and dignified burial activities, including continuing resistance in Bambu and Rwampara, delays confirmation, contributes to under-ascertainment, and disrupts key response activities.",
    ),
    factor(
        ["AfricaCDC", "INSP"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-05-29", "2026-05-29_INSP_report.pdf"),
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
        ],
        "community_behavior",
        "Ituri, North Kivu and South Kivu provinces",
        "2026-05-25",
        "Confirmed and suspected patients refused or fled isolation in several facilities; reports linked some departures to community pressure, inadequate treatment-centre standards or nutritional support, undermining isolation and increasing community-transmission and mistrust risks.",
    ),
    factor(
        ["AfroWHO", "INSP"],
        [
            history("AfroWHO", "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
        ],
        "community_behavior",
        "Mongbwalu, Rwampara and Bunia health zones",
        "2026-05-24",
        "Community fear, anxiety and hostility toward outbreak-control measures produced refusals and resistance around health facilities and burial activities, disrupting control efforts and increasing the risk of undetected transmission.",
    ),
    factor(
        ["INSP", "AfroWHO", "AfricaCDC"],
        [
            history("INSP", "2026-05-19", "2026-05-19_INSP_report.pdf"),
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-22", "2026-07-21_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "security_access",
        "Ituri and North Kivu provinces",
        "2026-05-19",
        "Persistent armed-group activity, including CODECO and ADF activity, restricts humanitarian access and response operations in high-risk areas; insecurity continues to impede alert investigation, surveillance, referrals, burials, IPC, case management and logistics.",
    ),
    factor(
        ["AfricaCDC"],
        [history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf")],
        "security_access",
        "Mongbwalu health zone",
        "2026-05-25",
        "Local community members burned an Ebola treatment centre in Mongbwalu, the second treatment centre reportedly destroyed, and suspected patients escaped during the incident.",
    ),
    factor(
        ["INSP", "AfroWHO"],
        [
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
        ],
        "security_access",
        "South Kivu, Ituri and North Kivu provinces",
        "2026-06-02",
        "Attacks on burial and response teams in Katana and Bunia injured personnel and forced abandonment of a body, while an ADF-attributed massacre near Oicha paralysed response activities; armed activity also disrupted surveillance, referral and burials.",
    ),
    factor(
        ["INSP"],
        [
            history("INSP", "2026-07-17", "2026-07-17_INSP_report.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "security_access",
        "Ituri Province",
        "2026-07-17",
        "Insecurity targeting burial teams, including an attack at Muchanga bridge, and insecurity-related paralysis of activities in Nyankunde continued to disrupt key response operations.",
    ),
    factor(
        ["INSP", "AfroWHO"],
        [
            history("INSP", "2026-05-19", "2026-05-19_INSP_report.pdf"),
            history("AfroWHO", "2026-05-31", "2026-05-31_afro_who_reports.pdf"),
        ],
        "population_mobility",
        "Ituri Province",
        "2026-05-19",
        "Ituri's chronic humanitarian crisis includes recurrent, large-scale population displacement and more than one million internally displaced people; the reports state that displacement and vulnerability complicate surveillance and response.",
    ),
    factor(
        ["INSP", "AfroWHO"],
        [
            history("INSP", "2026-05-19", "2026-05-19_INSP_report.pdf"),
            history("AfroWHO", "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
        ],
        "population_mobility",
        "Mongbwalu–Bunia–Nizi–Fataki corridor",
        "2026-05-19",
        "Frequent movement toward Uganda and migrant labour drawn to artisanal and industrial mining create highly mobile mining corridors; WHO identified Mongbwalu as the highest-priority transmission node and Kibali and Muchacha as potential amplification or spillover areas, with mining-linked movement possibly facilitating silent transmission before detection.",
    ),
    factor(
        ["AfroWHO"],
        [history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf")],
        "population_mobility",
        "Bunia",
        "2026-05-18",
        "Bunia is a commercial and transport hub with substantial population and cross-border movement, a condition reported to facilitate transmission and regional spread.",
    ),
    factor(
        ["AfroWHO", "AfricaCDC"],
        [
            history("AfroWHO", "2026-06-14", "2026-06-14_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-18", "2026-07-17_bundibugyo_sitrep.pdf"),
        ],
        "population_mobility",
        "North Kivu Province",
        "2026-06-14",
        "Transmission affects densely populated, highly connected commercial and urban centres including Beni, Butembo and Katwa; sustained mobility in border-adjacent health zones keeps cross-border spread risk high.",
    ),
    factor(
        ["AfroWHO"],
        [
            history("AfroWHO", "2026-06-28", "2026-06-28_afro_who_reports.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "population_mobility",
        "Uganda",
        "2026-06-28",
        "Frequent movement from eastern DRC, including international commercial trucking and possible informal crossings associated with border closures, sustains Uganda's exposure to importation.",
    ),
    factor(
        ["AfroWHO", "AfricaCDC"],
        [
            history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "surveillance_data_quality",
        "Democratic Republic of the Congo",
        "2026-05-18",
        "Epidemiological data remain provisional and subject to revision through laboratory investigation, reclassification and data harmonization; the most recent epidemiological week in the 5 July report was incomplete because of reporting delays.",
    ),
    factor(
        ["AfricaCDC", "INSP"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-05-31", "2026-05-31_INSP_report.pdf"),
        ],
        "surveillance_data_quality",
        "Ituri, North Kivu and South Kivu provinces",
        "2026-05-25",
        "Low alert reporting across the affected provinces was identified as delaying case detection; early INSP reports described weak alert reporting in all three provinces.",
    ),
    factor(
        ["AfroWHO", "INSP", "AfricaCDC"],
        [
            history("AfroWHO", "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-22", "2026-07-21_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "surveillance_data_quality",
        "Democratic Republic of the Congo",
        "2026-05-24",
        "Contact follow-up remained below the 95% target and was reported on 25 July at 75.6% in Ituri, 83.7% in North Kivu, 64.8% in Haut-Uélé and 90.9% in Tshopo, leaving transmission chains insufficiently monitored.",
    ),
    factor(
        ["AfricaCDC", "INSP", "AfroWHO"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-06-03", "2026-06-03_INSP_report.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "surveillance_data_quality",
        "North Kivu Province",
        "2026-05-25",
        "Limited laboratory throughput and sample-transport problems created multi-day confirmation delays and a testing backlog; the residual North Kivu backlog was reported fully cleared by 5 July.",
        "2026-07-05",
    ),
    factor(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-06-20", "2026-06-20_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-22", "2026-07-21_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "surveillance_data_quality",
        "Democratic Republic of the Congo",
        "2026-06-20",
        "Local diagnostic capacity remained insufficient: deployment of nearby laboratories in Butembo and Mambasa and broader diagnostic decentralization were still pending, creating long confirmation delays and risk of undetected transmission.",
    ),
    factor(
        ["AfroWHO"],
        [history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf")],
        "surveillance_data_quality",
        "Democratic Republic of the Congo",
        "2026-07-05",
        "Only 32.4% of confirmed infections had been detected through contact follow-up, while many occurred outside known contact lists; WHO attributed the gap to insecurity, displacement and mobility, delayed detection, resistance and incomplete investigations.",
    ),
    factor(
        ["AfroWHO"],
        [history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf")],
        "surveillance_data_quality",
        "Democratic Republic of the Congo",
        "2026-07-05",
        "Among investigated confirmed deaths, 92.3% occurred in the community or before treatment-facility admission, indicating persistent delays in detection, referral, isolation and access to care.",
    ),
    factor(
        ["INSP", "AfroWHO", "AfricaCDC"],
        [
            history("INSP", "2026-05-14", "2026-05-14_INSP_report.pdf"),
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-22", "2026-07-21_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Ituri and North Kivu provinces",
        "2026-05-14",
        "Standardized treatment and transit capacity remained insufficient. On 25 July bed occupancy was 121.3% in North Kivu and 75.1% in Ituri; reports linked inadequate capacity to admission delays and increased healthcare-associated transmission risk.",
    ),
    factor(
        ["INSP", "AfroWHO"],
        [
            history("INSP", "2026-05-14", "2026-05-14_INSP_report.pdf"),
            history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Democratic Republic of the Congo",
        "2026-05-14",
        "Health-facility screening, triage and isolation readiness was very weak; by 25 July only 175 of 1,170 assessed facilities (15%) had functional triage units, maintaining high nosocomial-transmission risk.",
    ),
    factor(
        ["INSP", "AfroWHO", "AfricaCDC"],
        [
            history("INSP", "2026-05-14", "2026-05-14_INSP_report.pdf"),
            history("AfroWHO", "2026-06-14", "2026-06-14_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-18", "2026-07-17_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Democratic Republic of the Congo",
        "2026-05-14",
        "Persistent shortages of IPC inputs—including PPE, chlorine, household/base kits and hygiene supplies—limit safe operations and contribute to a high risk of healthcare-associated infection.",
    ),
    factor(
        ["AfricaCDC", "INSP"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-05-31", "2026-05-31_INSP_report.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Democratic Republic of the Congo",
        "2026-05-25",
        "Health facilities continued to lack essential generic medicines and other medical inputs, weakening continuity and overall quality of care and encouraging some patients to seek care elsewhere.",
    ),
    factor(
        ["AfricaCDC", "INSP"],
        [
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Democratic Republic of the Congo",
        "2026-05-25",
        "Insufficient ambulances and inadequate pre-positioning at points of entry/control continued to delay transfer and isolation of suspected patients.",
    ),
    factor(
        ["AfroWHO", "AfricaCDC", "INSP"],
        [
            history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-18", "2026-07-17_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Democratic Republic of the Congo",
        "2026-05-18",
        "Infections and deaths among healthcare and frontline personnel, combined with continued IPC/PPE gaps, indicate ongoing nosocomial exposure and erosion of an already fragile workforce.",
    ),
    factor(
        ["INSP", "AfroWHO", "AfricaCDC"],
        [
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
            history("INSP", "2026-07-06", "2026-07-06_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-18", "2026-07-17_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "health_system",
        "Bunia and Rwampara health zones",
        "2026-07-05",
        "Non-payment triggered a strike by response providers in Bunia and Rwampara and paralysis of burial activities; although resumption was announced after intervention by Ituri's military governor, payment disruption remained listed as a threat to response continuity.",
    ),
    factor(
        ["INSP"],
        [history("INSP", "2026-05-29", "2026-05-29_INSP_report.pdf")],
        "health_system",
        "Bambu health zone",
        "2026-05-29",
        "Lack of nutritional support at Bambu General Referral Hospital contributed to suspected patients leaving isolation, weakening retention in care.",
    ),
    factor(
        ["AfroWHO"],
        [history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf")],
        "funding_resources",
        "Democratic Republic of the Congo",
        "2026-07-05",
        "Supply-chain and logistics constraints—including shortages of base kits, PPE and hygiene supplies and limited warehouse access on weekends and holidays—continued to delay IPC and field operations.",
    ),
    factor(
        ["INSP", "AfroWHO"],
        [
            history("INSP", "2026-05-31", "2026-05-31_INSP_report.pdf"),
            history("AfroWHO", "2026-06-21", "2026-06-21_afro_who_reports.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "funding_resources",
        "Democratic Republic of the Congo and regional response",
        "2026-05-31",
        "Funding remained severely inadequate. WHO reported a 72% operational funding gap on 5 July, while the broader interagency regional requirement was estimated at US$517 million; announced pledges had not yet been translated into operational resources.",
    ),
    factor(
        ["AfroWHO"],
        [
            history("AfroWHO", "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "risk_assessment",
        "Democratic Republic of the Congo",
        "2026-05-24",
        "WHO assessed the national public-health risk as Very High, driven by sustained and widespread transmission that was outpacing response capacity, delayed detection and access to care, strained treatment capacity, and still-insufficient contact follow-up and alert investigation.",
    ),
    factor(
        ["AfroWHO"],
        [
            history("AfroWHO", "2026-05-24", "2026-05-24_afro_who_reports.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "risk_assessment",
        "Uganda",
        "2026-05-24",
        "WHO assessed Uganda as facing a High risk of importation, driven by frequent movement from eastern DRC, commercial trucking routes and possible informal crossings associated with border closures.",
    ),
    factor(
        ["AfroWHO"],
        [
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
            history("AfroWHO", "2026-06-14", "2026-06-14_afro_who_reports.pdf"),
        ],
        "risk_assessment",
        "Countries sharing land borders with DRC and Uganda",
        "2026-06-07",
        "WHO assessed the risk for countries sharing land borders with the affected countries as High because of intense cross-border movement, porous borders, insecurity and the outbreak's expanding distribution; risk for other African-region countries and globally was assessed as Low.",
    ),
    factor(
        ["AfroWHO"],
        [history("AfroWHO", "2026-05-31", "2026-05-31_afro_who_reports.pdf")],
        "environment_other",
        "Ituri, North Kivu and South Kivu provinces",
        "2026-05-31",
        "The outbreak is occurring amid chronic humanitarian vulnerability, limited access to health services, food insecurity and underfunded humanitarian operations, complicating surveillance and response.",
    ),
    factor(
        ["INSP"],
        [
            history("INSP", "2026-06-19", "2026-06-19_INSP_report.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "environment_other",
        "Democratic Republic of the Congo",
        "2026-06-19",
        "Continuity of essential non-Ebola health services was compromised, which INSP stated could increase indirect mortality.",
    ),
]


def load_array(path):
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as fh:
        value = json.load(fh)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(value, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


source_dirs = [
    ("INSP", RAW / "INSP_reports"),
    ("AfroWHO", RAW / "who_reports"),
    ("AfricaCDC", RAW / "africacdc_reports"),
]

organization_reports = []
for source, directory in source_dirs:
    for pdf in sorted(directory.rglob("*.pdf")):
        organization_reports.append((source, pdf))

if len(organization_reports) != 102:
    raise RuntimeError(f"Expected 102 organization reports, found {len(organization_reports)}")

for source, pdf in organization_reports:
    text_variant = None
    if source == "INSP":
        stem = pdf.stem + ("_outdated" if "outdated_reports" in pdf.parts else "")
        text_variant = ROOT / "tmp/context_text/INSP" / f"{stem}.txt"
    elif source == "AfroWHO":
        text_variant = ROOT / "tmp/context_text/who" / f"{pdf.stem}.txt"
    else:
        text_variant = ROOT / "tmp/context_text/africacdc" / f"{pdf.stem}.txt"
    if not text_variant.exists() or text_variant.stat().st_size == 0:
        raise RuntimeError(f"Missing or empty extracted text for {pdf}")

screening = load_array(SCREENED)
summary = load_array(SUMMARY)
known_screened = {row.get("file_name") for row in screening if isinstance(row, dict)}
new_screening = []
for source, pdf in organization_reports:
    if pdf.name not in known_screened:
        row = {"source": source, "date_of_screening": TODAY, "file_name": pdf.name}
        screening.append(row)
        new_screening.append(row)
        known_screened.add(pdf.name)

if summary:
    raise RuntimeError("This run expected no pre-existing context entries; refusing an unsafe blind append")
summary.extend(factors)

atomic_json(SUMMARY, summary)
atomic_json(SCREENED, screening)

history_after_creation = sum(max(0, len(row["report_history"]) - 1) for row in factors)
source_updates = sum(1 for row in factors if len(row["source"]) > 1)
revised_entries = sum(1 for row in factors if len(row["report_history"]) > len(row["source"]))

print(json.dumps({
    "organization_reports": len(organization_reports),
    "screening_records_added": len(new_screening),
    "factor_entries_added": len(factors),
    "entries_with_additional_source": source_updates,
    "entries_with_revised_description_or_dates": revised_entries,
    "history_records_after_initial_creation": history_after_creation,
}, indent=2))
