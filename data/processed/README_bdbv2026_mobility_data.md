# BDBV2026 mobility data review for forecasting

Local mirror reviewed: `data/raw/bdbv2026_mobility_data`. Manifest source is `INRB-UMIE/BDBV2026-Data`, branch `main`, checked at `2026-07-17T18:29:19.386486+00:00`; snapshot hash `62c051187b7f51f291aa821ace9cc9a5ed87759094294f28b5bb44d9443c9e84`, 68 files, 80,910,064 bytes.

### Dataset inventory

| Dataset folder | Data kind | Main files inspected | Variables or matrix values | Spatial resolution | Period covered | Retrieved-on or source snapshot date |
|---|---|---|---|---|---|---|
| `data/osrm/` | Modelled road travel-time and road-distance origin-destination matrices | `README.md`, `metadata.yaml`, `processed/osrm__travel_time__static.matrix.csv`, `processed/osrm__road_distance__static.matrix.csv` | `nom` origin health-zone names; destination health-zone columns; travel time in minutes; road distance in kilometres | 519 x 519 DRC health-zone matrices; join labels are `Nom`/`nom`; README warns `Nom` alone can collide and recommends `ZSCode` for unambiguous joins | Static routing snapshot, period `2026-03`; retrieved `2026-03-17` | Metadata retrieved-on `2026-03-17`; manifest checked `2026-07-17` |
| `data/cross-border-movements/` | Point-of-entry passenger estimates entering Uganda | `README.md`, `metadata.yaml`, `raw/cross-border.csv`, `poe_coordinates.csv`, `processed/cross_border__poe_passengers__static.csv` | Processed columns: `nom`, `n_poes`, `mean_daily_passengers`, `mean_weekly_passengers`, `poe_names`; raw includes province, PoE, sitrep count, weekly passengers, daily passengers | Sparse health-zone vector: 7 PoEs assigned to 7 DRC health zones by nearest polygon; PoE coordinates are Uganda-side WGS84 points | Static sitrep-derived mean, tied to Imperial College report dated `2026-05-18`; not a daily time series | Metadata retrieved-on `2026-05-18`; manifest checked `2026-07-17` |
| `data/IDP/` | IOM DTM internal relocation/displacement flow matrices | `README.md`, `metadata.yaml`, `raw/matrix_individuals_*.csv`, `processed/idp__individuals__static.matrix.csv`, `processed/idp__individuals__weekly.matrix.csv`, `processed/idp__individuals__monthly.matrix.csv` | Cell values are counts of relocated individuals from row origin to column destination; weekly/monthly files add `date`; static file uses `nom` plus destination columns | 44 x 44 health-zone OD matrices for the IOM Ituri Round 14 extract; labels are canonical `Nom` values after ZSCode/name resolution | Weekly `2016-02-15` to `2025-12-22`; monthly `2016-02-01` to `2025-12-01`; static all-time cumulative | Metadata retrieved-on `2026-01-31`; manifest checked `2026-07-17` |
| `data/flowminder/` | Flowminder mobile-phone relocation estimates: March 2026 PDF matrices and April 2026 HDX long-table matrices | `README.md`, `metadata.yaml`, raw HDX CSV and variable list, March raw matrices, four processed matrices | March processed matrices contain person-count OD cells; April processed matrices use only `est_flows_2026_04` point estimates. Raw HDX also has origin/destination IDs, names, provinces, 71 point estimate fields, and 71 lower/upper-bound fields each | March matrices are 437 x 437 `nom` OD matrices from provincial PDF extracts; April matrices are 467 x 467 `nom` OD matrices from national HDX data | March PDF products: `2026-03`; April HDX product: `est_flows_2026_04` meaning `2026-03` to `2026-04`. Raw HDX point fields span `2020-03` to `2026-04`, with no `2021_06` or `2021_07` point columns present | Metadata retrieved-on `2026-07-14`; manifest checked `2026-07-17` |
| `data/flowminder_short_trips/` | Flowminder short-trip outflow proportions and cohort subscriber-day destination profiles | `README.md`, `metadata.yaml`, Annex PDF, `raw/short_trips_destination_rankings.csv`, HDX cohort CSVs and sidecars, processed matrices/vectors, `zone_resolution_log.csv` | Annex files: destination proportions (%) at D+7/D+14/D+21/D+28/D+31. HDX files: average subscriber presence days in prior/follow-up windows, with `Log2 ratio` and `Flag` in raw files; processed matrices and vectors keep prior/follow-up average days or snapshot proportions | Annex matrices have 3 origin rows (`Bunia`, `Mongbwalu`, `Rwampara`) x 130 destination columns; Ituri cohort matrices have 4 origin rows x 428 destinations; Nord-Kivu cohort matrices have 3 origin rows x 429 destinations. Rows repeat cohort-level destination profiles | Annex snapshots: `2026-04-30`, `2026-05-07`, `2026-05-14`, `2026-05-21`, `2026-05-24`. HDX Ituri/Nord-Kivu windows: prior `2026-04-12` to `2026-05-03`; follow-up `2026-05-18` to `2026-06-08` | Metadata retrieved-on `2026-06-08`; HDX sidecars created/updated `2026-07-01`; manifest checked `2026-07-17` |

