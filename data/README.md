# Data Summary

This directory stores raw source reports and processed numerical data for the DRC Ebola response workflow. Contents are updated regularly, so this file describes stable structure, variables, and metadata fields rather than current counts, date ranges, or latest values.

## Raw Reports

`raw/INSP_reports/` contains downloaded INSP situation report PDFs. The PDFs are source documents, not tidy tables. `manifest.json` records one entry per INSP post, keyed by source post URL, with:

- `pdf_url`: original PDF URL.
- `filename`: local PDF filename.
- `report_date`: report date when known, in ISO format.
- `report_number`: INSP situation report number when known.
- `downloaded_at`: UTC timestamp when the file was downloaded.

`raw/INSP_reports/outdated_reports/` holds PDFs that have been superseded by a corrected reissue of the same situation report. Superseded files are moved here rather than deleted so the revision history is preserved. `processed/outdated_INSP_reports.csv` records each moved file (see below).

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

`raw/numerical_data_uganda/` contains the latest raw cache from the Uganda Ministry of Health Ebola dashboard:

- `homepage_renderable.html`: the dashboard HTML with a `<base>` tag so CSS, images, and links resolve when opened locally.
- `api_stats.json`: the daily case time series returned by the dashboard API.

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
- `insp_fallback`: details of any single-report INSP PDF fallback extraction, including whether it was needed, extracted values, missing columns, and source report identifiers when applicable.
- `insp_gap_fallbacks`: list of gap-filling events where one or more intermediate dates lacked GitHub CSV coverage; each entry mirrors the `insp_fallback` structure with an additional `date` field for the filled observation date.

`processed/uganda/numerical_data_uganda_numerical_values.csv` is the official Uganda Ministry of Health dashboard snapshot history in wide time-series format, with one row per dashboard date and one column per metric. It replaces the row for the same dashboard date on rerun so daily automation is idempotent.

`processed/uganda/numerical_data_uganda_cases.csv` stores the official `/api/stats` daily case series with `date`, `new_confirmed_cases`, and calculated `cumulative_confirmed_cases`.

`processed/uganda/numerical_data_uganda_metadata.json` stores compact run metadata, including the collection time, dashboard as-of date and text, output paths, case-series coverage, and selected latest values.

`processed/outdated_INSP_reports.csv` tracks INSP PDFs that have been superseded by a corrected reissue. It has one row per moved file, with columns:

- `moved_at`: UTC timestamp when the file was moved to `outdated_reports/`.
- `filename`: original PDF filename.
- `report_date`: date of the superseded report in ISO format when known.
- `report_number`: INSP situation report number when known.
- `post_url`: source post URL.
- `superseded_by_filename`: filename of the replacement PDF that took its place.

## Mobility Data

`raw/bdbv2026_mobility_data/` is a local mirror of selected folders from the INRB-UMIE/BDBV2026-Data GitHub repository, branch `main`. `manifest.json` at the top level records the source repo, mirrored folder list, snapshot hash, file count, total size, and per-file SHA and download metadata.

The mirror contains five dataset folders under `data/`:

**`data/osrm/`** — Modelled road travel-time and road-distance origin-destination matrices derived from OSRM routing over OpenStreetMap and the DRC health-zone shapefile. `processed/` holds `osrm__travel_time__static.matrix.csv` (minutes) and `osrm__road_distance__static.matrix.csv` (kilometres), each a 519 × 519 directed health-zone OD matrix with a `nom` row-label column. Failed or unreachable routes are `NA` or blank; the `Idjwi` island zone is largely missing because the car network does not connect it to the mainland. The static routing snapshot is dated `2026-03`.

**`data/cross-border-movements/`** — Point-of-entry passenger estimates entering Uganda, derived from Imperial College London sitrep data (`2026-05-18`). `processed/cross_border__poe_passengers__static.csv` has 7 rows with `nom`, `n_poes`, `mean_daily_passengers`, `mean_weekly_passengers`, and `poe_names`, covering the seven DRC health zones nearest to monitored PoEs. `poe_coordinates.csv` stores WGS84 coordinates of the Uganda-side crossings.

**`data/IDP/`** — IOM DTM internal relocation/displacement flow matrices for eastern DRC (Ituri Round 14, January 2026). `processed/` holds three OD matrices over 44 health zones: `idp__individuals__static.matrix.csv` (all-time cumulative), `idp__individuals__weekly.matrix.csv` (weekly from 2016-02-15 to 2025-12-22), and `idp__individuals__monthly.matrix.csv` (monthly from 2016-02-01 to 2025-12-01). Cell values are counts of relocated individuals; absent flows are zero-filled rather than blank.

**`data/flowminder/`** — Flowminder CDR-derived relocation estimates in two generations. March 2026 PDF-derived products: `flowminder__outflow__static.matrix.csv` and `flowminder__inflow__static.matrix.csv`, each 437 × 437 health-zone OD matrices. April 2026 HDX-derived products: `flowminder__outflow_202604__static.matrix.csv` and `flowminder__inflow_202604__static.matrix.csv`, each 467 × 467, use point estimates from `est_flows_2026_04` only; lower/upper bounds from the raw HDX long table are not included in the processed files. Redacted cells (`count < 15`) and unavailable cells are left blank.

**`data/flowminder_short_trips/`** — Flowminder short-trip outflow proportions and cohort subscriber-day destination profiles. Processed Annex matrices (3 origin rows × 130 destination columns) give destination proportions (%) at five weekly snapshots from `2026-04-30` to `2026-05-24` for Bunia, Mongbwalu, and Rwampara origins. HDX cohort matrices cover Ituri (4 origins × 428 destinations) and Nord-Kivu (3 origins × 429 destinations) with prior-window (`2026-04-12` to `2026-05-03`) and follow-up-window (`2026-05-18` to `2026-06-08`) average subscriber presence days. `zone_resolution_log.csv` records health-zone name resolution attempts and any dropped labels.

`processed/README_bdbv2026_mobility_data.md` is an auto-generated review of the mobility data mirror. It documents the dataset inventory, variable coverage, cell-count statistics, provenance, and open follow-up items for each of the five dataset folders.
