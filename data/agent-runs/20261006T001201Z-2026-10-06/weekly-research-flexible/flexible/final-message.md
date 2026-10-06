Updated and validated:

- [flexible_summary.json](/work/data/web_research/flexible_summary.json)
- [flexible_screened_sources.json](/work/data/web_research/flexible_screened_sources.json)

Both remain valid UTF-8 JSON arrays with unique screening URLs.

## Structured brief

Nine new records capture material outside the existing report, news, and social pipelines. The strongest additions are a historical first-100-day comparison, Uganda response-timeliness measurements, quantified cross-border mobility and trade, a seasonal climate outlook, late-September financing commitments, and new reusable data products. No forecast was produced.

- `historical` — US CDC MMWR, 2026-09-24: CDC concluded that the 2026 outbreak grew faster in its first 100 days than any previous Ebola outbreak—about seven times the comparable 2014 West Africa burden and 16 times the 2018 eastern DRC burden. The record preserves CDC’s warning that case definitions differ across outbreaks. [Source](https://www.cdc.gov/mmwr/volumes/75/wr/mm7537e1.htm)

- `institutional` — Emerging Infectious Diseases, October 2026 issue: Uganda’s retrospective review measured detection in six days, notification in under one day, and completion of early response actions in two days, meeting all 7-1-7 benchmarks. [Source](https://wwwnc.cdc.gov/eid/article/32/10/26-1411_article)

- `humanitarian` — MHRN/SSHAP, September 2026: the Uganda–DRC brief reports route-specific denominators including roughly 20,000 people at Mpondwe on market days and approximately 2,000 daily users of the Bunia–Mahagi corridor. [Source](https://www.socialscienceinaction.org/resources/key-considerations-cross-border-dynamics-between-uganda-and-drc-in-the-context-of-the-bundibugyo-ebola-outbreak/)

- `humanitarian` — MHRN/SSHAP, September 2026: the South Sudan–DRC brief estimates approximately 1,000 daily travellers on the Bunia–Morobo–Yei route at the end of May, identifies cross-border refugee denominators, and reports approximately 6,000 people displaced from Morobo toward Juba. [Source](https://www.socialscienceinaction.org/resources/key-considerations-cross-border-dynamics-between-south-sudan-and-drc-in-the-context-of-the-bundibugyo-ebola-outbreak/)

- `economic` — MHRN/SSHAP, September 2026: the Uganda–DRC brief provides a pre-outbreak exposure baseline of about US$478 million in formal 2024 trade and US$320 million in informal trade; these are not outbreak-loss estimates. [Source](https://www.socialscienceinaction.org/resources/key-considerations-cross-border-dynamics-between-uganda-and-drc-in-the-context-of-the-bundibugyo-ebola-outbreak/)

- `environmental` — CAPC-AC, 2026-09-01: translated from French, the regional seasonal outlook expects normal-to-above-normal rainfall in eastern DRC during September–December and temperatures above the 1991–2020 normal. It does not claim an Ebola-transmission effect. [Source](https://capc-ac.net/actualites/bulletin-de-prevision-climatique-saisonniere-septembre-octobre-novembre-son-et-et-octobre-novembre-decembre-ond-2026-2/)

- `economic` — Africa CDC and US Department of State, 2026-09-24/30: Africa CDC tabulated US$2.997 billion in cash and in-kind commitments, while the later US chair’s statement reported more than US$470 million new and more than US$2 billion total pledges. The record preserves both accounting scopes and distinguishes pledges from verified disbursement. [Africa CDC](https://africacdc.org/news-item/g20-mobilises-us2-9-billion-for-ebola-response-as-africa-cdc-calls-for-full-transparency-and-traceability-of-every-dollar/), [G20 chair’s statement](https://www.g20.utoronto.ca/2026/260930-ebola.html)

- `data-source` — INOHA/INSP dashboard: filterable province and health-zone maps, weekly series, and Excel/PNG exports; raw epidemiological counts were deliberately omitted. [Source](https://observatoireinoha.com/surveillance?ph=mve-bundibugyo)

- `data-source` — a third-party daily dashboard exposes a machine-readable timeline, while explicit automation and data-quality limitations justify low confidence. [Source](https://github.com/MM33NA/ebola-outbreak)

Two existing data-source records were refreshed:

- IOM’s week-37 dashboard records 65,619 travellers at seven Ituri monitoring points, with 92% crossing a health-zone boundary and 5.8% leaving Ituri. [Source](https://dtm.iom.int/reports/drc-ituri-population-flow-monitoring-dashboard-context-ebola-virus-disease-evd-response-2)

- The live Epiforecasts record now cites the permanent 2026-10-01 Zenodo archive containing inputs, posterior outputs, latent-onset series, and one-to-four-week forecast files. [Source](https://zenodo.org/records/23073843)

## Handoffs

- Intervention-effectiveness pipeline: Lancet Infectious Diseases vaccination-strategy model.
- Intervention-effectiveness/numeric pipeline: MMWR Uganda clinical outcomes report.
- Standard-context pipeline: medRxiv response-worker survey on staffing, payments, security, and working conditions.
- Numeric report extractors: raw first-100-day case/death totals from MMWR.
- Social/residual pipeline: Google Trends public-attention component embedded in the third-party dashboard.

## Data gaps

- ProMED, GOARN deployments, and additional PHEIC material: **no new signal found**.
- New public forecasts beyond already-screened models and the new Zenodo packaging: **no new signal found**.
- Fresh ACLED quantitative conflict estimates: **no new signal found**.
- Swahili searches: **no new signal found**.
- No health-zone-scale climate forecast was found; the retained climate outlook is regional.
- Financing sources report commitments, not verified disbursements, and use differing accounting scopes.

## Completion output

- Candidate sources discovered: **16**
- Already screened URLs skipped: **1**
- Skipped for safety: **0**
- Skipped for scope: **3**
- Successfully processed: **12**
- Could not be processed: **0**
- New finding records: **9**
- Domain breakdown: **historical 1; institutional 1; humanitarian 2; environmental 1; economic 2; data-source 2**
- Existing records corroborated with another URL/source: **2**
- Existing records updated: **2**
- `source_history` entries appended to existing findings: **2**