### Variables and coverage

#### `data/osrm/`

- Processed files each have 519 rows and 520 columns: `nom` plus 519 destination columns. Matrix cells are directed OD values; rows and columns are health zones. The diagonal has 519 zero cells in each file.
- Travel-time matrix: 269,361 cells; 267,291 numeric cells; 2,070 `NA`/blank cells; numeric range `0` to `4453.5` minutes.
- Road-distance matrix: 269,361 cells; 267,291 numeric cells; 2,070 `NA`/blank cells; numeric range `0` to `4127.615` km.
- Missing-value convention: failed or unreachable routes are written as `NA`/blank. README highlights `Idjwi` as largely missing because the OSRM car network does not connect the island to the mainland.
- Provenance/license: OSRM road routing over OpenStreetMap data and `DRC_Health_zones.shp`; OSM ODbL 1.0 and OSRM BSD-2-Clause.
- Forecasting use: useful as a static connectivity prior, distance-decay covariate, accessibility metric, or OD impedance matrix. It is modelled car routing, not observed mobility; consider imputation or exclusion rules for Idjwi and any failed cells.

#### `data/cross-border-movements/`

- Processed vector has 7 rows and columns `nom`, `n_poes`, `mean_daily_passengers`, `mean_weekly_passengers`, `poe_names`. `poe_names` is text; numeric totals are 7 PoEs, 4,357 mean daily passengers, and 30,500 mean weekly passengers across processed rows. Values are passenger counts.
- Raw file has 7 PoEs with columns `Province`, `Point of Entry (PoE)`, `Number of sitreps with an observation`, `mean reported weekly passengers entering uganda through this PoE`, and `Mean daily passengers`. Sitrep observation counts vary from 1 to 4 according to the README.
- Health-zone mapping in the processed file: `Mahagi`/Goli, `Boga`/Ntoroko Main, `Ariwara`/Odramacaku, `Aru`/Vurra, `Binza`/Busanza, `Kamango`/Busunga, `Mutwanga`/Mpondwe.
- Missing/completeness: sparse by design, covering only 7 of 519 zones; zones without PoEs are omitted, not represented as zero. Coordinates are hand-curated and approximate, and nearest-zone assignment needs review for critical crossings.
- Provenance/license: Imperial College London MRC GIDA report dated `2026-05-18`, citing public sitrep data; coordinates from OpenStreetMap/Nominatim; reuse with attribution.
- Forecasting use: can add border-importation or surveillance exposure covariates for the seven mapped zones. Do not treat as full border flow coverage or DRC-side exit counts; values are passengers entering Uganda.

#### `data/IDP/`

- Static matrix has 44 rows, 45 columns, and 1,936 numeric OD cells. There are 251 non-zero cells; maximum cell is 49,203; total relocated individuals summed over the matrix is 564,940.
- Weekly matrix has 12,584 rows, 46 columns, 286 dates from `2016-02-15` to `2025-12-22`, and 553,696 numeric cells. It has 2,026 non-zero cells and no blanks.
- Monthly matrix has 4,004 rows, 46 columns, 91 dates from `2016-02-01` to `2025-12-01`, and 176,176 numeric cells. It has 1,372 non-zero cells and no blanks.
- Missing/completeness: empty cells are treated as zero during processing; processed matrices contain zeros rather than blanks. Coverage is partial, 44 health zones, not national.
- Provenance/license: IOM DTM DRC Mobility Tracking Round 14, Ituri, January 2026 public release; reuse with attribution per IOM data sharing terms.
- Forecasting use: useful for longer-run displacement pressure, OD relocation connectivity, and priors for population redistribution in eastern DRC. It is survey/DTM relocation, not CDR mobility, and should not be assumed exhaustive outside the monitored zones.

#### `data/flowminder/`

