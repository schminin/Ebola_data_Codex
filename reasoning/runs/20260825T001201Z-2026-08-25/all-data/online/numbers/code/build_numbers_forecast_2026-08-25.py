from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


ROOT = Path("/work")
FORECAST_DATE = "2026-08-25"
HEADER = [
    "forecast_date",
    "anchor_date",
    "days_from_anchor",
    "country",
    "metric",
    "type",
    "horizon",
    "horizon_date",
    "median",
    "lo50",
    "hi50",
    "lo90",
    "hi90",
]


def output_path() -> tuple[Path, Path]:
    out_dir = ROOT / "forecasts" / "numbers"
    out_dir.mkdir(parents=True, exist_ok=True)
    reasoning_dir = ROOT / "reasoning"
    reasoning_dir.mkdir(parents=True, exist_ok=True)
    stem = FORECAST_DATE + "_full"
    suffix = ""
    n = 1
    while (out_dir / f"{stem}{suffix}.csv").exists():
        n += 1
        suffix = f"_v{n}"
    return out_dir / f"{stem}{suffix}.csv", reasoning_dir / f"{stem}{suffix}.md"


def read_drc_anchor() -> tuple[str, int, int]:
    path = ROOT / "data" / "processed" / "DRC_numerical_data_daily.csv"
    usable = []
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            c = row["national_cumulative_confirmed_cases"]
            d = row["national_cumulative_confirmed_deaths"]
            if not c or not d:
                continue
            ci, di = int(c), int(d)
            # Reject malformed fallback rows and any non-monotone cumulative pair.
            if ci < 100 or di < 100 or (usable and (ci < usable[-1][1] or di < usable[-1][2])):
                continue
            usable.append((row["date"], ci, di))
    # The processed metadata identifies 20 August as the latest reliable complete
    # pair; assert the expected frozen values so the output cannot silently drift.
    assert usable[-1] == ("2026-08-20", 5375, 2557), usable[-1]
    return usable[-1]


def read_uganda_anchor() -> tuple[str, int, int]:
    cases_path = ROOT / "data" / "processed" / "uganda" / "numerical_data_uganda_cases.csv"
    rows = list(csv.DictReader(cases_path.open(newline="")))
    assert rows[-1]["date"] == "2026-07-28"
    assert int(rows[-1]["cumulative_confirmed_cases"]) == 20
    values_path = ROOT / "data" / "processed" / "uganda" / "numerical_data_uganda_numerical_values.csv"
    values = list(csv.DictReader(values_path.open(newline="")))
    assert values[-1]["date"] == "2026-07-28"
    assert int(values[-1]["cumulative_deaths"]) == 2
    return "2026-07-28", 20, 2


def make_rows(country: str, anchor_date: str, anchor_cases: int, anchor_deaths: int,
              case_new: list[tuple[int, int, int, int, int]],
              death_new: list[tuple[int, int, int, int, int]],
              horizon_dates: list[str]) -> list[dict[str, object]]:
    anchor = date.fromisoformat(anchor_date)
    rows: list[dict[str, object]] = []
    for metric, additions, anchor_value in (
        ("cases", case_new, anchor_cases),
        ("deaths", death_new, anchor_deaths),
    ):
        running = [0, 0, 0, 0, 0]
        for i, (horizon_date, q) in enumerate(zip(horizon_dates, additions), start=1):
            running = [running[j] + q[j] for j in range(5)]
            hdate = date.fromisoformat(horizon_date)
            days = (hdate - anchor).days
            h = f"+{i}"
            rows.append({
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date,
                "days_from_anchor": days,
                "country": country,
                "metric": metric,
                "type": "new",
                "horizon": h,
                "horizon_date": horizon_date,
                "median": q[0], "lo50": q[1], "hi50": q[2], "lo90": q[3], "hi90": q[4],
            })
            cumulative = [anchor_value + v for v in running]
            rows.append({
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date,
                "days_from_anchor": days,
                "country": country,
                "metric": metric,
                "type": "cumulative",
                "horizon": h,
                "horizon_date": horizon_date,
                "median": cumulative[0], "lo50": cumulative[1], "hi50": cumulative[2],
                "lo90": cumulative[3], "hi90": cumulative[4],
            })
    # Put each country in metric/type/horizon order, matching the requested grain.
    order = {"cases": 0, "deaths": 1}
    return sorted(rows, key=lambda r: (order[r["metric"]], r["type"] != "new", r["horizon"]))


