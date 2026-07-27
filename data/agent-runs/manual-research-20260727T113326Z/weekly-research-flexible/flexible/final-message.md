Saved 10 novel, in-scope records to [flexible_summary.json](/work/data/web_research/flexible_summary.json) and 14 reviewed URLs to [flexible_screened_sources.json](/work/data/web_research/flexible_screened_sources.json). The main uncovered inputs are model uncertainty/scenarios, genomic timing and divergence, reusable mobility/epidemiological data sources, formal emergency status, and response-financing mechanisms. No forecast was produced.

Key findings:

- `literature` — [CDC MMWR, 2026-06-11](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e1.htm): scenario model inferred likely spillover between late January and mid-February; outcomes varied sharply by assumptions, and CDC found no evidence that this outbreak’s R0 was unusually large.
- `institutional` — [ECDC, 2026-06-17](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread): one model put infections at 3.0–10.2× reported cases on 13 June, while stressing high uncertainty.
- `literature` — [Nature Health, 2026-07-17](https://www.nature.com/articles/s44360-026-00178-y): short cross-border trips and healthcare-seeking imports materially bias exportation-based burden estimates.
- `literature` — [Nature Medicine, 2026-06-11](https://www.nature.com/articles/s41591-026-04510-7): 2026 BDBV is a distinct lineage, ~1.2% divergent from 2007–08 and 2012 reference variants.
- `literature` — [Virological, 2026-05-28](https://virological.org/t/initial-genomes-from-may-2026-bundibugyo-virus-disease-outbreak-in-the-democratic-republic-of-the-congo-and-uganda/1032): preliminary 14-genome tMRCA falls between late February and late April, with substantial methodological caveats.
- `historical` — [WHO DON, 2026-07-17](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613): historical BDBV CFR benchmarks were 30% (Uganda 2007) and 50% (DRC 2012).
- `data-source` — [Flowminder, 2026-06-29](https://www.flowminder.org/resources/publications-reports/drc-reports-publications/population-movements-to-and-from-affected-health-zones-based-on-privacy-secure-analysis-of-mobile-operator-data-from-vodacom-congo-drc-29-june-2026): privacy-preserving Vodacom mobility cohorts and linked HDX data are available.
- `data-source` — [INRB-UMIE repository](https://github.com/INRB-UMIE/BDBV2026-Data): data/scripts and the [epidemic dashboard](https://inrb-umie.github.io/BDBV2026-Epidemic_Dashboard/) are available for downstream use.
- `economic` — [World Bank, 2026-05-27](https://www.worldbank.org/en/news/factsheet/2026/05/27/ebola-outbreak-response-democratic-republic-of-congo-uganda): US$243m stated available, including US$10m GFF, with rapid-response and Pandemic Fund mechanisms.
- `institutional` — [WHO IHR Emergency Committee, 2026-05-22](https://www.who.int/news/item/22-05-2026-first-meeting-of-the-ihr-emergency-committee-regarding-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-and-uganda-2026-temporary-recommendations): PHEIC declared 17 May; not a pandemic emergency under IHR.

Handoffs:

- CEPI’s US$50m countermeasure funding and candidate-vaccine pipeline → pharmaceutical-interventions pipeline.
- CDC/WHO current counts, response actions, and standard operational context → numeric/PDF and context pipelines.
- Flowminder’s destination-zone movement rankings → geographic-spread/context pipeline.

Data gaps: no accessible quantified current ACLED conflict analysis; IOM’s Ituri DTM report was inaccessible; no robust 2026 climate/ecology analysis or independent generation-interval/R0 estimate was found.

Completion output:

- Candidates discovered: 20; already-screened skips: 0.
- Successfully processed: 14; unprocessed: 6.
- New records: 10 — literature 4, institutional 2, historical 1, data-source 2, economic 1.
- Existing records corroborated/updated: 0/0; source-history additions to existing records: 0.
- Unprocessed URLs: Imperial model page (fetch error), ECDC threat brief (429), two PMC pages (reCAPTCHA), IOM DTM report (403), and the direct dashboard URL (fetch error; repository processed instead).