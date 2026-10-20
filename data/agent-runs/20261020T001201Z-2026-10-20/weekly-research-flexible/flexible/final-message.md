Updated [flexible_summary.json](/work/data/web_research/flexible_summary.json) and [flexible_screened_sources.json](/work/data/web_research/flexible_screened_sources.json). New material covers model-evaluation limitations, Beni food prices, and regional coordination; existing climate and historical estimates gained additional detail. No forecasts or biological procedures were produced.

**Structured brief**

- **literature — epiforecasts, 2026-10-16:** The development manuscript reports that forecasts beat persistence at most releases only for the symptom-onset curve, with substantial uncertainty in outbreak size. Peer review was not established. [Manuscript](https://epiforecasts.io/BVDOutbreakSize/dev/paper/)
- **economic — FEWS NET, September 2026:** Beni’s food basket cost 37% more than in May, while the median across assessed markets declined between July and August. FEWS NET does not attribute Beni’s increase specifically to Ebola. [Update, originally French](https://fews.net/fr/southern-africa/republique-democratique-du-congo/mise-jour-des-messages-cles/septembre-2026)
- **institutional — World Bank, 2026-10-13:** Regional support covers 11 countries, with ECSA-HC and IGAD identified as coordination partners. Financing totals already captured by News/Social were omitted. [Release](https://www.worldbank.org/en/news/press-release/2026/10/13/world-bank-group-expands-ongoing-support-for-ebola-response-in-drc-and-the-region)
- **historical — Emerging Infectious Diseases, 2026-09-16:** Added uncertainty intervals to the existing 2007 Uganda estimates; the later reproduction-number interval includes one. [Study](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article)
- **environmental — FEWS NET, September 2026:** Added the October–January rainfall outlook and elevated river-flow, flooding, and landslide expectations. No Ebola-transmission effect was quantified. [Update](https://fews.net/fr/southern-africa/republique-democratique-du-congo/mise-jour-des-messages-cles/septembre-2026)

**Completion output**

- Candidates: **15 shortlisted URLs**, excluding incidental search hits.
- Previously screened: **5**.
- Successfully processed: **5**, including one metadata-only DTM review yielding no new finding.
- Scope exclusions: **2**; safety exclusion: **1**; inaccessible: **2**.
- New findings: **3** — institutional 1, economic 1, literature 1.
- Existing descriptions refined: **2**, each receiving additional-source provenance; **2 source-history entries appended**. Corroboration-only updates: **0**.
- Screening entries appended: **10**. Final totals: **122 findings; 199 screening records**. Both files validate as JSON arrays.

Handoffs and exclusions:

- **News/Social residual:** World Bank financing totals already captured; primary release available above.
- **Numeric, spread, and context extractors:** [WHO DON619](https://www.who.int/india/home/emergencies/disease-outbreak-news/item/2026-DON619) concerns their scope.
- **NPI/intervention-effectiveness pipelines:** [Detection-isolation modelling paper](https://www.medrxiv.org/content/10.64898/2026.08.25.26361360v1.full).
- **Safety:** [Diagnostic-placement preprint metadata](https://preprints.epiforecasts.io/paper/10.64898/2026.09.29.26364338) skipped as **“operational methods content”** under precautionary metadata screening; safe separation was not established.
- **Could not process:** [African Development Bank release](https://www.afdb.org/en/news-and-events/press-releases/african-development-bank-group-provide-13-million-bolster-ebola-response-outbreak-democratic-republic-congo-south-sudan-and-uganda-95599): HTTP 402/403. [FEWS NET Data Explorer](https://fdw.fews.net/): HTTP 403.

Data gaps: **no new signal found** for updated displacement denominators or additional accessible datasets/dashboard releases. Exact FEWS NET publication day was unavailable and retained as `null`.