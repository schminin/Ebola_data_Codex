#!/usr/bin/env python3
"""Build and validate the 2026-07-28 BDBV neighbour-spillover forecast.

The endpoint probabilities are deliberately explicit structural priors, because
the frozen repository contains no current origin--destination travel volumes for
eight of the nine target countries.  They are not fitted incidence estimates.
"""
from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORECAST_DATE = date(2026, 7, 28)
ANCHOR_DATE = date(2026, 7, 25)
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZONS = [("+1", date(2026, 8, 2)), ("+2", date(2026, 8, 9)),
            ("+3", date(2026, 8, 16)), ("+4", date(2026, 8, 23))]

# 29-day cumulative endpoints.  The calibration is documented in the output
# rationale and has no interpretation as a fitted country-specific rate.
P29 = {
    "South Sudan": {"imported_case": 0.19, "local_transmission": 0.08},
    "Rwanda": {"imported_case": 0.16, "local_transmission": 0.07},
    "Burundi": {"imported_case": 0.11, "local_transmission": 0.05},
    "Tanzania": {"imported_case": 0.10, "local_transmission": 0.04},
    "Central African Republic": {"imported_case": 0.08, "local_transmission": 0.03},
    "Zambia": {"imported_case": 0.07, "local_transmission": 0.02},
    "Republic of the Congo": {"imported_case": 0.04, "local_transmission": 0.02},
    "Angola": {"imported_case": 0.04, "local_transmission": 0.02},
    "Kenya": {"imported_case": 0.03, "local_transmission": 0.02},
}

DRIVERS = {
    "South Sudan": "Highest endpoint: active Ariwara (Ituri) is a strategic South Sudan/Uganda border location with frequent trade and movement; active Haut-Uele expansion adds northern exposure. Repeat readiness assessment improved (counterweight).",
    "Rwanda": "High endpoint: active Beni, Butembo, Katwa and Kyondo in highly connected, border-adjacent North Kivu. Rwanda travel restrictions are a counterweight, but not evidence that informal movement stops.",
    "Burundi": "Moderate endpoint: direct DRC pathway is structural, but the recorded South Kivu episode has passed the 42-day threshold; no active adjacent target-specific corridor or flow denominator is in the repository.",
    "Tanzania": "Moderate endpoint: direct DRC/Uganda adjacency is the structural pathway, but the repository does not document active transmission adjacent to its border; repeat readiness improved (counterweight).",
    "Central African Republic": "Moderate-low endpoint: northern exposure is raised by active Haut-Uele, but no CAR-directed corridor, PoE series or target preparedness measure is present in the frozen data.",
    "Zambia": "Low endpoint: it directly borders DRC but is remote from documented active Ituri/North Kivu foci; no destination-specific movement evidence is available.",
    "Republic of the Congo": "Low endpoint: it directly borders DRC but is distant from the documented eastern/northern active foci; no directed corridor is documented.",
    "Angola": "Low endpoint: direct but remote southern/western DRC border; repeat readiness assessment improved (counterweight).",
    "Kenya": "Lowest endpoint: exposure is through Uganda only. Uganda's last confirmed case was 21 June and its transmission chain was in the 42-day countdown, while residual regional-mobility exposure remains a structural prior.",
}


def choose_path(directory: Path, stem: str, suffix: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    candidate = directory / f"{stem}{suffix}"
    n = 2
    while candidate.exists():
        candidate = directory / f"{stem}_v{n}{suffix}"
        n += 1
    return candidate


def probability(p29: float, days: int) -> float:
    """Cumulative Poisson-hazard probability by `days`, prior to rounding."""
    hazard = -math.log1p(-p29) / 29
    return 1 - math.exp(-hazard * days)


def make_rows() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    published: dict[tuple[str, str, str], float] = {}
    for country, events in P29.items():
        for event, p29 in events.items():
            for horizon, horizon_date in HORIZONS:
                days = (horizon_date - ANCHOR_DATE).days
                p = round(probability(p29, days) + 1e-12, 2)
                published[(country, event, horizon)] = p
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str(days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{p:.2f}",
                })
    # The aggregate is calculated from the unrounded country probabilities,
    # then rounded for publication. Validation below uses published values.
    for event in ("imported_case", "local_transmission"):
        for horizon, horizon_date in HORIZONS:
            days = (horizon_date - ANCHOR_DATE).days
            raw = [probability(P29[country][event], days) for country in P29]
            p = round(1 - math.prod(1 - x for x in raw) + 1e-12, 2)
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": str(days),
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{p:.2f}",
            })
    return rows


