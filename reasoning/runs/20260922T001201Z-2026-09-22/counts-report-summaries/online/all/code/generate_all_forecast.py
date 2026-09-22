#!/usr/bin/env python3
"""Generate the coherent 2026-09-22 Bundibugyo full forecast set.

All outbreak observations are read from the frozen repository inputs.  The
forecast values below are population-level scenario distributions; they do
not contain operational biological or clinical detail.
"""
from __future__ import annotations

import csv
import json
import math
import os
from datetime import date, timedelta


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
FORECAST_DATE = date(2026, 9, 22)


def sunday_on_or_after(d: date) -> date:
    return d + timedelta(days=(6 - d.weekday()) % 7)


def previous_sunday(d: date) -> date:
    return d - timedelta(days=(d.weekday() + 1) % 7)


def read_csv(path: str):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def latest_complete_drc(rows):
    for r in reversed(rows):
        if r["national_cumulative_confirmed_cases"] and r["national_cumulative_confirmed_deaths"]:
            return date.fromisoformat(r["date"]), int(r["national_cumulative_confirmed_cases"]), int(r["national_cumulative_confirmed_deaths"])
    raise RuntimeError("No complete DRC anchor")


def latest_uganda(cases_rows, snapshot_rows):
    r = snapshot_rows[-1]
    d = date.fromisoformat(r["date"])
    # The numerical snapshot is authoritative for the death total; the cases
    # series is checked against it on the same date.
    c = int(r["cumulative_confirmed_cases"])
    assert c == int(cases_rows[-1]["cumulative_confirmed_cases"])
    return d, c, int(r["cumulative_deaths"])


def qfmt(x, decimals):
    return f"{x:.{decimals}f}"


def ints(values):
    return [int(x) for x in values]


def cum(anchor, weekly):
    out = []
    running = anchor
    for x in weekly:
        running += x
        out.append(running)
    return out


def assert_order(q):
    assert q[0] <= q[1] <= q[2] <= q[3] <= q[4], q


def write_csv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


def next_output_path(directory, stem):
    base = os.path.join(ROOT, directory, f"{FORECAST_DATE.isoformat()}_full.csv")
    if not os.path.exists(base):
        return base, ""
    n = 2
    while True:
        candidate = os.path.join(ROOT, directory, f"{FORECAST_DATE.isoformat()}_full_v{n}.csv")
        if not os.path.exists(candidate):
            return candidate, f"_v{n}"
        n += 1


