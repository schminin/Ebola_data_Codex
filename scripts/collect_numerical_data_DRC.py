#!/usr/bin/env python3
"""
Update a national daily INSP indicator table from INRB-UMIE GitHub CSVs.

Workflow:
  1. Discover only national daily processed CSVs from GitHub:
       insp_sitrep__national_*__daily.csv
  2. Cache each national CSV when its GitHub SHA has changed, or when it is missing.
  3. Merge those national CSVs into one wide table with one column per CSV.
  4. Check the newest INSP SitRep. If its report date is newer than one or
     more national CSVs, extract only matching CSV-backed indicators from the
     report and add them to the wide table.

No province, zone, or other non-national CSVs are used. Report-derived columns
are never invented; a report value can only be written for an indicator column
that already exists in a national GitHub CSV.

Usage:
    python3 scripts/collect_numerical_data_DRC.py
    python3 scripts/collect_numerical_data_DRC.py --dry-run
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
import traceback
import unicodedata
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Iterable

import requests

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import collect_INSP_reports as insp  # noqa: E402


GITHUB_PROCESSED_API_URL = (
    "https://api.github.com/repos/INRB-UMIE/BDBV2026-Data/contents/"
    "data/insp_sitrep/processed?ref=main"
)
GITHUB_PROCESSED_RAW_BASE_URL = (
    "https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/"
    "data/insp_sitrep/processed/"
)
DEFAULT_GITHUB_OUT_DIR = "data/raw/DRC_numerical_data_github_csvs"
DEFAULT_COMBINED_OUT = "data/processed/DRC_numerical_data_daily.csv"
DEFAULT_METADATA = "data/processed/DRC_numerical_data_daily_metadata.json"
ID_COLUMNS = ["nom", "date"]
NATIONAL_CSV_RE = re.compile(r"^insp_sitrep__national_.+__daily\.csv$")
MISSING_VALUE_MARKERS = {"", "NA", "N/A", "ND", "NULL"}
USER_AGENT = "Mozilla/5.0 (compatible; INSPNationalIndicatorUpdater/1.0; data archival)"
REQUEST_TIMEOUT = 60
POLITE_DELAY = 1.0


@dataclass
class NationalCsvSource:
    filename: str
    raw_url: str | None
    out_path: Path
    sha: str | None = None


@dataclass
class CsvState:
    source: NationalCsvSource
    rows: list[dict[str, str]]
    column: str
    latest_row: dict[str, str]
    downloaded: bool
    used_local_cache: bool


@dataclass
class InspReport:
    post_url: str
    pdf_url: str
    filename: str | None
    local_path: Path | None
    report_date: date | None
    report_number: str | None
    title: str | None = None
    downloaded: bool = False
    temporary_path: bool = False


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": USER_AGENT,
            "Accept": "application/vnd.github+json,text/csv,text/html,*/*",
        }
    )
    return session


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_json(path: Path, default: dict) -> dict:
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Could not parse {path}: {exc}") from exc


def atomic_write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
        tmp_path = Path(tmp.name)
    tmp_path.replace(path)


def atomic_write_text(path: Path, text: str) -> None:
    atomic_write_bytes(path, text.encode("utf-8"))


def save_json(path: Path, data: dict) -> None:
    atomic_write_text(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def request_json(session: requests.Session, url: str) -> list | dict:
    response = session.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


def request_bytes(session: requests.Session, url: str) -> bytes:
    response = session.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.content


def raw_url_for_filename(raw_base_url: str, filename: str) -> str:
    return f"{raw_base_url.rstrip('/')}/{filename}"


def normalise_single_line_csv(text: str) -> str:
    """Make parsing tolerant if a CSV is served as one whitespace-separated line."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if "\n" not in text:
        text = re.sub(r"\s+(?=[^,\s]+,\d{4}-\d{2}-\d{2},)", "\n", text)
    return text + "\n"


def parse_int(value: str) -> int:
    compact = re.sub(r"[^\d-]", "", value)
    if compact in {"", "-"}:
        raise ValueError(f"Not an integer: {value!r}")
    return int(compact)


