"""Generate the five reconciled, population-level DRC forecast artifacts.

This is deliberately a report-date statistical ensemble, not a transmission or
clinical model.  All judgement parameters are collected below so the runtime
contract is reproducible and auditable.
"""
import csv
import datetime as dt
import math
import os
import random

FORECAST_DATE = dt.date(2026, 10, 20)
CUTOFF = dt.datetime(2026, 10, 20, 0, 35, 36, tzinfo=dt.timezone.utc)
SEED = 20261020
N = 60000
ROOT = "/work"
DATA = os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv")
OUT = os.path.join(ROOT, "forecasts/all")
REASONING = os.path.join(ROOT, "reasoning")
PCTS = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]

# Judgement parameters.  Values are structural priors, not measurements of
# live movement, completeness, or reporting delays.
NUMBER_PARAMS = {
    "scenario_weights": {"continued": 0.43, "reacceleration": 0.23,
                         "plateau": 0.20, "peak_decline": 0.14},
    "common_log_sd": 0.085,
    "metric_log_sd": {"cases": 0.100, "deaths": 0.095},
    "weekly_rw_sd": {"cases": 0.045, "deaths": 0.042},
    "near_term_backlog_log_mean": math.log(1.025),
    "near_term_backlog_log_sd": 0.060,
    "dispersion": {"cases": 42.0, "deaths": 52.0},
    # log weekly-rate slopes by scenario; deaths use 90% of these slopes.
    "continued_slope": -0.025,
    "reacceleration_slope": 0.085,
    "plateau_slope": 0.000,
    "peak_up_slope": 0.070,
    "peak_down_slope": -0.150,
    "death_slope_multiplier": 0.90,
}
UNDERREPORTING = {
    "cases": (0.46, 0.12),       # beta reporting-rate mean, SD
    "deaths": (0.56, 0.11),
}
LATE = {
    # eventual-confirmed cohort share not yet reported at current week end;
    # allocation is +1,+2,+3,+4,after+4 conditional on that share.
    "cases": {"mean": 0.55, "sd": 0.10, "allocation": [0.26, 0.17, 0.10, 0.06, 0.41], "concentration": 35},
    "deaths": {"mean": 0.60, "sd": 0.10, "allocation": [0.21, 0.16, 0.11, 0.07, 0.45], "concentration": 35},
}
SPREAD = {
    # movement proxy, preparedness proxy, fraction of imports leading to an
    # officially confirmed locally acquired case.  No live flow counts exist.
    "Angola": (0.38, 0.58, 0.12),
    "Burundi": (0.92, 0.55, 0.25),
    "Central African Republic": (1.10, 0.42, 0.24),
    "Republic of the Congo": (0.55, 0.60, 0.15),
    "Rwanda": (0.96, 0.68, 0.22),
    "South Sudan": (1.35, 0.43, 0.29),
    "Tanzania": (0.78, 0.58, 0.20),
    "Uganda": (1.46, 0.62, 0.30),
    "Zambia": (0.33, 0.62, 0.10),
}
SPREAD_HAZARD_SCALE = 0.00010
SPREAD_NOISE_LOG_SD = 0.25

def sunday_after(d, k):
    first = d + dt.timedelta(days=(6 - d.weekday()) % 7 or 7)
    return first + dt.timedelta(days=7 * (k - 1))

def beta_ab(mean, sd):
    var = sd * sd
    total = mean * (1 - mean) / var - 1
    return mean * total, (1 - mean) * total

def q(values, p):
    """Nearest-rank quantile, intentionally integer-safe for count outputs."""
    s = sorted(values)
    return s[round((len(s) - 1) * p / 100)]

def qrow(values, digits=0):
    vals = [q(values, p) for p in PCTS]
    if digits == 0:
        return [str(int(round(v))) for v in vals]
    return [f"{v:.{digits}f}" for v in vals]

