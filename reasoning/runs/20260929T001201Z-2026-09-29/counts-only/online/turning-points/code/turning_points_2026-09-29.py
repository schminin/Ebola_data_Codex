"""Reproducible DRC reported-incidence regime forecast; Python standard library.

Run from /work: python reasoning/code/turning_points_2026-09-29.py
No network, no clinical/biological inputs, no forecast count output.
All judgment parameters are in P; output files use the next common free suffix.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import random
import statistics as st
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[2]
P = {
    "seed": 20260929,
    "simulation_paths_per_metric": 120000,
    "week_days": 7,
    "history_weeks": 7,
    "recent_growth_weight": 0.65,
    "growth_innovation_sd_floor_per_sqrt_week": 0.12,
    "growth_mean_reversion_half_life_days": 28.0,
    "long_run_weekly_log_growth": 0.0,
    "daily_variability_window_days": 28,
    "report_log_sd_floor": {"cases": 0.08, "deaths": 0.12},
    "report_noise_half_life_days": 3.5,
    "report_pulse_probability_per_week": {"cases": 0.10, "deaths": 0.15},
    "report_pulse_factor": 1.35,
    "report_pulse_positive_probability": 0.5,
    "report_pulse_half_life_days": 7.0,
    "substantial_factor": 1.15,
    "sustained_decline_factor": 1.05,
    "sensitivity_substantial_factors": [1.10, 1.20],
    "horizon_count": 4,
    "intervention_drift_per_week": 0.0,
    "cross_metric_lag_days": None,
}
REGIMES = ["continued_trend", "plateau", "peak_decline", "reacceleration"]
EVENTS = ["continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"]
HEADER = "forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability".split(",")


def classify(log_relative_level, last_week_change, days, g0, factor):
    """Partition endpoint paths, with plateau taking precedence over past excursions.

    g0 is log growth per seven days; endpoint average growth uses the same units.
    An already falling curve continues unless its growth rate changes materially.
    A marked slowing of contraction is an upward growth-rate change, even if the
    endpoint remains below the anchor level. Sustained decline is a further fall
    of at least 1/1.05 in the endpoint's seven-day rate over the final seven days.
    """
    band = math.log(factor)
    if abs(log_relative_level) <= band:
        return 1
    growth_change = P["week_days"] * log_relative_level / days - g0
    if growth_change > band:
        return 3
    if (growth_change < -band and log_relative_level < -band
            and last_week_change < -math.log(P["sustained_decline_factor"])):
        return 2
    return 0


def rounded_probabilities(counts):
    # Largest remainder, in integer hundredths: exact coherence after rounding.
    n = sum(counts)
    hundredths = [100 * k // n for k in counts]
    order = sorted(range(4), key=lambda i: (-(100 * counts[i] % n), i))
    for i in order[:100 - sum(hundredths)]:
        hundredths[i] += 1
    result = dict(zip(REGIMES, hundredths))
    result["any_substantial_change"] = sum(hundredths[1:])
    return {k: f"{v / 100:.2f}" for k, v in result.items()}


def metric_inputs(rows, anchor, metric):
    col = "national_cumulative_confirmed_" + metric
    values = {dt.date.fromisoformat(r["date"]): int(r[col]) for r in rows if r[col]}
    latest = max(d for d in values if d <= anchor)
    weekly = []
    for k in reversed(range(P["history_weeks"])):
        end = anchor - dt.timedelta(days=P["week_days"] * k)
        start = end - dt.timedelta(days=P["week_days"])
        # No imputation: exact cumulative boundaries are required.
        assert end in values and start in values
        w = values[end] - values[start]
        assert w > 0
        weekly.append({"start": str(start), "end": str(end), "start_cumulative": values[start],
                       "end_cumulative": values[end], "new_reports": w})
    increments = [x["new_reports"] for x in weekly]
    growth = [math.log(b / a) for a, b in zip(increments, increments[1:])]
    weight = P["recent_growth_weight"]
    g0 = weight * growth[-1] + (1 - weight) * growth[-2]
    empirical_sd = st.stdev(growth)
    process_sd = max(empirical_sd, P["growth_innovation_sd_floor_per_sqrt_week"])
    # This independence approximation is deliberately conservative: adjacent
    # empirical growth ratios share weekly totals and are not independent.
    initial_sd = process_sd * math.sqrt(weight ** 2 + (1 - weight) ** 2)
    daily = []
    missing = []
    for k in reversed(range(P["daily_variability_window_days"])):
        end = anchor - dt.timedelta(days=k)
        start = end - dt.timedelta(days=1)
        if end in values and start in values:
            daily.append(values[end] - values[start])
        else:
            missing.append(str(end))
    daily_cv = st.stdev(daily) / st.mean(daily)
    report_sd = max(daily_cv / math.sqrt(P["week_days"]), P["report_log_sd_floor"][metric])
    return {"anchor_value": values[latest], "anchor_value_date": str(latest), "weekly": weekly,
            "weekly_log_growth": growth, "g0_per_week": g0, "g0_per_day": g0 / 7,
            "recent_daily_growth": growth[-1] / 7,
            "recent_halving_days": -7 * math.log(2) / growth[-1],
            "baseline_halving_days": -7 * math.log(2) / g0,
            "empirical_growth_sd": empirical_sd, "process_sd": process_sd,
            "initial_growth_sd": initial_sd, "daily_cv": daily_cv, "report_log_sd": report_sd,
            "daily_increments_used": len(daily), "missing_daily_differences": missing,
            "last_daily_increment": daily[-1], "previous_daily_increment": daily[-2]}


def simulate(inputs, metric, days, seed):
    rng = random.Random(seed)
    n = P["simulation_paths_per_metric"]
    variants = {"base": P["substantial_factor"]}
    variants.update({f"factor_{f:.2f}": f for f in P["sensitivity_substantial_factors"]})
    counts = {name: {str(t): [0] * 4 for t in days} for name in variants}
    counts["no_future_reporting_variation"] = {str(t): [0] * 4 for t in days}
    phi = 2 ** (-1 / P["growth_mean_reversion_half_life_days"])
    rho = 2 ** (-1 / P["report_noise_half_life_days"])
    psi = 2 ** (-1 / P["report_pulse_half_life_days"])
    eps_sd = inputs["process_sd"] / math.sqrt(P["week_days"])
    eta_sd = inputs["report_log_sd"] * math.sqrt(1 - rho ** 2)
    pulse_prob = 1 - (1 - P["report_pulse_probability_per_week"][metric]) ** (1 / 7)
    pulse_size = math.log(P["report_pulse_factor"])
    for _ in range(n):
        g = rng.gauss(inputs["g0_per_week"], inputs["initial_growth_sd"])
        e0 = rng.gauss(0, inputs["report_log_sd"])
        e = e0
        pulse = 0.0
        underlying = [0.0]
        observed = [0.0]
        for t in range(1, max(days) + 1):
            target = P["long_run_weekly_log_growth"] + P["intervention_drift_per_week"]
            g = target + phi * (g - target) + rng.gauss(0, eps_sd)
            underlying.append(underlying[-1] + g / P["week_days"])
            e = rho * e + rng.gauss(0, eta_sd)
            pulse *= psi
            # Consume both uniforms every day so sensitivity variants can share draws.
            occurs, sign = rng.random(), rng.random()
            if occurs < pulse_prob:
                pulse += pulse_size if sign < P["report_pulse_positive_probability"] else -pulse_size
            observed.append(underlying[-1] + e - e0 + pulse)
        for t in days:
            for name, factor in variants.items():
                idx = classify(observed[t], observed[t] - observed[t - 7], t, inputs["g0_per_week"], factor)
                counts[name][str(t)][idx] += 1
            idx = classify(underlying[t], underlying[t] - underlying[t - 7], t,
                           inputs["g0_per_week"], P["substantial_factor"])
            counts["no_future_reporting_variation"][str(t)][idx] += 1
    return counts


def validate(path, anchor, horizons, forecast_date):
    with path.open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        rows = list(reader)
    assert len(rows) == 40
    assert len({tuple(r[k] for k in ["metric", "event", "horizon"]) for r in rows}) == 40
    for m in ["cases", "deaths"]:
        for i, date in enumerate(horizons, 1):
            cell = [r for r in rows if r["metric"] == m and r["horizon"] == f"+{i}"]
            assert len(cell) == 5 and {r["event"] for r in cell} == set(EVENTS)
            probs = {r["event"]: Decimal(r["probability"]) for r in cell}
            assert probs["continued_trend"] + probs["any_substantial_change"] == Decimal("1")
            assert probs["any_substantial_change"] == sum(probs[x] for x in REGIMES[1:])
            for r in cell:
                assert Decimal(0) <= Decimal(r["probability"]) <= Decimal(1)
                assert len(r["probability"].split(".")[1]) == 2
                assert r["country"] == "DRC" and r["anchor_date"] == str(anchor)
                assert r["forecast_date"] == str(forecast_date)
                assert r["horizon_date"] == str(date) and date.weekday() == 6 and date > forecast_date
                assert int(r["days_from_anchor"]) == (date - anchor).days
    return {"rows": 40, "unique_keys": 40, "exact_probability_identities": True,
            "bounds_dates_header": True, "monotonicity_imposed": False}


def report(audit, csv_path, audit_path):
    a = audit
    inp = a["inputs"]
    text = [f"DRC turning-point forecast — {a['forecast_date']}\n",
        f"Forecast date: {a['forecast_date']} UTC. Frozen information cutoff: {a['issue_time_utc']}. "
        f"Source commit supplied by runtime: `{a['source_commit']}`. This is a DRC-only, population-level "
        "forecast of mutually exclusive endpoint regimes in **new reported confirmed cases** and **new confirmed deaths**. "
        "It does not forecast cumulative totals or spillover. Probabilities are model-conditional judgments, not empirically calibrated frequencies.\n",
        f"The shared anchor is **{a['anchor_date']}**: **{inp['cases']['anchor_value']:,} cumulative confirmed cases** "
        f"and **{inp['deaths']['anchor_value']:,} cumulative confirmed deaths**, each reported on that date. "
        "The three calendar days after the anchor and before the issue date are unobserved, not zero. "
        "Simulation starts at the anchor and includes that gap.\n",
        "| Horizon | Sunday endpoint | Days from anchor |\n|---|---|---:|"]
    for i, (date, days) in enumerate(zip(a["horizons"], a["days"]), 1):
        text.append(f"| +{i} | {date} | {days} |")
    text += ["\nEvidence and provenance. All outbreak figures below come exclusively from "
        "[the frozen DRC series](/work/data/processed/DRC_numerical_data_daily.csv). "
        f"Its SHA-256 is `{a['input_sha256']}`. The [local metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) "
        "identifies the national INSP/INRB source and the 2026-09-26 report: "
        "[INSP report landing page](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/). "
        "This URL is provenance from the repository, not a web count input; the report was not fetched. "
        "The metadata's top-level `checked_at` is 2026-07-17 and is stale relative to its September records. "
        "Availability is therefore taken from the frozen runtime/bundle contract, not that timestamp. "
        "The series' report dates are at or before the cutoff; individual publication timestamps are not supplied. "
        "Metadata records source reconciliation on 2026-08-08 and 2026-08-25; processed values remain authoritative. "
        "No alternative source counts or WHO weekly totals were merged.\n",
        "External method context: Gostic et al., published **2020-12-10**, "
        "[Practical considerations for measuring the effective reproductive number, Rt](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008409), "
        "accessed 2026-09-29. Its population-surveillance findings support accounting for reporting delays, "
        "changing observation processes and smoothing uncertainty. Its right-truncation warning concerns inference of "
        "recent infections; it does not prove that these report-date totals will be revised upward. "
        "No disease-specific delay or numerical parameter is borrowed from that paper. "
        "Search also surfaced undated, mutable EpiNow2 documentation; it was not used as a frozen forecast input. "
        "Only public statistical/surveillance context was used; no operational biological or clinical material was sought or retained.\n",
        "Arithmetic uses matched seven-day cumulative differences, `W(t)=C(t)-C(t-7)`, "
        "not growth of the cumulative curve. Seven full anchor-aligned weeks inform variability. "
        "There is no interpolation, forward-filling, or treating absent reports as zeros. "
        "The death value missing on 2026-09-16 does not prevent exact weekly differences.\n",
        "| Seven-day interval (start exclusive, end inclusive) | New cases | New deaths |\n|---|---:|---:|"]
    for c, d in zip(inp["cases"]["weekly"], inp["deaths"]["weekly"]):
        text.append(f"| {c['start']} → {c['end']} | {c['end_cumulative']} − {c['start_cumulative']} = {c['new_reports']} | "
                    f"{d['end_cumulative']} − {d['start_cumulative']} = {d['new_reports']} |")
    for metric, v in inp.items():
        w = [x["new_reports"] for x in v["weekly"]]
        text.append(f"\n**{metric.capitalize()}: declining**, with a less negative latest weekly growth rate. "
                    f"The latest two week-over-week ratios are {w[-2]}/{w[-3]} = {w[-2]/w[-3]:.4f} "
                    f"and {w[-1]}/{w[-2]} = {w[-1]/w[-2]:.4f}. "
                    f"Latest `r=ln({w[-1]}/{w[-2]})/7` = {v['recent_daily_growth']:.6f}/day; "
                    f"the associated halving time `ln(2)/abs(r)` is {v['recent_halving_days']:.1f} days. "
                    f"The model anchor growth `g0=0.65 ln({w[-1]}/{w[-2]}) + 0.35 ln({w[-2]}/{w[-3]})` "
                    f"is {v['g0_per_week']:.6f}/week ({v['g0_per_day']:.6f}/day), "
                    f"a descriptive halving time of {v['baseline_halving_days']:.1f} days if maintained. "
                    "There is no positive doubling time for this declining incidence curve.")
    text += ["\nNo Rt proxy is computed: the required generation-interval and reporting-delay assumptions are not "
        "identified by this aggregate report-date series. Case and death weekly reductions occur in the same aligned "
        "windows. A causal case-to-death lag may exist, but these data cannot estimate it reliably; `cross_metric_lag_days=None` "
        "means independent marginal fits with no forced shift or case/death probability ordering. "
        "A case-linked death forecast would risk adding an unidentifiable lag to a trend already present in reported deaths.\n",
        "Prior comparison. Read the latest mounted [2026-09-22 reasoning](/work/reasoning/2026-09-22_turning-point-forecast-full.md) "
        "and [prior CSV](/work/prior_forecasts/turning_points/2026-09-22_full.csv). "
        "Only the 2026-09-27 horizon has elapsed by this issue time; there is no 2026-09-27 observation. "
        "It is therefore **not scored as resolved**. Through 2026-09-26, the one-day-early, matched-week proxy is "
        "395 versus 472 cases and 202 versus 224 deaths, reductions of "
        f"{100*(1-395/472):.1f}% and {100*(1-202/224):.1f}%. The prior assigned continued-trend probabilities "
        "0.61/0.71 and any-change probabilities 0.39/0.29 (cases/deaths) to 2026-09-27. "
        "Those observations support continuing *incidence decline*, although the prior incorrectly described growth "
        "using cumulative ratios and compared offset weekly intervals. They cannot establish a calibrated success/failure "
        "for its unspecified numerical event boundaries. Later prior horizons have not elapsed. The current run corrects "
        "both arithmetic issues, explicitly distinguishes continuing decline from a new stronger downturn, adds reporting "
        "variation to the event probabilities, and removes the prior's unsupported lag and imposed death/case ordering. "
        "No probability parameter is fitted to this single unresolved prior outcome.\n",
        "Endpoint definition and disjoint classification. Let `L(t)` be the simulated log ratio of the trailing "
        "seven-day reported rate at horizon t to that at the anchor; let `G(t)=7 L(t)/t`. "
        "This measures net change from now, not whether a turning point occurred at any earlier time. "
        "The default threshold is `b=ln(1.15)=0.139762`, and rules are applied in this order:\n",
        "1. `plateau` if `abs(L(t)) <= b`: endpoint reported incidence is within the reciprocal band "
        "[1/1.15, 1.15] of the anchor. A rise followed by a return, or a fall followed by a return, is assigned here.\n"
        "2. `reacceleration` if outside that band and `G(t)-g0 > b`: average weekly growth has increased "
        "substantially relative to the current trajectory. This includes markedly slower contraction as well as renewed "
        "positive growth, consistent with an upward growth-rate change.\n"
        "3. `peak_decline` if outside that band, `G(t)-g0 < -b`, `L(t)<-b`, and "
        "`L(t)-L(t-7)<-ln(1.05)`: a substantially stronger net downturn than today's decline, with at least "
        "a further 4.76% contraction of the seven-day rate over the final week. The recent observed local peak can precede "
        "the anchor; a new peak inside the forecast window is not required.\n"
        "4. `continued_trend` otherwise: the current broad decline regime persists without meeting one of the "
        "specified substantial-change criteria. This includes noisy or weakly supported endpoint departures.\n",
        "The already declining anchor creates semantic overlap between continued decline and peak/decline. "
        "The relative-growth threshold resolves it explicitly: ordinary continuation of today's decline is not "
        "automatically a new turning point. `plateau` is deliberately an endpoint-level definition required by the "
        "task, so it takes precedence even if the terminal instantaneous slope is nonzero. "
        "The final-week test only checks persistence of a decline at that endpoint; no ever-crossed event is used.\n",
        "Computational method. This is a stochastic local-growth model of the smoothed **reported** series, "
        "not a mechanistic transmission or latent infection model. For each metric, compute six consecutive log weekly "
        "ratios from seven weeks. Let `s=max(sample_sd(ratios),0.12)`. Initialize "
        "`g(0)~Normal(g0,s*sqrt(0.65^2+0.35^2))`. For each future day, "
        "`g(t)=mu+phi*(g(t-1)-mu)+Normal(0,s/sqrt(7))`, `phi=2^(-1/28)`, `mu=0`. "
        "Integrate `x(t)=x(t-1)+g(t)/7`, starting at zero. This models the log trailing-week rate directly; "
        "no point count forecast is emitted.\n",
        "Reporting variation is part of the target: `e(0)~Normal(0,sigma_report)`, "
        "`e(t)=rho*e(t-1)+Normal(0,sigma_report*sqrt(1-rho^2))`, `rho=2^(-1/3.5)`. "
        "Use `sigma_report=max(daily_CV/sqrt(7),metric_floor)` from available adjacent daily differences "
        "in the final 28 days. Add pulses `p(t)=2^(-1/7)*p(t-1)+J(t)`, with daily pulse probability "
        "`1-(1-p_week)^(1/7)` and equal-probability positive/negative `ln(1.35)` amplitudes. "
        "Set `L(t)=x(t)+e(t)-e(0)+p(t)`, so the observed anchor is fixed exactly and its possible observation "
        "distortion can resolve later. Pulse effects may represent delayed batches, reporting interruption or changing "
        "ascertainment; they are not evidence of a known event. Report-date delays are not corrected away. "
        "Observed variability partly overlaps process variability, so this deliberately conservative decomposition "
        "may widen uncertainty; it is not an identified measurement-error model.\n",
        "| Fitted quantity | Cases | Deaths |\n|---|---:|---:|"]
    for key in ["g0_per_week", "empirical_growth_sd", "process_sd", "initial_growth_sd", "daily_cv", "report_log_sd", "daily_increments_used"]:
        text.append(f"| {key} | {inp['cases'][key]:.6f} | {inp['deaths'][key]:.6f} |")
    text += ["\nNamed judgment parameters and their basis (all live in `P` in the script):\n",
        "| Parameter | Value | Basis / limitation |\n|---|---|---|",
        "| week_days; history_weeks | 7; 7 | Match day-of-week boundaries; recent variability without giving the July reporting jump direct trend weight. |",
        "| recent_growth_weight | 0.65 newest, 0.35 preceding | Prefer fresh trend while avoiding dependence on one weekly ratio. |",
        "| growth_innovation_sd_floor_per_sqrt_week | 0.12 | Modest extra uncertainty if recent data become too smooth; empirical SD exceeds it for both metrics. |",
        "| growth_mean_reversion_half_life_days; long_run_weekly_log_growth | 28; 0 | Avoid indefinite extrapolation of contraction; four-week memory is a forecast judgment, not a biological duration. |",
        "| daily_variability_window_days | 28 | Recent report variability; omit only undefined adjacent differences for the noise calculation. |",
        "| report_log_sd_floor | cases 0.08; deaths 0.12 | Death series is smaller, has a missing daily value and is susceptible to delayed reconciliation; floors are judgmental. |",
        "| report_noise_half_life_days | 3.5 | Short-lived correlated reporting fluctuations across a week. |",
        "| report_pulse_probability_per_week | cases 0.10; deaths 0.15 | Low-frequency disruption allowance, larger for deaths; neither is estimated as an observed event frequency. |",
        "| report_pulse_factor; report_pulse_positive_probability; report_pulse_half_life_days | 1.35; 0.5; 7 | Material but temporary report-level shocks; no evidence warrants a directional bias. |",
        "| substantial_factor | 1.15 | 15% reciprocal level band and 0.139762/week growth-change band; defines substantial, not a fitted fact. |",
        "| sustained_decline_factor | 1.05 | Require terminal-week persistence, rather than a single downward excursion. |",
        "| sensitivity_substantial_factors | 1.10, 1.20 | Reclassify the same paths to expose threshold dependence. |",
        "| intervention_drift_per_week; cross_metric_lag_days | 0; None | No quantified response effect or identifiable lag supplied; independent metric trajectories. |",
        "| seed; simulation_paths_per_metric; horizon_count | 20260929 (+1 for deaths); 120000; 4 | Reproducibility and Monte Carlo precision; at most 0.00145 sampling SE per unrounded probability. |",
        "\nEvery emitted probability is the simulated frequency of its endpoint label. Exclusive probabilities are "
        "rounded together by the largest-remainder method in integer hundredths (ties follow regime order). "
        "`any_substantial_change` is then the sum of the three rounded change probabilities. No probability is "
        "typed into a forecast matrix, and no cross-horizon monotonicity is imposed.\n",
        "| Metric | Horizon | continued_trend | plateau | peak_decline | reacceleration | any_substantial_change |\n|---|---|---:|---:|---:|---:|---:|"]
    for m in ["cases", "deaths"]:
        for i, t in enumerate(a["days"], 1):
            q = rounded_probabilities(a["simulation_counts"][m]["base"][str(t)])
            text.append(f"| {m} | +{i} | " + " | ".join(q[k] for k in REGIMES + ["any_substantial_change"]) + " |")
    text += ["\nBalance behind the probabilities. Declining matched-week reports in both metrics place the "
        "anchor in contraction; continuation therefore remains a serious possibility at every endpoint. "
        "The latest contraction is less steep than the preceding week, and model mean reversion lets that decline "
        "soften into a plateau or a marked upward change in growth. Persistent negative growth shocks support the "
        "stronger peak/decline tail; positive shocks and report catch-up support reacceleration. "
        "Death uncertainty is wider because its fitted variability and reporting floor are larger, without assuming "
        "its probability of change must be below the case probability. As endpoints move out, accumulated growth "
        "uncertainty competes with the shrinking chance of ending inside the fixed anchor-level plateau band. "
        "Each row above results from that balance at its own endpoint, rather than a cumulative chance of ever turning.\n",
        "Threshold sensitivity, using identical paths. Entries are `any_substantial_change`; the last column "
        "removes future observation noise and pulses, retaining initial growth uncertainty. This is a diagnostic "
        "of reporting effects, not an alternative estimate of true transmission.\n",
        "| Metric | Horizon | 10% threshold | 15% main | 20% threshold | No future reporting variation |\n|---|---|---:|---:|---:|---:|"]
    for m in ["cases", "deaths"]:
        for i, t in enumerate(a["days"], 1):
            probs = []
            for variant in ["factor_1.10", "base", "factor_1.20", "no_future_reporting_variation"]:
                counts = a["simulation_counts"][m][variant][str(t)]
                probs.append(f"{sum(counts[1:])/sum(counts):.3f}")
            text.append(f"| {m} | +{i} | " + " | ".join(probs) + " |")
    text += ["\nReporting and response assessment. The isolated last-day increments increase from "
        "43 to 78 cases and from 19 to 49 deaths (2026-09-25 to 2026-09-26), while full-week totals "
        "remain lower. These may reflect batching or ordinary report variability; they do not establish renewed "
        "transmission. The missing 2026-09-16 death observation, historical source corrections, and the three-day "
        "gap after the latest report make reporting artifacts plausible. A missing date is not evidence of a zero "
        "and is not itself evidence of a biological decline. Delayed death backfill or expanded ascertainment can "
        "produce upward reported regimes even if underlying transmission falls; interruptions can produce downward "
        "reported regimes. The simulation counts these changes as events rather than discarding them. "
        "It does not automatically apply an infection-date right-truncation correction to report-date totals.\n",
        "The frozen counts and metadata do not identify intervention timing, population coverage or effectiveness. "
        "The observed fall is compatible with aggregate response effects, changing access or surveillance, "
        "or ordinary epidemic variation, but does not attribute causality. No verified evidence here supports a "
        "specific incremental pharmaceutical effect within these four horizons; no such effect is inserted. "
        "Possible ongoing nonpharmaceutical response effects are absorbed in the observed trend, without "
        "assuming they strengthen. Access or security disruption is an unquantified uncertainty, not an asserted "
        "current event. This counts-only analysis has no new verified qualitative response information.\n",
        "Leading indicators are complete subsequent seven-day increments aligned to the same weekday, revisions "
        "to cumulative confirmed totals, persistence or reversal of the September contraction, sustained "
        "case/death divergence, and evidence of changing completeness. A single report spike is weaker evidence "
        "than a sustained increase in rolling weekly reports, but either can affect the target. Principal uncertainties "
        "are the regime threshold, the unestimated 28-day persistence assumption, process/reporting decomposition, "
        "lack of data vintages or a reporting-delay distribution, aggregate geography, and absence of validated "
        "out-of-sample calibration. The sensitivity table is limited to classification and reporting assumptions; "
        "it does not quantify every structural uncertainty. Two decimals meet the file contract and do not imply "
        "two-decimal epidemiological certainty.\n",
        f"Reproduction: run `python reasoning/code/turning_points_2026-09-29.py` from `/work`. "
        "[Persistent code](/work/reasoning/code/turning_points_2026-09-29.py) computes all inputs, simulations, "
        f"rounding, this note and the [CSV]({csv_path}). "
        f"The [audit JSON]({audit_path}) contains all parameters, fitted statistics, raw simulation label counts "
        "and sensitivity counts, allowing every CSV value to be reconstructed as `count/120000` followed by "
        "documented coherent rounding. The code selects the next free `_vN` suffix on a rerun. "
        "Self-check passed: 40 unique rows; exact requested header, DRC only, both metrics, five events, four "
        "Sundays strictly after the forecast date; correct anchor day differences; all probabilities in [0,1]; "
        "both probability identities hold exactly in decimal arithmetic. No monotonicity constraint was applied.\n"]
    return "\n".join(text)


def main():
    context = json.loads((ROOT / "run-context.json").read_text())
    forecast_date = dt.date.fromisoformat(context["forecast_date"])
    cutoff = dt.datetime.fromisoformat(context["issue_time_utc"].replace("Z", "+00:00"))
    assert forecast_date == dt.date(2026, 9, 29)
    assert context["issue_time_utc"] == "2026-09-29T08:48:40Z"
    data_path = ROOT / "data/processed/DRC_numerical_data_daily.csv"
    all_rows = list(csv.DictReader(data_path.open()))
    rows = [r for r in all_rows if r["nom"] == "DRC" and dt.date.fromisoformat(r["date"]) <= cutoff.date()]
    anchor = max(dt.date.fromisoformat(r["date"]) for r in rows
                 if r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"])
    advance = (6 - forecast_date.weekday()) % 7 or 7
    horizons = [forecast_date + dt.timedelta(days=advance + 7 * i) for i in range(P["horizon_count"])]
    days = [(d - anchor).days for d in horizons]
    assert days == [8, 15, 22, 29]
    inputs = {m: metric_inputs(rows, anchor, m) for m in ["cases", "deaths"]}
    simulations = {m: simulate(inputs[m], m, days, P["seed"] + i) for i, m in enumerate(inputs)}
    outdir = ROOT / "forecasts/turning_points"
    outdir.mkdir(parents=True, exist_ok=True)
    version = 1
    while True:
        suffix = "" if version == 1 else f"_v{version}"
        csv_path = outdir / f"{forecast_date}_full{suffix}.csv"
        md_path = ROOT / "reasoning" / f"{forecast_date}_turning-point-forecast-full{suffix}.md"
        audit_path = ROOT / "reasoning/code" / f"{forecast_date}_turning-point-audit{suffix}.json"
        if not any(p.exists() for p in [csv_path, md_path, audit_path]):
            break
        version += 1
    with csv_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        for m in inputs:
            for i, (date, lead) in enumerate(zip(horizons, days), 1):
                probs = rounded_probabilities(simulations[m]["base"][str(lead)])
                for event in EVENTS:
                    writer.writerow(dict(zip(HEADER, [str(forecast_date), str(anchor), lead, "DRC", m,
                        event, f"+{i}", str(date), probs[event]])))
    audit = {"forecast_date": str(forecast_date), "issue_time_utc": context["issue_time_utc"],
             "source_commit": context["source_commit"], "anchor_date": str(anchor),
             "horizons": [str(d) for d in horizons], "days": days, "parameters": P,
             "inputs": inputs, "simulation_counts": simulations,
             "input_sha256": hashlib.sha256(data_path.read_bytes()).hexdigest(),
             "validation": validate(csv_path, anchor, horizons, forecast_date)}
    audit_path.write_text(json.dumps(audit, indent=2) + "\n")
    md_path.write_text(report(audit, csv_path, audit_path))
    print(json.dumps({"csv": str(csv_path), "reasoning": str(md_path), "audit": str(audit_path),
                      "validation": audit["validation"], "probabilities": {
                          m: [rounded_probabilities(simulations[m]["base"][str(t)]) for t in days] for m in inputs}}, indent=2))


if __name__ == "__main__":
    main()
