Unable to process the reports because the managed filesystem sandbox failed before every command and patch operation:

`codex-linux-sandbox: Permission denied`

Run summary:

- Report files discovered from the supplied manifest: 157
- Already screened: 0
- Successfully screened: 0
- Could not be processed: 157
- New location entries: 0
- Entries updated with an additional source: 0
- Entries revised: 0
- `report_history` items appended: 0

All 157 manifest files were inaccessible for the same sandbox-launcher reason. Neither `screened_reports.json` nor `spread_summary.json` was read or modified, preventing corruption or false screening records.