def is_missing_value(value: str) -> bool:
    return value.strip().upper() in MISSING_VALUE_MARKERS


def numeric_or_raw(value: str) -> int | None:
    if is_missing_value(value):
        return None
    return parse_int(value)


def parse_iso_date(value: str) -> date:
    return datetime.strptime(value.strip(), "%Y-%m-%d").date()


def parse_indicator_csv(raw_bytes: bytes, filename: str) -> tuple[list[dict[str, str]], str]:
    text = raw_bytes.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(normalise_single_line_csv(text)))
    if reader.fieldnames is None:
        raise ValueError(f"{filename} has no header")

    fieldnames = [name.strip() for name in reader.fieldnames]
    missing = [name for name in ID_COLUMNS if name not in fieldnames]
    if missing:
        raise ValueError(f"{filename} is missing expected column(s): {', '.join(missing)}")

    value_columns = [name for name in fieldnames if name not in ID_COLUMNS]
    if len(value_columns) != 1:
        raise ValueError(
            f"{filename} must contain exactly one national value column; "
            f"found {value_columns}"
        )
    column = value_columns[0]
    if not column.startswith("national_"):
        raise ValueError(f"{filename} value column is not national: {column}")

    rows: list[dict[str, str]] = []
    for line_no, row in enumerate(reader, start=2):
        clean = {key.strip(): (value or "").strip() for key, value in row.items() if key}
        if not any(clean.values()):
            continue
        try:
            parse_iso_date(clean["date"])
            value = "" if is_missing_value(clean[column]) else clean[column]
            if value:
                parse_int(value)
        except (KeyError, ValueError) as exc:
            raise ValueError(f"Bad CSV row in {filename} at line {line_no}: {clean}") from exc
        rows.append({"nom": clean["nom"], "date": clean["date"], column: value})

    if not rows:
        raise ValueError(f"{filename} contained no data rows")
    return rows, column


def latest_csv_row(rows: Iterable[dict[str, str]]) -> dict[str, str]:
    return max(rows, key=lambda row: parse_iso_date(row["date"]))


def discover_national_sources(
    session: requests.Session,
    github_api_url: str,
    raw_base_url: str,
    out_dir: Path,
    allow_local_cache_on_error: bool,
) -> tuple[list[NationalCsvSource], bool]:
    try:
        data = request_json(session, github_api_url)
    except requests.RequestException as exc:
        if not allow_local_cache_on_error:
            raise RuntimeError(
                "GitHub processed directory request failed; cannot discover "
                f"national CSVs: {exc}"
            ) from exc
        local_files = sorted(out_dir.glob("insp_sitrep__national_*__daily.csv"))
        if not local_files:
            raise RuntimeError(
                "GitHub processed directory request failed and no local national "
                f"CSV cache exists in {out_dir}: {exc}"
            ) from exc
        return [
            NationalCsvSource(filename=path.name, raw_url=None, out_path=path, sha=None)
            for path in local_files
            if NATIONAL_CSV_RE.match(path.name)
        ], True

    if not isinstance(data, list):
        raise RuntimeError(f"GitHub processed directory response was not a file list: {data!r}")

    sources: list[NationalCsvSource] = []
    for item in sorted(data, key=lambda entry: entry.get("name", "")):
        filename = item.get("name", "")
        if item.get("type") != "file" or not NATIONAL_CSV_RE.match(filename):
            continue
        sources.append(
            NationalCsvSource(
                filename=filename,
                raw_url=item.get("download_url") or raw_url_for_filename(raw_base_url, filename),
                out_path=out_dir / filename,
                sha=item.get("sha"),
            )
        )

    if not sources:
        raise RuntimeError(f"No national daily CSV files found at {github_api_url}")
    return sources, False


