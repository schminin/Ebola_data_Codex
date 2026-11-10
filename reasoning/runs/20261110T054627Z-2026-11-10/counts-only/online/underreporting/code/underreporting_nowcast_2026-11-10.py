"""Population-level eventual-ascertainment nowcast. Python 3 standard library only.

Run from any directory: python -B reasoning/code/underreporting_nowcast_2026-11-10.py
Creates versioned CSV, reasoning, and audit without replacing prior artifacts.
No web access: all numerical outbreak counts are read from the frozen DRC CSV.
External inputs below are restricted to dated epidemiological/surveillance findings.
"""
import copy
import csv
import hashlib
import itertools
import json
import math
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
CONTRACT = json.loads((ROOT / "run-context.json").read_text())
FORECAST_DATE = CONTRACT["forecast_date"]
CUTOFF = CONTRACT["issue_time_utc"]
CASE = "national_cumulative_confirmed_cases"
DEATH = "national_cumulative_confirmed_deaths"
RECOVERY = "national_cumulative_recovered_cases"
ISOLATION = "national_suspected_cases_in_isolation"
LABELS = [f"lo{i}" for i in range(90, 0, -10)] + ["median"] + [f"hi{i}" for i in range(10, 100, 10)]
PROBS = [i / 20 for i in range(1, 20)]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + LABELS
QUANTITIES = ["reporting_rate", "underreporting_rate", "underreporting_factor"]

# All substantive judgment calls; mixture weights are elicited, not fitted frequencies.
PARAMS = {
    "death_reporting_prior_median": 0.64,
    "death_reporting_logit_sd": 1.05,
    "true_cfr_scenarios": [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50], [0.50, 0.20], [0.55, 0.05]],
    "recency_window_days": [[7, 0.25], [14, 0.50], [21, 0.25]],
    "recent_outcome_unrealized_share": [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    "relative_notification_fraction": [[0.85, 0.20], [1.0, 0.60], [1 / 0.85, 0.20]],
    "new_qualitative_evidence_logit_shift": 0.0,
    "new_qualitative_evidence_sd_multiplier": 1.0,
    "input_independence_before_feasibility": True,
    "feasibility_rule": "condition jointly on R_cases <= 1; do not clip",
    "cohort_assumption": "approximately stable cumulative capture across contributing cohorts",
    "recency_proxy": "reported increments proxy onset recency; no interpolation",
    "case_target": "symptomatic BDBV illness by onset; asymptomatic infections excluded",
    "unidentified_signal_extra_penalties": 0.0,
    "bisection_iterations": 80,
}
SOURCES = [
    {"name": "WHO Disease Outbreak News", "date": "2026-10-23", "url": "https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622", "use": "Historical BDBV reported CFRs of 30% and 50%; qualitative community-death burden and access challenges. Current-outbreak case/death figures excluded."},
    {"name": "ECDC earlier event update", "date": "2026-10-28", "url": "https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28", "use": "84.5% identified-contact follow-up with data through 26 October; harmonization context only."},
    {"name": "ECDC latest eligible event update", "date": "2026-11-09", "url": "https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09", "use": "69.8% identified-contact follow-up in update with data through 7 November; information gaps and ongoing harmonization. No web case/death count enters the calculation."},
    {"name": "WHO community-survey feature", "date": "2026-11-04", "url": "https://www.afro.who.int/countries/democratic-republic-of-congo/news/community-surveys-contribute-behaviour-change-response-bundibugyo-virus-disease", "use": "Qualitative Nizi evidence: earlier reluctance and low recognition, followed by improved engagement and earlier alerts. No numerical case/death inputs or implementation details retained."},
    {"name": "WHO disinformation feature", "date": "2026-10-26", "url": "https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-response-disinformation-kills-care-saves-lives", "use": "Only the population-level finding that fear and misinformation deter or delay care seeking."},
    {"name": "Atkins et al., BMJ", "date": "2015-03-16", "url": "https://www.bmj.com/content/350/bmj.h1115", "use": "CFR interpretation requires separate case/death ascertainment and outcome/reporting timing; preferential severe-case ascertainment can elevate CFR. No historical numerical undercount transferred."},
]
CONTACT_CONTEXT = {"previous_followup": 0.845, "latest_followup": 0.698,
                   "numeric_mapping_to_eventual_capture": "none; no linked eventual outcomes"}


