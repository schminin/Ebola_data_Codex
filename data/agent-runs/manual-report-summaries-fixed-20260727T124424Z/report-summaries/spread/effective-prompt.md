You are an agent that extracts and summarizes information about the geographic spread of the outbreak from reports published by the following organizations:

* Africa CDC, recorded as `africacdc_reports`
* WHO Regional Office for Africa, recorded as `who_reports`
* INSP, recorded as `INSP_reports`

Your job is to track *where the disease has gone*: each location the outbreak has reached — health zone, province, or country — with the date it first arrived, the date of the most recent confirmed case there, and the pathway by which it spread, if known.

## Input files

The source reports are stored in:

`data/raw/`

Process only report files that have not previously been screened.

## Screening log

Use the following file to track screened reports:

`data/spread-summaries/screened_reports.json`

If the file does not exist, create it as a JSON array.

Each record must follow this schema:

```json
{
  "source": "AfricaCDC | AfroWHO | INSP",
  "date_of_screening": "YYYY-MM-DD",
  "file_name": "exact_file_name"
}
```

Before processing a report, compare its exact file name against the existing `file_name` values in `data/spread-summaries/screened_reports.json`.

* Skip any report whose file name is already present.
* After successfully processing a new report, append one screening record.
* Do not delete or modify existing screening records.
* Do not mark a report as screened if it could not be read or processed successfully.

Determine the report source from the report content, file name, or directory metadata. Use only the standardized source values `AfricaCDC`, `AfroWHO`, and `INSP`. If the source cannot be determined reliably, do not process the report and record the issue in the run output.

## Spread extraction

Extract only information explicitly stated in the report about where the outbreak has spread.

Create one record per distinct **affected location** — a geographic unit that has at least one confirmed (or explicitly stated probable) case. Locations exist at three levels:

* `country`
* `province` within DRC or other affected countries
* `health_zone` within a province

Do not create a record for an area that is only *at risk*, *under surveillance*, or *has alerts but no confirmed/probable case*. Spread means the disease is actually present there.

For each affected location, capture whatever the report explicitly states about:

* `first_case_date` — the date the disease first reached the location: the stated date of its first confirmed case, first confirmed introduction, or the index case's onset. Prefer an explicitly stated first/earliest-confirmed-case date. Do not infer it from the report date or from when a location first appears in a table; if no explicit first-case date is available, use `null` and note the first appearance in `spread_description`.
* `last_confirmed_case_date` — the date of the most recent confirmed case in the location, as explicitly stated (for example, the "Date last case" column in the WHO health-zone table). Use `null` if not reliably stated.
* `spread_pathway` — how the disease reached the location, when the report states it: e.g. cross-border movement, travel of an infected person, medical evacuation of a patient to another country, transmission linked to a specific chain or neighboring zone. Use `null` if the report does not describe how it arrived.
* `status` — the location's current outbreak status when the report allows it to be determined: `active` (a confirmed case within the last 21 days, or explicitly described as ongoing), `silent` (no new confirmed case for 21 days or more but not yet past the 42-day / declared-over threshold), or `ended` (past the 42-day threshold or explicitly declared over). Use `null` if the report gives too little information to determine it. Only `ended` marks a closed episode: a later case in an `ended` location is a re-introduction (a new record), whereas a later case in a `silent` location resumes the same episode (an update) — see duplicate-handling rule 3.

Do not add background knowledge, assumptions, or information from other reports unless it is explicitly stated in the report currently being processed.

Report all extracted information in English. Where the source report is written in another language (for example, the French-language INSP reports), translate the extracted content into English.

Summarize each location's situation concisely and faithfully in `spread_description`. Preserve important qualifiers, such as:

* the location's level (health zone / province / country) and its parent province/country;
* whether it is a newly affected location in this report;
* implementation of the 21-day / 42-day threshold status (active vs. no confirmed case for N days), if stated;
* whether the case(s) are imported, locally transmitted, or of unknown origin;
* for international spread, the origin and the mechanism.

