#!/usr/bin/env python3
"""Build and validate the 2026-07-27 full turning-point forecast.

Inputs are frozen repository data only.  The explicitly elicited probability
table is kept here so the CSV, arithmetic, and reasoning document have a
reproducible provenance.
"""
from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORECAST_DATE = "2026-07-27"
OUT_DIR = ROOT / "forecasts" / "turning_points"
REASONING = ROOT / "reasoning" / f"{FORECAST_DATE}_turning-point-forecast-full.md"
DRC_FILE = ROOT / "data" / "processed" / "DRC_numerical_data_daily.csv"
UG_CASES_FILE = ROOT / "data" / "processed" / "uganda" / "numerical_data_uganda_cases.csv"
UG_VALUES_FILE = ROOT / "data" / "processed" / "uganda" / "numerical_data_uganda_numerical_values.csv"

# Regime probabilities are point-in-time endpoint classifications.  Each tuple
# is (plateau, peak_decline, reacceleration); continued is calculated as the
# complement.  Death change probabilities are constrained to be no higher than
# their cases counterpart at every country/horizon.
TABLE = {
    "DRC": {
        "cases": [(0.12, 0.06, 0.11), (0.15, 0.10, 0.13), (0.16, 0.15, 0.14), (0.16, 0.20, 0.14)],
        "deaths": [(0.11, 0.05, 0.11), (0.14, 0.07, 0.13), (0.16, 0.12, 0.14), (0.17, 0.16, 0.14)],
    },
    "Uganda": {
        "cases": [(0.02, 0.01, 0.11), (0.03, 0.01, 0.14), (0.04, 0.02, 0.16), (0.05, 0.02, 0.19)],
        "deaths": [(0.01, 0.01, 0.07), (0.02, 0.01, 0.09), (0.02, 0.01, 0.11), (0.03, 0.01, 0.13)],
    },
}
HORIZONS = [
    ("+1", "2026-08-02"),
    ("+2", "2026-08-09"),
    ("+3", "2026-08-16"),
    ("+4", "2026-08-23"),
]
ANCHORS = {
    "DRC": ("2026-07-25", {"cases": 3200, "deaths": 1405}),
    "Uganda": ("2026-07-21", {"cases": 20, "deaths": 2}),
}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def cumulative_growth(observations: dict[str, int], anchor: str, days: int) -> dict[str, float]:
    earlier = date.fromisoformat(anchor).fromordinal(date.fromisoformat(anchor).toordinal() - days).isoformat()
    start, end = observations[earlier], observations[anchor]
    r = math.log(end / start) / days
    return {
        "start": start,
        "end": end,
        "r": r,
        "doubling": math.log(2) / r,
        "rt_proxy": math.exp(14 * r),
    }


def target_path() -> Path:
    base = OUT_DIR / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = OUT_DIR / f"{FORECAST_DATE}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def make_rows() -> list[dict[str, str]]:
    rows = []
    for country in ("DRC", "Uganda"):
        anchor_date, _ = ANCHORS[country]
        for metric in ("cases", "deaths"):
            for i, (horizon, horizon_date) in enumerate(HORIZONS):
                plateau, peak, reacceleration = TABLE[country][metric][i]
                change = round(plateau + peak + reacceleration, 2)
                continued = round(1 - change, 2)
                day_lead = (date.fromisoformat(horizon_date) - date.fromisoformat(anchor_date)).days
                probabilities = {
                    "continued_trend": continued,
                    "any_substantial_change": change,
                    "plateau": plateau,
                    "peak_decline": peak,
                    "reacceleration": reacceleration,
                }
                for event in ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"):
                    rows.append({
                        "forecast_date": FORECAST_DATE,
                        "anchor_date": anchor_date,
                        "days_from_anchor": str(day_lead),
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date,
                        "probability": f"{probabilities[event]:.2f}",
                    })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80, f"expected 80 rows, got {len(rows)}"
    expected_header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"]
    assert list(rows[0]) == expected_header
    grouped: dict[tuple[str, str, str], dict[str, float]] = {}
    for row in rows:
        value = float(row["probability"])
        assert 0 <= value <= 1
        grouped.setdefault((row["country"], row["metric"], row["horizon"]), {})[row["event"]] = value
    assert len(grouped) == 16
    for key, values in grouped.items():
        assert set(values) == {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}, key
        assert abs(values["continued_trend"] + values["any_substantial_change"] - 1) <= 0.01, key
        assert abs(values["any_substantial_change"] - values["plateau"] - values["peak_decline"] - values["reacceleration"]) <= 0.01, key
    for country in ("DRC", "Uganda"):
        for horizon, _ in HORIZONS:
            c = grouped[(country, "cases", horizon)]["any_substantial_change"]
            d = grouped[(country, "deaths", horizon)]["any_substantial_change"]
            assert d <= c, (country, horizon, d, c)
    for country in ("DRC", "Uganda"):
        assert sum(1 for row in rows if row["country"] == country) == 40