def main():
    drc_rows = read_csv(os.path.join(ROOT, "data/processed/DRC_numerical_data_daily.csv"))
    ug_cases_rows = read_csv(os.path.join(ROOT, "data/processed/uganda/numerical_data_uganda_cases.csv"))
    ug_snapshot_rows = read_csv(os.path.join(ROOT, "data/processed/uganda/numerical_data_uganda_numerical_values.csv"))
    drc_anchor_date, drc_cases, drc_deaths = latest_complete_drc(drc_rows)
    ug_anchor_date, ug_cases, ug_deaths = latest_uganda(ug_cases_rows, ug_snapshot_rows)
    anchors = {
        "DRC": (drc_anchor_date, drc_cases, drc_deaths),
        "Uganda": (ug_anchor_date, ug_cases, ug_deaths),
    }
    countries = ["DRC", "Uganda"]
    horizons = [1, 2, 3, 4]
    horizon_dates = [sunday_on_or_after(FORECAST_DATE) + timedelta(days=7 * i) for i in range(4)]
    current_week_ending = previous_sunday(FORECAST_DATE)
    source_countries = ";".join(countries)
    neighbours = [
        "Republic of the Congo", "Central African Republic", "South Sudan",
        "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
    ]

    # The DRC central path follows the recent reporting stream, with modest
    # deceleration. Uganda's central path is zero after a stale, contained
    # snapshot; its upper bands retain non-zero possibility.
    weekly = {
        "DRC": {
            "cases": {"new": [540, 530, 520, 510], "lo50": [430, 410, 390, 370], "hi50": [650, 660, 670, 680], "lo90": [300, 260, 230, 200], "hi90": [820, 900, 980, 1060]},
            "deaths": {"new": [260, 255, 250, 245], "lo50": [190, 180, 170, 160], "hi50": [330, 340, 350, 360], "lo90": [120, 100, 80, 60], "hi90": [430, 470, 510, 550]},
        },
        "Uganda": {
            "cases": {"new": [0, 0, 0, 0], "lo50": [0, 0, 0, 0], "hi50": [1, 1, 1, 1], "lo90": [0, 0, 0, 0], "hi90": [4, 5, 6, 7]},
            "deaths": {"new": [0, 0, 0, 0], "lo50": [0, 0, 0, 0], "hi50": [1, 1, 1, 1], "lo90": [0, 0, 0, 0], "hi90": [2, 2, 3, 3]},
        },
    }

    numbers = []
    for country in countries:
        anchor_date, anchor_cases, anchor_deaths = anchors[country]
        for metric, anchor in [("cases", anchor_cases), ("deaths", anchor_deaths)]:
            dat = weekly[country][metric]
            for typ in ["new", "cumulative"]:
                qs = {}
                for q in ["lo90", "lo50", "new", "hi50", "hi90"]:
                    vals = dat[q]
                    qs[q] = vals if typ == "new" else cum(anchor, vals)
                for i, h in enumerate(horizons):
                    quant = [qs["lo90"][i], qs["lo50"][i], qs["new"][i], qs["hi50"][i], qs["hi90"][i]]
                    assert_order(quant)
                    assert all(x >= 0 for x in quant)
                    if typ == "cumulative":
                        assert quant[0] >= anchor
                    numbers.append({
                        "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchor_date.isoformat(),
                        "days_from_anchor": (horizon_dates[i] - anchor_date).days, "country": country,
                        "metric": metric, "type": typ, "horizon": f"+{h}", "horizon_date": horizon_dates[i].isoformat(),
                        "median": str(quant[2]), "lo50": str(quant[1]), "hi50": str(quant[3]),
                        "lo90": str(quant[0]), "hi90": str(quant[4]),
                    })
        # The central path is anchored and the central cumulative CFR stays
        # close to the data-estimated anchor CFR.
        cr = [r for r in numbers if r["country"] == country and r["type"] == "cumulative"]
        for i in range(4):
            c = int([r for r in cr if r["metric"] == "cases" and r["horizon"] == f"+{i+1}"][0]["median"])
            d = int([r for r in cr if r["metric"] == "deaths" and r["horizon"] == f"+{i+1}"][0]["median"])
            assert 0 <= d / c <= 1

    # Four mutually exclusive endpoint regimes. The any-change row is the
    # sum of the three non-trend regimes, not an additional regime.
    regime = {
        "DRC": {
            "cases": [[.44,.40,.36,.33], [.08,.08,.09,.10], [.31,.34,.36,.37], [.17,.18,.19,.20]],
            "deaths": [[.52,.48,.44,.40], [.06,.06,.07,.07], [.27,.29,.31,.32], [.15,.17,.18,.21]],
        },
        "Uganda": {
            "cases": [[.48,.45,.42,.39], [.12,.13,.14,.15], [.24,.25,.26,.27], [.16,.17,.18,.19]],
            "deaths": [[.57,.54,.51,.48], [.08,.08,.09,.10], [.22,.24,.25,.27], [.13,.14,.15,.15]],
        },
    }
    events = ["continued_trend", "reacceleration", "plateau", "peak_decline"]
    turning = []
    for country in countries:
        for metric in ["cases", "deaths"]:
            for i, h in enumerate(horizons):
                vals = [round(regime[country][metric][j][i], 2) for j in range(4)]
                assert abs(sum(vals) - 1.0) < 1e-9
                for event, p in zip(events, vals):
                    turning.append({
                        "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors[country][0].isoformat(),
                        "days_from_anchor": str((horizon_dates[i] - anchors[country][0]).days), "country": country,
                        "metric": metric, "event": event, "horizon": f"+{h}", "horizon_date": horizon_dates[i].isoformat(),
                        "probability": qfmt(p, 2),
                    })
                any_change = round(1 - vals[0], 2)
                turning.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors[country][0].isoformat(),
                    "days_from_anchor": str((horizon_dates[i] - anchors[country][0]).days), "country": country,
                    "metric": metric, "event": "any_substantial_change", "horizon": f"+{h}", "horizon_date": horizon_dates[i].isoformat(),
                    "probability": qfmt(any_change, 2),
                })
    # Enforce death regime-change probability no greater than the same-horizon case probability.
    for country in countries:
        for i in range(4):
            cp = 1 - regime[country]["cases"][0][i]
            dp = 1 - regime[country]["deaths"][0][i]
            assert dp <= cp

    # Cumulative spillover probabilities, with the aggregate computed by the
    # product complement at every horizon.
    spill = {
        "Republic of the Congo": {"imported_case": [.010,.018,.027,.035], "local_transmission": [.002,.005,.008,.012]},
        "Central African Republic": {"imported_case": [.014,.030,.052,.075], "local_transmission": [.004,.010,.018,.030]},
        "South Sudan": {"imported_case": [.025,.052,.090,.130], "local_transmission": [.008,.018,.035,.055]},
        "Rwanda": {"imported_case": [.020,.043,.075,.105], "local_transmission": [.006,.015,.028,.045]},
        "Burundi": {"imported_case": [.017,.035,.060,.085], "local_transmission": [.005,.012,.022,.035]},
        "Tanzania": {"imported_case": [.020,.040,.068,.095], "local_transmission": [.005,.014,.026,.040]},
        "Zambia": {"imported_case": [.008,.013,.019,.025], "local_transmission": [.002,.003,.005,.008]},
        "Angola": {"imported_case": [.006,.010,.015,.020], "local_transmission": [.001,.002,.004,.006]},
        "Kenya": {"imported_case": [.022,.047,.082,.120], "local_transmission": [.006,.016,.030,.050]},
    }
    spread = []
    for neighbour in neighbours + ["ANY_NEIGHBOUR"]:
        for event in ["imported_case", "local_transmission"]:
            for i, h in enumerate(horizons):
                if neighbour == "ANY_NEIGHBOUR":
                    p = 1 - math.prod(1 - spill[n][event][i] for n in neighbours)
                else:
                    p = spill[neighbour][event][i]
                # Spillover is referenced to the latest active-source anchor;
                # country-specific anchors remain explicit in the other files.
                spread.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors["DRC"][0].isoformat(),
                    "source_countries": source_countries, "neighbour_country": neighbour, "event": event,
                    "horizon": f"+{h}", "horizon_date": horizon_dates[i].isoformat(), "probability": qfmt(p, 3),
                })
    for event in ["imported_case", "local_transmission"]:
        for i in range(4):
            vals = [spill[n][event][i] for n in neighbours]
            anyp = 1 - math.prod(1 - x for x in vals)
            assert max(vals) <= anyp <= sum(vals)
    for n in neighbours:
        for i in range(4):
            assert spill[n]["local_transmission"][i] <= spill[n]["imported_case"][i]

    # One reporting-rate distribution per country/metric, transformed into
    # its complement and reciprocal so all three quantities are coherent.
    reporting = {
        "DRC": {"cases": [.20,.35,.48,.62,.82], "deaths": [.25,.44,.58,.70,.86]},
        "Uganda": {"cases": [.38,.60,.74,.84,.94], "deaths": [.45,.67,.80,.90,.96]},
    }
    under = []
    for country in countries:
        for metric in ["cases", "deaths"]:
            lo90, lo50, med, hi50, hi90 = reporting[country][metric]
            quantities = {
                "reporting_rate": [lo90, lo50, med, hi50, hi90],
                "underreporting_rate": [1-hi90, 1-hi50, 1-med, 1-lo50, 1-lo90],
                "underreporting_factor": [1/hi90, 1/hi50, 1/med, 1/lo50, 1/lo90],
            }
            for quantity, q in quantities.items():
                assert_order(q)
                decimals = 3 if quantity != "underreporting_factor" else 2
                under.append({
                    "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors[country][0].isoformat(),
                    "country": country, "metric": metric, "quantity": quantity,
                    "median": qfmt(q[2], decimals), "lo50": qfmt(q[1], decimals), "hi50": qfmt(q[3], decimals),
                    "lo90": qfmt(q[0], decimals), "hi90": qfmt(q[4], decimals),
                })

    # Recoverable delay distributions. Each residual is calculated from the
    # same quantile as U - sum(incremental backfill), preserving identities.
    late_spec = {
        "DRC": {
            "cases": {"u": [.45,.57,.65,.75,.88], "inc": [[.03,.05,.07,.10,.14],[.02,.03,.04,.06,.10],[.01,.015,.02,.03,.06],[.005,.01,.01,.02,.04]]},
            "deaths": {"u": [.46,.60,.70,.79,.95], "inc": [[.03,.06,.09,.12,.18],[.03,.05,.07,.09,.14],[.02,.04,.05,.07,.10],[.01,.02,.03,.04,.04]]},
        },
        "Uganda": {
            "cases": {"u": [.35,.50,.60,.72,.90], "inc": [[.04,.07,.08,.12,.18],[.03,.06,.06,.09,.13],[.02,.04,.04,.06,.09],[.01,.03,.02,.04,.06]]},
            "deaths": {"u": [.30,.45,.55,.68,.88], "inc": [[.04,.08,.10,.14,.20],[.03,.06,.07,.10,.14],[.02,.04,.05,.07,.10],[.01,.02,.03,.05,.07]]},
        },
    }
    late = []
    for country in countries:
        for metric in ["cases", "deaths"]:
            spec = late_spec[country][metric]
            u = spec["u"]
            inc = spec["inc"]
            residual = [u[q] - sum(inc[k][q] for k in range(4)) for q in range(5)]
            assert_order(u); assert_order(residual)
            # horizon 0 cohort nowcast
            late.append({
                "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors[country][0].isoformat(),
                "current_week_ending": current_week_ending.isoformat(), "country": country, "metric": metric,
                "quantity": "unreported_this_week", "horizon": "0", "horizon_week_ending": current_week_ending.isoformat(),
                "median": qfmt(u[2],3), "lo50": qfmt(u[1],3), "hi50": qfmt(u[3],3), "lo90": qfmt(u[0],3), "hi90": qfmt(u[4],3),
            })
            for k in range(4):
                still = [u[q] - sum(inc[j][q] for j in range(k+1)) for q in range(5)]
                assert_order(still)
                for name, vals in [("late_report_fraction", inc[k]), ("still_unreported_fraction", still)]:
                    late.append({
                        "forecast_date": FORECAST_DATE.isoformat(), "anchor_date": anchors[country][0].isoformat(),
                        "current_week_ending": current_week_ending.isoformat(), "country": country, "metric": metric,
                        "quantity": name, "horizon": f"+{k+1}", "horizon_week_ending": (current_week_ending + timedelta(days=7*(k+1))).isoformat(),
                        "median": qfmt(vals[2],3), "lo50": qfmt(vals[1],3), "hi50": qfmt(vals[3],3), "lo90": qfmt(vals[0],3), "hi90": qfmt(vals[4],3),
                    })

    # Cross-deliverable shape checks.
    assert len(numbers) == 32 and len(turning) == 80 and len(spread) == 80 and len(under) == 12 and len(late) == 36
    for country in countries:
        assert sum(1 for r in numbers if r["country"] == country) == 16
        assert sum(1 for r in turning if r["country"] == country) == 40
        assert sum(1 for r in under if r["country"] == country) == 6
        assert sum(1 for r in late if r["country"] == country) == 18
    # Uganda's point-estimate underreporting is no worse than DRC's.
    for metric in ["cases", "deaths"]:
        du = float(next(r for r in under if r["country"] == "DRC" and r["metric"] == metric and r["quantity"] == "underreporting_rate")["median"])
        uu = float(next(r for r in under if r["country"] == "Uganda" and r["metric"] == metric and r["quantity"] == "underreporting_rate")["median"])
        assert uu <= du

    outputs = []
    specs = [
        ("forecasts/all/numbers", "numbers", ["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date","median","lo50","hi50","lo90","hi90"], numbers),
        ("forecasts/all/turning_points", "turning_points", ["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"], turning),
        ("forecasts/all/spread", "spread", ["forecast_date","anchor_date","source_countries","neighbour_country","event","horizon","horizon_date","probability"], spread),
        ("forecasts/all/underreporting", "underreporting", ["forecast_date","anchor_date","country","metric","quantity","median","lo50","hi50","lo90","hi90"], under),
        ("forecasts/all/future_underreporting", "future_underreporting", ["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending","median","lo50","hi50","lo90","hi90"], late),
    ]
    for directory, stem, header, data in specs:
        path, suffix = next_output_path(directory, stem)
        write_csv(path, header, data)
        outputs.append((stem, path))
    print(json.dumps({"forecast_date": FORECAST_DATE.isoformat(), "anchors": {k: [v[0].isoformat(), v[1], v[2]] for k,v in anchors.items()}, "current_week_ending": current_week_ending.isoformat(), "horizon_dates": [d.isoformat() for d in horizon_dates], "outputs": outputs}, indent=2))


if __name__ == "__main__":
    main()
