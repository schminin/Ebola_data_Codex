# Data Summary

This directory stores raw source reports and processed numerical data for the DRC Ebola response workflow. Contents are updated regularly, so this file describes stable structure, variables, and metadata fields rather than current counts, date ranges, or latest values.

## Raw Reports

`raw/INSP_reports/` contains downloaded INSP situation report PDFs. The PDFs are source documents, not tidy tables. `manifest.json` records one entry per INSP post, keyed by source post URL, with:

- `pdf_url`: original PDF URL.
- `filename`: local PDF filename.
- `report_date`: report date when known, in ISO format.
- `report_number`: INSP situation report number when known.
- `downloaded_at`: UTC timestamp when the file was downloaded.

`raw/africacdc_reports/` contains downloaded Africa CDC Bundibugyo situation report PDFs. `metadata.json` records one entry per Africa CDC report URL, with:

- `url`: source report page URL.
- `report_date`: report date when known, in ISO format.
- `title`: source page title.
- `sitrep_no`: situation report number when parsed.
- `found`: whether the report page was found.
- `pdf_url`: source PDF URL when available.
- `filename`: local PDF filename when downloaded.
- `downloaded`: whether the PDF was downloaded.
- `downloaded_at`: UTC timestamp when the file was downloaded.

`raw/who_reports/` contains downloaded WHO AFRO report PDFs. `metadata.json` records one entry per WHO report identifier, with:

- `url`: source PDF or bitstream URL.
- `source`: discovery route, such as a seed list or WHO AFRO page.
- `report_date`: report date when known, in ISO format.
- `report_number`: WHO report number when known.
- `filename`: local PDF filename when downloaded.
- `downloaded`: whether the PDF was downloaded.
- `downloaded_at`: UTC timestamp when the file was downloaded.
- `duplicate_of_date`: date of an already represented report, for duplicate source entries.

## Raw Indicator CSVs

`raw/DRC_numerical_data_github_csvs/` contains cached national indicator CSVs from the INRB-UMIE GitHub data repository. These preserve source files as retrieved, including source missing-value markers such as `ND`.

Each raw indicator CSV has:

- `nom`: geographic label, usually `DRC`.
- `date`: observation date in ISO format.
- one `national_*` indicator column.

The current indicator files feed these variables into the processed dataset:

- `national_cumulative_confirmed_cases`
- `national_cumulative_confirmed_deaths`
- `national_cumulative_recovered_cases`
- `national_cumulative_suspected_cases`
- `national_cumulative_suspected_deaths`
- `national_suspected_cases_in_isolation`
- `national_suspected_cases_under_investigation`

## Processed Data

`processed/DRC_numerical_data_daily.csv` is the tidy national-level numerical dataset for DRC. It combines the cached national indicator CSVs into one daily table with:

- `nom`: geographic label.
- `date`: observation date in ISO format.
- `national_cumulative_confirmed_cases`: cumulative confirmed cases.
- `national_cumulative_confirmed_deaths`: cumulative confirmed deaths.
- `national_cumulative_recovered_cases`: cumulative recovered cases.
- `national_cumulative_suspected_cases`: cumulative suspected cases.
- `national_cumulative_suspected_deaths`: cumulative suspected deaths.
- `national_suspected_cases_in_isolation`: suspected cases in isolation.
- `national_suspected_cases_under_investigation`: suspected cases or contacts under investigation, as defined by the source indicator.

Missing values in the processed CSV are blank.

`processed/DRC_numerical_data_daily_metadata.json` stores provenance and run metadata for the processed CSV:

- `checked_at`: UTC timestamp for the processing run.
- `github.api_url`, `github.raw_base_url`, `github.local_dir`: source and cache locations for the raw GitHub CSVs.
- `github.files`: one entry per source CSV, including `sha`, `raw_url`, `local_path`, `column`, `downloaded_this_run`, `used_local_cache`, `latest_date`, and `latest_value`.
- `combined.local_path`: path to the processed CSV.
- `combined.columns`: column order in the processed CSV.
- `combined.fallback_changed_output`: whether INSP report fallback extraction changed the processed CSV.
- `insp_fallback`: details of any INSP PDF fallback extraction, including whether it was needed, extracted values, missing columns, and source report identifiers when applicable.

