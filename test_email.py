#!/usr/bin/env python3
"""Send a test email using the SMTP settings in config.ini."""

import configparser
import smtplib
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).parent
cfg = configparser.ConfigParser()
cfg.read(ROOT / "config.ini")
smtp = cfg["smtp"]

msg = EmailMessage()
msg["Subject"] = "[gather_Ebola_reports] test email"
msg["From"] = smtp["user"]
msg["To"] = smtp["recipient"]
msg.set_content("This is a test email from run_daily.py. SMTP settings are working correctly.")

port = int(smtp["port"])
print(f"Connecting to {smtp['host']}:{port} ...")
# Port 465 uses implicit SSL; port 587 uses STARTTLS.
if port == 465:
    with smtplib.SMTP_SSL(smtp["host"], port) as conn:
        conn.login(smtp["user"], smtp["password"])
        conn.send_message(msg)
else:
    with smtplib.SMTP(smtp["host"], port) as conn:
        conn.starttls()
        conn.login(smtp["user"], smtp["password"])
        conn.send_message(msg)

print(f"Test email sent to {smtp['recipient']}.")
