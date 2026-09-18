import ast
import json
import os
from pathlib import Path


ROOT = Path("/work")
RAW = ROOT / "data/raw"
OUT = ROOT / "data/npi-summaries"
SCREENING = OUT / "screened_reports.json"
SUMMARY = OUT / "npi_summary.json"


def h(source, date_report, file_name):
    return {"source": source, "date_report": date_report, "file_name": file_name}


def n(source, report_history, location, starting_date, npi_description, end_date=None):
    return {
        "source": source,
        "report_history": report_history,
        "location": location,
        "starting_date": starting_date,
        "end_date": end_date,
        "npi_description": npi_description,
    }


def read_array(file):
    if not file.exists():
        return []
    value = json.loads(file.read_text(encoding="utf-8"))
    if not isinstance(value, list):
        raise ValueError(f"{file} is not a JSON array")
    return value


def atomic_write(file, value):
    temporary = file.with_name(f"{file.name}.tmp-{os.getpid()}")
    temporary.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    os.replace(temporary, file)


source_text = (ROOT / "tmp/build_npi_outputs.js").read_text(encoding="utf-8")
start = source_text.index("const records = ") + len("const records = ")
end = source_text.index("\n\nfs.mkdirSync", start)
records_expression = source_text[start:end].strip()
if records_expression.endswith(";"):
    records_expression = records_expression[:-1]
records_expression = records_expression.replace("null", "None")

A = "AfricaCDC"
W = "AfroWHO"
I = "INSP"
records = eval(
    compile(ast.parse(records_expression, mode="eval"), "<records>", "eval"),
    {"__builtins__": {}, "n": n, "h": h, "A": A, "W": W, "I": I, "None": None},
)

OUT.mkdir(parents=True, exist_ok=True)
if read_array(SUMMARY) or read_array(SCREENING):
    raise RuntimeError(
        "This build expects absent or empty output arrays; refusing to overwrite existing data."
    )

target_files = sorted(
    file
    for file in RAW.rglob("*.pdf")
    if any(part in {"INSP_reports", "who_reports", "africacdc_reports"} for part in file.parts)
)
screened = []
for file in target_files:
    if "INSP_reports" in file.parts:
        source = I
    elif "who_reports" in file.parts:
        source = W
    elif "africacdc_reports" in file.parts:
        source = A
    else:
        raise RuntimeError(f"Unrecognized source for {file}")
    screened.append(
        {
            "source": source,
            "date_of_screening": "2026-07-27",
            "file_name": file.name,
        }
    )

atomic_write(SUMMARY, records)
atomic_write(SCREENING, screened)

multi_source_updates = sum(len(record["source"]) - 1 for record in records)
appended_history = sum(len(record["report_history"]) - 1 for record in records)
revised_updates = appended_history - multi_source_updates
print(
    json.dumps(
        {
            "records": len(records),
            "screened": len(screened),
            "multiSourceUpdates": multi_source_updates,
            "appendedHistory": appended_history,
            "revisedUpdates": revised_updates,
        },
        indent=2,
    )
)