def fetch_national_csv(
    session: requests.Session,
    source: NationalCsvSource,
    metadata: dict,
    force: bool,
    dry_run: bool,
    used_directory_cache: bool,
) -> CsvState:
    previous = metadata.get("github", {}).get("files", {}).get(source.filename, {})
    needs_download = force or (
        not used_directory_cache
        and (not source.out_path.exists() or source.sha != previous.get("sha"))
    )

    if used_directory_cache:
        if not source.out_path.exists():
            raise RuntimeError(f"Local national CSV cache is missing: {source.out_path}")
        raw_bytes = source.out_path.read_bytes()
        downloaded = False
    elif needs_download:
        if not source.raw_url:
            raise RuntimeError(f"No raw URL available for {source.filename}")
        raw_bytes = request_bytes(session, source.raw_url)
        rows, column = parse_indicator_csv(raw_bytes, source.filename)
        if not dry_run:
            atomic_write_bytes(source.out_path, raw_bytes)
        return CsvState(
            source=source,
            rows=rows,
            column=column,
            latest_row=latest_csv_row(rows),
            downloaded=True,
            used_local_cache=False,
        )
    else:
        raw_bytes = source.out_path.read_bytes()
        downloaded = False

    rows, column = parse_indicator_csv(raw_bytes, source.filename)
    return CsvState(
        source=source,
        rows=rows,
        column=column,
        latest_row=latest_csv_row(rows),
        downloaded=downloaded,
        used_local_cache=used_directory_cache,
    )


def fetch_national_csvs(
    session: requests.Session,
    github_api_url: str,
    raw_base_url: str,
    out_dir: Path,
    metadata: dict,
    force: bool,
    dry_run: bool,
    allow_local_cache_on_error: bool,
) -> list[CsvState]:
    out_dir.mkdir(parents=True, exist_ok=True)
    sources, used_directory_cache = discover_national_sources(
        session=session,
        github_api_url=github_api_url,
        raw_base_url=raw_base_url,
        out_dir=out_dir,
        allow_local_cache_on_error=allow_local_cache_on_error,
    )
    return [
        fetch_national_csv(
            session=session,
            source=source,
            metadata=metadata,
            force=force,
            dry_run=dry_run,
            used_directory_cache=used_directory_cache,
        )
        for source in sources
    ]


def strip_accents(value: str) -> str:
    return "".join(
        char
        for char in unicodedata.normalize("NFKD", value)
        if not unicodedata.combining(char)
    )


MONTHS_FR = {
    "janvier": 1,
    "fevrier": 2,
    "mars": 3,
    "avril": 4,
    "mai": 5,
    "juin": 6,
    "juillet": 7,
    "aout": 8,
    "septembre": 9,
    "octobre": 10,
    "novembre": 11,
    "decembre": 12,
}


def parse_date_from_sources(*sources: str | None) -> date | None:
    patterns = [
        re.compile(r"(?<!\d)(\d{1,2})[-_./](\d{1,2})[-_./](20\d{2})(?!\d)"),
        re.compile(r"(?<!\d)(20\d{2})(\d{2})(\d{2})(?!\d)"),
    ]
    for source in sources:
        if not source:
            continue
        source = source.replace("%20", " ")
        for pattern in patterns:
            match = pattern.search(source)
            if not match:
                continue
            parts = match.groups()
            try:
                if len(parts[0]) == 4:
                    return date(int(parts[0]), int(parts[1]), int(parts[2]))
                return date(int(parts[2]), int(parts[1]), int(parts[0]))
            except ValueError:
                continue
    return None


def extract_report_date_from_text(text: str) -> date | None:
    normal = strip_accents(text).lower()
    match = re.search(
        r"date\s+de\s+rapportage\s+(\d{1,2})\s+([a-z]+)\s+(20\s*\d{2})",
        normal,
    )
    if not match:
        match = re.search(
            r"cumul\s+au\s+(\d{1,2})\s+([a-z]+)\s+(20\s*\d{2})",
            normal,
        )
    if not match:
        return None
    day = int(match.group(1))
    month = MONTHS_FR.get(match.group(2))
    year = int(match.group(3).replace(" ", ""))
    if not month:
        return None
    try:
        return date(year, month, day)
    except ValueError:
        return None


