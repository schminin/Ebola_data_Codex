import csv
import datetime as dt
import math
from pathlib import Path


FORECAST_DATE = dt.date(2026, 9, 1)
HORIZON_DATES = [dt.date(2026, 9, d) for d in (6, 13, 20, 27)]
EVENTS = ("continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration")


def round_probs(values):
    """Round to two decimals while preserving a sum of one after rounding."""
    out = {k: round(v, 2) for k, v in values.items()}
    out["continued_trend"] = round(1.0 - out["any_substantial_change"], 2)
    out["any_substantial_change"] = round(
        out["plateau"] + out["peak_decline"] + out["reacceleration"], 2
    )
    return out


# Expert-judgment regime probabilities.  These are endpoint snapshots, not
# cumulative probabilities of a change having appeared at any earlier horizon.
raw = {
    ("DRC", "cases"): [
        {"plateau": 0.18, "peak_decline": 0.34, "reacceleration": 0.10},
        {"plateau": 0.20, "peak_decline": 0.40, "reacceleration": 0.11},
        {"plateau": 0.21, "peak_decline": 0.43, "reacceleration": 0.10},
        {"plateau": 0.20, "peak_decline": 0.46, "reacceleration": 0.11},
    ],
    ("DRC", "deaths"): [
        {"plateau": 0.16, "peak_decline": 0.25, "reacceleration": 0.08},
        {"plateau": 0.18, "peak_decline": 0.31, "reacceleration": 0.09},
        {"plateau": 0.19, "peak_decline": 0.36, "reacceleration": 0.08},
        {"plateau": 0.19, "peak_decline": 0.40, "reacceleration": 0.08},
    ],
    ("Uganda", "cases"): [
        {"plateau": 0.05, "peak_decline": 0.02, "reacceleration": 0.17},
        {"plateau": 0.05, "peak_decline": 0.02, "reacceleration": 0.19},
        {"plateau": 0.06, "peak_decline": 0.02, "reacceleration": 0.21},
        {"plateau": 0.06, "peak_decline": 0.02, "reacceleration": 0.23},
    ],
    ("Uganda", "deaths"): [
        {"plateau": 0.03, "peak_decline": 0.01, "reacceleration": 0.06},
        {"plateau": 0.03, "peak_decline": 0.01, "reacceleration": 0.07},
        {"plateau": 0.04, "peak_decline": 0.02, "reacceleration": 0.08},
        {"plateau": 0.05, "peak_decline": 0.02, "reacceleration": 0.09},
    ],
}


anchors = {
    ("DRC", "cases"): (dt.date(2026, 8, 30), 6100),
    ("DRC", "deaths"): (dt.date(2026, 8, 30), 2950),
    ("Uganda", "cases"): (dt.date(2026, 7, 28), 20),
    ("Uganda", "deaths"): (dt.date(2026, 7, 28), 2),
}


out_dir = Path("forecasts/turning_points")
out_dir.mkdir(parents=True, exist_ok=True)
base = out_dir / f"{FORECAST_DATE.isoformat()}_full.csv"
out_path = base
version = 2
while out_path.exists():
    out_path = out_dir / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
    version += 1

rows = []
for country in ("DRC", "Uganda"):
    for metric in ("cases", "deaths"):
        anchor_date, _ = anchors[(country, metric)]
        for i, horizon_date in enumerate(HORIZON_DATES):
            p = raw[(country, metric)][i].copy()
            p["any_substantial_change"] = sum(p.values())
            p = round_probs(p)
            days = (horizon_date - anchor_date).days
            for event in EVENTS:
                rows.append(
                    {
                        "forecast_date": FORECAST_DATE.isoformat(),
                        "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": days,
                        "country": country,
                        "metric": metric,
                        "event": event,
                        "horizon": f"+{i + 1}",
                        "horizon_date": horizon_date.isoformat(),
                        "probability": f"{p[event]:.2f}",
                    }
                )

with out_path.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "forecast_date", "anchor_date", "days_from_anchor", "country",
        "metric", "event", "horizon", "horizon_date", "probability",
    ])
    writer.writeheader()
    writer.writerows(rows)


