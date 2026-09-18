import json
import os
import tempfile
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "data" / "pharma-summaries"
RAW = ROOT / "data" / "raw"
SCREENED = OUT / "screened_reports.json"
SUMMARY = OUT / "pharma_summary.json"
SCREEN_DATE = "2026-07-27"


def history(source, date_report, file_name):
    return {
        "source": source,
        "date_report": date_report,
        "file_name": file_name,
    }


def entry(sources, histories, location, start, description, end=None):
    return {
        "source": sources,
        "report_history": histories,
        "location": location,
        "starting_date": start,
        "end_date": end,
        "pharma_description": description,
    }


new_entries = [
    entry(
        ["AfroWHO", "AfricaCDC"],
        [
            history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-05-27", "2026-05-27_bundibugyo_sitrep.pdf"),
            history("AfroWHO", "2026-06-14", "2026-06-14_afro_who_reports.pdf"),
        ],
        "Kampala",
        "2026-05-18",
        "The Mulago Ebola Treatment Unit in Kampala was active for clinical management. By 14 June, its treatment capacity was reported as 84 beds, including 10 critical-care beds.",
    ),
    entry(
        ["INSP", "AfricaCDC", "AfroWHO"],
        [
            history("INSP", "2026-05-24", "2026-05-24_INSP_report.pdf"),
            history("AfricaCDC", "2026-05-25", "2026-05-25_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-06-15", "2026-06-15_INSP_report.pdf"),
            history("INSP", "2026-06-25", "2026-06-25_INSP_report.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "Bunia",
        "2026-05-24",
        "Construction of an Ebola Treatment Centre at Bunia General Referral Hospital began with IMC support. Twelve tents were functional by 15 June while the permanent building remained under construction; the centre was reported operational by 25 June, and further treatment capacity continued to be added in July.",
    ),
    entry(
        ["INSP"],
        [
            history("INSP", "2026-05-31", "2026-05-31_INSP_report.pdf"),
            history("INSP", "2026-06-23", "2026-06-23_INSP_report.pdf"),
            history("INSP", "2026-07-05", "2026-07-05_INSP_report.pdf"),
            history("INSP", "2026-07-25", "2026-07-25_INSP_report.pdf"),
        ],
        "Rwampara",
        "2026-05-31",
        "The Rwampara Ebola Treatment Centre was open by 31 May. Its extension continued in June, a new building was operational by 5 July, and 100 beds were reported operational by 25 July.",
    ),
    entry(
        ["AfroWHO", "INSP"],
        [
            history("AfroWHO", "2026-05-31", "2026-05-31_afro_who_reports.pdf"),
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
            history("INSP", "2026-06-24", "2026-06-24_INSP_report.pdf"),
        ],
        "Bunia",
        "2026-05-31",
        "Rehabilitation of the Centre Médical Évangélique Ebola Treatment Centre in Bunia was completed with capacity for 100 beds. The centre was fully operational by 7 June, and 12 additional tents were put into service on 24 June.",
    ),
    entry(
        ["AfroWHO"],
        [
            history("AfroWHO", "2026-06-07", "2026-06-07_afro_who_reports.pdf"),
            history("AfroWHO", "2026-06-28", "2026-06-28_afro_who_reports.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
        ],
        "national",
        "2026-06-07",
        "Clinical treatment capacity expanded across the Democratic Republic of the Congo: 14 Bundibugyo virus disease treatment and transit facilities were operational in nine health zones on 7 June; 654 beds had been established across 35 affected health zones by 28 June; and approximately 700 treatment and isolation beds were available nationally across more than 22 Ebola treatment centres and care facilities by 5 July.",
    ),
    entry(
        ["INSP"],
        [history("INSP", "2026-06-25", "2026-06-25_INSP_report.pdf")],
        "Nyankunde",
        "2026-06-25",
        "Ebola treatment facilities at Nyankunde General Referral Hospital and ISTM Nyankunde were operational.",
    ),
    entry(
        ["INSP"],
        [history("INSP", "2026-06-25", "2026-06-25_INSP_report.pdf")],
        "Aru",
        "2026-06-25",
        "The Ebola Treatment Centre at Aru General Referral Hospital was operational.",
    ),
    entry(
        ["INSP"],
        [
            history("INSP", "2026-07-04", "2026-07-04_INSP_report.pdf"),
            history("INSP", "2026-07-05", "2026-07-05_INSP_report.pdf"),
        ],
        "Mongbwalu",
        "2026-07-04",
        "The Mongbwalu Ebola Treatment Centre was being expanded by at least 50 beds on 4 July and was reported operational on 5 July.",
    ),
    entry(
        ["INSP"],
        [
            history("INSP", "2026-07-02", "2026-07-02_INSP_report.pdf"),
            history("INSP", "2026-07-05", "2026-07-05_INSP_report.pdf"),
        ],
        "Bunia",
        "2026-07-02",
        "Development of the Elikya Ebola Treatment Centre continued with 14 tents available, a laboratory under construction, and electrical installation work; the centre was reported operational by 5 July.",
    ),
    entry(
        ["INSP"],
        [history("INSP", "2026-07-04", "2026-07-04_INSP_report.pdf")],
        "Beni",
        "2026-07-04",
        "A 20-bed Ebola Treatment Centre in Beni officially opened.",
    ),
    entry(
        ["INSP"],
        [
            history("INSP", "2026-07-05", "2026-07-05_INSP_report.pdf"),
            history("INSP", "2026-07-17", "2026-07-17_INSP_report.pdf"),
        ],
        "Rwankole",
        "2026-07-05",
        "Construction of a 100-bed Ebola Treatment Centre at Rwankole was underway, with finishing work reported on 17 July.",
    ),
    entry(
        ["AfricaCDC"],
        [history("AfricaCDC", "2026-07-13", "2026-07-13_bundibugyo_sitrep.pdf")],
        "Isiro",
        "2026-07-13",
        "Plans were finalized for a permanent 100-bed Ebola Treatment Centre and an Ebola survivor clinic in Isiro, and the proposed treatment-centre site was assessed.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-07-14", "2026-07-14_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-14", "2026-07-14_bundibugyo_sitrep.pdf"),
        ],
        "Kasenyi",
        "2026-07-14",
        "Construction began on an 80-bed Ebola Treatment Centre in Kasenyi with Ugandan support.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-07-14", "2026-07-14_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-14", "2026-07-14_bundibugyo_sitrep.pdf"),
        ],
        "Bambu",
        "2026-07-14",
        "Preparation began for a 50-bed Ebola Treatment Centre at Bambu.",
    ),
    entry(
        ["INSP"],
        [history("INSP", "2026-07-17", "2026-07-17_INSP_report.pdf")],
        "Nia-Nia",
        "2026-07-17",
        "Two tents were installed at the Nia-Nia Ebola Treatment Centre.",
    ),
    entry(
        ["INSP"],
        [history("INSP", "2026-07-19", "2026-07-19_INSP_report.pdf")],
        "Lita",
        "2026-07-19",
        "Earthworks were finalized and construction began on an extension of the Ebola Treatment Centre in Lita Health Zone.",
    ),
    entry(
        ["INSP", "AfricaCDC", "AfroWHO"],
        [
            history("INSP", "2026-05-27", "2026-05-27_INSP_report.pdf"),
            history("AfricaCDC", "2026-05-28", "2026-05-28_bundibugyo_sitrep.pdf"),
            history("AfroWHO", "2026-06-14", "2026-06-14_afro_who_reports.pdf"),
        ],
        "national",
        "2026-05-27",
        "Essential-medicine shortages affected Ebola care: reports described a complete lack of essential medicines at the Ebola Treatment Centre and isolation blocks in Rwampara and Nyankunde, lack of generic essential medicines in four targeted general referral hospitals, and continuing shortages of essential medicines and medical inputs in affected facilities.",
    ),
    entry(
        ["AfroWHO", "INSP", "AfricaCDC"],
        [
            history("AfroWHO", "2026-05-18", "2026-05-18_afro_who_reports.pdf"),
            history("INSP", "2026-05-30", "2026-05-30_INSP_report.pdf"),
            history("AfricaCDC", "2026-05-31", "2026-05-31_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-06-09", "2026-06-09_INSP_report.pdf"),
            history("INSP", "2026-06-16", "2026-06-16_INSP_report.pdf"),
            history("INSP", "2026-06-20", "2026-06-20_INSP_report.pdf"),
            history("INSP", "2026-06-22", "2026-06-22_INSP_report.pdf"),
            history("INSP", "2026-06-27", "2026-06-27_INSP_report.pdf"),
            history("INSP", "2026-06-30", "2026-06-30_INSP_report.pdf"),
            history("INSP", "2026-07-04", "2026-07-04_INSP_report.pdf"),
        ],
        "Ituri",
        "2026-05-18",
        "Medicine supply was expanded across Ituri. An initial WHO shipment to Bunia included medicines; five tonnes of UG-PDSS-supported medicines were delivered to Bunia on 30 May. Subsequent deliveries supplied health zones and treatment facilities including Rwampara, Bunia, Lolwa, Gety, Lita, Rethy, Mongbwalu, Mandima, Jiba, Drodro, Komanda, Nyankunde, Fataki, Tchomia, Damas, Kilo, Mangala, Nia-Nia, Logo, Aru and Mambasa. Medicines were also supplied directly to the Bunia HGR and CME treatment centres.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-06-24", "2026-06-24_INSP_report.pdf"),
            history("INSP", "2026-07-01", "2026-07-01_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-02", "2026-07-02_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-10", "2026-07-10_INSP_report.pdf"),
            history("INSP", "2026-07-17", "2026-07-17_INSP_report.pdf"),
        ],
        "North Kivu",
        "2026-06-24",
        "UG-PDSS, WHO and UNICEF-supported medicine distributions supplied North Kivu health zones and facilities. Deliveries included Butembo, Kalunguta and Katwa on 24 June; 38 medicine boxes to Beni, 370 boxes to Mutwanga, and later medicines or medical-care kits for M'PA, Mambangu, Beni, Butembo, Musienene and Oicha.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-06-29", "2026-06-29_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-07", "2026-07-07_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-11", "2026-07-11_INSP_report.pdf"),
        ],
        "national",
        "2026-06-29",
        "Essential medicines were provided for primary and complementary care packages in other health zones as part of continuity-of-care and free-healthcare activities.",
    ),
    entry(
        ["INSP", "AfricaCDC", "AfroWHO"],
        [
            history("INSP", "2026-07-01", "2026-07-01_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-02", "2026-07-02_bundibugyo_sitrep.pdf"),
            history("AfroWHO", "2026-07-05", "2026-07-05_afro_who_reports.pdf"),
            history("AfricaCDC", "2026-07-11", "2026-07-11_bundibugyo_sitrep.pdf"),
        ],
        "Rwampara",
        "2026-07-01",
        "The WHO-sponsored PARTNERS clinical trial was launched at participating Ebola treatment centres in the Democratic Republic of the Congo. WHO reported that it evaluates the monoclonal antibody MBP134 and remdesivir, individually and in combination; Africa CDC reported that one patient had enrolled at the CME Ebola Treatment Centre by 11 July.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-07-13", "2026-07-13_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-13", "2026-07-13_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-24", "2026-07-24_INSP_report.pdf"),
        ],
        "Ituri",
        "2026-07-13",
        "The ALIMA-supported EBO-PEP clinical study was officially launched in Ituri and remained ongoing through 24 July.",
    ),
    entry(
        ["INSP", "AfricaCDC"],
        [
            history("INSP", "2026-07-13", "2026-07-13_INSP_report.pdf"),
            history("AfricaCDC", "2026-07-13", "2026-07-13_bundibugyo_sitrep.pdf"),
            history("INSP", "2026-07-24", "2026-07-24_INSP_report.pdf"),
        ],
        "Ituri",
        "2026-07-13",
        "An Ebola vaccine clinical trial, described in INSP reports as the Partners trial, was ongoing in Ituri through 24 July. It is kept separate from the therapeutic PARTNERS trial because the reports characterize the intervention differently.",
    ),
]