def write_reasoning(output_csv: Path, drc_rows: list[dict[str, str]], ug_cases: list[dict[str, str]], ug_values: list[dict[str, str]]) -> None:
    drc_cases = {r["date"]: int(r["national_cumulative_confirmed_cases"]) for r in drc_rows if r["national_cumulative_confirmed_cases"]}
    drc_deaths = {r["date"]: int(r["national_cumulative_confirmed_deaths"]) for r in drc_rows if r["national_cumulative_confirmed_deaths"]}
    case7 = cumulative_growth(drc_cases, "2026-07-25", 7)
    case14 = cumulative_growth(drc_cases, "2026-07-25", 14)
    death7 = cumulative_growth(drc_deaths, "2026-07-25", 7)
    death14 = cumulative_growth(drc_deaths, "2026-07-25", 14)

    # The 28 June values are midpoint interpolation of the two adjacent source
    # reports. They are used only for the diagnostic weekly comparison, not for
    # the anchor or probability output.
    weekly_cases = [240.0, 255.5, 320.5, 339.0, 460.0, 906.5]
    weekly_deaths = [75.0, 112.5, 141.5, 198.0, 248.0, 511.0]
    case_ratios = [weekly_cases[i] / weekly_cases[i - 1] for i in range(1, len(weekly_cases))]
    death_ratios = [weekly_deaths[i] / weekly_deaths[i - 1] for i in range(1, len(weekly_deaths))]

    text = f"""# Turning-point forecast — 2026-07-27 (Full, online)

## Scope and forecast frame

- **Forecast date / frozen issue time:** 2026-07-27; 2026-07-27T21:22:44Z. This is a forecast of the probability that the **reported curve's shape** changes by each endpoint, not a forecast of case/death counts, true incidence, under-ascertainment, or spillover.
- **Countries assessed:** DRC and Uganda. The newest `data/spread-summaries/spread_summary.json` marks DRC active through 25 July (five provinces/48 health zones). Uganda is **silent, not ended**: last confirmed case 21 June, last patient discharged 16 July, and the 42-day countdown had begun. It is retained because a contained-but-not-formally-closed chain counts. Individual previously imported/recovered episodes in ended/silent subnational DRC zones are not separate country forecasts.
- **Week ending convention:** Sunday. The newest WHO/AfroWHO situation-report date visible in the context summaries is Sunday 2026-07-19 (with DRC INSP updates through 25 July); therefore the four next Sundays on/after issue date are 02, 09, 16 and 23 August. Horizons are endpoint snapshots relative to the current trajectory, rather than cumulative probabilities of having changed by then.
- **Anchors:** DRC uses the latest INSP-derived national reported cumulative series, 25 July: **3,200 confirmed cases; 1,405 confirmed deaths**. Uganda uses the 21 July dashboard snapshot: **20 confirmed cases; 2 deaths**, with no active contacts or admissions, 18 recoveries, 15 imported and 5 local cases. Sources: [`DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), its metadata (latest raw INRB/INSP series URL: https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv; accessed 2026-07-17), and [`uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) plus [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) (dashboard as of 2026-07-21). No prior `reasoning/2026-07-27_turning-point-forecast-full.md` was mounted.

## Method

The diagnostic read combines recent calendar-week increments, log growth from reported cumulative totals, and an intentionally rough 14-day-generation-time reproduction proxy, `exp(14r)`. This is a **growth-rate proxy**, not a fitted or nowcast Rt: the instantaneous-R framework estimates Rt from incidence and an infectivity/generation-time distribution, and cannot remove reporting-delay bias from this cumulative report series ([Cori et al., 2013](https://pubmed.ncbi.nlm.nih.gov/24043437/); [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3816335/)). Mapping growth to reproduction depends on the generation-interval distribution ([Wallinga & Lipsitch, 2007](https://pubmed.ncbi.nlm.nih.gov/17476782/)); the 14-day proxy is the task's specified approximation. Deaths are interpreted as lagging cases by roughly 1–3 weeks, as required.

For every country/metric/horizon, the mutually exclusive endpoint regimes are `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`; `any_substantial_change` is their latter-three sum. Probabilities are judgementally calibrated from the data plus the forces below, remain interior, and are not forced to be monotone across endpoints. Script: [`tmp/build_turning_point_forecast.py`](../tmp/build_turning_point_forecast.py).

## Recent reported dynamics and anchors

### DRC — cases

Anchor: **3,200 cumulative confirmed cases, 25 July**. Published Sunday-to-Sunday case increments were 240 (14–21 Jun), about 256 (21–28 Jun), about 321 (28 Jun–5 Jul), 339 (5–12 Jul), and 460 (12–19 Jul); the latest 19–25 Jul interval added 777 in six days, equivalent to about 907/week. The associated week-on-week ratios are {', '.join(f'{x:.2f}' for x in case_ratios)}. The 28 June estimates are midpoint interpolations from reports on 27 and 29 June; the final interval is calendarized, so neither is treated as an exact onset curve.

Seven-day cumulative growth was {case7['start']}→{case7['end']}: `r=ln(3200/2344)/7={case7['r']:.4f}/day`, doubling time {case7['doubling']:.1f} days, proxy `R={case7['rt_proxy']:.2f}`. Fourteen-day growth was {case14['start']}→{case14['end']}: `r={case14['r']:.4f}/day`, doubling {case14['doubling']:.1f} days, proxy `R={case14['rt_proxy']:.2f}`. Read: **accelerating reported growth**, although the precise newest acceleration is uncertain.

### DRC — deaths

Anchor: **1,405 cumulative confirmed deaths, 25 July**. Corresponding increments were 75, about 113, about 142, 198, 248, then 438 in six days (about 511/week), with ratios {', '.join(f'{x:.2f}' for x in death_ratios)}. Seven-day cumulative growth was {death7['start']}→{death7['end']}: `r={death7['r']:.4f}/day`, doubling {death7['doubling']:.1f} days, proxy `R={death7['rt_proxy']:.2f}`; 14-day growth was {death14['start']}→{death14['end']}: `r={death14['r']:.4f}/day`, doubling {death14['doubling']:.1f} days, proxy `R={death14['rt_proxy']:.2f}`. Read: **accelerating reported deaths**, but not a valid independent measure of contemporaneous transmission because of the case-to-death lag and death ascertainment/backfill.

### Uganda — cases and deaths

Anchor: **20 cumulative confirmed cases and 2 deaths, 21 July**. The processed case series shows its sole post-5-June case on 21 June and zero daily new cases from 22 June through 21 July; the latest values snapshot records zero active contacts and admissions, with 18 recoveries. Thus the reported case curve is **quiescent/contained**, not merely slowly declining; a current r, doubling time, and Rt proxy would be uninformative at zero incidence. The processed deaths snapshot has 2 cumulative deaths but no daily death series, so it supports a quiescent death read but not a separate recent death-growth calculation. The appropriate substantial endpoint change for either metric is consequently reacceleration; it is lower for deaths at a matched horizon owing to lag.

## Evidence and confounders used to balance probabilities

### DRC

**Upward/continued-growth forces.** The newest source summaries (INSP, report dated 25 July) record active cases across five provinces/48 health zones, contact follow-up below target (75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo), inadequate local diagnostic capacity and data integration, recurrent insecurity, resistance to post-mortem swabbing/safe burial, poor triage/IPC readiness (175/1,170 facilities functional), and treatment capacity pressure (121.3% occupancy North Kivu; 75.1% Ituri). Payment disruption/strikes also paralysed some activities. These raise the probabilities of `continued_trend` and genuine `reacceleration`. They are summarized in [`context_summary.json`](../data/context-summaries/context_summary.json), [`spread_summary.json`](../data/spread-summaries/spread_summary.json), and [`effectiveness_summary.json`](../data/web_research/effectiveness_summary.json); underlying linked sources include INSP 25 July 2026; WHO Afro 19 July 2026; and Associated Press 23/25 July 2026 (URLs are retained in those repository summaries).

**Downward/plateau forces.** Active case finding, isolation, diagnostic decentralization, IPC/RCCE, traveller screening, and 22 treatment/care facilities with about 841 beds were all operating by 19–25 July; Rwampara had 100 operational beds and prophylaxis/vaccine trials were ongoing. These make a four-week plateau or peak/decline plausible, especially if response continuity improves. Evidence is in [`npi_summary.json`](../data/npi-summaries/npi_summary.json) and [`pharma_summary.json`](../data/pharma-summaries/pharma_summary.json), sourced chiefly to INSP/WHO/Africa CDC reports dated 19–26 July 2026.

**Reporting artifact guardrail.** The 22 July increase alone was 369 cases and 236 deaths. It could represent true deterioration, but it coincides with a documented reporting environment in which current data are provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation, delayed results, weak data integration, and harmonization; the latest epidemiological week was previously incomplete. It is therefore *not* treated as conclusive biological reacceleration. This is why `reacceleration` is materially below `continued_trend` despite the recent step, and why an apparent late-July turn should be regarded as likely at least partly a reporting artifact until onset-date and backfill data corroborate it.

### Uganda

**Containment forces.** The latest processed dashboard values show no active contacts/admissions and no reported case for 30 days after 21 June; the in-repo effectiveness summary reports discharge of the last confirmed patient and launch of the 42-day countdown on 16 July, attributing rapid control to pre-established facilities, trained teams, and supplies (The Guardian, 16 July 2026 URL recorded in [`effectiveness_summary.json`](../data/web_research/effectiveness_summary.json)). These dominate `continued_trend` (continued quiescence).

**Reintroduction forces.** The spread/context summaries preserve WHO's 19 July assessment of **high** Ugandan reintroduction risk while DRC transmission persists, with frequent truck traffic and possible informal crossings. This supports a non-trivial, rising-with-lead reacceleration probability but does not evidence an active Uganda chain. The Uganda probabilities deliberately remain below one because endpoint snapshots can revert and because importation need not establish sustained transmission.

## Endpoint probability interpretation and leading indicators

DRC's modal endpoint remains continued rapid reported growth at each horizon, with `any_substantial_change` rising from 0.29 to 0.50 for cases and 0.27 to 0.47 for deaths; by +4, a plateau/peak response has more support than a further marked acceleration, but neither exceeds continued growth alone. Uganda's modal endpoint is continued quiescence: any substantial reported-curve change is 0.14, 0.18, 0.22, and 0.26 for cases, dominated by reacceleration; deaths are 0.09, 0.12, 0.14, and 0.17, always no higher than cases.

The most decision-relevant updates would be: (1) onset-date incidence and the share of the 22 July jump that is backlog/reclassification; (2) weekly contact follow-up, safe-burial and treatment-facility access/occupancy by zone; (3) whether strikes, insecurity, and laboratory delays improve or worsen; (4) DRC geographic spread into new connected zones; and (5) Uganda border alerts, contacts and confirmed local transmission. Key uncertainties are under-ascertainment, right truncation/backfill, incomplete death timing, and the lack of a daily Uganda death series. These probabilities classify a **net curve-shape regime at each horizon**—they are not count forecasts and do not quantify spillover or hidden infections.

## Validation

The build script checks: exact header; 80 total rows and 40 per country; five rows for every country × metric × horizon; all values in [0,1] at two decimals; `continued_trend + any_substantial_change = 1`; `any_substantial_change = plateau + peak_decline + reacceleration` (tolerance 0.01); and death any-change probability no greater than the corresponding case probability. Output: `{output_csv.relative_to(ROOT)}`.
"""
    REASONING.write_text(text, encoding="utf-8")


def main() -> None:
    drc_rows = read_csv(DRC_FILE)
    ug_cases = read_csv(UG_CASES_FILE)
    ug_values = read_csv(UG_VALUES_FILE)
    assert drc_rows[-1]["date"] == "2026-07-25"
    assert drc_rows[-1]["national_cumulative_confirmed_cases"] == "3200"
    assert drc_rows[-1]["national_cumulative_confirmed_deaths"] == "1405"
    assert ug_cases[-1]["date"] == "2026-07-21" and ug_cases[-1]["cumulative_confirmed_cases"] == "20"
    assert ug_values[-1]["cumulative_deaths"] == "2"
    rows = make_rows()
    validate(rows)
    output = target_path()
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    write_reasoning(output, drc_rows, ug_cases, ug_values)
    print(output.relative_to(ROOT))
    print(REASONING.relative_to(ROOT))
    print("validated: 80 rows; 40 rows/country; coherence and death<=case checks passed")


if __name__ == "__main__":
    main()