reasoning = Path("reasoning") / f"{FORECAST_DATE.isoformat()}_turning-point-forecast-full.md"
reasoning_text = f"""# Turning-point forecast — {FORECAST_DATE.isoformat()}

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of reported incident cases or deaths changes at each weekly endpoint over the next four weeks. It does not forecast count levels, spillover, or under-ascertainment. Each horizon is an independent endpoint snapshot compared with the current country-specific trajectory; probabilities are not cumulative and are not forced to be monotone.

The countries assessed are **DRC** and **Uganda**, following the task scope. DRC is active in the frozen spread summary. Uganda is included as the contained cross-border chain requested in scope, despite the spread summary labeling the national status `ended`; the latest frozen Uganda dashboard extract is retained as the surveillance anchor because the task explicitly asks for Uganda. France, Germany, and single imported, recovered, or locally ended chains were excluded from the country-level output.

The reporting-week cadence is Sunday. The latest DRC observation is Sunday 2026-08-30, and the next endpoints are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. Uganda's latest available observation is 2026-07-28, so its endpoint lead times are 40, 47, 54, and 61 days.

## Sources and data provenance

* DRC cases and deaths: `data/processed/DRC_numerical_data_daily.csv`, with provenance in `data/processed/DRC_numerical_data_daily_metadata.json`. The latest values trace to INSP report 108, dated 2026-08-30 and published in the repository as `2026-08-30_INSP_report.pdf`; the metadata records the official INSP page [INSP SitRep N108](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVEBDB_108_30_08_2026.pdf).
* Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`; Uganda cases and deaths/dashboard metadata: `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`. The frozen dashboard metadata is as of 2026-07-28, with 20 cumulative confirmed cases and 2 cumulative deaths. No public dashboard URL is present in the frozen metadata; no web figure was substituted.
* Qualitative context: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, whose report histories run through the 2026-08-30 INSP report (reported in the repository on 2026-08-31). Only high-level surveillance, reporting, mobility, response-capacity, and containment context was used; operational biological or clinical material was not used.
* Calculation/output script: `tmp/turning_points_calc.py`.

## Anchors and recent dynamics

### DRC

The DRC anchor is **6,100 cumulative confirmed cases and 2,950 cumulative confirmed deaths on 2026-08-30**. Incident proxies are differences between Sunday cumulative values:

* Cases: 640 in the week ending 2026-08-16, 563 in the week ending 2026-08-23, and 516 in the week ending 2026-08-30. The week-over-week ratios are `563/640 = 0.88` and `516/563 = 0.92`, a two-week decline in weekly additions after the 2026-08-16 peak.
* Deaths: 367, 302, and 270 over the same three weeks. The ratios are `302/367 = 0.82` and `270/302 = 0.89`, also declining after the same recent peak window.

Using cumulative endpoints as a smoothed reported-growth diagnostic, cases changed from 5,584 to 6,100 over 7 days: `6100/5584 = 1.092`, `r = ln(1.092)/7 = 0.0126/day`, doubling-time proxy `ln(2)/r = 55.0 days`, and 14-day-generation-time proxy `exp(14r) = 1.19`. Over 14 days, `6100/5021 = 1.215`, `r = 0.0139/day`, doubling-time proxy 49.9 days, and Rt proxy 1.21. Deaths changed from 2,680 to 2,950 over 7 days: `2950/2680 = 1.101`, `r = 0.0137/day`, doubling-time proxy 50.6 days, and generation-time proxy 1.21; over 14 days, `2950/2378 = 1.241`, `r = 0.0154/day`, doubling-time proxy 45.0 days, and generation-time proxy 1.24. These are reported-cumulative growth proxies, not estimates of biological Rt; the incident series is already decelerating while cumulative totals remain positive.

Read: **decelerating / early peak-decline in reported incidence**, with a still-positive cumulative growth rate. Cases receive more weight on `peak_decline` than deaths because deaths lag cases by roughly 1–3 weeks and because death backfill can preserve apparent growth after case incidence turns.

### Uganda

The Uganda anchor is **20 cumulative confirmed cases and 2 cumulative confirmed deaths on 2026-07-28**. The case series records its last new confirmed case (one) on 2026-06-21 and zero new cases thereafter through 2026-07-28; the dashboard values show deaths unchanged at 2 on 2026-07-17, 07-20, 07-21, and 07-28. For both metrics the available endpoint arithmetic is `20/20 = 1.00` and `2/2 = 1.00` over 7 days, so `r = 0`; doubling/halving and an Rt proxy are not substantively estimable at zero recent incidence. Read: **quiescent/contained**, but with a 35-day data gap by the forecast date and a 40–61-day lead to the requested endpoints.

## Confounders and probability balance

For DRC, down/turning forces are the two consecutive weekly declines after 2026-08-16 and continuing surveillance/response activity documented in the qualitative summaries. Upward or false-turn forces are geographic spread into additional provinces and health zones, cross-border and other population movement, incomplete contact and alert reporting, security/access and community-resistance constraints, local treatment-capacity saturation, and revisions/harmonisation. Those factors make a short-lived reporting dip, a backlog-driven rise, or a genuine re-acceleration plausible. The apparent DRC turn is therefore treated as **moderate-confidence peak-decline**, not as a settled transmission endpoint; the recent fall may be partly a reporting artifact because the summaries document intermittent provincial reporting, carry-forward/revision, and incomplete surveillance visibility.

For Uganda, the zero-incidence plateau is supported by the frozen series and the qualitative summary that all 831 listed contacts had completed follow-up by 2026-07-13, while the same high-level summaries retain re-introduction risk from ongoing transmission in neighbouring DRC and continued cross-border movement/surveillance. The principal confounder is the stale national extract: a long no-new-case run cannot distinguish sustained containment from delayed reporting. I therefore assign most case-change probability to `reacceleration`, with small plateau/peak-decline mass, and keep death-change probabilities lower because only two cumulative deaths are reported and deaths lag cases.

## Forecast probabilities

The CSV contains 40 rows per country. For every horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend = 1 - any_substantial_change`. DRC case/death change probabilities are:

| country/metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| DRC cases | 0.62 | 0.71 | 0.74 | 0.77 |
| DRC deaths | 0.49 | 0.58 | 0.63 | 0.67 |
| Uganda cases | 0.24 | 0.26 | 0.29 | 0.31 |
| Uganda deaths | 0.10 | 0.11 | 0.14 | 0.16 |

These are endpoint probabilities. For example, a path that rises and then returns near the current level is classified as `plateau`, not as a cumulative change having emerged earlier.

## Leading indicators and key uncertainties

The most useful leading indicators are the next Sunday-to-Sunday incident increments, whether the DRC weekly decline persists for a third and fourth week, any new DRC province/health-zone activity, changes in alert/contact-reporting completeness, and any abrupt cumulative backfill. For Uganda, any newly reported confirmed case or death, renewed alert signal, or confirmation that reporting continued after 2026-07-28 would dominate the current stale-data uncertainty. Main uncertainties are reporting delay and completeness, retrospective reclassification, the case-to-death lag, spatial heterogeneity hidden by national aggregation, and the possibility that cross-border mobility or response disruption changes the regime.
"""
reasoning.write_text(reasoning_text)

print(out_path)
print(reasoning)
