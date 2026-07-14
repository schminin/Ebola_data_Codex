#!/usr/bin/env python3
"""
Daily runner for Ebola report collectors.

Runs all three collector scripts sequentially. Sends a summary email
regardless of outcome. Appends a one-line status to run_daily.log.
"""

import configparser
import smtplib
import subprocess
import sys
from datetime import date, datetime, timedelta
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).parent
LOG_FILE = ROOT / "run_daily.log"


def scripts() -> list[tuple[Path, list[str]]]:
    week_ago = (date.today() - timedelta(days=7)).isoformat()
    return [
        (ROOT / "scripts" / "collect_AfricaCDC_reports.py", ["--start", week_ago]),
        (ROOT / "scripts" / "collect_AfricanWHO_reports.py", []),
        (ROOT / "scripts" / "collect_INSP_reports.py", ["--start", week_ago]),
    ]


def run_script(script: Path, args: list[str]) -> tuple[int, str]:
    result = subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )
    combined = result.stdout + result.stderr
    return result.returncode, combined


def send_email(
    results: list[tuple[Path, int, str]],
    cfg: configparser.SectionProxy,
) -> None:
    failures = [(s, c, o) for s, c, o in results if c != 0]
    now = datetime.now()

    if failures:
        subject = f"[gather_Ebola_reports] {len(failures)} script(s) failed — {now.date()}"
    else:
        subject = f"[gather_Ebola_reports] all scripts succeeded — {now.date()}"

    lines = [f"Run completed at {now:%Y-%m-%d %H:%M}.\n"]
    for script, code, output in results:
        lines.append("=" * 60)
        lines.append(f"Script   : {script.name}")
        lines.append(f"Status   : {'OK' if code == 0 else f'FAILED (exit {code})'}")
        lines.append("Output:")
        lines.append(output.strip() if output.strip() else "(no output)")
        lines.append("")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = cfg["user"]
    msg["To"] = cfg["recipient"]
    msg.set_content("\n".join(lines))

    port = int(cfg["port"])
    if port == 465:
        with smtplib.SMTP_SSL(cfg["host"], port) as smtp:
            smtp.login(cfg["user"], cfg["password"])
            smtp.send_message(msg)
    else:
        with smtplib.SMTP(cfg["host"], port) as smtp:
            smtp.starttls()
            smtp.login(cfg["user"], cfg["password"])
            smtp.send_message(msg)


def main() -> None:
    cfg = configparser.ConfigParser()
    cfg.read(ROOT / "config.ini")
    smtp_cfg = cfg["smtp"]

    results = []
    for script, args in scripts():
        code, output = run_script(script, args)
        results.append((script, code, output))

    failures = [(s, c, o) for s, c, o in results if c != 0]
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    if failures:
        failed_names = ", ".join(p.name for p, *_ in failures)
        with open(LOG_FILE, "a") as f:
            f.write(f"{timestamp}  FAILED  {failed_names}\n")
    else:
        with open(LOG_FILE, "a") as f:
            f.write(f"{timestamp}  OK\n")

    try:
        send_email(results, smtp_cfg)
    except Exception as exc:
        print(f"Could not send email: {exc}", file=sys.stderr)

    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
