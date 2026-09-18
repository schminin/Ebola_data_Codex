from __future__ import annotations

import csv
import json
import math
from datetime import date, timedelta
from pathlib import Path


FORECAST_DATE = date(2026, 8, 12)
ANCHOR_DATE = date(2026, 8, 10)
SOURCE_COUNTRIES = "DRC;Uganda"
NEIGHBOURS = [
    "Republic of the Congo",
    "Central African Republic",
    "South Sudan",
    "Rwanda",
    "Burundi",
    "Tanzania",
    "Zambia",
    "Angola",
    "Kenya",
]

# Cumulative probabilities at Sunday week-endings +1 through +4.  These are
# transparent expert-elicited values on a 0.01 grid, calibrated against the
# prior repository forecast and updated for the frozen 2026-08-10 anchor.
P = {
    "Republic of the Congo": {
        "imported_case": [0.01, 0.02, 0.03, 0.04],
        "local_transmission": [0.01, 0.01, 0.02, 0.02],
    },
    "Central African Republic": {
        "imported_case": [0.02, 0.04, 0.06, 0.09],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
    "South Sudan": {
        "imported_case": [0.05, 0.10, 0.16, 0.22],
        "local_transmission": [0.02, 0.04, 0.07, 0.10],
    },
    "Rwanda": {
        "imported_case": [0.04, 0.08, 0.12, 0.15],
        "local_transmission": [0.01, 0.03, 0.05, 0.07],
    },
    "Burundi": {
        "imported_case": [0.02, 0.03, 0.04, 0.06],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
    "Tanzania": {
        "imported_case": [0.02, 0.04, 0.05, 0.07],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
    "Zambia": {
        "imported_case": [0.01, 0.02, 0.03, 0.04],
        "local_transmission": [0.01, 0.01, 0.02, 0.02],
    },
    "Angola": {
        "imported_case": [0.01, 0.02, 0.03, 0.04],
        "local_transmission": [0.01, 0.01, 0.02, 0.02],
    },
    "Kenya": {
        "imported_case": [0.01, 0.02, 0.03, 0.05],
        "local_transmission": [0.01, 0.01, 0.02, 0.03],
    },
}


def sunday_horizons():
    d = FORECAST_DATE
    while d.weekday() != 6:
        d += timedelta(days=1)
    return [d + timedelta(days=7 * i) for i in range(4)]


def aggregate(event: str, k: int) -> float:
    return 1.0 - math.prod(1.0 - P[n][event][k] for n in NEIGHBOURS)


def validate(rows):
    assert len(rows) == (len(NEIGHBOURS) + 1) * 2 * 4
    expected = {
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    }
    assert set(rows[0]) == expected
    vals = {}
    for r in rows:
        p = float(r["probability"])
        assert 0.0 <= p <= 1.0
        vals[(r["neighbour_country"], r["event"], r["horizon"])] = p
    for n in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for e in ("imported_case", "local_transmission"):
            seq = [vals[(n, e, f"+{k}")] for k in range(1, 5)]
            assert seq == sorted(seq), (n, e, seq)
        for k in range(1, 5):
            assert vals[(n, "local_transmission", f"+{k}")] <= vals[(n, "imported_case", f"+{k}")]
    for e in ("imported_case", "local_transmission"):
        for k in range(1, 5):
            ps = [vals[(n, e, f"+{k}")] for n in NEIGHBOURS]
            a = vals[("ANY_NEIGHBOUR", e, f"+{k}")]
            assert max(ps) <= a <= sum(ps) + 1e-12, (e, k, a, ps)


def render_reasoning(csv_path: Path, horizons, aggregate_values):
    horizon_lines = "\n".join(
        f"- +{i}: {d.isoformat()} ({(d - ANCHOR_DATE).days} days from anchor)"
        for i, d in enumerate(horizons, 1)
    )
    driver_rows = [
        ("Republic of the Congo", "Low structural prior: land-border adjacency to western DRC, but the frozen summaries place the active geographic expansion in eastern/northeastern DRC rather than near this border. Regional mobility and incomplete alerting keep a small residual risk.", P["Republic of the Congo"]["imported_case"][-1]),
        ("Central African Republic", "Moderate-low structural prior: direct adjacency to the DRC and a possible connection to the expanding Haut-Uele area, but no target-specific importation precedent or active border-zone signal is documented in the frozen summaries. This is higher than the western DRC targets because of the northeastern geographic extension, but remains connectivity-uncertain.", P["Central African Republic"]["imported_case"][-1]),
        ("South Sudan", "Highest evidence-supported risk. WHO identifies South Sudan as high risk because the Ariwara–Aru–Mahagi mobility corridor links the DRC outbreak through Uganda's West Nile region to Eastern Equatoria; the summary also records sustained cross-border movement, porous crossings and artisanal-mining/displacement mobility. Counterweights are intensified surveillance, cross-border coordination and a repeat readiness assessment, so local establishment remains below importation.", P["South Sudan"]["imported_case"][-1]),
        ("Rwanda", "High structural/connectivity prior: Rwanda directly borders the DRC's Kivu area, which is included in the affected-country transmission footprint, and the region has dense cross-border movement. The frozen summaries do not document a current Rwanda-specific spillover signal; therefore the value is below South Sudan and should be read as an adjacency-and-connectivity prior moderated by preparedness and point-of-entry controls.", P["Rwanda"]["imported_case"][-1]),
        ("Burundi", "Moderate structural prior: direct DRC adjacency and regional movement links, including the Kivu corridor, but less direct evidence of current transmission at the Burundi-facing border than for the Uganda/South Sudan corridor. Strengthened regional border screening is a counterweight.", P["Burundi"]["imported_case"][-1]),
        ("Tanzania", "Moderate-low structural prior: Tanzania borders Uganda and the DRC's eastern/southern lake region, creating regional connectivity, but the current frozen evidence concentrates active border-area concern on Mahagi, Aru and Ariwara. WHO records Tanzania among countries receiving repeat readiness assessment, which lowers local-transmission risk relative to importation.", P["Tanzania"]["imported_case"][-1]),
        ("Zambia", "Low structural prior: land-border adjacency to the DRC but substantial distance from the active Ituri/Kivu/Haut-Uele border corridors in the frozen evidence. No Zambia-specific importation precedent is recorded; regional screening and preparedness provide countervailing protection.", P["Zambia"]["imported_case"][-1]),
        ("Angola", "Low structural prior: land-border adjacency to the DRC but no current target-specific signal in the frozen summaries and greater distance from the active northeastern/eastern transmission corridors. WHO records Angola among countries with repeat readiness assessment, a countervailing control factor.", P["Angola"]["imported_case"][-1]),
        ("Kenya", "Low structural prior with indirect connectivity through Uganda and South Sudan rather than a direct DRC outbreak corridor. WHO records preparedness assessment of designated isolation units and guidance in Kenya; the absence of a current Kenya-specific signal keeps the estimate low.", P["Kenya"]["imported_case"][-1]),
    ]
    driver_table = "\n".join(f"| {n} | {d} | {p:.2f} |" for n, d, p in driver_rows)
    agg_table = "\n".join(
        f"| +{i} | {aggregate_values['imported_case'][i-1]:.2f} | {aggregate_values['local_transmission'][i-1]:.2f} |"
        for i in range(1, 5)
    )
    return f"""# BDBV cross-border spillover forecast ({FORECAST_DATE.isoformat()})

This is a non-actionable, population-level forecast of observing an officially confirmed Bundibugyo virus (BDBV) event in a neighbouring country. It forecasts neighbours only: DRC and Uganda are source countries and never appear as `neighbour_country` rows.

## Forecast frame

- Forecast date: **{FORECAST_DATE.isoformat()}** (current UTC run date).
- Anchor date: **{ANCHOR_DATE.isoformat()}**, the latest reliable affected-country numerical date available in the frozen repository. DRC's numerical series runs through 2026-08-10; Uganda's frozen series runs through 2026-07-28.
- Source countries: `{SOURCE_COUNTRIES}`.
- Week-ending convention: the next Sunday week-endings after the forecast date.

{horizon_lines}

The `days_from_anchor` field is the calendar difference from 2026-08-10 to each horizon date. Probabilities are cumulative by horizon. `imported_case` means at least one officially confirmed BDBV case detected in the target country by the horizon; `local_transmission` means sustained local transmission (at least one onward generation beyond an imported case) established by the horizon.

## Evidence used

Outbreak counts and anchor dates were taken from the frozen repository files, not reconstructed from the web:

1. [DRC daily numerical series](https://github.com/INRB-UMIE/BDBV2026-Data/blob/59a55cc42b97df638d8a414001e7f8b1fd45199b/data/processed/DRC_numerical_data_daily.csv), local path `data/processed/DRC_numerical_data_daily.csv`, latest row dated 2026-08-10. Its metadata also records the [INSP report page](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/) dated 2026-08-07 and the [INSP PDF](https://insp.cd/wp-content/uploads/2026/08/SITREP_MVEBDB_085_070826_TK-2.pdf).
2. [Uganda frozen numerical series and metadata](https://github.com/INRB-UMIE/BDBV2026-Data/tree/59a55cc42b97df638d8a414001e7f8b1fd45199b/data/processed/uganda), local paths `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, series end date 2026-07-28.
3. [Frozen context summaries](https://github.com/INRB-UMIE/BDBV2026-Data/tree/59a55cc42b97df638d8a414001e7f8b1fd45199b/data/context-summaries), local `data/context-summaries/context_summary.json`, screened through 2026-08-12. Relevant dated findings include: active border-area transmission near Uganda in Mahagi/Aru/Ariwara (INSP/Africa CDC/WHO, 2026-07-12 through 2026-08-07); the Ariwara–Aru–Mahagi corridor toward Uganda's West Nile region and Eastern Equatoria (WHO, 2026-07-26); sustained cross-border mobility, artisanal-mining and displacement corridors with porous/uncontrolled crossings (INSP/WHO/Africa CDC, 2026-06-21 through 2026-08-07); and readiness work in South Sudan, Tanzania, Angola and Kenya (WHO, 2026-07-12 through 2026-07-26).
4. [Frozen spread summaries](https://github.com/INRB-UMIE/BDBV2026-Data/tree/59a55cc42b97df638d8a414001e7f8b1fd45199b/data/spread-summaries), local `data/spread-summaries/spread_summary.json`, screened through 2026-08-12. It records Uganda's prior route-linked importation precedent (WHO/Africa CDC, 2026-06-21 through 2026-07-28), Uganda's declaration that its outbreak was over on 2026-07-28, and continued high reintroduction risk from eastern DRC corridors (WHO/Africa CDC, 2026-07-26 through 2026-08-07).
5. Prior calibration only: `prior_forecasts/spread/2026-08-03_full.csv`; not copied as current output.

## Neighbour set

The union of the land-border neighbours of DRC and Uganda, excluding the affected source countries, is: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. France and Germany are excluded because the repository describes isolated imported/medevac cases without land-border adjacency; DRC and Uganda are excluded because they are the affected source countries.

## Model and probability assignment

This is an expert-elicited, transparent rare-event model on a 0.01 probability grid. It updates the prior repository forecast for the 2026-08-10 anchor using five qualitative dimensions: (1) proximity to active transmission and recency of cases, (2) documented cross-border mobility, trade, mining and displacement corridors, (3) realized importation precedent, (4) point-of-entry surveillance and preparedness, and (5) the regional-risk assessment in the frozen WHO/Africa CDC/INSP summaries. Where the frozen summaries do not provide a target-specific signal, the estimate is explicitly labelled a **structural prior** based only on permitted static border geography and regional connectivity. The model script is [tmp/spillover_model.py](/work/tmp/spillover_model.py).

### Per-neighbour assessment

The final column is the +4-week cumulative `imported_case` probability; all earlier horizons are in the CSV and are monotone by construction.

| Neighbour | Driver assessment | +4 imported |
|---|---|---:|
{driver_table}

Local-transmission probabilities are lower because even when an imported case is detected, prompt referral, point-of-entry surveillance, contact follow-up and preparedness reduce the chance that an onward generation is established. DRC-side operational weaknesses (insecurity, incomplete alert escalation/contact listing, stockouts and uneven IPC capacity) pull risk upward; the DRC-Uganda 90-day cross-border response, mobile laboratory/care arrangements, intensified screening and regional readiness work pull it downward. These controls are population-health counterweights, not operational instructions.

## ANY_NEIGHBOUR calculation

For each event and horizon, the aggregate is calculated as `1 - product(1 - p_i)` across the nine individual neighbour probabilities, using an approximate-independence assumption. This is a simplifying assumption; a regional surge would positively correlate risks, so the aggregate should not be interpreted as a precise joint-distribution estimate. With the rounded individual probabilities, the aggregate values are:

| Horizon | ANY imported | ANY local |
|---|---:|---:|
{agg_table}

The generated file is validated so that each aggregate is at least the largest individual probability and no greater than the sum of individual probabilities, in addition to the requested monotonicity and event-ordering checks.

## Leading indicators to watch

- New confirmed cases or active chains in DRC border health zones, especially Mahagi, Aru, Ariwara and the Haut-Uele/Tshopo expansion corridors.
- New cases on the Uganda–DRC route, in Uganda's West Nile region, or along the corridor toward Eastern Equatoria/South Sudan.
- Confirmed cases or alerts in Rwanda, Burundi, Tanzania, CAR, Kenya or other target countries; the first verified importation would dominate subsequent updates.
- Changes in movement restrictions or informal-crossing patterns, point-of-entry screening coverage, cross-border contact follow-up, and regional readiness.
- Completeness and timeliness of alert escalation, contact listing and reporting from insecure or mobile populations.

## Key uncertainties

The largest uncertainty is the location and reporting delay of infections in DRC's mobile, insecure and cross-border populations; the repository itself records incomplete alerts/contact listing and uneven operational reporting. The DRC numerical series includes a data-quality discontinuity on 2026-08-07, so it was used for the latest available anchor date and broad activity signal rather than a precise incidence-rate fit. Uganda's numerical series is older than the DRC series, although the screened spread summary records the official end declaration on 2026-07-28. Target-specific evidence is strongest for South Sudan and the Uganda-facing corridor; Rwanda, CAR, Burundi, Tanzania, Zambia, Angola and Kenya contain more structural-prior content, and their estimates should be revised quickly if target-country surveillance changes.

The forecast is for observed reported events in neighbours, not latent infections, and is not a forecast for the affected countries themselves.
"""


def main():
    horizons = sunday_horizons()
    rows = []
    for n in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            for k, d in enumerate(horizons, 1):
                p = aggregate(event, k - 1) if n == "ANY_NEIGHBOUR" else P[n][event][k - 1]
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str((d - ANCHOR_DATE).days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": n,
                    "event": event,
                    "horizon": f"+{k}",
                    "horizon_date": d.isoformat(),
                    "probability": f"{p:.2f}",
                })
    validate(rows)

    out_dir = Path("forecasts/spread")
    reason_dir = Path("reasoning")
    out_dir.mkdir(parents=True, exist_ok=True)
    reason_dir.mkdir(parents=True, exist_ok=True)
    stem = FORECAST_DATE.isoformat() + "_full"
    csv_path = out_dir / f"{stem}.csv"
    suffix = 2
    while csv_path.exists():
        csv_path = out_dir / f"{stem}_v{suffix}.csv"
        suffix += 1
    reason_path = reason_dir / f"{FORECAST_DATE.isoformat()}_spread-forecast-full.md"
    # A rerun uses the versioned CSV but the date-labelled reasoning file is
    # refreshed to point to the current generated output.
    text = render_reasoning(csv_path, horizons, {
        e: [aggregate(e, k) for k in range(4)] for e in ("imported_case", "local_transmission")
    })
    text = text.replace("The generated file is validated", f"The generated CSV is `{csv_path}` and is validated")
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    reason_path.write_text(text)
    print(json.dumps({
        "csv": str(csv_path),
        "reasoning": str(reason_path),
        "rows": len(rows),
        "horizons": [d.isoformat() for d in horizons],
        "aggregate_imported": [round(aggregate("imported_case", k), 2) for k in range(4)],
        "aggregate_local": [round(aggregate("local_transmission", k), 2) for k in range(4)],
    }, indent=2))


if __name__ == "__main__":
    main()
