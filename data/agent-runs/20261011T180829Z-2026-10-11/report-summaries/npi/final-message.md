Updated and validated [npi_summary.json](/work/data/npi-summaries/npi_summary.json) and [screened_reports.json](/work/data/npi-summaries/screened_reports.json), preserving existing records.

| Result | Count |
|---|---:|
| Reports discovered | 3 |
| Already screened; skipped | 0 |
| Successfully screened | 3 |
| Could not process | 0 |
| New NPI entries | 9 |
| Existing entries with additional sources | 0 |
| Existing entries with revised descriptions or dates | 27 |
| History records appended to existing entries | 55 |

No report-processing failures. Atomic replacement was unavailable across filesystems; both files were backed up, written, and verified.