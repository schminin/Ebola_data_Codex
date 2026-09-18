"""Build and validate the 2026-08-03 reported-count forecast.

This is deliberately a reported-data projection: five quantile-consistent
trajectory regimes (5th, 25th, 50th, 75th, 95th) are specified after reading
the frozen national time series.  Cumulative values are built, rather than
forecast independently, so every band is the anchor plus the corresponding
running weekly-new band.
"""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "forecasts" / "numbers" / "2026-08-03_full.csv"
NOTE = ROOT / "reasoning" / "2026-08-03_numbers-forecast-full.md"
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
QCOLS = ("lo90", "lo50", "median", "hi50", "hi90")

# Rows are quantile-consistent *weekly new reported counts*, ordered as
# (5th, 25th, 50th, 75th, 95th).  The q-path construction retains joint
# case/death coherence at each quantile and avoids incompatible independent
# marginal intervals.
MODELS = {
    ("DRC", "cases"): {
        "anchor": 3748, "anchor_date": "2026-08-01", "days": (8, 15, 22, 29),
        "new": ((390, 520, 630, 760, 1010), (340, 505, 650, 820, 1150),
                (310, 490, 680, 900, 1350), (280, 475, 710, 1000, 1600)),
    },
    ("DRC", "deaths"): {
        "anchor": 1657, "anchor_date": "2026-08-01", "days": (8, 15, 22, 29),
        # One-week reported-death lag: week 1 applies the current data-derived
        # ratio to the latest observed case week; later weeks apply it to the
        # preceding forecast case interval at the same trajectory quantile.
        "new": ((190, 245, 295, 360, 475), (180, 240, 290, 350, 465),
                (155, 230, 300, 375, 530), (140, 220, 315, 415, 620)),
    },
    ("Uganda", "cases"): {
        "anchor": 20, "anchor_date": "2026-07-28", "days": (12, 19, 26, 33),
        "new": ((0, 0, 0, 1, 2), (0, 0, 0, 1, 3),
                (0, 0, 0, 1, 5), (0, 0, 0, 2, 8)),
    },
    ("Uganda", "deaths"): {
        "anchor": 2, "anchor_date": "2026-07-28", "days": (12, 19, 26, 33),
        "new": ((0, 0, 0, 0, 1), (0, 0, 0, 0, 2),
                (0, 0, 0, 1, 2), (0, 0, 0, 1, 4)),
    },
}
DATES = ("2026-08-09", "2026-08-16", "2026-08-23", "2026-08-30")


def make_rows():
    rows = []
    for (country, metric), model in MODELS.items():
        running = [model["anchor"]] * 5
        for i, week in enumerate(model["new"]):
            assert list(week) == sorted(week) and min(week) >= 0
            fields = dict(zip(QCOLS, week))
            common = {
                "forecast_date": "2026-08-03", "anchor_date": model["anchor_date"],
                "days_from_anchor": model["days"][i], "country": country,
                "metric": metric, "horizon": f"+{i+1}", "horizon_date": DATES[i],
            }
            rows.append({**common, "type": "new", **fields})
            running = [a + b for a, b in zip(running, week)]
            rows.append({**common, "type": "cumulative", **dict(zip(QCOLS, running))})
    return rows


def validate(rows):
    assert [date.fromisoformat(d).weekday() for d in DATES] == [6] * 4
    assert len(rows) == 32 and set(HEADER) == set(rows[0])
    for r in rows:
        values = [int(r[x]) for x in QCOLS]
        assert min(values) >= 0 and values == sorted(values), r
    for (country, metric), model in MODELS.items():
        series = [r for r in rows if r["country"] == country and r["metric"] == metric]
        assert len(series) == 8
        cumulative = [r for r in series if r["type"] == "cumulative"]
        new = [r for r in series if r["type"] == "new"]
        for qi, col in enumerate(QCOLS):
            expected = model["anchor"]
            previous = expected
            for n, c in zip(new, cumulative):
                expected += int(n[col])
                assert int(c[col]) == expected >= previous
                previous = expected
        # Cumulative interval widths are non-decreasing across forecast weeks.
        widths50 = [int(r["hi50"]) - int(r["lo50"]) for r in cumulative]
        widths90 = [int(r["hi90"]) - int(r["lo90"]) for r in cumulative]
        assert widths50 == sorted(widths50) and widths90 == sorted(widths90)
    # Matched DRC trajectory quantiles retain a 42--47% terminal CFR.
    dc = [r for r in rows if r["country"] == "DRC" and r["metric"] == "cases" and r["type"] == "cumulative"][-1]
    dd = [r for r in rows if r["country"] == "DRC" and r["metric"] == "deaths" and r["type"] == "cumulative"][-1]
    ratios = [int(dd[q]) / int(dc[q]) for q in QCOLS]
    assert all(0.42 <= x <= 0.47 for x in ratios), ratios