def read_series():
    rows = list(csv.DictReader(SERIES.open()))
    rows = sorted([r for r in rows if r["nom"] == "DRC" and r["date"] <= CUTOFF[:10]], key=lambda r: r["date"])
    assert len({r["date"] for r in rows}) == len(rows)
    return rows


def latest(rows, column, through):
    eligible = [r for r in rows if r["date"] <= through and r[column] != ""]
    r = eligible[-1]
    return {"date": r["date"], "value": int(r[column])}


def evidence(rows, anchor):
    c, d = latest(rows, CASE, anchor), latest(rows, DEATH, anchor)
    recent = {}
    for window, _ in PARAMS["recency_window_days"]:
        boundary = (date.fromisoformat(anchor) - timedelta(days=window)).isoformat()
        base = latest(rows, CASE, boundary)
        increment = c["value"] - base["value"]
        recent[str(window)] = {"boundary": boundary, "base": base, "increment": increment, "share": increment / c["value"]}
    aux = {column: latest(rows, column, anchor) for column in rows[0] if column not in ("nom", "date", CASE, DEATH)}
    return {"anchor_date": anchor, "cases": c, "deaths": d, "crude_cfr": d["value"] / c["value"], "recent": recent, "auxiliary": aux}


def logit(x):
    return math.log(x / (1 - x))


