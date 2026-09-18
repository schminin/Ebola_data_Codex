import json
import os
import tempfile
from pathlib import Path


BASE = Path("/work/data/pharma-summaries")
SUMMARY = BASE / "pharma_summary.json"
SCREENED = BASE / "screened_reports.json"


def atomic_dump(path, data):
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


with SUMMARY.open(encoding="utf-8") as handle:
    summary = json.load(handle)
with SCREENED.open(encoding="utf-8") as handle:
    screened = json.load(handle)

assert isinstance(summary, list) and isinstance(screened, list)

updates = {
    4: (
        "Clinical treatment capacity expanded across the Democratic Republic of the Congo: 14 Bundibugyo virus disease treatment and transit facilities were operational in nine health zones on 7 June, and 654 beds had been established across 35 affected health zones by 28 June. Capacity rose to approximately 700 beds across more than 22 facilities by 5 July and approximately 750 beds across more than 25 facilities by 12 July, when additional capacity was being established in Nizi, Kisangani Sota, Nia-Nia and other hotspots, including 100 beds planned in Bunia. By 19 July, 22 operational Ebola treatment and care facilities provided approximately 841 beds nationally; operational treatment and care facilities provided 941 beds by 26 July. Africa CDC reported that care teams managed 773 patients in treatment facilities on 25 July (307 confirmed and 466 suspected cases), with 82.1% overall bed occupancy and 121.3% occupancy in North Kivu. On 27 July, care teams managed 733 patients (313 confirmed and 420 suspected cases), with 77.3% overall occupancy, 67.3% in Ituri and 134.0% in North Kivu. On 1 August, INSP reported 1,050 beds across Ituri (821), North Kivu (141), Haut-Uélé (68) and Tshopo (20), with 690 patients occupying them (333 confirmed and 357 suspected cases); overall occupancy was 65.7%, while North Kivu occupancy was 128.4%. South Kivu capacity was not reported. On 2 August, 707 patients were in treatment and transit facilities, including 335 confirmed and 372 suspected cases; WHO reported 1,050 beds across 33 treatment facilities, 67.3% overall occupancy and 131.9% occupancy in North Kivu. On 3 August, 717 patients were being managed in the facilities, including 471 in Ituri, 196 in North Kivu, 31 in Haut-Uélé, 3 in Tshopo and 16 in South Kivu; reported bed capacity was 833 in Ituri, 141 in North Kivu, 68 in Haut-Uélé and 20 in Tshopo. On 4 August, INSP reported 674 patients in treatment facilities: 468 in Ituri, 186 in North Kivu, 3 in Tshopo and 17 in South Kivu; Haut-Uélé data were unavailable, and Ituri reported 833 beds.",
        [
            {"source": "AfroWHO", "date_report": "2026-08-02", "file_name": "2026-08-02_afro_who_reports.pdf"},
            {"source": "INSP", "date_report": "2026-08-05", "file_name": "2026-08-04_INSP_report.pdf"},
        ],
    ),
    10: (
        "Construction of a 100-bed Ebola Treatment Centre at Rwankole was underway; finishing work was reported on 17 July, bed installation was in progress by 26 July, and tiling, paving and electrical installation work continued on 30 July. Construction was completed by 3 August, and the centre officially opened on 4 August with a reported capacity of 120 beds.",
        [{"source": "INSP", "date_report": "2026-08-05", "file_name": "2026-08-04_INSP_report.pdf"}],
    ),
    19: (
        "Essential medicines were provided for primary and complementary care packages in other health zones as part of continuity-of-care and free-healthcare activities. Essential response commodities, including medicines, continued to reach affected areas as of 2 August; medicines accounted for US$0.89 million in procurement.",
        [{"source": "AfroWHO", "date_report": "2026-08-02", "file_name": "2026-08-02_afro_who_reports.pdf"}],
    ),
    21: (
        "The ALIMA-supported EBO-PEP clinical study was officially launched in Ituri on 13 July 2026 and remained ongoing through 24 July. WHO reported that the trial assesses obeldesivir as post-exposure prophylaxis for high-risk contacts. Africa CDC reported that EBO-PEP trial preparation continued on 25 July. On 1 August, the Ituri research pillar reported receiving results from the EBO-PEP and PARTNERS clinical trials and preparing teams, with WHO support, to open research activities in Nizi Health Zone. The 1 August research update covering EBO-PEP and PARTNERS reported follow-up of 22 participants, including 19 under product or placebo and 3 under RMD. On 4 August, a customary chief and 17 members of his family joined the EBO-PEP campaign in Rwampara.",
        [{"source": "INSP", "date_report": "2026-08-05", "file_name": "2026-08-04_INSP_report.pdf"}],
    ),
    25: (
        "Phase I evaluation of candidate Bundibugyo virus vaccines was underway in the United Kingdom and Canada by 2 August 2026.",
        [{"source": "AfroWHO", "date_report": "2026-08-02", "file_name": "2026-08-02_afro_who_reports.pdf"}],
    ),
    30: (
        "Experimental treatment continued for seven professional contacts of HC Kisangani; one contact's treatment had been interrupted by 4 August.",
        [{"source": "INSP", "date_report": "2026-08-05", "file_name": "2026-08-04_INSP_report.pdf"}],
    ),
}

assert len(summary) == 31
for index, (description, histories) in updates.items():
    entry = summary[index]
    present = {item.get("file_name") for item in entry["report_history"]}
    for history in histories:
        assert history["file_name"] not in present
        entry["report_history"].append(history)
        present.add(history["file_name"])
    entry["pharma_description"] = description

summary[25]["location"] = "United Kingdom and Canada"

new_screening = [
    {"source": "AfroWHO", "date_of_screening": "2026-08-07", "file_name": "2026-08-02_afro_who_reports.pdf"},
    {"source": "INSP", "date_of_screening": "2026-08-07", "file_name": "2026-08-04_INSP_report.pdf"},
]
screened_names = {item.get("file_name") for item in screened}
for record in new_screening:
    assert record["file_name"] not in screened_names
    screened.append(record)
    screened_names.add(record["file_name"])

atomic_dump(SUMMARY, summary)
atomic_dump(SCREENED, screened)