def extract_pdf_text(pdf_path: Path) -> str:
    pdftotext = shutil.which("pdftotext")
    if pdftotext:
        result = subprocess.run(
            [pdftotext, "-layout", str(pdf_path), "-"],
            text=True,
            capture_output=True,
            check=False,
        )
        if result.stdout.strip():
            return result.stdout
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip() or "pdftotext failed")
        print(
            "pdftotext succeeded but produced no text; falling back to Python readers",
            file=sys.stderr,
        )

    for module_name in ("pypdf", "PyPDF2"):
        try:
            module = __import__(module_name)
        except ImportError:
            continue
        reader = module.PdfReader(str(pdf_path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    raise RuntimeError(
        "Could not extract PDF text. Install pdftotext or the pypdf Python package."
    )


def first_integer_in_line(line: str) -> int | None:
    match = re.search(r"(?<!\d)\d+(?:[,.\s]\d{3})*(?!\d)", line)
    if not match:
        return None
    return parse_int(match.group(0))


KEY_INDICATOR_PATTERNS = [
    ("national_cumulative_confirmed_cases", re.compile(r"CAS\s+CONFIRM")),
    ("national_cumulative_confirmed_deaths", re.compile(r"DECES\s+CONFIRM")),
    ("national_cumulative_suspected_cases", re.compile(r"CAS\s+SUSPECTS?")),
    ("national_suspected_cases_in_isolation", re.compile(r"PATIENTS\s+EN\s+ISOLEMENT")),
    (
        "national_cumulative_recovered_cases",
        re.compile(r"GUERIS?\s*(?:[-—·]\s*)?CUMUL|NOMBRE\s+CUMULE\s+DES\s+GUERIS"),
    ),
    ("national_suspected_cases_under_investigation", re.compile(r"SUIVI\s+DES\s+CONTACTS")),
]


def normal_for_matching(line: str) -> str:
    return strip_accents(line).upper()


def label_positions(line: str) -> list[tuple[int, str]]:
    normal = normal_for_matching(line)
    found: list[tuple[int, str]] = []
    for column, pattern in KEY_INDICATOR_PATTERNS:
        match = pattern.search(normal)
        if match:
            found.append((match.start(), column))
    return sorted(found)


def next_value_line(lines: list[str], start_index: int) -> tuple[int, str] | None:
    for index in range(start_index + 1, min(start_index + 8, len(lines))):
        line = lines[index]
        if line.strip() and re.search(r"\d", line):
            return index, line
    return None


def extract_key_indicator_grid(text: str) -> dict[str, int]:
    lines = text.splitlines()
    values: dict[str, int] = {}

    for index, line in enumerate(lines):
        positions = label_positions(line)
        if not positions:
            continue
        value_line = next_value_line(lines, index)
        if not value_line:
            continue
        _value_index, raw_values = value_line
        for position_index, (start, column) in enumerate(positions):
            if column == "national_suspected_cases_under_investigation":
                # Included in KEY_INDICATOR_PATTERNS only to establish column
                # boundaries for neighboring indicators; extracted separately via
                # extract_contact_seen_count.
                continue
            end = positions[position_index + 1][0] if position_index + 1 < len(positions) else len(raw_values)
            segment = raw_values[max(0, start - 2):end]
            value = first_integer_in_line(segment)
            if value is not None:
                values.setdefault(column, value)

    return values


def extract_contact_seen_count(text: str) -> int | None:
    normal = strip_accents(text)
    match = re.search(
        r"([0-9][0-9\s.,]*)\s*/\s*[0-9][0-9\s.,]*\s+vus",
        normal,
        flags=re.IGNORECASE,
    )
    if match:
        return parse_int(match.group(1))
    return None


def extract_suspected_deaths(text: str) -> int | None:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        positions = label_positions(line)
        suspected = [
            (position_index, start)
            for position_index, (start, column) in enumerate(positions)
            if column == "national_cumulative_suspected_cases"
        ]
        if not suspected:
            continue
        position_index, start = suspected[0]
        end = positions[position_index + 1][0] if position_index + 1 < len(positions) else None
        for offset in range(1, 7):
            if index + offset >= len(lines):
                break
            segment = lines[index + offset][max(0, start - 2):end]
            normal_segment = strip_accents(segment)
            match = re.search(
                r"(?:dont\s+)?([0-9][0-9\s.,]*)\s*(?:deces|deces\s+communautaires)",
                normal_segment,
                flags=re.IGNORECASE,
            )
            if match:
                return parse_int(match.group(1))

    normal = strip_accents(text[:8000])
    match = re.search(
        r"cas\s+suspects?.{0,120}?\(\s*([0-9][0-9\s.,]*)\s*deces\s*\)",
        normal,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if match:
        return parse_int(match.group(1))
    return None


def extract_report_indicators(text: str, columns: set[str]) -> dict[str, int]:
    extracted = extract_key_indicator_grid(text)

    contact_seen = extract_contact_seen_count(text)
    if contact_seen is not None:
        extracted["national_suspected_cases_under_investigation"] = contact_seen

    suspected_deaths = extract_suspected_deaths(text)
    if suspected_deaths is not None:
        extracted["national_cumulative_suspected_deaths"] = suspected_deaths

    return {column: value for column, value in extracted.items() if column in columns}


def load_insp_manifest(path: Path) -> dict:
    return insp.load_manifest(path)


def save_insp_manifest(path: Path, manifest: dict) -> None:
    insp.save_manifest(path, manifest)


def find_latest_insp_post(session: requests.Session) -> tuple[str, str]:
    response = insp.get(session, insp.CATEGORY_URL)
    post_urls = insp.find_post_links(response.text)
    if not post_urls:
        raise RuntimeError(f"No INSP SitRep posts found on {insp.CATEGORY_URL}")
    return post_urls[0], response.text


def find_title(html: str) -> str | None:
    match = re.search(r"<title[^>]*>(.*?)</title>", html, flags=re.IGNORECASE | re.DOTALL)
    if not match:
        return None
    return re.sub(r"\s+", " ", match.group(1)).strip()


def resolve_latest_insp_report(
    session: requests.Session,
    out_dir: Path,
    manifest_path: Path,
    dry_run: bool,
) -> InspReport:
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = load_insp_manifest(manifest_path)
    known_posts = manifest["posts"]
    post_url, _listing_html = find_latest_insp_post(session)

    known = known_posts.get(post_url)
    if known and known.get("filename"):
        filename = known["filename"]
        local_path = out_dir / filename
        report_date_str = known.get("report_date")
        if report_date_str:
            try:
                report_date = parse_iso_date(report_date_str)
            except ValueError:
                report_date = parse_date_from_sources(post_url, known.get("pdf_url"), filename)
        else:
            report_date = parse_date_from_sources(post_url, known.get("pdf_url"), filename)
        return InspReport(
            post_url=post_url,
            pdf_url=known.get("pdf_url", ""),
            filename=filename,
            local_path=local_path if local_path.exists() else None,
            report_date=report_date,
            report_number=known.get("report_number"),
            downloaded=False,
        )

    post_response = insp.get(session, post_url)
    time.sleep(POLITE_DELAY)
    pdf_url = insp.find_pdf_url(post_response.text)
    if not pdf_url:
        raise RuntimeError(f"No PDF URL found on latest INSP post: {post_url}")

    report_date = parse_date_from_sources(post_url, pdf_url)
    report_number = insp.parse_report_number(post_url)
    used_names = {path.name for path in out_dir.glob("*.pdf")}
    used_names.update(
        value.get("filename")
        for value in known_posts.values()
        if value.get("filename")
    )
    filename = insp.build_filename(post_url, pdf_url, used_names)
    local_path = out_dir / filename

    pdf_bytes = request_bytes(session, pdf_url)
    time.sleep(POLITE_DELAY)

    if dry_run:
        tmp = tempfile.NamedTemporaryFile(prefix="insp_latest_", suffix=".pdf", delete=False)
        tmp.write(pdf_bytes)
        tmp.close()
        local_path = Path(tmp.name)
        temporary_path = True
    else:
        atomic_write_bytes(local_path, pdf_bytes)
        known_posts[post_url] = {
            "pdf_url": pdf_url,
            "filename": filename,
            "report_date": report_date.isoformat() if report_date else None,
            "report_number": report_number,
            "downloaded_at": utc_now(),
        }
        save_insp_manifest(manifest_path, manifest)
        temporary_path = False

    return InspReport(
        post_url=post_url,
        pdf_url=pdf_url,
        filename=filename,
        local_path=local_path,
        report_date=report_date,
        report_number=report_number,
        title=find_title(post_response.text),
        downloaded=True,
        temporary_path=temporary_path,
    )


def ensure_insp_pdf(
    report: InspReport,
    session: requests.Session,
    out_dir: Path,
    manifest_path: Path,
    dry_run: bool,
) -> InspReport:
    if report.local_path and report.local_path.exists():
        return report
    if not report.pdf_url:
        post_response = insp.get(session, report.post_url)
        time.sleep(POLITE_DELAY)
        report.pdf_url = insp.find_pdf_url(post_response.text) or ""
    if not report.pdf_url:
        raise RuntimeError(f"No PDF URL found for INSP post: {report.post_url}")

    filename = report.filename or insp.safe_filename(report.pdf_url)
    pdf_bytes = request_bytes(session, report.pdf_url)
    time.sleep(POLITE_DELAY)

    if dry_run:
        tmp = tempfile.NamedTemporaryFile(prefix="insp_latest_", suffix=".pdf", delete=False)
        tmp.write(pdf_bytes)
        tmp.close()
        report.local_path = Path(tmp.name)
        report.temporary_path = True
    else:
        report.local_path = out_dir / filename
        atomic_write_bytes(report.local_path, pdf_bytes)
        manifest = load_insp_manifest(manifest_path)
        manifest["posts"][report.post_url] = {
            "pdf_url": report.pdf_url,
            "filename": filename,
            "report_date": report.report_date.isoformat() if report.report_date else None,
            "report_number": report.report_number,
            "downloaded_at": utc_now(),
        }
        save_insp_manifest(manifest_path, manifest)
        report.temporary_path = False
    report.filename = filename
    report.downloaded = True
    return report


def maybe_extract_insp_fallback(
    session: requests.Session,
    latest_dates_by_column: dict[str, date],
    out_dir: Path,
    manifest_path: Path,
    dry_run: bool,
) -> dict:
    report = resolve_latest_insp_report(session, out_dir, manifest_path, dry_run)

    columns = set(latest_dates_by_column)
    if report.report_date:
        needed_columns = [
            column
            for column, latest_date in latest_dates_by_column.items()
            if report.report_date > latest_date
        ]
        if not needed_columns:
            return {
                "needed": False,
                "reason": "latest INSP report is not newer than any national GitHub CSV",
                "report_date": report.report_date.isoformat(),
                "post_url": report.post_url,
                "values": {},
                "missing_columns": [],
            }
    else:
        needed_columns = sorted(columns)

    report = ensure_insp_pdf(report, session, out_dir, manifest_path, dry_run)
    if not report.local_path:
        raise RuntimeError("Latest INSP report has no local PDF path")

    try:
        text = extract_pdf_text(report.local_path)
        if not report.report_date:
            report.report_date = extract_report_date_from_text(text)
        if not report.report_date:
            report.report_date = parse_date_from_sources(report.filename, report.pdf_url)
        if not report.report_date:
            raise RuntimeError("Could not determine latest INSP report date")

        needed_columns = [
            column
            for column, latest_date in latest_dates_by_column.items()
            if report.report_date > latest_date
        ]
        if not needed_columns:
            return {
                "needed": False,
                "reason": "latest INSP report is not newer than any national GitHub CSV",
                "report_date": report.report_date.isoformat(),
                "post_url": report.post_url,
                "values": {},
                "missing_columns": [],
            }

        extracted = extract_report_indicators(text, columns)
        values = {
            column: str(extracted[column])
            for column in needed_columns
            if column in extracted
        }
        missing_columns = [
            column
            for column in needed_columns
            if column not in values
        ]
    finally:
        if report.temporary_path and report.local_path:
            report.local_path.unlink(missing_ok=True)

    if needed_columns and not values:
        raise RuntimeError(
            "Latest INSP report is newer than national GitHub CSVs, but no "
            f"CSV-backed national indicators could be extracted from {report.filename or report.post_url}"
        )
    if missing_columns:
        print(
            "INSP fallback did not find report values for: "
            + ", ".join(missing_columns),
            file=sys.stderr,
        )

    return {
        "needed": True,
        "nom": "DRC",
        "date": report.report_date.isoformat(),
        "values": values,
        "missing_columns": missing_columns,
        "post_url": report.post_url,
        "pdf_url": report.pdf_url,
        "filename": report.filename,
        "report_number": report.report_number,
        "downloaded_report": report.downloaded,
    }


def build_wide_rows(states: list[CsvState]) -> tuple[list[dict[str, str]], list[str]]:
    columns = ID_COLUMNS + [state.column for state in states]
    by_key: dict[tuple[str, str], dict[str, str]] = {}
    for state in states:
        for row in state.rows:
            key = (row["nom"], row["date"])
            record = by_key.setdefault(key, {"nom": row["nom"], "date": row["date"]})
            record[state.column] = row[state.column]

    rows = []
    for record in by_key.values():
        rows.append({column: record.get(column, "") for column in columns})
    rows.sort(key=lambda row: (row["date"], row["nom"]))
    return rows, columns


def apply_fallback_to_wide_rows(
    rows: list[dict[str, str]],
    columns: list[str],
    fallback: dict,
) -> bool:
    if not fallback.get("needed") or not fallback.get("values"):
        return False
    key = (fallback["nom"], fallback["date"])
    for row in rows:
        if (row["nom"], row["date"]) == key:
            target = row
            break
    else:
        target = {column: "" for column in columns}
        target["nom"] = fallback["nom"]
        target["date"] = fallback["date"]
        rows.append(target)

    changed = False
    for column, value in fallback["values"].items():
        if column in columns and not target.get(column):
            target[column] = value
            changed = True
    rows.sort(key=lambda row: (row["date"], row["nom"]))
    return changed


def render_csv(rows: list[dict[str, str]], columns: list[str]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({column: row.get(column, "") for column in columns})
    return buffer.getvalue()


def write_combined_csv(
    states: list[CsvState],
    fallback: dict,
    combined_path: Path,
    dry_run: bool,
) -> tuple[bool, list[str], list[dict[str, str]]]:
    rows, columns = build_wide_rows(states)
    fallback_changed = apply_fallback_to_wide_rows(rows, columns, fallback)
    if not dry_run:
        atomic_write_text(combined_path, render_csv(rows, columns))
    return fallback_changed, columns, rows


def update_metadata(
    metadata_path: Path,
    metadata: dict,
    states: list[CsvState],
    github_api_url: str,
    raw_base_url: str,
    github_out_dir: Path,
    combined_out: Path,
    columns: list[str],
    fallback: dict,
    fallback_changed: bool,
    dry_run: bool,
) -> None:
    metadata["checked_at"] = utc_now()
    metadata["github"] = {
        "api_url": github_api_url,
        "raw_base_url": raw_base_url,
        "local_dir": str(github_out_dir),
        "files": {
            state.source.filename: {
                "sha": state.source.sha,
                "raw_url": state.source.raw_url,
                "local_path": str(state.source.out_path),
                "column": state.column,
                "downloaded_this_run": state.downloaded,
                "used_local_cache": state.used_local_cache,
                "latest_date": state.latest_row["date"],
                "latest_value": numeric_or_raw(state.latest_row[state.column]),
            }
            for state in states
        },
    }
    metadata["combined"] = {
        "local_path": str(combined_out),
        "columns": columns,
        "fallback_changed_output": fallback_changed,
    }
    metadata["insp_fallback"] = fallback
    if not dry_run:
        save_json(metadata_path, metadata)


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Update national INSP indicator CSVs with an INSP report fallback."
    )
    parser.add_argument("--github-api-url", default=GITHUB_PROCESSED_API_URL)
    parser.add_argument("--github-raw-base-url", default=GITHUB_PROCESSED_RAW_BASE_URL)
    parser.add_argument("--github-out-dir", default=DEFAULT_GITHUB_OUT_DIR)
    parser.add_argument("--combined-out", default=DEFAULT_COMBINED_OUT)
    parser.add_argument("--metadata", default=DEFAULT_METADATA)
    parser.add_argument("--insp-out", default="data/raw/INSP_reports")
    parser.add_argument("--insp-manifest", default=None)
    parser.add_argument("--force-github", action="store_true")
    parser.add_argument(
        "--allow-local-cache-on-github-error",
        action="store_true",
        help=(
            "Use existing local national CSV caches when GitHub metadata cannot "
            "be fetched. By default, this is an error so scheduled workflows fail."
        ),
    )
    parser.add_argument("--skip-insp", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser


def github_actions_escape(value: str) -> str:
    return value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def fail_for_github_actions(exc: BaseException) -> int:
    message = github_actions_escape(str(exc) or exc.__class__.__name__)
    print(
        "::error file=scripts/collect_numerical_data_DRC.py,"
        f"title=National indicator updater failed::{message}",
        file=sys.stderr,
    )
    traceback.print_exception(type(exc), exc, exc.__traceback__, file=sys.stderr)
    return 1


def main() -> int:
    args = build_arg_parser().parse_args()
    session = make_session()

    github_out_dir = Path(args.github_out_dir)
    combined_out = Path(args.combined_out)
    metadata_path = Path(args.metadata)
    insp_out = Path(args.insp_out)
    insp_manifest = Path(args.insp_manifest) if args.insp_manifest else insp_out / "manifest.json"

    metadata = load_json(metadata_path, {})
    states = fetch_national_csvs(
        session=session,
        github_api_url=args.github_api_url,
        raw_base_url=args.github_raw_base_url,
        out_dir=github_out_dir,
        metadata=metadata,
        force=args.force_github,
        dry_run=args.dry_run,
        allow_local_cache_on_error=args.allow_local_cache_on_github_error,
    )

    latest_dates_by_column = {
        state.column: parse_iso_date(state.latest_row["date"])
        for state in states
    }
    fallback: dict = {"needed": False, "values": {}, "missing_columns": []}
    if not args.skip_insp:
        fallback = maybe_extract_insp_fallback(
            session=session,
            latest_dates_by_column=latest_dates_by_column,
            out_dir=insp_out,
            manifest_path=insp_manifest,
            dry_run=args.dry_run,
        )

    fallback_changed, columns, rows = write_combined_csv(states, fallback, combined_out, args.dry_run)
    update_metadata(
        metadata_path,
        metadata,
        states,
        args.github_api_url,
        args.github_raw_base_url,
        github_out_dir,
        combined_out,
        columns,
        fallback,
        fallback_changed,
        args.dry_run,
    )

    downloaded_count = sum(1 for state in states if state.downloaded)
    print("GitHub national CSVs:")
    print(f"  files: {len(states)}")
    print(f"  {'would download' if args.dry_run else 'downloaded'}: {downloaded_count}")
    for state in states:
        latest_value = numeric_or_raw(state.latest_row[state.column])
        print(f"  {state.column}: {state.latest_row['date']} -> {latest_value}")

    if args.skip_insp:
        print("INSP fallback: skipped")
    elif fallback.get("needed"):
        values = fallback.get("values", {})
        print(
            "INSP fallback:"
            f" {fallback['date']} from {fallback.get('filename') or fallback['post_url']};"
            f" {len(values)} value(s) added"
        )
        if fallback.get("missing_columns"):
            print("  missing in report: " + ", ".join(fallback["missing_columns"]))
    else:
        print(f"INSP fallback: not needed ({fallback.get('reason', 'no newer report values')})")

    print(
        f"Combined national CSV: {combined_out} "
        f"({len(rows)} row(s), {len(columns) - len(ID_COLUMNS)} indicator column(s))"
    )
    if args.dry_run:
        print("Dry run: no persistent files were written.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        raise SystemExit(130)
    except Exception as exc:
        raise SystemExit(fail_for_github_actions(exc))