def validate(rows: list[dict[str, str]]) -> None:
    header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
              "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    assert len(rows) == 80, f"expected 80 rows, got {len(rows)}"
    assert all(list(row) == header for row in rows)
    countries = list(P29)
    for country in countries + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            series = [float(next(r["probability"] for r in rows if r["neighbour_country"] == country and r["event"] == event and r["horizon"] == h)) for h, _ in HORIZONS]
            assert all(0 <= p <= 1 for p in series)
            assert series == sorted(series), (country, event, series)
    for country in countries:
        for horizon, _ in HORIZONS:
            imported = float(next(r["probability"] for r in rows if r["neighbour_country"] == country and r["event"] == "imported_case" and r["horizon"] == horizon))
            local = float(next(r["probability"] for r in rows if r["neighbour_country"] == country and r["event"] == "local_transmission" and r["horizon"] == horizon))
            assert local <= imported, (country, horizon, local, imported)
    for event in ("imported_case", "local_transmission"):
        for horizon, _ in HORIZONS:
            individual = [float(next(r["probability"] for r in rows if r["neighbour_country"] == c and r["event"] == event and r["horizon"] == horizon)) for c in countries]
            aggregate = float(next(r["probability"] for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == horizon))
            assert max(individual) <= aggregate <= sum(individual), (event, horizon, individual, aggregate)


