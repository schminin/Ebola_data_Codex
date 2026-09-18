"""Generate and validate the reconciled 2026-07-28 full forecast set.

All outbreak observations are read from the frozen repository.  Scenario
quantiles below are an explicitly elicited, reconciled forecast conditional on
those observations and the qualitative evidence; this program does not fetch
data or modify any input.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ISSUE = "2026-07-28"
COUNTRIES = ["DRC", "Uganda"]
ANCHOR = {"DRC": ("2026-07-25", 3200, 1405), "Uganda": ("2026-07-21", 20, 2)}
HORIZON_DATES = {1: "2026-08-02", 2: "2026-08-09", 3: "2026-08-16", 4: "2026-08-23"}
DAYS = {"DRC": {1: 8, 2: 15, 3: 22, 4: 29}, "Uganda": {1: 12, 2: 19, 3: 26, 4: 33}}
CURRENT_WEEK = "2026-07-26"
NEIGHBOURS = ["Republic of the Congo", "Central African Republic", "South Sudan", "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya"]
Q = ("median", "lo50", "hi50", "lo90", "hi90")


def vals(median, lo50, hi50, lo90, hi90):
    """Store output order but make ordering checks unambiguous."""
    return dict(zip(Q, (median, lo50, hi50, lo90, hi90)))


# Weekly reported-confirmed incidence.  DRC follows a damped continuation after
# the 22 July reporting step; Uganda's central path remains a silent contained
# chain, with upper tails for reintroduction.
NEW = {
    "DRC": {
        "cases": [vals(1050, 830, 1310, 600, 1700), vals(1250, 930, 1620, 600, 2150), vals(1450, 1020, 1970, 600, 2750), vals(1650, 1120, 2350, 650, 3400)],
        "deaths": [vals(490, 380, 620, 270, 800), vals(590, 440, 780, 290, 1030), vals(700, 500, 960, 300, 1320), vals(800, 560, 1130, 310, 1600)],
    },
    "Uganda": {
        "cases": [vals(0, 0, 1, 0, 3), vals(0, 0, 2, 0, 6), vals(0, 0, 2, 0, 10), vals(0, 0, 3, 0, 14)],
        "deaths": [vals(0, 0, 0, 0, 1), vals(0, 0, 0, 0, 1), vals(0, 0, 0, 0, 1), vals(0, 0, 1, 0, 1)],
    },
}

# Four exclusive endpoint regimes in order plateau, peak/decline, reacceleration.
REGIMES = {
    "DRC": {
        "cases": [(0.14, 0.08, 0.20), (0.14, 0.10, 0.22), (0.14, 0.12, 0.24), (0.14, 0.14, 0.25)],
        "deaths": [(0.14, 0.08, 0.15), (0.15, 0.10, 0.16), (0.15, 0.12, 0.18), (0.15, 0.14, 0.20)],
    },
    "Uganda": {
        "cases": [(0.12, 0.05, 0.18), (0.13, 0.06, 0.20), (0.14, 0.07, 0.22), (0.14, 0.08, 0.25)],
        "deaths": [(0.12, 0.05, 0.13), (0.13, 0.06, 0.14), (0.13, 0.07, 0.16), (0.14, 0.08, 0.18)],
    },
}

# Cumulative risks of one *confirmed* import, then the lower risk of an onward
# generation.  Values are structural-prior calibrated using the active DRC-
# Uganda corridor, realized Uganda importations, and country-specific readiness.
IMPORTS = {
    "Republic of the Congo": [0.020, 0.030, 0.040, 0.060],
    "Central African Republic": [0.030, 0.050, 0.070, 0.100],
    "South Sudan": [0.080, 0.130, 0.180, 0.230],
    "Rwanda": [0.035, 0.055, 0.080, 0.110],
    "Burundi": [0.020, 0.032, 0.045, 0.065],
    "Tanzania": [0.035, 0.055, 0.080, 0.115],
    "Zambia": [0.010, 0.017, 0.026, 0.038],
    "Angola": [0.008, 0.014, 0.022, 0.032],
    "Kenya": [0.065, 0.105, 0.150, 0.200],
}
LOCAL = {
    "Republic of the Congo": [0.004, 0.007, 0.010, 0.015],
    "Central African Republic": [0.006, 0.011, 0.016, 0.024],
    "South Sudan": [0.015, 0.027, 0.042, 0.060],
    "Rwanda": [0.007, 0.012, 0.018, 0.027],
    "Burundi": [0.004, 0.007, 0.010, 0.016],
    "Tanzania": [0.006, 0.011, 0.017, 0.026],
    "Zambia": [0.002, 0.004, 0.006, 0.010],
    "Angola": [0.002, 0.003, 0.005, 0.008],
    "Kenya": [0.012, 0.022, 0.035, 0.050],
}

# Reporting-rate quantiles listed as lo90, lo50, median, hi50, hi90.  The
# underreporting rate and factor are mathematically transformed from these same
# draws, rather than independently elicited.
REPORTING = {
    "DRC": {"cases": (0.25, 0.34, 0.42, 0.53, 0.65), "deaths": (0.34, 0.46, 0.58, 0.70, 0.82)},
    "Uganda": {"cases": (0.62, 0.74, 0.82, 0.89, 0.96), "deaths": (0.70, 0.80, 0.88, 0.94, 0.98)},
}

# Delay components use [lo90, lo50, median, hi50, hi90] and satisfy exact
# cohort identities at every listed quantile.  Values are fractions of the
# current week's true cohort, not fractions of reported counts.
DELAY = {
    "DRC": {
        "cases": {"unreported": (.55, .67, .76, .85, .92), "late": [(.03, .05, .07, .09, .11), (.02, .03, .04, .05, .07), (.01, .02, .03, .03, .05), (.01, .01, .02, .02, .03)]},
        "deaths": {"unreported": (.44, .54, .64, .73, .84), "late": [(.03, .04, .06, .08, .10), (.02, .03, .04, .05, .07), (.01, .02, .03, .03, .05), (.01, .01, .02, .02, .03)]},
    },
    "Uganda": {
        "cases": {"unreported": (.12, .22, .33, .45, .60), "late": [(.02, .04, .06, .09, .12), (.02, .03, .04, .05, .07), (.01, .02, .02, .03, .04), (.01, .01, .01, .02, .03)]},
        "deaths": {"unreported": (.08, .17, .25, .37, .52), "late": [(.02, .03, .05, .07, .10), (.01, .02, .03, .04, .06), (.01, .01, .02, .03, .04), (.01, .01, .01, .02, .03)]},
    },
}


def ordered(d):
    return d["lo90"] <= d["lo50"] <= d["median"] <= d["hi50"] <= d["hi90"]


def write_csv(path, header, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader()
        writer.writerows(rows)


def number_rows():
    rows = []
    for country in COUNTRIES:
        anchor_date, case_anchor, death_anchor = ANCHOR[country]
        for metric, anchor in (("cases", case_anchor), ("deaths", death_anchor)):
            running = {q: 0 for q in Q}
            for h, week in enumerate(NEW[country][metric], 1):
                running = {q: running[q] + week[q] for q in Q}
                common = {"forecast_date": ISSUE, "anchor_date": anchor_date, "days_from_anchor": DAYS[country][h], "country": country, "metric": metric, "horizon": f"+{h}", "horizon_date": HORIZON_DATES[h]}
                rows.append({**common, "type": "new", **week})
                rows.append({**common, "type": "cumulative", **{q: anchor + running[q] for q in Q}})
    return rows


def turning_rows():
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            for h, (plateau, decline, reacc) in enumerate(REGIMES[country][metric], 1):
                change = plateau + decline + reacc
                events = {"continued_trend": 1 - change, "any_substantial_change": change, "plateau": plateau, "peak_decline": decline, "reacceleration": reacc}
                for event, p in events.items():
                    rows.append({"forecast_date": ISSUE, "anchor_date": ANCHOR[country][0], "days_from_anchor": DAYS[country][h], "country": country, "metric": metric, "event": event, "horizon": f"+{h}", "horizon_date": HORIZON_DATES[h], "probability": f"{p:.2f}"})
    return rows


def spread_rows():
    rows = []
    for event, table in (("imported_case", IMPORTS), ("local_transmission", LOCAL)):
        for neighbour in NEIGHBOURS:
            for h, p in enumerate(table[neighbour], 1):
                rows.append({"forecast_date": ISSUE, "anchor_date": ANCHOR["DRC"][0], "days_from_anchor": DAYS["DRC"][h], "source_countries": "DRC;Uganda", "neighbour_country": neighbour, "event": event, "horizon": f"+{h}", "horizon_date": HORIZON_DATES[h], "probability": f"{p:.3f}"})
        for h in range(4):
            p = 1 - math.prod(1 - table[n][h] for n in NEIGHBOURS)
            rows.append({"forecast_date": ISSUE, "anchor_date": ANCHOR["DRC"][0], "days_from_anchor": DAYS["DRC"][h + 1], "source_countries": "DRC;Uganda", "neighbour_country": "ANY_NEIGHBOUR", "event": event, "horizon": f"+{h + 1}", "horizon_date": HORIZON_DATES[h + 1], "probability": f"{p:.3f}"})
    return rows


def underreport_rows():
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            lo90, lo50, med, hi50, hi90 = REPORTING[country][metric]
            rate = vals(med, lo50, hi50, lo90, hi90)
            under = vals(1 - med, 1 - hi50, 1 - lo50, 1 - hi90, 1 - lo90)
            factor = vals(1 / med, 1 / hi50, 1 / lo50, 1 / hi90, 1 / lo90)
            for quantity, data in (("reporting_rate", rate), ("underreporting_rate", under), ("underreporting_factor", factor)):
                row = {"forecast_date": ISSUE, "anchor_date": ANCHOR[country][0], "country": country, "metric": metric, "quantity": quantity}
                for q in Q:
                    row[q] = f"{data[q]:.2f}" if quantity == "underreporting_factor" else f"{data[q]:.3f}"
                rows.append(row)
    return rows


def delay_dict(qvals):
    return vals(qvals[2], qvals[1], qvals[3], qvals[0], qvals[4])


def late_rows():
    rows = []
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            spec = DELAY[country][metric]
            unreported = delay_dict(spec["unreported"])
            base = {"forecast_date": ISSUE, "anchor_date": ANCHOR[country][0], "current_week_ending": CURRENT_WEEK, "country": country, "metric": metric}
            rows.append({**base, "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": CURRENT_WEEK, **{q: f"{unreported[q]:.3f}" for q in Q}})
            cumulative = [0.0] * 5
            for h, component in enumerate(spec["late"], 1):
                late = delay_dict(component)
                cumulative = [a + b for a, b in zip(cumulative, component)]
                residual = tuple(a - b for a, b in zip(spec["unreported"], cumulative))
                still = delay_dict(residual)
                rows.append({**base, "quantity": "late_report_fraction", "horizon": f"+{h}", "horizon_week_ending": HORIZON_DATES[h], **{q: f"{late[q]:.3f}" for q in Q}})
                rows.append({**base, "quantity": "still_unreported_fraction", "horizon": f"+{h}", "horizon_week_ending": HORIZON_DATES[h], **{q: f"{still[q]:.3f}" for q in Q}})
    return rows


def validate(nrows, trows, srows, urows, lrows):
    assert len(nrows) == 32 and len(trows) == 80 and len(srows) == 80 and len(urows) == 12 and len(lrows) == 36
    for row in nrows:
        assert ordered(row)
        assert all(float(row[q]).is_integer() and row[q] >= 0 for q in Q)
        anchor = ANCHOR[row["country"]][1 if row["metric"] == "cases" else 2]
        if row["type"] == "cumulative": assert row["lo90"] >= anchor
    # cumulative equals anchor plus same-quantile running weekly incidence
    index = {(r["country"], r["metric"], r["type"], r["horizon"]): r for r in nrows}
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            anchor = ANCHOR[country][1 if metric == "cases" else 2]
            for q in Q:
                run = 0
                for h in range(1, 5):
                    run += index[country, metric, "new", f"+{h}"][q]
                    assert index[country, metric, "cumulative", f"+{h}"][q] == anchor + run
    grouped = defaultdict(dict)
    for row in trows: grouped[row["country"], row["metric"], row["horizon"]][row["event"]] = float(row["probability"])
    assert len(grouped) == 16
    for k, x in grouped.items():
        assert 0 < x["continued_trend"] < 1 and abs(x["continued_trend"] + x["any_substantial_change"] - 1) < 1e-9
        assert abs(x["any_substantial_change"] - x["plateau"] - x["peak_decline"] - x["reacceleration"]) < 1e-9
    for country in COUNTRIES:
        for h in range(1, 5): assert grouped[country, "deaths", f"+{h}"]["any_substantial_change"] <= grouped[country, "cases", f"+{h}"]["any_substantial_change"]
    by_spread = defaultdict(dict)
    for row in srows: by_spread[row["event"], row["neighbour_country"], row["horizon"]] = float(row["probability"])
    for event in ("imported_case", "local_transmission"):
        for n in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
            ps = [by_spread[event, n, f"+{h}"] for h in range(1, 5)]
            assert all(0 < p < 1 for p in ps) and ps == sorted(ps)
        for h in range(1, 5):
            imp = by_spread["imported_case", "ANY_NEIGHBOUR", f"+{h}"]
            loc = by_spread["local_transmission", "ANY_NEIGHBOUR", f"+{h}"]
            indiv = [by_spread["imported_case", n, f"+{h}"] for n in NEIGHBOURS]
            assert loc <= imp and max(indiv) <= imp <= sum(indiv) + 1e-9
            for n in NEIGHBOURS: assert by_spread["local_transmission", n, f"+{h}"] <= by_spread["imported_case", n, f"+{h}"]
    for row in urows:
        d = {q: float(row[q]) for q in Q}; assert ordered(d)
    un = {(r["country"], r["metric"], r["quantity"]): r for r in urows}
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            rr, ur, uf = (un[country, metric, x] for x in ("reporting_rate", "underreporting_rate", "underreporting_factor"))
            for q in Q: assert abs(float(ur[q]) - (1 - float(rr[{"lo90":"hi90","lo50":"hi50","median":"median","hi50":"lo50","hi90":"lo90"}[q]]))) < .002
            assert float(un["Uganda", metric, "underreporting_rate"]["median"]) <= float(un["DRC", metric, "underreporting_rate"]["median"])
    delays = defaultdict(dict)
    for row in lrows: delays[row["country"], row["metric"], row["quantity"], row["horizon"]] = row
    for country in COUNTRIES:
        for metric in ("cases", "deaths"):
            base = delays[country, metric, "unreported_this_week", "0"]
            for q in Q:
                late_sum = sum(float(delays[country, metric, "late_report_fraction", f"+{h}"][q]) for h in range(1, 5))
                final = float(delays[country, metric, "still_unreported_fraction", "+4"][q])
                assert abs(float(base[q]) - late_sum - final) < .001
            previous = 1
            for h in range(1, 5):
                still = delays[country, metric, "still_unreported_fraction", f"+{h}"]
                d = {q: float(still[q]) for q in Q}; assert ordered(d) and d["median"] <= previous
                previous = d["median"]


def main():
    nrows, trows, srows, urows, lrows = number_rows(), turning_rows(), spread_rows(), underreport_rows(), late_rows()
    validate(nrows, trows, srows, urows, lrows)
    write_csv(ROOT / "forecasts/all/numbers/2026-07-28_full.csv", ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90"], nrows)
    write_csv(ROOT / "forecasts/all/turning_points/2026-07-28_full.csv", ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event", "horizon", "horizon_date", "probability"], trows)
    write_csv(ROOT / "forecasts/all/spread/2026-07-28_full.csv", ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country", "event", "horizon", "horizon_date", "probability"], srows)
    write_csv(ROOT / "forecasts/all/underreporting/2026-07-28_full.csv", ["forecast_date", "anchor_date", "country", "metric", "quantity", "median", "lo50", "hi50", "lo90", "hi90"], urows)
    write_csv(ROOT / "forecasts/all/future_underreporting/2026-07-28_full.csv", ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50", "lo90", "hi90"], lrows)
    print("validated: numbers=32 turning_points=80 spread=80 underreporting=12 future_underreporting=36")


if __name__ == "__main__":
    main()