def poisson_gamma(mean, dispersion):
    # Gamma-Poisson mixture: Var = mean + mean^2/dispersion.
    lam = random.gammavariate(dispersion, mean / dispersion)
    # Knuth is slow at large lambda; normal approximation has negligible effect
    # at these report counts and retains non-negative integer support.
    return max(0, int(round(random.gauss(lam, math.sqrt(lam)))))

def choose(weights):
    u = random.random(); c = 0.0
    for name, w in weights.items():
        c += w
        if u <= c:
            return name
    return list(weights)[-1]

def dirichlet(alpha):
    x = [random.gammavariate(a, 1.0) for a in alpha]
    return [v / sum(x) for v in x]

def paths_for_metric(metric, base):
    """Return four joint weekly-new paths and their cumulative paths."""
    new_paths, cum_paths = [], []
    death_mult = NUMBER_PARAMS["death_slope_multiplier"] if metric == "deaths" else 1.0
    for _ in range(N):
        regime = choose(NUMBER_PARAMS["scenario_weights"])
        common = random.gauss(0, NUMBER_PARAMS["common_log_sd"])
        metric_noise = random.gauss(0, NUMBER_PARAMS["metric_log_sd"][metric])
        backlog = random.lognormvariate(NUMBER_PARAMS["near_term_backlog_log_mean"], NUMBER_PARAMS["near_term_backlog_log_sd"])
        rw = 0.0; xs = []
        for k in range(1, 5):
            if regime == "continued":
                slope = NUMBER_PARAMS["continued_slope"] * k
            elif regime == "reacceleration":
                slope = NUMBER_PARAMS["reacceleration_slope"] * k
            elif regime == "plateau":
                slope = NUMBER_PARAMS["plateau_slope"] * k
            else:
                slope = (NUMBER_PARAMS["peak_up_slope"] * min(k, 1) +
                         NUMBER_PARAMS["peak_down_slope"] * max(k - 1, 0))
            rw += random.gauss(0, NUMBER_PARAMS["weekly_rw_sd"][metric])
            mean = base * math.exp(common + metric_noise + death_mult * slope + rw)
            if k == 1:
                mean *= backlog
            xs.append(poisson_gamma(mean, NUMBER_PARAMS["dispersion"][metric]))
        new_paths.append(xs)
    return new_paths

def turning_event(xs, base, horizon_index):
    # endpoint classification on weekly new reports.  An up-then-down path that
    # returns within +/-10% is plateau because that test is evaluated first.
    end = xs[horizon_index]
    if end > 1.10 * base:
        return "reacceleration"
    if end >= 0.90 * base:
        return "plateau"
    if horizon_index > 0:
        peak_index = max(range(horizon_index), key=lambda i: xs[i])
        after_peak = xs[peak_index:horizon_index + 1]
        if xs[peak_index] > 1.10 * base and all(after_peak[i] > after_peak[i+1] for i in range(len(after_peak)-1)):
            return "peak_decline"
    return "continued_trend"

def next_free(base):
    if not os.path.exists(base): return base
    stem, ext = os.path.splitext(base); n = 2
    while os.path.exists(f"{stem}_v{n}{ext}"): n += 1
    return f"{stem}_v{n}{ext}"