def write_csv(rows):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)


def write_note():
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    NOTE.write_text("""# Reported confirmed BDBV counts: four-week forecast

**Issue date:** 2026-08-03 (frozen-source issue time: 2026-08-03T14:42:20Z)  
**Target:** national *reported confirmed* weekly-new and cumulative cases and deaths. This is not a forecast of infections, suspected/probable cases, under-ascertainment, spillover to other countries, or the underlying transmission curve.  
**Output:** `forecasts/numbers/2026-08-03_full.csv`  
**Reproducible build/audit:** `tmp/build_numbers_forecast_20260803.py` (Python standard library; deterministic quantile-trajectory construction and assertions).

## Scope and source discipline

Affected countries are **DRC** (active transmission) and **Uganda** (contained but not closed at the frozen data cut). The numerical outbreak anchors below come only from repository files, not from an internet lookup. I read the newest numerical series, all current summary families (`data/{context,spread,npi,pharma}-summaries/`), `data/web_research/`, the mobility-data README, and the 28 July reasoning note/previous forecast only as a calibration comparator.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Frozen-data basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | Final row of `data/processed/DRC_numerical_data_daily.csv`; its metadata records the 1 August INSP fallback, report 79, [web post](https://insp.cd/sitrep-n079-mve-b_01-08-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf), both dated 1 August 2026. The normal-series upstream INSP repository URLs are recorded in `DRC_numerical_data_daily_metadata.json`. |
| Uganda | 2026-07-28 | 20 | 2 | Final dated case and dashboard snapshots in `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. The metadata identifies the dashboard cut as Tuesday 28 July 2026, and `data/web_research/flexible_summary.json` records the upstream [INRB-UMIE repository](https://github.com/INRB-UMIE/BDBV2026-Data) and [dashboard](https://inrb-umie.github.io/BDBV2026-Epidemic_Dashboard/) (accessed 27 July 2026). |

`data/spread-summaries/spread_summary.json` explicitly marks DRC active through 31 July: 74 new confirmed cases across Ituri, North Kivu and Haut-Uélé, with ongoing transmission in five affected provinces. It marks Uganda as a non-closed, contained chain with no ongoing local case series; the current summary material rates Uganda's reintroduction risk high because DRC transmission persists along cross-border corridors. Medically evacuated cases in other countries are excluded.

The endpoints are the next four **Sunday** reporting week-endings after Monday 3 August: **9, 16, 23 and 30 August 2026**. Therefore `days_from_anchor` is 8/15/22/29 for DRC and 12/19/26/33 for Uganda. `+0` is each country's anchor date; cumulative outputs are anchor plus the running sum of the corresponding new-count band.

## Numerical read and projection

### DRC

The reported cumulative series reads 1,624 cases/521 deaths on 5 July; 1,963/719 on 12 July; 2,423/967 on 19 July; 3,262/1,437 on 26 July; and 3,748/1,657 on 1 August. Thus the recent weekly case increments were **+339, +460, +839, and +548 in six days** (the last is **+639 per seven days**); deaths were **+198, +248, +470, and +220 in six days** (**+257 per seven days**). The latest observed week has moderated materially from the 19--26 July reporting surge, which itself contained large daily revisions/backlogs; the 28 July prior forecast's +1 DRC case median was above the subsequently observed 1 August cumulative count, a calibration reason not to extrapolate the surge.

The DRC median weekly new cases are therefore **630, 650, 680, 710**: essentially the recent seven-day rate, rising only gently with continued geographic activity rather than assuming either exponential continuation or a turning point. The median case cumulative path is **4,378, 5,028, 5,708, 6,418**. Deaths use a deliberately lag-aware reported death/case ratio of about 45--47%, not a patient-level fatality risk: current `1,657/3,748 = 44.2%`; the 26 July--1 August reporting increment is `220/486 = 45.3%`; and the 19--26 July increment is `470/839 = 56.0%`, evidently affected by delayed death reporting. I apply 46% with a one-week reporting lag: week 1 to the latest observed case week, then each death week to the preceding forecast case week. The median death increments are **295, 290, 300, 315**, producing cumulative deaths **1,952, 2,242, 2,542, 2,857** and a terminal median ratio `2,857/6,418 = 44.5%`.

The 5th/25th/50th/75th/95th weekly trajectories are encoded in the build script as joint quantile regimes, and cumulative values are then summed within each regime. This produces the CSV's 90% (5th--95th) and 50% (25th--75th) central intervals while maintaining exact cumulative arithmetic and a matching-quantile terminal DRC reported CFR range of **42.3--45.8%**. Broadening upside reflects the spread summary's active/reintroduced zones, current surveillance incompleteness (including missing provincial indicators), resistance to referral/burial, access and IPC constraints, and high mobility; it is moderated, but not collapsed, by expanded testing, contact follow-up, isolation capacity and screening documented in the NPI/pharma summaries. The mobility README supports a qualitative cross-border-risk treatment only: its seven-PoE passenger data are static averages with unknown averaging windows, so no contemporaneous numerical mobility covariate was fitted.

### Uganda

Uganda's case series has **zero** new confirmed cases on every dated observation from 22 June through 28 July; its latest dashboard snapshot has zero admissions and zero contacts under follow-up, with 18 recoveries. There is therefore no defensible fitted domestic-growth signal: the median is zero new reported cases and deaths at every horizon. The intervals retain a zero-inflated importation/limited-cluster tail, rather than collapsing the upper bands: case new-count 75th/95th paths are **(1,1,1,2)** and **(2,3,5,8)**; death paths are **(0,0,1,1)** and **(1,2,2,4)**. At the 95th endpoint this implies 38 total reported cases and 11 deaths (29%), a limited-event tail consistent with, rather than a replacement for, the current 20/2 tally.

## External method and parameter checks

No external outbreak count was used. The only external methodological check was performed on **3 August 2026**: CDC's [branching-process analysis](https://wwwnc.cdc.gov/eid/article/21/8/15-0170_article) (published August 2015) fits negative-binomial offspring distributions and shows why an imported Ebola case can have a highly dispersed outcome even after control. This supports retaining an asymmetric Uganda upper tail and broad DRC upper uncertainty, but its $R$ and dispersion values were **not** imported because national reported-count data here cannot identify them. As a severity plausibility check, the frozen `flexible_summary.json` cites WHO's [BDBV Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), published 17 July 2026 and accessed in the repository on 27 July, reporting historical BDBV CFRs of 30% (Uganda 2007) and 50% (DRC 2012); those historical values were not used to substitute for the contemporaneous DRC ratios.

## Self-checks

The build assertions verify: exact requested header; 32 data rows and 16 per country; non-negative integer values; `lo90 <= lo50 <= median <= hi50 <= hi90`; Sunday endpoints; non-decreasing cumulative paths; exact `cumulative = anchor + sum(new)` arithmetic at every band; widening cumulative 50% and 90% widths; and matched-quantile DRC terminal CFRs in 42--47%. The output forecasts **reported confirmed counts only**, not curve-shape change, spillover, or under-ascertainment.
""")


if __name__ == "__main__":
    rows = make_rows()
    validate(rows)
    write_csv(rows)
    write_note()
    print(OUT)
    print(NOTE)
