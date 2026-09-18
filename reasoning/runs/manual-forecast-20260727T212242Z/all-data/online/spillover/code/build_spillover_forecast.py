from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path


FORECAST_DATE = date(2026, 7, 27)
ANCHOR_DATE = date(2026, 7, 25)
SOURCES = "DRC;Uganda"

# Four-week (29 days after the anchor) endpoints. These are evidence-calibrated
# structural priors, not observed rates: current destination-specific movement
# denominators are unavailable except at Uganda-facing PoEs.
ENDPOINTS = {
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

HORIZONS = [
    ("+1", date(2026, 8, 2)),
    ("+2", date(2026, 8, 9)),
    ("+3", date(2026, 8, 16)),
    ("+4", date(2026, 8, 23)),
]


def probability_at(endpoint: float, days: int) -> float:
    """Constant-hazard cumulative probability, anchored to a 29-day endpoint."""
    hazard = -math.log1p(-endpoint) / 29
    return 1 - math.exp(-hazard * days)


def rounded_probability(endpoint: float, days: int) -> float:
    # All chosen endpoints keep every displayed value interior at two decimals.
    return round(probability_at(endpoint, days) + 1e-12, 2)


def main() -> None:
    rows: list[dict[str, str]] = []
    displayed: dict[tuple[str, str, str], float] = {}
    countries = list(ENDPOINTS)

    for country in countries:
        for event in ("imported_case", "local_transmission"):
            for horizon, horizon_date in HORIZONS:
                days = (horizon_date - ANCHOR_DATE).days
                p = rounded_probability(ENDPOINTS[country][event], days)
                displayed[(country, event, horizon)] = p
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": ANCHOR_DATE.isoformat(),
                        "days_from_anchor": str(days),
                        "source_countries": SOURCES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{p:.2f}",
                    }
                )

    # Regional aggregate: approximate independence only for aggregation. Shared
    # source conditions mean this is an approximation, not a claim of independence.
    for event in ("imported_case", "local_transmission"):
        for horizon, horizon_date in HORIZONS:
            days = (horizon_date - ANCHOR_DATE).days
            p_any = 1 - math.prod(1 - displayed[(c, event, horizon)] for c in countries)
            p_any = round(p_any + 1e-12, 2)
            rows.append(
                {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str(days),
                    "source_countries": SOURCES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{p_any:.2f}",
                }
            )

    # Contract and coherence checks on the values that will actually be published.
    assert len(rows) == 80
    assert all(0 <= float(r["probability"]) <= 1 for r in rows)
    for country in countries:
        for event in ("imported_case", "local_transmission"):
            values = [displayed[(country, event, h)] for h, _ in HORIZONS]
            assert values == sorted(values)
        for horizon, _ in HORIZONS:
            assert displayed[(country, "local_transmission", horizon)] <= displayed[(country, "imported_case", horizon)]
    for event in ("imported_case", "local_transmission"):
        for horizon, _ in HORIZONS:
            vals = [displayed[(c, event, horizon)] for c in countries]
            aggregate = next(float(r["probability"]) for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == horizon)
            assert max(vals) <= aggregate <= sum(vals)

    root = Path(__file__).resolve().parents[1]
    csv_path = root / "forecasts/spread/2026-07-27_full.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    report = root / "reasoning/2026-07-27_spread-forecast-full.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("""# Four-week BDBV cross-border spillover forecast

## Scope and time frame

- **Forecast issued:** 2026-07-27 (pipeline issue time 2026-07-27T21:22:44Z).
- **Affected source countries:** DRC and Uganda. These are sources only and do not occur as target rows.
- **Anchor:** 2026-07-25, the newest reliable affected-country numerical datum: DRC cumulative confirmed cases 3,200 and confirmed deaths 1,405 in `data/processed/DRC_numerical_data_daily.csv`. The DRC metadata links this datum to INSP SitRep 72, 25 July 2026: https://insp.cd/sitrep-n072-mvb_25-07-2026/ (source date 2026-07-25).
- **Uganda status:** the newest Uganda dashboard series is dated 2026-07-21 (`data/processed/uganda/numerical_data_uganda_cases.csv` and metadata), with 20 cumulative confirmed cases and no new case after 2026-06-21. The qualitative source records that the final patient was discharged on 16 July and Uganda was in the 42-day countdown on 19 July (`data/spread-summaries/spread_summary.json`, sourced to WHO AFRO and Africa CDC).
- **Weekly horizons:** +1 2026-08-02 (8 days after anchor), +2 2026-08-09 (15), +3 2026-08-16 (22), +4 2026-08-23 (29). Sunday is used because the newest WHO AFRO weekly situation-report sequence in `data/context-summaries/` includes reports dated Sunday 2026-07-19; it is therefore the reporting-week end used here.

## Target set

The land-neighbour union for DRC and Uganda, less the two affected source countries, is: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya**. France and Germany (medical-evacuation/importation observations) are excluded because they are not land neighbours; DRC and Uganda are excluded because they are sources, not forecast targets. This is static border geography supplied by the task; it is not an epidemiological inference.

## Evidence used

1. **Current source pressure.** The DRC series rose from 2,344 confirmed cases on 18 July to 3,200 on 25 July (an increase of 856 reported confirmations; reporting/backlog effects are possible). The spread summary, from INSP/WHO AFRO/Africa CDC reports dated through 25 July, records active transmission in Ituri and North Kivu, active/new Wamba in Haut-Uélé, five affected provinces and 48 health zones. It also notes DRC contact-follow-up coverage of 75.6% in Ituri, 83.7% in North Kivu, 64.8% in Haut-Uélé and 90.9% in Tshopo on 25 July (`data/context-summaries/context_summary.json`). Treatment capacity is a partial counterweight: 22 operational treatment/care facilities with about 841 beds were reported on 19 July and Rwampara had 100 beds operational on 25 July (`data/pharma-summaries/pharma_summary.json`); however, the context summary records 121.3% bed occupancy in North Kivu on 25 July and continuing operational disruption.
2. **Connectivity and precedent.** The same context summary reports highly mobile mining and trade activity along the Mongbwalu–Bunia–Nizi–Fataki corridor towards Uganda, border-adjacent mobility in North Kivu, and frequent trucking/informal crossings on the eastern DRC–Uganda corridor. Uganda had a realised DRC importation on 15 May; its latest case was a truck driver on the DRC–Uganda international route (spread summary). The repository's PoE dataset records 30,500 mean weekly passengers entering Uganda through seven selected DRC-facing PoEs, but explicitly warns that it is incomplete, Uganda-bound, and not an exit-flow denominator; it is used only as directional evidence, not applied to other borders. Sources: `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` and README, source report Imperial College London, 18 May 2026, https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/.
3. **Risk and response.** WHO AFRO source summaries assess countries sharing land borders with DRC/Uganda as high risk because of intense cross-border movement, porous borders, insecurity and expanding distribution; the official WHO risk assessment is also available at https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607 (13 June 2026). Uganda’s screening, contact tracing and transport restrictions are evidence of countervailing control, while the same reports show heterogeneity: Rwanda imposed restrictions; repeat preparedness assessments found significant improvement in Angola, South Sudan and Tanzania by 19 July. No comparable target-specific flow/PoE data were present for the other borders.
4. **Methods brought from the web (not outbreak inputs).** ECDC's *Estimation of the importation risk of Bundibugyo virus into the EU/EEA in June 2026* (15 June 2026; https://www.ecdc.europa.eu/en/publications-data/estimation-importation-risk-bundibugyo-virus-eueea-june-2026; PDF https://www.ecdc.europa.eu/sites/default/files/documents/estimation-importation-risk-bundibugyo.pdf) uses a disease-stage model plus traveller volumes and treats importation as at least one exposed/infectious traveller. Its reference estimate is about one importation per 24,000 travellers from Ituri/North Kivu, but that denominator is not transferred here because the required destination-specific travel volumes are absent. WHO's 2024 PoE guidance says that border measures should be risk-assessed and regularly reviewed: https://www.who.int/publications/m/item/considerations-for-border-health-and-points-of-entry-for-filovirus-disease-outbreaks.

## Model and interpretation

The model follows the ECDC importation framing but is deliberately a **semi-quantitative Poisson-hazard forecast**, not a fitted mobility model. For each country/event, I set an evidence-calibrated 29-day endpoint probability `p29`, then converted it to each horizon using `h = -ln(1-p29)/29` and `P(d) = 1-exp(-h*d)`. Values are rounded to two decimals only after calculation. `imported_case` is the chance of at least one laboratory-confirmed BDBV case being detected; `local_transmission` is the chance of at least one onward generation being established and is constrained to be no larger.

**Structural priors, explicitly labelled:** the country-level 29-day endpoints encode proximity of *active* eastern/northern DRC transmission, known corridor evidence, border adjacency and source-country trajectory where the repository has no country-pair denominator. They are not reported incidence, passenger counts, border volumes or estimates of a target country’s response capacity. This prevents the Uganda-only PoE counts from being misrepresented as movement to every neighbour. The exact endpoints are in `tmp/build_spillover_forecast.py` and are fully reproducible.

## Per-neighbour driver assessment

| Neighbour | +4 imported | +4 local | Main drivers and counterweights |
|---|---:|---:|---|
| South Sudan | 0.19 | 0.08 | Highest: Ariwara is explicitly described as a strategic South Sudan/Uganda border location with frequent trade/movement; northern/eastern expansion includes active Haut-Uélé. Improved repeat readiness assessment is a counterweight. |
| Rwanda | 0.16 | 0.07 | High: active North Kivu is border-adjacent and highly connected; Rwanda had travel restrictions. The restriction is a counterweight, not evidence that informal movement is absent. |
| Burundi | 0.11 | 0.05 | Moderate: direct DRC border is the structural pathway, but the recorded South Kivu episode was ended, so no named active adjacent corridor supports a higher estimate. |
| Tanzania | 0.10 | 0.04 | Moderate: direct DRC/Uganda adjacency is the structural pathway; active DRC transmission is not documented near its border. Improved readiness is a counterweight. |
| Central African Republic | 0.08 | 0.03 | Moderate-low: northern geographic exposure is raised by Haut-Uélé expansion, but no repository-documented CAR corridor or target flow volume is available. |
| Zambia | 0.07 | 0.02 | Low: direct DRC border but geographically remote from the documented active Ituri/North Kivu epicentres; no destination-specific flow evidence. |
| Republic of the Congo | 0.04 | 0.02 | Low: it borders DRC, but the currently active documented transmission is eastern/northern, distant from the western border; no directed corridor evidence. |
| Angola | 0.04 | 0.02 | Low: direct but remote southern/western DRC border; repeat readiness assessment improved. |
| Kenya | 0.03 | 0.02 | Lowest: exposure is via Uganda only; Uganda had no new case after 21 June and was in countdown, although it remains an affected source and regional mobility is a residual structural pathway. |

## Aggregate and checks

`ANY_NEIGHBOUR` is computed separately for each event/horizon as `1 - product(1-p_i)` using the **published univariate neighbour probabilities**. It uses approximate independence solely to obtain an aggregate; common DRC source pressure, insecurity and shared mobility mean the events are correlated, so this is a simplification. The script asserts: 80 rows (eight per each of nine neighbours plus eight aggregate rows), exact header/order, probability bounds, monotonic cumulative horizons, local ≤ imported, and `max(p_i) ≤ ANY_NEIGHBOUR ≤ sum(p_i)`.

## Leading indicators and uncertainty

Watch confirmed onset nearer the Rwanda/Burundi/Tanzania borders; additional cases in Haut-Uélé/Ariwara; weekly PoE volumes and informal-crossing reports; timeliness/completeness of contact follow-up; cross-border alerts; and restoration or further disruption of response work. Key uncertainty is large: reported DRC increases include backlog/reclassification; no current country-pair flows exist except incomplete Uganda-facing PoEs; target-country preparedness is only partly documented; and a regional surge would violate the aggregate’s approximate-independence assumption. These are probabilities of *observed* events, so surveillance changes can alter observations without changing underlying infections.
""")

    print(csv_path)
    print(report)
    for event in ("imported_case", "local_transmission"):
        values = []
        for horizon, _ in HORIZONS:
            aggregate = next(r["probability"] for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == horizon)
            values.append(aggregate)
        print(event, ",".join(values))


if __name__ == "__main__":
    main()