def read_array(path):
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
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


screened = read_array(SCREENED)
existing_names = {item.get("file_name") for item in screened if isinstance(item, dict)}
source_dirs = {
    "INSP_reports": "INSP",
    "africacdc_reports": "AfricaCDC",
    "who_reports": "AfroWHO",
}
report_paths = []
for directory, source in source_dirs.items():
    for path in sorted((RAW / directory).rglob("*.pdf")):
        report_paths.append((path.name, source))

for file_name, source in report_paths:
    if file_name not in existing_names:
        screened.append(
            {
                "source": source,
                "date_of_screening": SCREEN_DATE,
                "file_name": file_name,
            }
        )
        existing_names.add(file_name)

summary = read_array(SUMMARY)
known_entries = {
    (
        item.get("location"),
        item.get("starting_date"),
        item.get("pharma_description"),
    )
    for item in summary
    if isinstance(item, dict)
}
for item in new_entries:
    identity = (
        item["location"],
        item["starting_date"],
        item["pharma_description"],
    )
    if identity not in known_entries:
        summary.append(item)
        known_entries.add(identity)

atomic_write(SCREENED, screened)
atomic_write(SUMMARY, summary)

print(
    json.dumps(
        {
            "screening_records": len(screened),
            "summary_records": len(summary),
            "new_screening_records": len(report_paths),
            "new_summary_records": len(new_entries),
            "report_history_records": sum(len(item["report_history"]) for item in new_entries),
        },
        indent=2,
    )
)