- Raw HDX long table has 64,612 rows and 221 columns. Identifier columns are `from_hz_id`, `from_hz_id_cd`, `from_hz_name`, `from_province_name`, `to_hz_id`, `to_hz_id_cd`, `to_hz_name`, `to_province_name`. It includes 71 point estimate fields `est_flows_YYYY_MM`, 71 `_LB` lower-bound fields, and 71 `_UB` upper-bound fields.
- For `est_flows_2026_04`, raw values contain 7,251 numeric rows, 9,416 `redacted (count <15)` rows, and 47,945 blanks. Numeric values range from 15 to 8,142 and sum to 1,191,612.
- April processed matrices `flowminder__outflow_202604__static.matrix.csv` and `flowminder__inflow_202604__static.matrix.csv` each have 467 rows, 468 columns, and 218,089 OD cells. They contain 160,750 numeric cells, 57,339 blanks, 153,499 zero cells, and 7,251 non-zero cells. The max cell is 8,142; total numeric sum is 1,191,612. Inflow is the transpose/arrival orientation; outflow is departures from row zone to column zone.
- March PDF-derived matrices `flowminder__outflow__static.matrix.csv` and `flowminder__inflow__static.matrix.csv` each have 437 rows, 438 columns, 190,969 numeric cells, 7,100 non-zero cells, max 11,840, and total 1,202,153. No blanks are present in these processed files.
- Missing/completeness: April processed blanks come from HDX blanks and redactions; README states redacted count `<15` cells are left empty. March PDF extracts include important flows above the PDF reporting threshold and exclude unavailable zones noted in annexes.
- Provenance/license: Flowminder Foundation, Vodacom RDC CDR-derived relocation estimates; external release, cite Flowminder. March products used PDF table extraction; April products use national HDX long table.
- Forecasting use: strongest direct mobility signal for dynamic OD coupling. April national matrix can support current relocation connectivity for March-to-April 2026; March matrix can support outbreak-area provincial coupling. For uncertainty-aware models, raw `_LB`/`_UB` columns should be processed or joined separately because current April processed matrices use point estimates only.

#### `data/flowminder_short_trips/`

- Raw Annex table `short_trips_destination_rankings.csv` has 142 rows and columns `rank`, `province`, `health_zone`, `d7`, `d14`, `d21`, `d28`, `d31`, and corresponding date columns. Processed Annex outputs keep 130 resolved destination health zones per snapshot.
- Annex processed vectors each have 130 rows and one metric column: `outflow_20260430`, `outflow_20260507`, `outflow_20260514`, `outflow_20260521`, or `outflow_20260524`. Values are percentages. Vector maxima increase from 11.0 on `2026-04-30` to 21.55 on `2026-05-24`; vector sums rise from 50.44 to 98.29.
- Annex processed matrices each have 3 rows and 130 destination columns. Origin rows are `Bunia`, `Mongbwalu`, and `Rwampara`; README says rows carry the same cohort-level destination profile per snapshot, so they should not be interpreted as three independently measured OD profiles.
- Raw HDX Ituri cohort file has 519 rows with `Province`, `Health Zone`, `Avg days (prior)`, `Avg days (follow-up)`, `Log2 ratio`, and `Flag`. Flags are 449 blank/usable rows, 66 `No data`, and 4 `Origin`. The processed Ituri prior/follow-up vectors have 428 resolved destinations; matrices have 4 origin rows and 428 destination columns.
- Raw HDX Nord-Kivu cohort file has 519 rows with the same columns. Flags are 450 blank/usable rows, 66 `No data`, and 3 `Origin`. The processed Nord-Kivu prior/follow-up vectors have 429 resolved destinations; matrices have 3 origin rows and 429 destination columns.
- Missing/completeness: raw `No data` and `Origin` rows are not represented as usable destination values. `zone_resolution_log.csv` lists 144 dropped labels across 9 snapshots, all because no shapefile `Nom` or alias matched. Processed matrices contain zeros and no blanks.
- Provenance/license: Flowminder public report `Population_movements_Ebola_28_May_2026_Flowminder_Final.pdf` and HDX cohort subscriber-day extracts, retrieved `2026-06-08`; HDX sidecar metadata created/updated `2026-07-01`; cite Flowminder.
- Forecasting use: useful for near-outbreak destination risk features from Bunia/Mongbwalu/Rwampara and Nord-Kivu cohorts, especially short-horizon seeding risk or destination prioritization. Treat Annex profiles as cohort-level destination proportions and HDX values as average presence days, not counts of people or full OD flows.

### Files needing follow-up

- `data/processed/README_bdbv2026_mobility_data.md` was not present before this review and has been created from the local raw mirror.
- `data/osrm/README.md` names processed files as `*.csv`, while the local files are `*.matrix.csv`. Confirm whether this is an upstream documentation drift or local naming convention.
- OSRM `Idjwi` and other `NA` cells need an explicit imputation/exclusion rule before use in distance-decay or connectivity models.
- Cross-border PoE coordinates and nearest-health-zone assignments are approximate and should be checked against authoritative crossing data before high-stakes border importation modelling.
- `data/flowminder/` April processed matrices drop `_LB`/`_UB` uncertainty bounds even though the raw HDX table contains them. Process those bounds if forecasts need uncertainty in mobility covariates.
- `data/flowminder/` contains both March PDF-derived and April HDX-derived matrices with overlapping filenames (`__static` vs `_202604__static`). Forecast code should select the intended generation explicitly.
- `data/flowminder_short_trips/zone_resolution_log.csv` records 144 dropped labels. Human review is recommended if dropped destinations are epidemiologically important.
- The raw IDP workbook zip is present but only 132 bytes locally. The processed matrices appear complete, but the zip itself should be verified if raw-workbook reproducibility is required.
