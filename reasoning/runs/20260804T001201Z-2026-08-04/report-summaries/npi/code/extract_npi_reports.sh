#!/bin/sh
set -eu
mkdir -p /work/tmp/npi_report_text
for report in \
  /work/data/raw/africacdc_reports/2026-07-30_bundibugyo_sitrep.pdf \
  /work/data/raw/africacdc_reports/2026-07-31_bundibugyo_sitrep.pdf \
  /work/data/raw/africacdc_reports/2026-08-01_bundibugyo_sitrep.pdf \
  /work/data/raw/INSP_reports/2026-08-02_INSP_report.pdf
do
  base=$(basename "$report" .pdf)
  pdftotext -layout "$report" "/work/tmp/npi_report_text/$base.txt"
done
