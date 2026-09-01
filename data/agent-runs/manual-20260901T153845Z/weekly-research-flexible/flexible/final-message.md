Overview: Added two literature-based forecasting-context records and one recurring mobility-data source. IOM’s July baseline also updates the existing Ituri displacement finding with a newer denominator and distribution.

Key findings:

- `literature` — [New Microbes and New Infections](https://pmc.ncbi.nlm.nih.gov/articles/PMC13380055/), 2026-07-07: early-growth R₀ estimates were 3.26 (suspected+confirmed series) and 8.90 (confirmed-only); authors caution that evolving ascertainment/reclassification makes the higher estimate unsuitable as intrinsic transmissibility evidence.

- `literature` — [Preprints.org](https://www.preprints.org/manuscript/202608.1151), 2026-08-18: conditional six-month DRC scenarios from a 14 July cutoff range from 2,624 to 10,839 cumulative cases, with explicit structural uncertainty and documented prior under-prediction.

- `data-source` — [IOM DTM weekly flow-monitoring dashboard](https://dtm.iom.int/taxonomy/term/4), accessed 2026-09-01: recurring Ituri mobility feed, updated weekly; 60,248 travellers recorded across seven points during 17–23 August.

- `humanitarian` — [IOM DTM Ituri baseline](https://dtm.iom.int/data-product-series/baseline-assessment-ituri), accessed 2026-09-01: 1,011,568 IDPs in Ituri (about 14% of provincial population), 10% above January; Djugu, Irumu/Bunia, and Mahagi account for nearly 96%.

Handoffs:

- WHO DON616’s raw counts, geographic expansion, and standard risk/context material: numeric/PDF-context extractors.
- IOM Beni and Arua mobility-mapping products: standard population-movement/context pipeline.

Data gaps: no new environmental/climate, historical-analog, or economic/financing signal beyond already screened material.

Safety/scope skips: one medRxiv source was skipped for operational biological-methods content; WHO DON616 and two IOM mapping pages yielded only other-pipeline scope.

Completion output:

- Candidate sources discovered: 14
- Already screened: 6
- Newly skipped: 4
- Successfully processed: 4
- Could not process: 0
- New finding records: 3 (`literature`: 2; `data-source`: 1)
- Existing records corroborated: 1
- Existing records updated: 1
- Source-history records appended to existing findings: 1

Persisted to [flexible_summary.json](/work/data/web_research/flexible_summary.json) and [flexible_screened_sources.json](/work/data/web_research/flexible_screened_sources.json).