def distribution(ev, params):
    mu = logit(params["death_reporting_prior_median"]) + params["new_qualitative_evidence_logit_shift"]
    sd = params["death_reporting_logit_sd"] * params["new_qualitative_evidence_sd_multiplier"]
    normal = NormalDist(mu, sd)

    def g(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        return normal.cdf(logit(x))

    components = []
    for (f, wf), (w, ww), (u, wu), (h, wh) in itertools.product(
        params["true_cfr_scenarios"], params["recency_window_days"],
        params["recent_outcome_unrealized_share"], params["relative_notification_fraction"]
    ):
        maturity = 1 - u * ev["recent"][str(w)]["share"]
        k = f * maturity * h / ev["crude_cfr"]
        cap = min(1.0, 1.0 / k)
        components.append({"F": f, "window": w, "u": u, "H": h, "M": maturity,
                           "K": k, "weight": wf * ww * wu * wh, "death_cap": cap})
    assert abs(sum(c["weight"] for c in components) - 1) < 1e-12
    z = sum(c["weight"] * g(c["death_cap"]) for c in components)

    def cdf(metric, x):
        return sum(c["weight"] * g(min(c["death_cap"], x / c["K"] if metric == "cases" else x)) for c in components) / z

    result = {}
    for metric in ("cases", "deaths"):
        q = []
        for p in PROBS:
            lo, hi = 0.0, 1.0
            for _ in range(params["bisection_iterations"]):
                mid = (lo + hi) / 2
                if cdf(metric, mid) < p:
                    lo = mid
                else:
                    hi = mid
            value = (lo + hi) / 2
            assert abs(cdf(metric, value) - p) < 1e-12
            q.append(value)
        result[metric] = {"reporting_rate": q, "underreporting_rate": [1 - x for x in reversed(q)],
                          "underreporting_factor": [1 / x for x in reversed(q)]}
    return {"quantiles": result, "feasible_mass": z, "components": components}


def formatted_rows(model, forecast_date, anchor_date):
    result = []
    for metric, by_quantity in model["quantiles"].items():
        for quantity, q in by_quantity.items():
            digits = 2 if quantity == "underreporting_factor" else 3
            result.append(dict(zip(HEADER, [forecast_date, anchor_date, "DRC", metric, quantity] + [f"{x:.{digits}f}" for x in q])))
    return result


def validate(path, expected_rows, model, anchor):
    with path.open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert rows == expected_rows
    assert len(rows) == 6
    assert {(r["metric"], r["quantity"]) for r in rows} == set(itertools.product(("cases", "deaths"), QUANTITIES))
    for r in rows:
        assert (r["forecast_date"], r["anchor_date"], r["country"]) == (FORECAST_DATE, anchor, "DRC")
        q = [float(r[label]) for label in LABELS]
        assert q == sorted(q)
        if r["quantity"] == "reporting_rate":
            assert all(0 < x <= 1 for x in q)
        elif r["quantity"] == "underreporting_rate":
            assert all(0 <= x < 1 for x in q)
        else:
            assert all(x >= 1 for x in q)
    for metric in ("cases", "deaths"):
        m = model["quantiles"][metric]
        formatted = {r["quantity"]: [float(r[label]) for label in LABELS] for r in rows if r["metric"] == metric}
        for i in range(19):
            assert abs(m["underreporting_rate"][i] - (1 - m["reporting_rate"][18-i])) < 1e-14
            assert abs(m["underreporting_factor"][i] * m["reporting_rate"][18-i] - 1) < 1e-14
            r = formatted["reporting_rate"][18-i]
            u = formatted["underreporting_rate"][i]
            factor = formatted["underreporting_factor"][i]
            assert abs(u - (1 - r)) <= 0.0010000001
            # Check compatibility of rounding bins, not an arbitrary reciprocal tolerance.
            assert factor + 0.00500001 >= 1 / min(1, r + 0.000500001)
            assert factor - 0.00500001 <= 1 / max(1e-12, r - 0.000500001)
    return {"rows": 6, "numeric_cells": 114, "exact_header": True, "ranges": True,
            "ordering": True, "transforms_unrounded_and_rounding_bins": True,
            "all_cells_regenerated": True, "unique_labels_and_correct_dates": True}


def table(rows, headers):
    return "| " + " | ".join(headers) + " |\n| " + " | ".join(["---"] * len(headers)) + " |\n" + "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows)


def interval(values, digits=3):
    return f"{values[9]:.{digits}f} ({values[0]:.{digits}f}–{values[-1]:.{digits}f})"


def main():
    assert datetime.fromisoformat(CUTOFF.replace("Z", "+00:00")).date().isoformat() == FORECAST_DATE
    assert json.loads((ROOT / "bundle-metadata.json").read_text())["available_at"] == CUTOFF
    assert all(s["date"] < CUTOFF[:10] for s in SOURCES)
    rows = read_series()
    anchor = max(r["date"] for r in rows if r[CASE] or r[DEATH])
    ev = evidence(rows, anchor)
    model = distribution(ev, PARAMS)
    prior_files = sorted((ROOT / "prior_forecasts/underreporting").glob("*_full*.csv"))
    prior_path = prior_files[-1]
    prior_csv = list(csv.DictReader(prior_path.open()))
    prior_ev = evidence(rows, prior_csv[0]["anchor_date"])
    prior_model = distribution(prior_ev, PARAMS)
    prior_rebuilt = formatted_rows(prior_model, prior_csv[0]["forecast_date"], prior_ev["anchor_date"])
    assert prior_rebuilt == prior_csv, "Mounted prior does not match reconstructed model"

    sensitivity_specs = {
        "Main": {},
        "Equal notification fractions": {"relative_notification_fraction": [[1, 1]]},
        "Mature outcomes and equal notification fractions": {"relative_notification_fraction": [[1, 1]], "recent_outcome_unrealized_share": [[0, 1]]},
        "Death completeness center 0.50": {"death_reporting_prior_median": 0.50},
        "Death completeness center 0.80": {"death_reporting_prior_median": 0.80},
        "True CFR fixed at 0.30": {"true_cfr_scenarios": [[0.30, 1]]},
        "True CFR fixed at 0.50": {"true_cfr_scenarios": [[0.50, 1]]},
        "Wider notification ratio": {"relative_notification_fraction": [[0.70, 0.2], [1, 0.6], [1 / 0.70, 0.2]]},
        "Illustrative deterioration, logit shift -0.10": {"new_qualitative_evidence_logit_shift": -0.10},
        "Illustrative improvement, logit shift +0.10": {"new_qualitative_evidence_logit_shift": 0.10},
    }
    sensitivities = {}
    for name, changes in sensitivity_specs.items():
        p = copy.deepcopy(PARAMS)
        p.update(changes)
        out = distribution(ev, p)
        sensitivities[name] = {"parameter_changes": changes, "median_factors": {m: out["quantiles"][m]["underreporting_factor"][9] for m in ("cases", "deaths")}}

    (ROOT / "forecasts/underreporting").mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = "" if version == 1 else f"_v{version}"
        csv_path = ROOT / f"forecasts/underreporting/{FORECAST_DATE}_full{suffix}.csv"
        md_path = ROOT / f"reasoning/{FORECAST_DATE}_underreporting-full{suffix}.md"
        audit_path = ROOT / f"reasoning/code/{FORECAST_DATE}_underreporting-audit{suffix}.json"
        if not any(p.exists() for p in (csv_path, md_path, audit_path)):
            break
        version += 1
    output_rows = formatted_rows(model, FORECAST_DATE, anchor)
    with csv_path.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(output_rows)
    validation = validate(csv_path, output_rows, model, anchor)
    c, d, o = ev["cases"]["value"], ev["deaths"]["value"], ev["crude_cfr"]
    central_m = 1 - 0.5 * ev["recent"]["14"]["share"]
    central_k = 0.4 * central_m / o
    totals = {m: [ev[m]["value"] * x for x in model["quantiles"][m]["underreporting_factor"]] for m in ("cases", "deaths")}
    audit = {"forecast_date": FORECAST_DATE, "cutoff": CUTOFF, "input_path": str(SERIES.relative_to(ROOT)),
             "input_sha256": hashlib.sha256(SERIES.read_bytes()).hexdigest(), "parameters": PARAMS,
             "sources": SOURCES, "source_access_date": FORECAST_DATE, "contact_context": CONTACT_CONTEXT,
             "evidence": ev, "model": model, "quantile_labels": LABELS, "quantile_probabilities": PROBS,
             "conditional_corrected_notification_equivalents": totals, "sensitivities": sensitivities,
             "prior": {"path": str(prior_path.relative_to(ROOT)), "evidence": prior_ev,
                       "all_114_numeric_cells_and_labels_reproduced": True, "model_quantiles": prior_model["quantiles"]},
             "validation": validation, "output_csv": str(csv_path.relative_to(ROOT)),
             "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    audit_path.write_text(json.dumps(audit, indent=2) + "\n")
    result_table = table([[m.capitalize()] + [interval(model["quantiles"][m][q], 2 if q.endswith("factor") else 3) for q in QUANTITIES] for m in ("cases", "deaths")], ["Metric", "Reporting rate: median (90%)", "Never-reported share: median (90%)", "Factor: median (90%)"])
    recent_table = table([[w, r["base"]["date"], f'{c:,} − {r["base"]["value"]:,} = {r["increment"]:,}', f'{r["increment"]:,}/{c:,} = {r["share"]:.10f}'] for w, r in ev["recent"].items()], ["Days", "Base date", "Reported increment", "Recent share"])
    source_text = "\n".join(f'- [{s["name"]}, {s["date"]}]({s["url"]}): {s["use"]}' for s in SOURCES)
    sensitivity_table = table([[n] + [f'{v["median_factors"][m]:.2f}' for m in ("cases", "deaths")] for n, v in sensitivities.items()], ["Sensitivity", "Case median factor", "Death median factor"])
    prior_table = table([[m.capitalize(), interval(prior_model["quantiles"][m]["underreporting_factor"], 2), interval(model["quantiles"][m]["underreporting_factor"], 2)] for m in ("cases", "deaths")], ["Metric", "3 November factor (90%)", "10 November factor (90%)"])
    recovery = ev["auxiliary"][RECOVERY]["value"]
    isolation = ev["auxiliary"][ISOLATION]["value"]
    m_range = [min(x["M"] for x in model["components"]), max(x["M"] for x in model["components"])]
    report = f'''# DRC eventual-confirmation underreporting nowcast — {FORECAST_DATE}

Estimated median shares never reported as confirmed are **{100 * model["quantiles"]["cases"]["underreporting_rate"][9]:.1f}% for cases** and **{100 * model["quantiles"]["deaths"]["underreporting_rate"][9]:.1f}% for deaths**. These are assumption-dependent ascertainment distributions, not measured undercounts or empirically calibrated confidence intervals. Absolute completeness is not identifiable from this aggregate series alone.

## Target, cutoff, and anchor

[run-context.json](../run-context.json) fixes forecast date **{FORECAST_DATE}** and information cutoff **{CUTOFF}**; the bundle availability agrees. The latest eligible date with either cumulative confirmed metric in [the reference DRC CSV](../data/processed/DRC_numerical_data_daily.csv) is **{anchor}**. Both metric values are observed on this date: **{c:,} confirmed cases** and **{d:,} confirmed deaths**. Every current-outbreak case/death figure used here comes from that file. Source publication dates precede the cutoff; information first published after it is not used.

The target is the eventual confirmed fraction of all true symptomatic BDBV cases with onset through the anchor, and all true BDBV deaths occurring through the anchor, in DRC only. Cases include illness never brought into surveillance; asymptomatic infections lack a symptom-onset date and are outside this target. Pending events that will eventually be confirmed are counted as captured. Deaths that have not yet occurred are outside the death target. This is a present-state nowcast with no forecast horizons.

```text
Observed confirmed CFR O = {d:,}/{c:,} = {o:.10f} = {100*o:.4f}%.
```

At the anchor the CSV also reports {recovery:,} recoveries and an isolation stock of {isolation:,}. The isolation stock is {isolation:,}/{c:,} = {100*isolation/c:.3f}% of cumulative confirmations; it is not a true-case or permanent-omission denominator. The residual {c:,} − {d:,} − {recovery:,} = {c-d-recovery:,} is not a linked cohort of unresolved outcomes; {d:,}/({d:,}+{recovery:,}) = {100*d/(d+recovery):.3f}% is therefore not used as a completed-cohort CFR.

Latest nonmissing suspected-case and under-investigation values are 282 and 14,673, both on 5 August; latest suspected-death value is 91 on 11 July. They are stale, nonmonotone series with no linked final classifications, despite some column labels saying cumulative. No conversion of these stocks to true unreported events is justified. All these auxiliary values are read into the audit from the reference CSV.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) has a stale July `checked_at`, direct source summaries through 6 November, and a fallback supplying the 7 November anchor. The CSV remains authoritative. Missing observations, including 2 November and confirmed counts on 7–8 October, are not zeros. Recent increments use the last nonmissing value at or before each boundary without interpolation. ECDC's latest same-date headline totals agree with the series; its narrative change totals use a different apparent comparison baseline, so they are not used. No external count is imported or used to repair the series.

## Bounded external evidence

All sources below were accessed {FORECAST_DATE}; publication dates are given beside URLs. Only population-level epidemiological and surveillance findings are retained. Incidental current-outbreak counts and operational biological/clinical material are excluded.

{source_text}

The latest contact-follow-up percentage is used as surveillance context, not a case/death figure or reporting-rate input. The apparent decline is 69.8% − 84.5% = **−14.7 percentage points**, while the proportion not under follow-up is 30.2% versus 15.5%. These are cross-sectional snapshots of identified contacts, possibly with changing composition, not a permanent-loss fraction. The WHO community feature reports local improvement but is neither representative of DRC nor an independent true-case denominator. The new findings have opposing qualitative directions and neither identifies a numeric change in cumulative eventual ascertainment.

No independent overlapping case lists, representative symptomatic-case survey, target-aligned serosurvey, linked onset/death/notification records, or excess-mortality denominator is mounted. Capture–recapture cannot be fitted without list overlaps. Direct CFR deconvolution or back-calculation cannot separately identify fatality, timing, and absolute completeness from a single cumulative series.

## Signal triangulation

| Signal | Evidence and arithmetic | Direction and rough magnitude in the model |
|---|---|---|
| Apparent versus expected CFR | Confirmed CFR {100*o:.4f}%; historical reported BDBV CFRs 30% and 50%. True symptomatic-fatality scenarios span 25%–55%, centered at 40%. | Central 0.40/O = {0.4/o:.6f}; after outcome maturity, relative case/death reporting K = {central_k:.6f}. Thus cases are centrally about {100*(1-central_k):.1f}% less likely than deaths to be captured, conditional on assumptions. This is relative completeness, not proof of an absolute undercount. |
| Recent fatal outcomes not yet occurring | Recent reported-case shares below; maturity M spans {m_range[0]:.6f}–{m_range[1]:.6f}, central {central_m:.6f}. | Reduces central inferred case/death capture ratio by {100*(1-central_m):.2f}% relative to fully mature outcomes. Future deaths are not put into the anchor death denominator. |
| Reports still pending | Relative notification fraction H spans 0.85–1/0.85, centered at 1. | Marginalized nuisance uncertainty, never an added permanent-loss rate. This task does not estimate the late-reporting distribution or pending counts. |
| Community deaths and unsafe burials | WHO describes a substantial community-death burden and local resistance. Repository has no community-death or burial denominator. | Supports broad uncertainty in eventual death completeness; magnitude unidentifiable. Already-confirmed community deaths are captured, not missed. No numeric web death share is imported and no separate burial penalty is added. |
| Contact follow-up gaps | ECDC snapshots: 84.5% to 69.8%; no linked subsequent outcomes. | Direction toward possible case-detection loss; zero calibrated center shift and no uncertainty narrowing. Unreached contacts are not necessarily cases or permanently missed. |
| Suspected cases never confirmed | Isolation stock {isolation:,}; stale auxiliary series above; no final classification histories. | Could contain noncases, pending events, or eventual losses; true-case yield and permanent loss cannot be estimated. Zero additional multiplier. |
| Mild illness, care seeking, and distrust | High apparent CFR plus WHO descriptions of low recognition and fear; later local improvement. | Less visible mild illness represented once through fatality/relative-capture scenarios. No measured mild-case proportion or permanent nonattendance rate. |
| Access, insecurity, and abscondment | High-level access challenges; no current quantitative insecurity exposure, abscondment rate, or loss denominator. | Access uncertainty retained in broad priors; no specific numeric penalty. Abscondment cannot be assessed. |
| Harmonization | Metadata freshness problems and ECDC ongoing review; no independent revision history. | Keep frozen reference series; no count repair or harmonization-to-permanent-loss conversion. |

Recent-case arithmetic:

{recent_table}

The mechanisms overlap, so independent penalty multipliers would double-count them. They inform one joint scenario distribution; its case and death marginals generate all six CSV rows.

## Model, parameters, and reproducibility

Generator and validator: [reasoning/code/{Path(__file__).name}](code/{Path(__file__).name}). Machine-readable audit: [reasoning/code/{audit_path.name}](code/{audit_path.name}). The audit records input/script hashes, every parameter, all 135 components, all unrounded quantiles, all source dates/URLs, sensitivity results, and validation. Run:

```text
python -B reasoning/code/{Path(__file__).name}
```

Reruns create the next free `_vN` CSV, reasoning, and audit paths. The calculation is deterministic and uses only Python's standard library.

Let R_C and R_D be eventual-confirmation probabilities for the two target populations; F the true eventual symptomatic fatality among cases with onset through the anchor; M the fraction of those fatal outcomes already occurring by the anchor; and H=L_D/L_C the relative fraction of eventual eligible reports already notified. Under approximately stable cumulative capture across contributing cohorts:

```text
O ≈ F × M × H × R_D/R_C
K = F × M × H/O
R_C = K × R_D
M = 1 − u × recent_reported_case_share(window)
logit(R_D) ~ Normal(logit(0.64), 1.05²), before feasibility conditioning.
```

Using report-date recency for onset recency and treating cumulative capture as approximately stable are explicit approximations. H allows differential reporting lags to change the observed CFR without labelling those lags as permanent omission. The model does not assume all unresolved reported cases die, nor that every unreported event is permanently lost.

| Named parameter | Value | Judgment and basis |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Retained elicited prior: fatal events centrally more visible, but community and access losses plausible. Not estimated from a death denominator. |
| `death_reporting_logit_sd` | 1.05 | Retained broad uncertainty: unconditioned 90% range roughly 24%–91% reporting. Absolute death capture dominates scale uncertainty. |
| `true_cfr_scenarios` | 0.25, 0.30, 0.40, 0.50, 0.55; weights 0.05, 0.20, 0.50, 0.20, 0.05 | Historical 30%–50% reported benchmarks widened because reported CFR differs from true symptomatic fatality. Weights and center are judgments, not estimates of scenario frequencies. |
| `recency_window_days` | 7, 14, 21; weights 0.25, 0.50, 0.25 | Coarse uncertainty about recent contributing cohorts; not fitted duration distributions. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75; weights 0.25, 0.50, 0.25 | Elicited unresolved fraction of eventual fatal outcomes in the selected recent window. |
| `relative_notification_fraction` | 0.85, 1, 1/0.85; weights 0.20, 0.60, 0.20 | Symmetric multiplicative timing uncertainty, not permanent loss; wider support examined. |
| `new_qualitative_evidence_logit_shift` | 0 | No denominator links new surveillance context to cumulative permanent loss; mixed directions. |
| `new_qualitative_evidence_sd_multiplier` | 1 | No new precision justified by repeated descriptions or contact snapshots. |
| `unidentified_signal_extra_penalties` | 0 | No independent numerical penalties for overlapping/unmeasured signals. |
| `input_independence_before_feasibility` | true | Elicitation simplification, not asserted causal independence; capture marginals are dependent. |
| `feasibility_rule` | condition on R_C ≤ 1 | Exclude impossible joint combinations rather than clipping rates to 1. |
| `cohort_assumption`, `recency_proxy`, `case_target` | as defined above | Aggregate-data approximations and target definition. |
| `bisection_iterations` | 80 | Numerical precision only. |

Central arithmetic:

```text
M = 1 − 0.50 × ({ev["recent"]["14"]["increment"]:,}/{c:,}) = {central_m:.10f}
K = 0.40 × M × 1/O = {central_k:.10f}
R_C at R_D=0.64 = 0.64 × K = {0.64*central_k:.10f}.
```

The mixture median need not equal this central plug-in value. For G the logit-normal death-prior CDF, component multiplier k_j, product weight w_j, and cap_j=min(1,1/k_j):

```text
Z = sum_j w_j G(cap_j)
CDF_cases(x)  = sum_j w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = sum_j w_j G(min(cap_j, x)) / Z
```

Z={model["feasible_mass"]:.10f}; {100*(1-model["feasible_mass"]):.4f}% of prior mass is infeasible. CDF inversion gives reporting quantiles at p=0.05,0.10,…,0.95. For each probability:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p).
```

Column `loX` corresponds to (50−X/2)th percentile and `hiX` to (50+X/2)th percentile. Bounds reverse under both transforms. Round only after transformation: rates to three decimals, factors to two. Thus every one of the 114 numeric CSV cells follows from the same two reporting-rate marginals; no forecast quantile is typed into code.

## Results, context totals, and sensitivity

{result_table}

Applying factor quantiles to the reported anchors gives conditional corrected notification equivalents: **{totals["cases"][9]:,.0f} cases ({totals["cases"][0]:,.0f}–{totals["cases"][-1]:,.0f})** and **{totals["deaths"][9]:,.0f} deaths ({totals["deaths"][0]:,.0f}–{totals["deaths"][-1]:,.0f})**, median and 90% range. These are context, conditional on no additional anchor-eligible confirmations pending. They are not identified event-time totals: with A pending eventual confirmations, true total=(reported anchor+A)/R. This task does not estimate A.

{sensitivity_table}

The ±0.10 logit shifts are deliberately illustrative stress tests (odds multipliers exp(±0.10)), not fitted effects of the change in contact follow-up. Sensitivity parameters are explicitly stored in the code and audit. The prior's additional 0.328 historical-meta-analysis sensitivity is not repeated: its source could not be reverified in this run, and it was never an input to the main distribution. Main-model parameters are unchanged.

Absolute death completeness and the true symptomatic fatality range dominate uncertainty. Under the central assumptions, the high observed CFR implies preferential ascertainment of fatal/severe illness and hence a larger case underreporting factor. Some feasible high-fatality or timing scenarios permit higher case than death completeness; that ordering is not imposed universally. Heterogeneity, imperfect onset proxies, uncertain historical transportability, and the lack of independent denominators limit interpretation. Intervals express elicited scenario uncertainty, not frequentist coverage guarantees.

## Comparison with the mounted prior

The latest mounted reasoning is [3 November reasoning](2026-11-03_underreporting-full.md); its CSV is [the mounted 3 November output](../{prior_path.relative_to(ROOT)}). Prior referenced scripts are not mounted. This run independently reconstructs **all 114 numeric cells and labels exactly** from its documented model before using new evidence. That checks implementation continuity, not forecast calibration.

The anchor advances from {prior_ev["anchor_date"]} to {anchor}. Repository confirmations rise by {c-prior_ev["cases"]["value"]:,} cases and {d-prior_ev["deaths"]["value"]:,} deaths. The crude CFR changes from {prior_ev["deaths"]["value"]:,}/{prior_ev["cases"]["value"]:,}={100*prior_ev["crude_cfr"]:.4f}% to {100*o:.4f}%, a change of {100*(o-prior_ev["crude_cfr"]):+.4f} percentage points. The isolation stock changes from {prior_ev["auxiliary"][ISOLATION]["value"]:,} to {isolation:,}. The central recent-case share falls from {100*prior_ev["recent"]["14"]["share"]:.4f}% to {100*ev["recent"]["14"]["share"]:.4f}%.

{prior_table}

New ECDC contact context points to greater detection gaps; new WHO qualitative local findings point to improved engagement. Neither validates or falsifies prior never-reported shares. No observed true-event denominator is available, and later confirmations alone cannot test an eventual-ascertainment estimate. Retain prior center, width, and weights; update only the frozen-series CFR and recency arithmetic in the main distribution. Do not treat repeated qualitative observations as independent likelihood evidence.

## Self-check

Output: [forecasts/underreporting/{csv_path.name}](../forecasts/underreporting/{csv_path.name}). The executed validator confirms **6 rows**, exact requested header, no horizon columns, DRC only, correct forecast/anchor dates, unique metric/quantity pairs, and all 114 numeric cells regenerated. Reporting rates are in (0,1], underreporting rates in [0,1), and factors ≥1 for every bound and median. Every row has lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90. All complementary and reciprocal quantile transforms hold exactly before rounding and are compatible with the rounding bins afterward. Sources, parameter rationale, arithmetic, metric differences, prior comparison, code, and all unrounded values are recorded. Current-outbreak case/death figures come only from the repository; every retained web input is dated and linked. This is an eventual-ascertainment nowcast separate from reporting delay and any future count or spillover forecast.
'''
    md_path.write_text(report)
    print(json.dumps({"csv": str(csv_path), "reasoning": str(md_path), "audit": str(audit_path),
                      "anchor": {"date": anchor, "cases": c, "deaths": d},
                      "factors": {m: interval(model["quantiles"][m]["underreporting_factor"], 2) for m in ("cases", "deaths")},
                      "validation": validation}, indent=2))


if __name__ == "__main__":
    main()