def validate(rows: list[dict[str, object]], anchors: dict[str, tuple[str, int, int]]) -> None:
    assert len(rows) == 32
    assert all(r["forecast_date"] == FORECAST_DATE for r in rows)
    assert all(r["median"] >= 0 and r["lo50"] >= 0 and r["hi50"] >= 0 and r["lo90"] >= 0 and r["hi90"] >= 0 for r in rows)
    assert all(r["lo90"] <= r["lo50"] <= r["median"] <= r["hi50"] <= r["hi90"] for r in rows)
    for country, (anchor_date, cases, deaths) in anchors.items():
        subset = [r for r in rows if r["country"] == country]
        assert len(subset) == 16
        assert {r["metric"] for r in subset} == {"cases", "deaths"}
        for metric, anchor_value in (("cases", cases), ("deaths", deaths)):
            for q in ("median", "lo50", "hi50", "lo90", "hi90"):
                new = [r[q] for r in subset if r["metric"] == metric and r["type"] == "new"]
                cum = [r[q] for r in subset if r["metric"] == metric and r["type"] == "cumulative"]
                assert all(cum[i] == anchor_value + sum(new[: i + 1]) for i in range(4))
                widths = [r["hi50"] - r["lo50"] for r in subset if r["metric"] == metric and r["type"] == "new"]
                widths90 = [r["hi90"] - r["lo90"] for r in subset if r["metric"] == metric and r["type"] == "new"]
                assert widths == sorted(widths) and widths90 == sorted(widths90)
            assert all(r["anchor_date"] == anchor_date for r in subset)


def write_reasoning(path: Path, out_csv: Path, drc: tuple[str, int, int], uga: tuple[str, int, int]) -> None:
    text = f'''# Reported confirmed counts: four-week forecast, {FORECAST_DATE}

## Scope and time frame

This is a non-actionable, population-level probabilistic forecast of **reported confirmed case and death counts**. It is not a forecast of infections, under-ascertainment, spillover, curve-shape change, or operational response outcomes. The run uses UTC forecast date `{FORECAST_DATE}`, shared frozen issue time `2026-08-25T00:24:36Z`, source commit `ba6be5703853bc3ad61de0b043758df6e326a461`, task `numbers`, online/all-data mode, and affected-country scope DRC and Uganda. The current-country scope excludes recovered medevac-only cases.

The outbreak reporting week-ending convention is Sunday. The next four Sunday horizons on or after the forecast date are 30 August, 6 September, 13 September, and 20 September 2026. DRC's anchor is 20 August, so its horizons are 10, 17, 24, and 31 days after anchor. Uganda's anchor is 28 July, so its horizons are 33, 40, 47, and 54 days after anchor. `+0` is the anchor; each cumulative forecast is anchor plus the running sum of weekly-new quantiles.

## Sources and data decisions

Outbreak counts were taken from the frozen repository. No current-outbreak figures were substituted from the public internet.

- DRC counts: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata records the underlying INRB/INSP processed [daily confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [daily confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both current through 20 August 2026 in the frozen metadata. The same metadata records later INSP fallback provenance, including the [21 August report](https://insp.cd/sitrep-n099-mvebdb-21-08-2026/) and [22 August report](https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/). Those fallback rows are not used as counts because the combined tail contains non-monotone/malformed case/death fields; the last internally consistent complete pair is used.
- Uganda counts: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The frozen dashboard snapshot is as of 28 July 2026; the metadata records 20 cumulative confirmed cases and the numerical-values snapshot records 2 cumulative deaths. The frozen Uganda metadata contains no source URL, so no external dashboard figure was substituted.
- Qualitative calibration: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/*summary.json`. I used only high-level surveillance, reporting-quality, access, and response-context implications. The latest local summaries include continued DRC geographic extension through the 21–22 August reports, incomplete contact-follow-up reporting, and health-system/access constraints; these widen uncertainty rather than change the count anchor. Mobility files under `data/raw/bdbv2026_mobility_data` and the description `data/processed/README_bdbv2026_mobility_data.md` were reviewed as static/contextual covariates and were not used as incidence inputs.
- Method: transparent empirical continuation of recent reported weekly increments with manually specified quantile bands. No operational biological or clinical material and no external numerical parameter were used. Build/check script: `tmp/build_numbers_forecast_2026-08-25.py`.

## Anchors and recent reported-count read

| Country | Anchor date | Confirmed cases | Confirmed deaths | Anchor reported CFR | Data read |
|---|---:|---:|---:|---:|---|
| DRC | {drc[0]} | {drc[1]:,} | {drc[2]:,} | {drc[2]}/{drc[1]} = {drc[2]/drc[1]:.1%} | Latest reliable complete pair; later fallback rows are structurally inconsistent. |
| Uganda | {uga[0]} | {uga[1]:,} | {uga[2]:,} | {uga[2]}/{uga[1]} = {uga[2]/uga[1]:.1%} | Case series remained at 20 from 21 June through 28 July; latest snapshot has no active contacts under follow-up and 18 recoveries. Uganda is retained under the task's contained-but-not-closed affected-country rule. |

For DRC, reliable Sunday-to-Sunday increments were:

| Window ending | New cases | New deaths |
|---|---:|---:|
| 12 Jul | 1,963 - 1,624 = 339 | 719 - 521 = 198 |
| 19 Jul | 2,423 - 1,963 = 460 | 967 - 719 = 248 |
| 26 Jul | 3,262 - 2,423 = 839 | 1,437 - 967 = 470 |
| 2 Aug | 3,802 - 3,262 = 540 | 1,707 - 1,437 = 270 |
| 9 Aug | 4,381 - 3,802 = 579 | 2,011 - 1,707 = 304 |

These five complete Sunday windows sum to 2,757 cases and 1,490 deaths, or averages of 551.4 and 298.0 per seven days. The latest usable anchor-to-anchor segment, 9–20 August, adds 994 cases and 546 deaths over 11 days, equivalent to about 633 cases and 347 deaths per seven days. The recent increment ratio is 546/994 = 54.9%; across the five Sunday windows it is 1,490/2,757 = 54.0%. The reported cumulative ratio at the anchor is 47.6%, so the central path allows the reported ratio to rise gradually as death reporting continues.

## Forecast construction and arithmetic

The forecast is an empirical continuation, not a mechanistic transmission model. DRC central weekly-new values are 900 cases and 500 deaths for the 10-day first horizon, then 650/345, 670/355, and 690/365 for the three seven-day horizons. The first horizon is therefore about 630/350 per seven days, matching the latest usable pace; later case additions remain near the five-window average with modest persistence of the recent elevated level. No turning point is imposed because the local summaries document ongoing geographic extension and uneven surveillance/reporting conditions.

The DRC central cumulative path is:

| Horizon date | New cases | Cumulative cases | New deaths | Cumulative deaths | Matching cumulative reported CFR |
|---|---:|---:|---:|---:|---:|
| 2026-08-30 | 900 | 6,275 | 500 | 3,057 | 3,057/6,275 = 48.7% |
| 2026-09-06 | 650 | 6,925 | 345 | 3,402 | 49.1% |
| 2026-09-13 | 670 | 7,595 | 355 | 3,757 | 49.5% |
| 2026-09-20 | 690 | 8,285 | 365 | 4,122 | 49.7% |

The DRC interval bands are widest for the noisy/revised series and widen with horizon. Matching quantile cumulative CFRs remain coherent with the observed reported ratios: approximately 47.3–47.5% for the lower 90% path, 48.7–49.8% for the medians, and 51.0–59.3% for the upper 90% path. This is a reporting-count consistency check, not an infection-fatality estimate.

For Uganda, the median weekly-new count is zero for both metrics at every horizon because the frozen case series is flat after 21 June and the snapshot has no new reported death. Upper bounds remain nonzero to preserve genuine small-count/reporting uncertainty: case 90th-percentile weekly additions are 3, 6, 10, and 15; death 90th-percentile additions are 1, 2, 4, and 7. The corresponding upper cumulative paths are 23, 29, 39, 54 cases and 3, 5, 9, 16 deaths. These are broad count bands for a small contained chain, not a claim of ongoing transmission intensity or a spillover estimate.

All intervals are encoded as 25th/75th percentiles for the 50% interval and 5th/95th percentiles for the 90% interval. Cumulative quantiles are the anchor plus the running sum of the corresponding weekly-new quantiles; all outputs are non-negative integers.

## Checks

The generated CSV has the exact requested header, 32 rows total, and 16 rows per country. It has one row per country × metric × type × horizon, Sunday horizon dates, correct calendar day offsets, ascending quantiles, non-negative integer values, cumulative values at or above the anchor, cumulative arithmetic equal to anchor plus summed weekly-new values, and nondecreasing interval widths by horizon. It forecasts reported counts only; it does not forecast curve-shape change, spillover, or under-ascertainment.
'''
    path.write_text(text)