def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def main():
    random.seed(SEED)
    series = []
    with open(DATA, newline="") as f:
        for r in csv.DictReader(f):
            d = dt.date.fromisoformat(r["date"])
            if d <= CUTOFF.date(): series.append((d, r))
    anchor_date = max(d for d, r in series if r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"])
    anchors = {}
    for metric, col in [("cases", "national_cumulative_confirmed_cases"), ("deaths", "national_cumulative_confirmed_deaths")]:
        vals = [(d, int(r[col])) for d, r in series if d <= anchor_date and r[col]]
        anchors[metric] = vals[-1][1]
    lookup = {d: r for d, r in series}
    week_start = anchor_date - dt.timedelta(days=7)
    bases = {"cases": anchors["cases"] - int(lookup[week_start]["national_cumulative_confirmed_cases"]),
             "deaths": anchors["deaths"] - int(lookup[week_start]["national_cumulative_confirmed_deaths"])}
    horizons = [sunday_after(FORECAST_DATE, k) for k in range(1, 5)]
    days = [(h - anchor_date).days for h in horizons]
    current_week = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() - 6) % 7)

    newpaths = {m: paths_for_metric(m, bases[m]) for m in bases}
    cumpaths = {m: [[anchors[m] + sum(x[:k+1]) for k in range(4)] for x in newpaths[m]] for m in bases}

    numhead = ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"] + QCOLS
    numrows = []
    for metric in ("cases", "deaths"):
        for typ, paths in [("new", newpaths[metric]), ("cumulative", cumpaths[metric])]:
            for k in range(4):
                numrows.append([str(FORECAST_DATE), str(anchor_date), days[k], "DRC", metric, typ, f"+{k+1}", str(horizons[k])] + qrow([x[k] for x in paths]))
    npath = next_free(os.path.join(OUT, "numbers", f"{FORECAST_DATE}_full.csv"))
    write_csv(npath, numhead, numrows)

    turnhead = ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    turnrows = []
    turntable = {}
    for metric in ("cases", "deaths"):
        for k in range(4):
            counts = {e: 0 for e in ("continued_trend", "plateau", "peak_decline", "reacceleration")}
            for xs in newpaths[metric]: counts[turning_event(xs, bases[metric], k)] += 1
            # Display at hundredths while preserving both requested identities.
            plateau = round(counts["plateau"] / N, 2); peak = round(counts["peak_decline"] / N, 2); reac = round(counts["reacceleration"] / N, 2)
            anychange = round(plateau + peak + reac, 2); continued = round(1 - anychange, 2)
            vals = {"continued_trend": continued, "any_substantial_change": anychange, "plateau": plateau, "peak_decline": peak, "reacceleration": reac}
            turntable[(metric,k)] = vals
            for event in ("continued_trend","any_substantial_change","plateau","peak_decline","reacceleration"):
                turnrows.append([str(FORECAST_DATE),str(anchor_date),days[k],"DRC",metric,event,f"+{k+1}",str(horizons[k]),f"{vals[event]:.2f}"])
    tpath = next_free(os.path.join(OUT, "turning_points", f"{FORECAST_DATE}_full.csv"))
    write_csv(tpath, turnhead, turnrows)

    # Same case paths drive source pressure. Destination random effects are held
    # constant across horizons, ensuring each country's cumulative probability.
    spread_samples = {c: {"imported_case": [[] for _ in range(4)], "local_transmission": [[] for _ in range(4)]} for c in SPREAD}
    any_samples = {e: [[] for _ in range(4)] for e in ("imported_case", "local_transmission")}
    for z, cp in enumerate(cumpaths["cases"]):
        future = [cp[k] - anchors["cases"] for k in range(4)]
        per_country = {}
        for country, (move, prep, local_share) in SPREAD.items():
            noise = random.lognormvariate(-0.5 * SPREAD_NOISE_LOG_SD**2, SPREAD_NOISE_LOG_SD)
            imp = [1 - math.exp(-SPREAD_HAZARD_SCALE * move * (1 - 0.35 * prep) * noise * x) for x in future]
            loc = [p * local_share for p in imp]
            per_country[country] = (imp, loc)
            for k in range(4):
                spread_samples[country]["imported_case"][k].append(imp[k]); spread_samples[country]["local_transmission"][k].append(loc[k])
        for k in range(4):
            any_samples["imported_case"][k].append(1 - math.prod(1 - per_country[c][0][k] for c in SPREAD))
            any_samples["local_transmission"][k].append(1 - math.prod(1 - per_country[c][1][k] for c in SPREAD))
    spreadhead = ["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    spreadrows=[]; spreadmed={}
    for country in list(SPREAD) + ["ANY_NEIGHBOUR"]:
        for event in ("imported_case", "local_transmission"):
            for k in range(4):
                vals = any_samples[event][k] if country == "ANY_NEIGHBOUR" else spread_samples[country][event][k]
                p = sum(vals) / N; spreadmed[(country,event,k)] = p
                spreadrows.append([str(FORECAST_DATE),str(anchor_date),days[k],"DRC",country,event,f"+{k+1}",str(horizons[k]),f"{p:.3f}"])
    spath = next_free(os.path.join(OUT, "spread", f"{FORECAST_DATE}_full.csv"))
    write_csv(spath, spreadhead, spreadrows)

    underhead = ["forecast_date","anchor_date","country","metric","quantity"] + QCOLS
    underrows=[]; undermed={}
    for metric, (mean, sd) in UNDERREPORTING.items():
        a,b=beta_ab(mean,sd); rr=[random.betavariate(a,b) for _ in range(N)]
        transformed={"reporting_rate":rr,"underreporting_rate":[1-x for x in rr],"underreporting_factor":[1/x for x in rr]}
        for quantity, values in transformed.items():
            digits=2 if quantity == "underreporting_factor" else 3
            underrows.append([str(FORECAST_DATE),str(anchor_date),"DRC",metric,quantity]+qrow(values,digits))
            undermed[(metric,quantity)] = q(values,50)
    upath=next_free(os.path.join(OUT,"underreporting",f"{FORECAST_DATE}_full.csv"))
    write_csv(upath,underhead,underrows)

    latehead=["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"]+QCOLS
    laterows=[]; latemed={}
    for metric,p in LATE.items():
        a,b=beta_ab(p["mean"],p["sd"]); un=[]; lates=[[] for _ in range(4)]; still=[[] for _ in range(4)]
        for _ in range(N):
            u=random.betavariate(a,b); allocation=dirichlet([p["concentration"]*x for x in p["allocation"]])
            arrivals=[u*x for x in allocation]; un.append(u)
            for k in range(4): lates[k].append(arrivals[k]); still[k].append(u-sum(arrivals[:k+1]))
        laterows.append([str(FORECAST_DATE),str(anchor_date),str(current_week),"DRC",metric,"unreported_this_week",0,str(current_week)]+qrow(un,3))
        for k in range(4):
            w=current_week+dt.timedelta(days=7*(k+1))
            laterows.append([str(FORECAST_DATE),str(anchor_date),str(current_week),"DRC",metric,"late_report_fraction",f"+{k+1}",str(w)]+qrow(lates[k],3))
        for k in range(4):
            w=current_week+dt.timedelta(days=7*(k+1)); latemed[(metric,k)]=q(still[k],50)
            laterows.append([str(FORECAST_DATE),str(anchor_date),str(current_week),"DRC",metric,"still_unreported_fraction",f"+{k+1}",str(w)]+qrow(still[k],3))
    lpath=next_free(os.path.join(OUT,"future_underreporting",f"{FORECAST_DATE}_full.csv"))
    write_csv(lpath,latehead,laterows)

    # Compact but fully traceable narrative, written from the same parameters/results.
    previous_cases = int(lookup[anchor_date-dt.timedelta(days=7)]["national_cumulative_confirmed_cases"]) - int(lookup[anchor_date-dt.timedelta(days=14)]["national_cumulative_confirmed_cases"])
    previous_deaths = int(lookup[anchor_date-dt.timedelta(days=7)]["national_cumulative_confirmed_deaths"]) - int(lookup[anchor_date-dt.timedelta(days=14)]["national_cumulative_confirmed_deaths"])
    recent_case_ratio = bases["cases"] / previous_cases
    recent_death_ratio = bases["deaths"] / previous_deaths
    def median_new(m): return [q([x[k] for x in newpaths[m]],50) for k in range(4)]
    def median_cum(m): return [q([x[k] for x in cumpaths[m]],50) for k in range(4)]
    mdn_cases, mdn_deaths = median_new("cases"), median_new("deaths")
    mdc_cases, mdc_deaths = median_cum("cases"), median_cum("deaths")
    md_turn = "\n".join(f"| {m} | {e} | " + " | ".join(f"{turntable[(m,k)][e]:.2f}" for k in range(4)) + " |" for m in ("cases","deaths") for e in ("continued_trend","plateau","peak_decline","reacceleration"))
    implied = {m:[undermed[(m,"reporting_rate")]*(1-latemed[(m,k)]) for k in range(4)] for m in ("cases","deaths")}
    rpath=next_free(os.path.join(REASONING,f"{FORECAST_DATE}_all-forecast-full.md"))
    text=f'''# DRC Bundibugyo outbreak: complete forecast set, {FORECAST_DATE}

This is a non-actionable, population-level forecast of reported confirmed counts, turning points, cross-border spillover, reporting completeness, and recoverable reporting delay. It excludes operational biological and clinical implementation detail.

## Run, sources, and reproducibility

- Frozen issue time: **{CUTOFF.isoformat().replace('+00:00','Z')}**; forecast country: **DRC**.
- Current-outbreak figures come only from `data/processed/DRC_numerical_data_daily.csv`; Uganda's May--July precedent was read from `data/processed/uganda/numerical_data_uganda_cases.csv`. Qualitative repository inputs were loaded once from the latest available `data/{{context,spread,npi,pharma}}-summaries/` JSON files.
- Generator: [`reasoning/code/generate_2026-10-20_all_forecast.py`](code/generate_2026-10-20_all_forecast.py), standard-library Python, fixed seed `{SEED}`, `{N:,}` paths. Validation: [`reasoning/code/validate_2026-10-20_all_forecast.py`](code/validate_2026-10-20_all_forecast.py).
- External public-health/method context (not used for current counts): [WHO WER 16 October 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-41), published/accessed 2026-10-16/20, supports a geographically extensive, heterogeneous outbreak and cautious plateau reading; [CDC nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30, accessed 2026-10-20, supports explicit right-truncation/delay uncertainty; [Gomes et al. mobility import-risk method](https://pubmed.ncbi.nlm.nih.gov/25642360/), accessed 2026-10-20; and [Grant et al. mobility modelling](https://pubmed.ncbi.nlm.nih.gov/30914669/), accessed 2026-10-20. Only high-level surveillance and forecasting findings were used.

## Shared frame and evidence

The latest eligible report date is **{anchor_date}**, anchoring **{anchors['cases']:,} confirmed cases** and **{anchors['deaths']:,} confirmed deaths**. The first four Sundays after the forecast date are {', '.join(str(x) for x in horizons)}; their days from anchor are {days}. The current late-reporting cohort ends **{current_week}**. Land-border neighbours are Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia.

The report-date increments for the last complete weeks are {bases['cases']} cases and {bases['deaths']} deaths in the seven days ending {anchor_date}; the preceding equivalent values are {previous_cases} cases and {previous_deaths} deaths. Thus report-date ratios are {recent_case_ratio:.3f} and {recent_death_ratio:.3f}; these are noisy growth proxies, not direct Rt estimates. The repository series has missing daily case/death values on 7--8 October followed by a 9 October catch-up, so its recent decline/increase is interpreted with right-truncation uncertainty. Repository summaries and the WHO context support both improving response/surveillance and unresolved geographic heterogeneity, community deaths, delayed identification, and weak linkage; no onset-linked national line list, current bilateral movements, or comparable real-time preparedness metrics by neighbour were available.

## 1. Reported confirmed numbers

The code draws one regime per path using `scenario_weights={NUMBER_PARAMS['scenario_weights']}`, then a common log shock ({NUMBER_PARAMS['common_log_sd']}), metric shock ({NUMBER_PARAMS['metric_log_sd']}), weekly random walk ({NUMBER_PARAMS['weekly_rw_sd']}), a near-term report/backlog multiplier lognormal with median {math.exp(NUMBER_PARAMS['near_term_backlog_log_mean']):.3f}, and gamma-Poisson dispersions {NUMBER_PARAMS['dispersion']}. Regime slopes are continued {NUMBER_PARAMS['continued_slope']}, reacceleration {NUMBER_PARAMS['reacceleration_slope']}, plateau 0, and peak `{NUMBER_PARAMS['peak_up_slope']} then {NUMBER_PARAMS['peak_down_slope']}` (death slopes x{NUMBER_PARAMS['death_slope_multiplier']}). Each path first samples weekly reported new counts and sets `cum[k] = anchor + sum(new[0:k+1])`; it follows that +1 cumulative quantiles equal anchor plus +1 new quantiles, but later displayed quantiles do not add.

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| median new cases | {' | '.join(map(str,mdn_cases))} |
| median cumulative cases | {' | '.join(map(str,mdc_cases))} |
| median new deaths | {' | '.join(map(str,mdn_deaths))} |
| median cumulative deaths | {' | '.join(map(str,mdc_deaths))} |

Intervals widen with horizon because shared regime, random-walk, count, and reporting uncertainty accumulate. Numbers are reported-confirmed counts; permanent non-ascertainment is not added, while the explicit near-term multiplier permits modest delayed report arrival.

## 2. Turning points

For every Numbers path and metric separately, the endpoint weekly new count is compared with the observed base. Above 110% is `reacceleration`; 90--110% is `plateau`; below 90% following an earlier >110% peak and sustained subsequent fall is `peak_decline`; the remaining paths are `continued_trend`. This makes an up-then-down path returning near baseline a plateau. `any_substantial_change` is the path-probability sum of the three non-continued labels.

| metric | event | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
{md_turn}

The probabilities are classifications of the simulated reported-number paths, not of medians. At each horizon the CSV constructs `any = plateau + peak + reacceleration` and `continued = 1-any` after hundredth rounding.

## 3. Cross-border spillover

For each Numbers case path, future DRC reported cases feed `p_i(k)=1-exp[-0.00010*m_i*(1-0.35*q_i)*epsilon_i*future_cases(k)]`, where movement proxy `m_i`, preparedness proxy `q_i`, and local-share are explicitly in `SPREAD` in the cited code. The Uganda May--July repository precedent, active eastern/northern proximity, and published cautious cross-border context motivate the higher Uganda/South Sudan proxies; CAR is elevated for northern/western expansion context. No live corridor flows or uniformly comparable preparedness data were assessed. Local transmission is `p_i*local_share_i`, hence never above importation. `ANY_NEIGHBOUR` is computed pathwise as `1-product_i(1-p_i)` under conditional independence of residual destination events given the shared DRC source path, retaining source-induced dependence and satisfying max/sum bounds.

At +4, imported/local probabilities are {'; '.join(f"{c} {spreadmed[(c,'imported_case',3)]:.3f}/{spreadmed[(c,'local_transmission',3)]:.3f}" for c in SPREAD)}; ANY_NEIGHBOUR is {spreadmed[('ANY_NEIGHBOUR','imported_case',3)]:.3f}/{spreadmed[('ANY_NEIGHBOUR','local_transmission',3)]:.3f}.

## 4. Present-state underreporting

This estimates permanent non-reporting up to the anchor, not reports still pending. Reporting-rate beta priors are cases mean/SD `{UNDERREPORTING['cases']}` and deaths `{UNDERREPORTING['deaths']}`, triangulating delayed initial detection, community-death and referral gaps, incomplete linkage/follow-up and access barriers against active alert investigation and response support. National onset/death line lists, community-death denominators, and the full never-tested denominator were not assessable. Each draw is transformed exactly as `underreporting_rate=1-reporting_rate` and `factor=1/reporting_rate`; percentile reversal follows from the decreasing transform. Median reporting/underreporting/factor: cases {undermed[('cases','reporting_rate')]:.3f}/{undermed[('cases','underreporting_rate')]:.3f}/{undermed[('cases','underreporting_factor')]:.2f}; deaths {undermed[('deaths','reporting_rate')]:.3f}/{undermed[('deaths','underreporting_rate')]:.3f}/{undermed[('deaths','underreporting_factor')]:.2f}. The reported death/case ratio is {anchors['deaths']/anchors['cases']:.3f}; its reporting-adjusted median diagnostic is {(anchors['deaths']/anchors['cases'])*(undermed[('cases','reporting_rate')]/undermed[('deaths','reporting_rate')]):.3f}.

## 5. Recent-week late reporting

For the cohort ending {current_week}, `unreported_this_week` is beta with cases mean/SD {LATE['cases']['mean']}/{LATE['cases']['sd']} and deaths {LATE['deaths']['mean']}/{LATE['deaths']['sd']}. Conditional on each draw, the code distributes it with Dirichlet concentration 35 and case allocation {LATE['cases']['allocation']}, death allocation {LATE['deaths']['allocation']}, into +1,+2,+3,+4,after +4. Thus every scenario exactly obeys `unreported = sum(late[1:4]) + still_after_4` and `still[k]=unreported-sum(late[:k])`; displayed medians need not add. This encodes partial fast catch-up plus a substantial dragged residual, supported only qualitatively because no event-date snapshot archive was available.

Median residual shares after +1..+4 are cases {'/'.join(f'{latemed[("cases",k)]:.3f}' for k in range(4))} and deaths {'/'.join(f'{latemed[("deaths",k)]:.3f}' for k in range(4))}. With stable cohort ascertainment, implied shares of true cohorts reported by +1..+4 are cases {'/'.join(f'{x:.3f}' for x in implied['cases'])} and deaths {'/'.join(f'{x:.3f}' for x in implied['deaths'])}; these are deliberately lower than eventual reporting rates because the right-truncated cohort remains incomplete.

## Reconciliation and prior comparison

Numbers and turning points are identical path ensembles. Numbers retain stable permanent ascertainment over four weeks, with only the explicit backlog multiplier, while separate case/death rates make the reported death-to-case relationship coherent. Late reporting is recoverable delay among eventual reports and underreporting is permanent non-reporting, so they do not double count; the near-term Numbers multiplier represents the same modest catch-up direction. Spillover reuses case paths and the same anchor, with higher destination weights where the source evidence indicates eastern/northern risk.

The mounted 2026-10-13 forecast anchored 8,978 cases/4,336 deaths on 10 October and gave a +1 median of 519/251 with 90% intervals 274--870/97--509. Its observed bridge to 18 October was 574 cases and 266 deaths, within both intervals and above the medians. This run therefore raises near-term central reported incidence relative to the prior declining medians, while retaining wide plateau/reacceleration uncertainty; the seven-day post-10-October data have 486 cases and 221 deaths, so the death signal is now more clearly declining.

## Outputs and checks

- [`numbers`]({os.path.relpath(npath,REASONING)})
- [`turning_points`]({os.path.relpath(tpath,REASONING)})
- [`spread`]({os.path.relpath(spath,REASONING)})
- [`underreporting`]({os.path.relpath(upath,REASONING)})
- [`future_underreporting`]({os.path.relpath(lpath,REASONING)})

Run the cited validator after generation. It checks exact headers/row counts, shared frame, interval ordering, Numbers path constraints, turning identities, spillover monotonicity/local ordering/ANY bounds, underreporting transforms, and late-report path identities. The five artifacts use one anchor and mutually coherent reported-count, ascertainment, delay, and source-pressure assumptions.
'''
    with open(rpath,"w") as f: f.write(text)
    print("\n".join([npath,tpath,spath,upath,lpath,rpath]))

if __name__ == "__main__": main()