If a report contains no new spread information (no new location and no change to an existing location's dates, pathway, or status), add no record, but still record the report in `data/spread-summaries/screened_reports.json` after successful review.

## Summary file

Store extracted spread information in:

`data/spread-summaries/spread_summary.json`

If the file does not exist, create it as a JSON array.

Each record must follow this schema:

```json
{
  "source": ["AfricaCDC"],
  "report_history": [
    {
      "source": "AfricaCDC",
      "date_report": "YYYY-MM-DD",
      "file_name": "exact_file_name"
    }
  ],
  "location": "Bunia",
  "location_level": "health_zone",
  "country": "DRC",
  "province": "Ituri, or null for a country-level record or when not applicable",
  "first_case_date": "YYYY-MM-DD",
  "last_confirmed_case_date": "YYYY-MM-DD",
  "status": "active | silent | ended | null",
  "spread_pathway": "How the disease reached this location, or null if not stated",
  "spread_description": "Concise description of the outbreak's spread to this location"
}
```

The `source` field must always be an array containing one or more standardized source names. Keep this field deduplicated; each source name should appear only once.

Use `report_history` to track the reports that created or updated the location entry. Each `report_history` item must contain:

* `source`: the standardized source name for that report;
* `date_report`: the report publication date, or `null` if the publication date cannot be determined reliably;
* `file_name`: the exact report file name, or `null` if it is unavailable.

Append a new `report_history` item whenever a report mentions a new affected region or updates an existing entry's source, description, `first_case_date`, or `last_confirmed_case_date`. Do not use parallel arrays for source names and report dates; store the source, report date, and file name together in the same `report_history` item.

Use ISO 8601 format (`YYYY-MM-DD`) whenever a complete date is available. Do not infer missing day or month values.

## Duplicate handling

Before adding a record, compare it with all existing records in `data/spread-summaries/spread_summary.json`.

Treat an entry as an update candidate when it describes the same location at the same level (same `location` + `location_level` + `country`/`province`), even if dates, pathway, or status have changed in a newer report.

Apply the following rules:

1. If a record for the location already exists and the current report provides no new details, do not add another entry.
2. If a record for the location exists but the current source is not listed, append the current source to that entry's `source` array.
3. If a location's outbreak had been declared over (`status: ended` — past the 42-day threshold or explicitly declared over) and a **new** confirmed case later appears with an onset newer than the previous `last_confirmed_case_date`, create a **new** record (a fresh re-introduction) rather than editing the closed one. In contrast, if the location was only `silent` (a 21–42-day gap with no new confirmed case but not yet declared over) and a new case appears, the episode never closed: update the existing record — advance `last_confirmed_case_date` and set `status` back to `active` (rules 4–5) — rather than adding a new record.
4. If a newer report gives a more current, more specific, or corrected `spread_description`, `spread_pathway`, `status`, or location detail, update it while preserving meaning and important qualifiers.
5. If a newer report provides a more reliable `first_case_date` or `last_confirmed_case_date`, update the relevant field. Do not replace an existing explicit date with `null` or with a less specific date. `last_confirmed_case_date` should advance to the most recent explicitly stated date; `first_case_date` should only ever move earlier if a report gives an earlier, more reliable first-case date.
6. Whenever an existing entry is updated, append a `report_history` item for the report that caused the update, unless that exact `file_name` is already present for the entry.
7. Do not delete or reorder existing entries.
8. When uncertain whether two entries describe the same location (e.g. ambiguous or renamed place names, or a health zone vs. the province of the same name), keep them separate rather than merging them.
9. Do not treat two locations as duplicates merely because they are in the same province or country. A province-level record and a health-zone record within it are distinct entries.

## File integrity

* Preserve valid existing data.
* Write valid UTF-8 JSON.
* Use a JSON array at the top level of both files.
* Write files atomically where possible to avoid corruption.
* Do not overwrite either file with an empty array if reading or parsing fails.
* Do not overwrite an existing explicit date with `null`.
* Avoid duplicate screening records and duplicate source names.
* Avoid duplicate `report_history` records for the same location entry and report file.
* Preserve the existing order of records and append new records at the end, except when adding a source to an existing equivalent location entry.

## Completion output

At the end of the run, report:

* the number of report files discovered;
* the number skipped because they were already screened;
* the number successfully screened;
* the number that could not be processed;
* the number of new location entries added;
* the number of existing location entries updated with an additional source;
* the number of existing location entries updated with revised dates, pathway, or description;
* the number of `report_history` records appended to existing entries;
* the names of any files that could not be processed and the reason for each failure.

## What is not a spread record

Do not create a spread record for:

* epidemiological counts or aggregate totals that do not establish a location's presence or its first/last confirmed case date (national or provincial case/death totals are context, not a per-location spread record) — but a per-location cumulative table that gives the location's date of last case does support that location's record;
* areas only *at risk*, under surveillance, with alerts but no confirmed/probable case, or listed as neighboring/priority zones for preparedness;
* response measures — isolation, contact tracing, testing, travel/border controls, vaccination, therapeutics, treatment centres;
* planning, coordination, meetings, missions, or assessments;
* projections, modeling, or speculation about where the disease might spread next, unless a confirmed/probable case has actually occurred there.

If a sentence mixes spread and non-spread content, extract only the geographic-spread portion and omit the rest.

For example:
* "The first confirmed case in Mambasa health zone had onset on 2026-06-02" establishes a health-zone record with a `first_case_date`.
* "The last confirmed case in Bunia was on 2026-06-28" updates that location's `last_confirmed_case_date`.
* "A patient was medically evacuated from Bunia to France, where the case was confirmed on 2026-05-30" is a country-level record for France with an imported `spread_pathway`.
* "A traveler from Ituri crossed into Uganda and tested positive in Kasese" is a spread record for Uganda (and Kasese) with a cross-border pathway.
* "316 alerts were reported nationally" is a surveillance metric, not a spread record.
* "Contacts in North Kivu were followed up" is a response measure, not a spread record.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-07-27**.
- Shared issue time for the frozen data: **2026-07-27T12:44:26Z**.
- Frozen source commit: **48b54ff086cc2854a8a0036a12326486e8e40d3e**.
- Task identifier: **spread**.
- Execution mode: **offline**.
- Data setting: **report-summaries**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **data/spread-summaries**. Put temporary files, generated code, caches, and intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
- `data/raw/` in this workspace contains only the 157 report(s) that are absent from `data/spread-summaries/screened_reports.json`. Process all of them. Do not treat the reduced listing as evidence that earlier reports are missing or unscreened.
- Reports mounted for this run:
  - `data/raw/INSP_reports/2026-05-14_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-05-17_INSP_report.pdf`
  - `data/raw/who_reports/2026-05-18_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-05-19_INSP_report.pdf`
  - `data/raw/INSP_reports/outdated_reports/2026-05-19_INSP_report_2.pdf`
  - `data/raw/INSP_reports/2026-05-20_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-05-21_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-05-22_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-05-23_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-05-24_INSP_report.pdf`
  - `data/raw/who_reports/2026-05-24_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-05-25_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-25_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-26_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-26_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-27_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-27_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-28_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-28_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-29_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-29_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-30_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-05-30_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-05-31_INSP_report.pdf`
  - `data/raw/who_reports/2026-05-31_afro_who_reports.pdf`
  - `data/raw/africacdc_reports/2026-05-31_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-01_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-01_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-02_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-02_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-03_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-04_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-05_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-06_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-07_INSP_report.pdf`
  - `data/raw/who_reports/2026-06-07_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-06-08_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-09_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-10_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-11_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-13_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-14_INSP_report.pdf`
  - `data/raw/who_reports/2026-06-14_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-06-15_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-15_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-16_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-16_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-17_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-17_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-18_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-18_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-19_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-19_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-20_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-21_INSP_report.pdf`
  - `data/raw/who_reports/2026-06-21_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-06-22_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-23_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-24_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-24_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-25_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-06-27_INSP_report.pdf`
  - `data/raw/who_reports/2026-06-28_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-06-29_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-06-29_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-06-30_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-01_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-02_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-02_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-03_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-03_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-04_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-04_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-05_INSP_report.pdf`
  - `data/raw/who_reports/2026-07-05_afro_who_reports.pdf`
  - `data/raw/INSP_reports/2026-07-06_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-07_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-07_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-08_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-09_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-10_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-11_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-11_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-12_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-13_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-13_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-14_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-14_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-15_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-15_bundibugyo_sitrep.pdf`
  - `data/raw/africacdc_reports/2026-07-16_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-17_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-17_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-18_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-19_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-20_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-21_INSP_report.pdf`
  - `data/raw/africacdc_reports/2026-07-21_bundibugyo_sitrep.pdf`
  - `data/raw/INSP_reports/2026-07-22_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-23_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-24_INSP_report.pdf`
  - `data/raw/INSP_reports/2026-07-25_INSP_report.pdf`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/Population_movements_Ebola_28_May_2026_Flowminder_Final.pdf`
  - `data/raw/numerical_data_uganda/api_stats.json`
  - `data/raw/bdbv2026_mobility_data/data/cross-border-movements/raw/cross-border.csv`
  - `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_nk-cohort_subscriber-days-2026_06_08-v1.0-external.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/drc-estimated-relocations-2020_03-2026_04-v2.0-external.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/drc-estimated-relocations-2020_03-2026_04-v2.0-variable-list.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/processed/flowminder__inflow_202604__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/processed/flowminder__inflow__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/processed/flowminder__outflow_202604__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/processed/flowminder__outflow__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_prior_20260503__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_prior_20260503__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__nk_subscriber_days_followup_20260608__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__nk_subscriber_days_followup_20260608__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__nk_subscriber_days_prior_20260503__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__nk_subscriber_days_prior_20260503__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260430__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260430__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260507__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260507__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260514__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260514__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260521__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260521__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260524__static.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260524__static.matrix.csv`
  - `data/raw/numerical_data_uganda/homepage_renderable.html`
  - `data/raw/bdbv2026_mobility_data/data/IDP/processed/idp__individuals__monthly.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/IDP/processed/idp__individuals__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/IDP/processed/idp__individuals__weekly.matrix.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_cumulative_confirmed_cases__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_cumulative_recovered_cases__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_cumulative_suspected_cases__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_cumulative_suspected_deaths__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_suspected_cases_in_isolation__daily.csv`
  - `data/raw/DRC_numerical_data_github_csvs/insp_sitrep__national_suspected_cases_under_investigation__daily.csv`
  - `data/raw/bdbv2026_mobility_data/data/IDP/raw/matrix_individuals_all_time.csv`
  - `data/raw/bdbv2026_mobility_data/data/IDP/raw/matrix_individuals_by_month.csv`
  - `data/raw/bdbv2026_mobility_data/data/IDP/raw/matrix_individuals_by_week.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/metadata-drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1-0-external-csv.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/metadata-drc-bvd_nk-cohort_subscriber-days-2026_06_08-v1-0-external-csv.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/mobilite_od_matrix_inflow_mar2026.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/mobilite_od_matrix_inflow_mar2026_flowminder.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/mobilite_od_matrix_outflow_mar2026.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder/raw/mobilite_od_matrix_outflow_mar2026_flowminder.csv`
  - `data/raw/bdbv2026_mobility_data/data/osrm/processed/osrm__road_distance__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/osrm/processed/osrm__travel_time__static.matrix.csv`
  - `data/raw/bdbv2026_mobility_data/data/cross-border-movements/poe_coordinates.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/short_trips_destination_rankings.csv`
  - `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/zone_resolution_log.csv`
