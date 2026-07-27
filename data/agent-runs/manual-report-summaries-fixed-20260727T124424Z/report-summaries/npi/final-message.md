Completed and validated:

- Files discovered: 157
- Already screened: 0
- Successfully screened: 102
- Could not be processed: 55
- New NPI entries: 40
- Existing entries given additional sources: 19
- Existing entries revised: 16
- `report_history` records appended to existing entries: 50

Outputs:

- [npi_summary.json](/work/data/npi-summaries/npi_summary.json)
- [screened_reports.json](/work/data/npi-summaries/screened_reports.json)

All 102 Africa CDC, AfroWHO, and INSP PDFs were readable. JSON integrity, schemas, source deduplication, history deduplication, dates, and complete target-report screening were validated.

Unprocessed files

`Population_movements_Ebola_28_May_2026_Flowminder_Final.pdf` was malformed/unreadable and is not from an allowed source.

The following 54 files are numerical or mobility datasets rather than reports from an allowed organization, so their source could not be standardized and they were not marked screened:

- `DRC_numerical_data_github_csvs/`: all seven `insp_sitrep__national_*__daily.csv` files.
- `numerical_data_uganda/`: `api_stats.json`, `homepage_renderable.html`.
- `IDP/`: `idp__individuals__monthly.matrix.csv`, `idp__individuals__static.matrix.csv`, `idp__individuals__weekly.matrix.csv`, `matrix_individuals_all_time.csv`, `matrix_individuals_by_month.csv`, `matrix_individuals_by_week.csv`.
- `cross-border-movements/`: `cross-border.csv`, `cross_border__poe_passengers__static.csv`, `poe_coordinates.csv`.
- `flowminder/`: all four `flowminder__inflow/outflow*.matrix.csv` files, both `drc-estimated-relocations-*` files, and all four `mobilite_od_matrix_*` files.
- `flowminder_short_trips/`: both subscriber-day source files, both metadata files, all 18 processed `flowminder_short_trips__*.csv` files, `short_trips_destination_rankings.csv`, and `zone_resolution_log.csv`.
- `osrm/processed/`: `osrm__road_distance__static.matrix.csv`, `osrm__travel_time__static.matrix.csv`.