import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/pharma-summaries")
SUMMARY_PATH = BASE / "pharma_summary.json"
SCREENED_PATH = BASE / "screened_reports.json"


def load_array(path):
    with path.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, list):
        raise ValueError(f"{path} does not contain a top-level JSON array")
    return value


def atomic_write(path, value):
    fd, temp_name = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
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


summary = load_array(SUMMARY_PATH)
screened = load_array(SCREENED_PATH)

new_files = {
    "2026-07-25_bundibugyo_sitrep.pdf",
    "2026-07-27_bundibugyo_sitrep.pdf",
}
already_screened = {
    row.get("file_name") for row in screened if isinstance(row, dict)
}
overlap = new_files & already_screened
if overlap:
    raise ValueError(f"Unexpected already-screened files: {sorted(overlap)}")


def find_one(predicate, label):
    matches = [entry for entry in summary if predicate(entry)]
    if len(matches) != 1:
        raise ValueError(f"Expected one {label} entry, found {len(matches)}")
    return matches[0]


def append_history(entry, item):
    history = entry.get("report_history")
    if not isinstance(history, list):
        raise ValueError("PI entry has invalid report_history")
    if not any(row.get("file_name") == item["file_name"] for row in history):
        history.append(item)


national_care = find_one(
    lambda entry: entry.get("location") == "national"
    and entry.get("starting_date") == "2026-06-07"
    and "Clinical treatment capacity expanded" in entry.get(
        "pharma_description", ""
    ),
    "national clinical-treatment-capacity",
)
sources = national_care.get("source")
if not isinstance(sources, list):
    raise ValueError("National clinical-care entry has invalid source")
if "AfricaCDC" not in sources:
    sources.append("AfricaCDC")
national_care["pharma_description"] = (
    "Clinical treatment capacity expanded across the Democratic Republic "
    "of the Congo: 14 Bundibugyo virus disease treatment and transit "
    "facilities were operational in nine health zones on 7 June, and 654 "
    "beds had been established across 35 affected health zones by 28 June. "
    "Capacity rose to approximately 700 beds across more than 22 facilities "
    "by 5 July and approximately 750 beds across more than 25 facilities by "
    "12 July, when additional capacity was being established in Nizi, "
    "Kisangani Sota, Nia-Nia and other hotspots, including 100 beds planned "
    "in Bunia. By 19 July, 22 operational Ebola treatment and care "
    "facilities provided approximately 841 isolation and treatment beds "
    "nationally; operational treatment and care facilities provided 941 "
    "beds by 26 July. Africa CDC reported that care teams managed 773 "
    "patients in treatment and isolation facilities on 25 July (307 "
    "confirmed and 466 suspected cases), with 82.1% overall treatment-bed "
    "occupancy and 121.3% occupancy in North Kivu. On 27 July, care teams "
    "managed 733 patients (313 confirmed and 420 suspected cases), with "
    "77.3% overall occupancy, 67.3% in Ituri and 134.0% in North Kivu."
)
append_history(
    national_care,
    {
        "source": "AfricaCDC",
        "date_report": "2026-07-26",
        "file_name": "2026-07-25_bundibugyo_sitrep.pdf",
    },
)
append_history(
    national_care,
    {
        "source": "AfricaCDC",
        "date_report": "2026-07-28",
        "file_name": "2026-07-27_bundibugyo_sitrep.pdf",
    },
)

ebo_pep = find_one(
    lambda entry: entry.get("location") == "Ituri"
    and "EBO-PEP clinical study" in entry.get("pharma_description", ""),
    "EBO-PEP",
)
ebo_pep["pharma_description"] = (
    "The ALIMA-supported EBO-PEP clinical study was officially launched in "
    "Ituri on 13 July 2026 and remained ongoing through 24 July. WHO "
    "reported that the trial assesses obeldesivir as post-exposure "
    "prophylaxis for high-risk contacts. Africa CDC reported that EBO-PEP "
    "trial preparation continued on 25 July."
)
append_history(
    ebo_pep,
    {
        "source": "AfricaCDC",
        "date_report": "2026-07-26",
        "file_name": "2026-07-25_bundibugyo_sitrep.pdf",
    },
)

vaccine_trial = find_one(
    lambda entry: entry.get("location") == "Ituri"
    and "Ebola vaccine clinical trial" in entry.get("pharma_description", ""),
    "Ebola vaccine trial",
)
vaccine_trial["pharma_description"] = (
    "An Ebola vaccine clinical trial, described in INSP reports as the "
    "Partners trial, was ongoing in Ituri through 24 July. Africa CDC "
    "reported that vaccination trial preparation continued on 25 July. It "
    "is kept separate from the therapeutic PARTNERS trial because the "
    "reports characterize the intervention differently."
)
append_history(
    vaccine_trial,
    {
        "source": "AfricaCDC",
        "date_report": "2026-07-26",
        "file_name": "2026-07-25_bundibugyo_sitrep.pdf",
    },
)

screened.extend(
    [
        {
            "source": "AfricaCDC",
            "date_of_screening": "2026-07-30",
            "file_name": "2026-07-25_bundibugyo_sitrep.pdf",
        },
        {
            "source": "AfricaCDC",
            "date_of_screening": "2026-07-30",
            "file_name": "2026-07-27_bundibugyo_sitrep.pdf",
        },
    ]
)

atomic_write(SUMMARY_PATH, summary)
atomic_write(SCREENED_PATH, screened)
