Updated and validated:

- [flexible_summary.json](/work/data/web_research/flexible_summary.json)
- [flexible_screened_sources.json](/work/data/web_research/flexible_screened_sources.json)

Both remain valid UTF-8 JSON arrays with no duplicate screening URLs or duplicate per-finding source-history URLs.

### Structured brief

This run added uncovered environmental, humanitarian, coordination, and response-capacity context. It also incorporated a peer-reviewed revision of an existing scenario study, an expanded official dashboard description, a later European risk assessment, and updated financing information. These are attributed contextual inputs, not forecasts or operational guidance.

Key findings:

- `literature` — The peer-reviewed version of the six-month scenario analysis revised its conditional January 2027 scenarios to approximately 2,435, 3,508, and 10,839 cumulative cases under different assumptions. The authors stress that these are highly uncertain planning scenarios; Gompertz fits underpredicted later observations in four checks. [Viruses, 2026-10-06](https://www.mdpi.com/1999-4915/18/10/1104)
- `environmental` — Uganda’s official seasonal outlook expects near-normal to above-normal rainfall in the Rwenzori region, including Bundibugyo District, peaking in late October–November and potentially continuing into January 2027. It identifies regional flooding potential but does not quantify an Ebola effect. [Uganda Ministry of Water and Environment, 2026-09-10](https://mwe.go.ug/publications/meteorological/seasonal/september-to-december-sond-2026-climate-outlook)
- `humanitarian` — ACLED reported that shelter destruction and unrest at Kigonze camp in Bunia caused many residents to leave on 23 September. The camp hosted about 20,000 displaced people; the number departing was not quantified. [ACLED](https://acleddata.com/expert-comment/why-are-tensions-escalating-displacement-camp-eastern-drc)
- `institutional` — A revised 180-day DRC response plan launched on 4 September was described as a six-month multisectoral coordination roadmap requiring an estimated US$1.3 billion. [WHO AFRO, 2026-09-04](https://www.afro.who.int/fr/countries/democratic-republic-of-congo/news/la-rdc-et-ses-partenaires-lancent-un-plan-revise-de-180-jours-pour-intensifier-la-reponsea?form=FUNKUKTZPCK)
- `institutional` — CDC’s page updated 9 October reported about 500 CDC personnel involved in the response, including more than 120 deployed to affected countries. [US CDC](https://www.cdc.gov/ebola/situation-summary/index.html)
- `economic` — The DRC Prime Minister’s office said DRC had disbursed US$50 million from domestic resources and reported an updated additional financing need exceeding US$1.4 billion. [DRC Prime Minister’s Office, 2026-10-08](https://www.primature.gouv.cd/2026/10/08/reunion-du-g20-sur-ebola-29-milliards-usd-mobilises-judith-suminwa-appelle-a-transformer-les-engagements-en-actions-concretes/)
- `data-source` — The official INRB/INOHA/INSP dashboard repository documents populated current-snapshot, epidemiological-trends, spatial-risk, and public-health-context views, with automated rebuilding after data updates. [INRB-UMIE dashboard repository](https://github.com/INRB-UMIE/BDBV2026-Epidemic_Dashboard)
- `institutional` — Following the fourth outbreak-linked European importation, ECDC retained its “very low” general-population risk assessment and noted that all four European importations involved medical or humanitarian personnel. [ECDC, 2026-10-01](https://www.ecdc.europa.eu/en/news-events/risk-general-population-remains-very-low-following-fourth-imported-ebola-case-europe)

Handoffs:

- Raw case/death values and provincial distribution on CDC/ECDC pages → numeric and geographic-spread pipelines.
- Travel restrictions, screening, and related measures → NPI pipeline.
- Journalism returned by searches → `SummarizeNews.md`.
- Clinical-treatment case report → not processed; relevant only to appropriately safety-bounded clinical/effectiveness review.

No new signal found from ProMED, current UNHCR/ReliefWeb searches, additional historical-analog searches, standalone forecast hubs beyond those already logged, or Swahili-language searches.

### Completion output

- Candidate URLs shortlisted: **21**
- Already screened: **9**
- Skipped for safety or scope: **1**
  - Safety: **1**, operational methods content
  - Scope: **0**
- Successfully processed: **10**
- Could not be processed: **1**
  - `https://mediacentre.go.ug/press-room/september-to-december-2026-seasonal-climate-outlook-over-uganda-9mdg` — direct page returned 404; the authoritative ministry version was processed instead.
- New finding records: **4**
  - Institutional: **2**
  - Environmental: **1**
  - Humanitarian: **1**
- Existing findings corroborated with another URL/source: **5**
- Existing findings with revised descriptions or dates: **4**
- Source-history entries appended to existing findings: **5**
- Safety-skipped source:
  - `https://pubmed.ncbi.nlm.nih.gov/42742180/` — `"operational methods content"`
- Remaining gaps: no new published Rt or generation-interval estimate, no newer accessible IOM weekly mobility issue than those already represented, and no new independent public forecast repository.