def main() -> None:
    drc = read_drc_anchor()
    uga = read_uganda_anchor()
    horizons = ["2026-08-30", "2026-09-06", "2026-09-13", "2026-09-20"]

    # Each tuple is (median, lo50, hi50, lo90, hi90) for weekly-new counts.
    drc_cases = [(900, 650, 1200, 350, 1800), (650, 350, 1000, 180, 1900),
                 (670, 330, 1050, 140, 2050), (690, 300, 1100, 100, 2200)]
    drc_deaths = [(500, 320, 700, 150, 1100), (345, 220, 650, 90, 1250),
                  (355, 210, 700, 70, 1400), (365, 200, 750, 50, 1600)]
    uga_cases = [(0, 0, 1, 0, 3), (0, 0, 2, 0, 6), (0, 0, 3, 0, 10), (0, 0, 4, 0, 15)]
    uga_deaths = [(0, 0, 0, 0, 1), (0, 0, 1, 0, 2), (0, 0, 2, 0, 4), (0, 0, 3, 0, 7)]

    anchors = {"DRC": drc, "Uganda": uga}
    rows = make_rows("DRC", drc[0], drc[1], drc[2], drc_cases, drc_deaths, horizons)
    rows += make_rows("Uganda", uga[0], uga[1], uga[2], uga_cases, uga_deaths, horizons)
    validate(rows, anchors)
    out_csv, out_md = output_path()
    with out_csv.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    write_reasoning(out_md, out_csv, drc, uga)
    print(out_csv)
    print(out_md)


if __name__ == "__main__":
    main()
