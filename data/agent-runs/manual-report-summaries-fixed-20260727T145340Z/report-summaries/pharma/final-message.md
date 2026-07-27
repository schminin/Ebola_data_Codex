Screening is complete. Seven INSP epidemiological datasets were successfully reviewed and recorded in [screened_reports.json](/work/data/pharma-summaries/screened_reports.json). They contained no pharmaceutical interventions, so [pharma_summary.json](/work/data/pharma-summaries/pharma_summary.json) remains unchanged.

Run totals:

- Report files discovered: 55
- Already screened: 0
- Successfully screened: 7
- Could not be processed: 48
- New PI entries added: 0
- Existing entries updated with an additional source: 0
- Existing entries revised: 0
- `report_history` records appended to existing entries: 0

Unprocessed files:

- `Population_movements_Ebola_28_May_2026_Flowminder_Final.pdf` — file is only a Git LFS pointer, not readable PDF content.
- The following 47 files could not be reliably attributed to Africa CDC, AfroWHO, or INSP. They are Flowminder/mobility-derived data or Uganda Ministry of Health data:

```text
api_stats.json
homepage_renderable.html
cross-border.csv
cross_border__poe_passengers__static.csv
poe_coordinates.csv
drc-estimated-relocations-2020_03-2026_04-v2.0-external.csv
drc-estimated-relocations-2020_03-2026_04-v2.0-variable-list.csv
flowminder__inflow_202604__static.matrix.csv
flowminder__inflow__static.matrix.csv
flowminder__outflow_202604__static.matrix.csv
flowminder__outflow__static.matrix.csv
mobilite_od_matrix_inflow_mar2026.csv
mobilite_od_matrix_inflow_mar2026_flowminder.csv
mobilite_od_matrix_outflow_mar2026.csv
mobilite_od_matrix_outflow_mar2026_flowminder.csv
drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv
drc-bvd_nk-cohort_subscriber-days-2026_06_08-v1.0-external.csv
metadata-drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1-0-external-csv.csv
metadata-drc-bvd_nk-cohort_subscriber-days-2026_06_08-v1-0-external-csv.csv
short_trips_destination_rankings.csv
zone_resolution_log.csv
flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv
flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.matrix.csv
flowminder_short_trips__ituri_subscriber_days_prior_20260503__static.csv
flowminder_short_trips__ituri_subscriber_days_prior_20260503__static.matrix.csv
flowminder_short_trips__nk_subscriber_days_followup_20260608__static.csv
flowminder_short_trips__nk_subscriber_days_followup_20260608__static.matrix.csv
flowminder_short_trips__nk_subscriber_days_prior_20260503__static.csv
flowminder_short_trips__nk_subscriber_days_prior_20260503__static.matrix.csv
flowminder_short_trips__outflow_20260430__static.csv
flowminder_short_trips__outflow_20260430__static.matrix.csv
flowminder_short_trips__outflow_20260507__static.csv
flowminder_short_trips__outflow_20260507__static.matrix.csv
flowminder_short_trips__outflow_20260514__static.csv
flowminder_short_trips__outflow_20260514__static.matrix.csv
flowminder_short_trips__outflow_20260521__static.csv
flowminder_short_trips__outflow_20260521__static.matrix.csv
flowminder_short_trips__outflow_20260524__static.csv
flowminder_short_trips__outflow_20260524__static.matrix.csv
idp__individuals__monthly.matrix.csv
idp__individuals__static.matrix.csv
idp__individuals__weekly.matrix.csv
matrix_individuals_all_time.csv
matrix_individuals_by_month.csv
matrix_individuals_by_week.csv
osrm__road_distance__static.matrix.csv
osrm__travel_time__static.matrix.csv
```

Both output files passed JSON and duplicate-integrity validation.