def markdown(csv_path: Path) -> str:
    table = "\n".join(
        f"| {country} | {P29[country]['imported_case']:.2f} | {P29[country]['local_transmission']:.2f} | {DRIVERS[country]} |"
        for country in P29
    )
    return f"""# Four-week BDBV cross-border spillover forecast

## Scope, anchor and horizons

- **Forecast issued:** {FORECAST_DATE.isoformat()} (pipeline issue time: 2026-07-28T00:25:52Z; frozen source commit `0fe099e30011f6ac1285ae08b2fdf51756523198`).
- **Affected source countries:** DRC and Uganda. They are sources only and do not occur as targets.
- **Anchor:** {ANCHOR_DATE.isoformat()}, the newest reliable affected-country numerical datum. `data/processed/DRC_numerical_data_daily.csv` records 3,200 cumulative confirmed cases and 1,405 confirmed deaths. The accompanying metadata identifies INSP SitRep 72 (25 July 2026), [INSP post](https://insp.cd/sitrep-n072-mvb_25-07-2026/) and [INSP processed source](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), both source date 2026-07-25.
- **Uganda status check:** `data/processed/uganda/numerical_data_uganda_cases.csv` and `numerical_data_uganda_metadata.json` are latest at 2026-07-21 (20 cumulative confirmations). The in-repo `data/spread-summaries/spread_summary.json`, sourced to WHO AFRO reports through 2026-07-19, records the last case on 2026-06-21 and the start of the 42-day countdown after the last discharge on 2026-07-16. The metadata does not retain a public dashboard URL, so no URL is invented.
- **Horizon week endings:** +1 2026-08-02 (8 days after anchor), +2 2026-08-09 (15), +3 2026-08-16 (22), +4 2026-08-23 (29). Sunday is used because the latest WHO AFRO weekly report represented in `data/context-summaries/screened_reports.json` is dated Sunday 2026-07-19.

## Target set

The land-neighbour union for DRC and Uganda, less the two source countries, is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya**. This is the task-supplied static-geography neighbour set. DRC and Uganda are excluded as sources; France and Germany are excluded because their reported importations/medical evacuation are not land-border neighbours.

## Evidence used

1. **Current source pressure (repository evidence).** DRC confirmations rose from 2,344 on 2026-07-18 to 3,200 on 2026-07-25 (+856 reported confirmations; this can include reporting/backlog/reclassification effects). `data/spread-summaries/spread_summary.json` documents active transmission on 25 July in five provinces/48 health zones, including active Ariwara (last confirmed case 20 July), Beni/Butembo/Katwa (25 July) and new active Haut-Uele zones. The matching context summary records contact-follow-up of 75.6% in Ituri, 83.7% in North Kivu, 64.8% in Haut-Uele and 90.9% in Tshopo on 25 July, plus insecurity and response disruption. The source reports represented in the frozen repository are INSP (25 July 2026) and WHO AFRO (19 July 2026); the traceable public INSP URL is above.
2. **Corridor evidence and realised precedent (repository evidence).** `data/context-summaries/context_summary.json` (WHO AFRO, 12 July 2026) identifies Ariwara as a strategic South Sudan/Uganda border location with frequent movement and trade. It also identifies border-adjacent mobility in North Kivu (WHO AFRO, 14 June; Africa CDC, 17 July). `data/spread-summaries/spread_summary.json` records Uganda's realised DRC importation on 15 May and a final confirmed truck-driver case on the DRC-Uganda international route (21 June). The repository PoE file records 30,500 mean weekly passengers entering Uganda through seven selected DRC-facing PoEs: `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`; its provenance is [Imperial College MRC GIDA, 18 May 2026](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/). It is incomplete and Uganda-bound, therefore used only as directional support for that corridor—not as an all-country travel denominator.
3. **Regional risk and counterweights (repository evidence).** The context summary records WHO's high risk assessment for countries sharing land borders with the affected countries (report dates 7 and 14 June), citing movement, porous borders, insecurity and expanding distribution. It also records improved repeat readiness assessments for Angola, South Sudan and Tanzania on 19 July. Uganda controls in `data/npi-summaries/npi_summary.json` include entry/exit screening, surveillance, contact tracing, restrictions and patrols (WHO AFRO/Africa CDC, latest cited 5 July); Rwanda restrictions appear in the same file. These measures reduce, but do not eliminate, observed importation/local-transmission risk.
4. **Method sources (web; no web outbreak inputs used).** [ECDC, *Estimation of the importation risk of Bundibugyo virus into the EU/EEA in June 2026* (15 June 2026)](https://www.ecdc.europa.eu/en/publications-data/estimation-importation-risk-bundibugyo-virus-eueea-june-2026) frames importation as the chance of at least one infected traveller and combines disease-state and travel-volume inputs. I retain that event framing, but do **not** transfer its EU traveller ratio because the repository lacks target-specific current traveller volumes. [WHO, *Considerations for border health and points of entry for filovirus disease outbreaks* (10 October 2024)](https://www.who.int/publications/m/item/considerations-for-border-health-and-points-of-entry-for-filovirus-disease-outbreaks) supports treating PoE/readiness measures as risk-dependent counterweights.

## Model and probability interpretation

This is a transparent semi-quantitative Poisson-hazard forecast, not a fitted gravity or mobility model. For each target and event I set an evidence-calibrated 29-day cumulative endpoint `p29`, then use `h = -ln(1-p29)/29` and `P(d) = 1-exp(-h*d)` for each horizon. `imported_case` means at least one laboratory-confirmed BDBV case detected; `local_transmission` means at least one onward generation established. Probabilities are rounded to two decimal places only for the CSV.

**Structural priors (explicit):** In the absence of country-pair volumes or target-specific surveillance denominators (except the incomplete Uganda-facing PoE snapshot), `p29` values are judgements informed by active-focus proximity, documented corridors/predecessor importation, land adjacency and documented controls. They are not incidence, observed passenger volumes, fitted rates or a claim of target-country response capacity. The executable audit script is `{Path('tmp/build_spillover_forecast.py')}`.

## Per-neighbour driver assessment

| Neighbour | +4 imported | +4 local | Evidence-based assessment / structural-prior calibration |
|---|---:|---:|---|
{table}

## Aggregate and validation

`ANY_NEIGHBOUR` is separately calculated for each event and horizon as `1 − product(1 − p_i)` from the **unrounded** neighbour probabilities and then rounded to two decimals. This uses an approximate-independence assumption solely to obtain an aggregate. Common source pressure, regional mobility and insecurity correlate risks, so the assumption is a limitation; the output still satisfies `max(p_i) ≤ ANY_NEIGHBOUR ≤ sum(p_i)` after publication rounding.

The build script asserts the exact header, 80 rows (8 per each of nine neighbours, plus 8 aggregate rows), `[0,1]` bounds, monotonic cumulative horizons, local transmission no greater than imported case, and aggregate inequalities. Output CSV: `{csv_path.relative_to(ROOT)}`.

## Leading indicators and key uncertainties

Watch: (1) confirmed onset nearer the Rwanda/Burundi/Tanzania borders; (2) new cases in Haut-Uele/Ariwara and change in cross-border alerts/PoE or informal-crossing reporting; (3) contact-follow-up completeness, diagnostic and response interruptions; and (4) target-country PoE and readiness updates. Uncertainty is substantial: recent DRC reports may include delayed confirmation/reclassification; flows are neither contemporaneous nor country-pair-complete; and the probability of an **observed** event is sensitive to target surveillance as well as infection/importation. A regional surge would also invalidate approximate independence.
"""


def main() -> None:
    rows = make_rows()
    validate(rows)
    csv_path = choose_path(ROOT / "forecasts" / "spread", f"{FORECAST_DATE.isoformat()}_full", ".csv")
    md_path = choose_path(ROOT / "reasoning", f"{FORECAST_DATE.isoformat()}_spread-forecast-full", ".md")
    header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
              "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)
    md_path.write_text(markdown(csv_path), encoding="utf-8")
    print(csv_path.relative_to(ROOT))
    print(md_path.relative_to(ROOT))
    print("validated 80 rows")


if __name__ == "__main__":
    main()
