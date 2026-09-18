import json
import os
import tempfile
from pathlib import Path


SUMMARY_PATH = Path("/work/data/context-summaries/context_summary.json")
SCREENED_PATH = Path("/work/data/context-summaries/screened_reports.json")

REPORT_12 = {
    "source": "AfroWHO",
    "date_report": "2026-07-12",
    "file_name": "2026-07-12_afro_who_reports.pdf",
}
REPORT_19 = {
    "source": "AfroWHO",
    "date_report": "2026-07-19",
    "file_name": "2026-07-19_afro_who_reports.pdf",
}


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, temp_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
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


def find_one(records, category, location, description_fragment):
    matches = [
        record
        for record in records
        if record.get("category") == category
        and record.get("location") == location
        and description_fragment in record.get("context_description", "")
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one match for {category!r}, {location!r}, "
            f"{description_fragment!r}; found {len(matches)}"
        )
    return matches[0]


def append_history(record, report):
    file_name = report["file_name"]
    if not any(item.get("file_name") == file_name for item in record["report_history"]):
        record["report_history"].append(dict(report))
        return 1
    return 0


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

if len(summary) != 36:
    raise ValueError(f"Expected 36 existing summary records; found {len(summary)}")

new_files = {REPORT_12["file_name"], REPORT_19["file_name"]}
already_screened = {
    record.get("file_name") for record in screened if isinstance(record, dict)
}
duplicates = sorted(new_files & already_screened)
if duplicates:
    raise ValueError(f"Reports unexpectedly already screened: {duplicates}")

history_appended_existing = 0
updated_source_entries = set()
updated_description_entries = set()

record = find_one(
    summary,
    "population_mobility",
    "Ituri Province",
    "large-scale population displacement",
)
record["context_description"] = (
    "Ituri's chronic humanitarian crisis includes recurrent, large-scale population "
    "displacement and more than one million internally displaced people; Nizi Health "
    "Zone hosts several IDP camps. Displacement, vulnerability and dense camp settings "
    "complicate surveillance and response and can facilitate transmission."
)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "Epidemiological data remain provisional",
)
record["context_description"] = (
    "Epidemiological data remain provisional and subject to revision through laboratory "
    "investigation, reclassification, retrospective geographic allocation and data "
    "harmonization; the most recent epidemiological week in the 19 July report was "
    "incomplete because of reporting delays."
)
history_appended_existing += append_history(record, REPORT_12)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "Local diagnostic capacity remained insufficient",
)
if "AfroWHO" not in record["source"]:
    record["source"].append("AfroWHO")
    updated_source_entries.add(id(record))
record["context_description"] = (
    "Local diagnostic capacity remained insufficient: deployment of nearby laboratories "
    "in Butembo and Mambasa and broader diagnostic decentralization were still pending. "
    "WHO also reported delayed result reporting, weak data integration and information "
    "management, limited laboratory logistics and shortages of complementary diagnostic "
    "tests, creating confirmation delays and risk of an unreliable epidemiological picture."
)
history_appended_existing += append_history(record, REPORT_12)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "surveillance_data_quality",
    "Democratic Republic of the Congo",
    "Among investigated confirmed deaths",
)
record["context_description"] = (
    "Deaths continued to occur predominantly before access to designated treatment "
    "centres: 59.4% during 24 June–19 July and 65.4% during 13–19 July occurred outside "
    "such centres, indicating persistent delays in detection, referral, isolation and "
    "access to care."
)
history_appended_existing += append_history(record, REPORT_12)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "health_system",
    "Democratic Republic of the Congo",
    "Health-facility screening, triage and isolation readiness",
)
record["context_description"] = (
    "Health-facility screening, triage, isolation and IPC readiness remained very weak. "
    "Only 12 facilities assessed in Ituri by 19 July scored above 80% for IPC/WASH, and "
    "by 25 July only 175 of 1,170 assessed facilities nationally (15%) had functional "
    "triage units, maintaining high nosocomial-transmission risk."
)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "funding_resources",
    "Democratic Republic of the Congo",
    "Supply-chain and logistics constraints",
)
record["context_description"] = (
    "Supply-chain and logistics constraints continued to delay IPC and field operations. "
    "As of 19 July, only 28% of WHO's approximately US$9.37 million emergency supply "
    "pipeline had been delivered, while 38% was in transit and 35% remained under "
    "procurement; substantial quantities of gloves, coveralls and other critical items "
    "therefore still required close stock monitoring."
)
history_appended_existing += append_history(record, REPORT_12)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "risk_assessment",
    "Democratic Republic of the Congo",
    "WHO assessed the national public-health risk as Very High",
)
record["context_description"] = (
    "WHO continued to assess the national public-health risk as Very High on 19 July, "
    "driven by sustained transmission, rising mortality, geographic expansion, delayed "
    "detection and access to care, and below-target contact follow-up, particularly in "
    "Ituri and newly affected areas."
)
history_appended_existing += append_history(record, REPORT_12)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

record = find_one(
    summary,
    "risk_assessment",
    "Uganda",
    "WHO assessed Uganda as facing a High risk",
)
record["context_description"] = (
    "WHO continued to assess Uganda as facing a High risk of reintroduction on 19 July "
    "because transmission persisted in neighbouring DRC and population movement continued "
    "across the shared border, despite no evidence of an active transmission chain in Uganda."
)
history_appended_existing += append_history(record, REPORT_12)
history_appended_existing += append_history(record, REPORT_19)
updated_description_entries.add(id(record))

new_records = [
    {
        "source": ["AfroWHO"],
        "report_history": [dict(REPORT_12)],
        "category": "population_mobility",
        "location": "Makiso-Kisangani health zone",
        "starting_date": "2026-07-12",
        "end_date": None,
        "context_description": (
            "Kisangani has a large urban population and is a major transport hub connecting "
            "northeastern DRC with other parts of the country, conditions WHO stated raise "
            "concern for onward transmission."
        ),
    },
    {
        "source": ["AfroWHO"],
        "report_history": [dict(REPORT_12)],
        "category": "population_mobility",
        "location": "Ariwara health zone",
        "starting_date": "2026-07-12",
        "end_date": None,
        "context_description": (
            "Ariwara is a strategic border location near South Sudan and Uganda where "
            "frequent population movement and trade increase the potential for cross-border spread."
        ),
    },
    {
        "source": ["AfroWHO"],
        "report_history": [dict(REPORT_12), dict(REPORT_19)],
        "category": "risk_assessment",
        "location": "Priority 1 and 2 African-region countries",
        "starting_date": "2026-07-12",
        "end_date": None,
        "context_description": (
            "Recent WHO assessments gave Priority 1 and 2 countries an average operational "
            "readiness score of 58%. By 19 July, 90% of assessments had been submitted, "
            "30 of 47 Member States had updated assessments, and repeat assessments in "
            "Angola, South Sudan and Tanzania showed significant improvement."
        ),
    },
]
summary.extend(new_records)

for report in (REPORT_12, REPORT_19):
    screened.append(
        {
            "source": "AfroWHO",
            "date_of_screening": "2026-07-27",
            "file_name": report["file_name"],
        }
    )

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)

print(
    json.dumps(
        {
            "new_factor_entries": len(new_records),
            "existing_entries_updated_additional_source": len(updated_source_entries),
            "existing_entries_updated_description_or_dates": len(
                updated_description_entries
            ),
            "report_history_appended_existing": history_appended_existing,
            "summary_records_after": len(summary),
            "screened_records_after": len(screened),
        },
        indent=2,
    )
)
